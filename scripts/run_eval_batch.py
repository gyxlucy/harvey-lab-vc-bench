#!/usr/bin/env python3
"""Run/resume a fixed task manifest through the agent, judge, and HTML reports.

Usage: .venv/bin/python scripts/run_eval_batch.py --manifest results/batches/NAME/manifest.json
The manifest records model, judge, max_turns, parallel, judge_parallel, and
tasks (each with task and run_id). Existing runs are reused only if their
configuration matches; failed grading is retried on the next invocation.
"""

import argparse
import html
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def run_command(cmd, log_path):
    with log_path.open("w", encoding="utf-8") as log:
        process = subprocess.Popen(
            cmd, cwd=ROOT, env={**os.environ, "LAB_ROOT": str(ROOT)},
            stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            return process.wait(timeout=3600)
        except BaseException:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
            raise


def summarize(rows):
    graded = [r for r in rows if r.get("status") == "completed"]
    total = sum(r["n_criteria"] for r in graded)
    passed = sum(r["n_passed"] for r in graded)
    return {
        "selected": len(rows), "graded": len(graded),
        "all_pass_tasks": sum(r["all_pass"] for r in graded),
        "all_pass_rate": sum(r["all_pass"] for r in graded) / len(graded) if graded else None,
        "criteria_passed": passed, "criteria_total": total,
        "criterion_pass_rate_pooled": passed / total if total else None,
        "criterion_pass_rate_macro": sum(r["n_passed"] / r["n_criteria"] for r in graded) / len(graded) if graded else None,
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "tasks": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--limit", type=int, help="Run only the first N tasks (for a pilot)")
    args = parser.parse_args()
    manifest = read_json(args.manifest)
    batch = args.manifest.resolve().parent
    selected = manifest["tasks"][:args.limit]
    if not selected or len({t["run_id"] for t in selected}) != len(selected):
        parser.error("Manifest must contain tasks with unique run IDs")
    for task in selected:
        for key, base in (("task", ROOT / "tasks"), ("run_id", ROOT / "results")):
            if not (base / task[key]).resolve().is_relative_to(base.resolve()):
                parser.error(f"Invalid {key}: {task[key]}")

    rows = [{**t, "status": "pending"} for t in selected]
    lock = threading.Lock()

    def update(index, **fields):
        with lock:
            rows[index].update(fields)
            summary = summarize(rows)
            (batch / "summary.tmp").write_text(json.dumps(summary, indent=2))
            (batch / "summary.tmp").replace(batch / "summary.json")
            print(f'[{index + 1:02}/{len(rows)}] {rows[index]["status"]}: {rows[index]["task"]}', flush=True)

    def work(index):
        row = rows[index]
        run_dir = ROOT / "results" / row["run_id"]
        stem = f"{index + 1:02}"
        try:
            metrics_path = run_dir / "metrics.json"
            config_path = run_dir / "config.json"
            if metrics_path.exists():
                config = read_json(config_path)
                expected = {"model": manifest["model"], "task": row["task"], "max_turns": manifest["max_turns"]}
                if any(config.get(k) != v for k, v in expected.items()):
                    raise ValueError("Saved run configuration differs from the manifest")
                update(index, status="agent_reused")
            else:
                update(index, status="agent_running")
                rc = run_command([
                    sys.executable, "-u", "-m", "lab_core.harness.run",
                    "--model", manifest["model"], "--task", row["task"],
                    "--run-id", row["run_id"], "--max-turns", str(manifest["max_turns"]),
                ], batch / f"{stem}-agent.log")
                if rc:
                    raise RuntimeError(f"Agent exited {rc}; see {stem}-agent.log")
            metrics = read_json(metrics_path)
            update(index, status="grading", turns=metrics["turn_count"],
                   finished_cleanly=metrics["finished_cleanly"], finish_reason=metrics["finish_reason"],
                   input_tokens=metrics["input_tokens"], output_tokens=metrics["output_tokens"],
                   agent_seconds=metrics["wall_clock_seconds"])
            scores_path = run_dir / "scores.json"
            saved = read_json(scores_path) if scores_path.exists() else {}
            if not saved or saved.get("n_grading_errors", 0) or saved.get("judge_model") != manifest["judge"]:
                rc = run_command([
                    sys.executable, "-u", "-m", "lab_core.evaluation.run_eval",
                    "--task", row["task"], "--run-id", row["run_id"],
                    "--judges", manifest["judge"], "--parallel", str(manifest["judge_parallel"]),
                    *(["--retry-errors"] if saved.get("n_grading_errors", 0) and saved.get("judge_model") == manifest["judge"] else []),
                ], batch / f"{stem}-judge.log")
                if rc:
                    raise RuntimeError(f"Judge exited {rc}; see {stem}-judge.log")
            scores = read_json(scores_path)
            if scores.get("n_grading_errors", 0):
                raise RuntimeError(f'{scores["n_grading_errors"]} criteria could not be graded')
            update(index, status="completed", n_criteria=scores["n_criteria"],
                   n_passed=scores["n_passed"], all_pass=scores["all_pass"])
        except Exception as error:
            update(index, status="error", error=f"{type(error).__name__}: {error}")

    with ThreadPoolExecutor(max_workers=manifest["parallel"]) as pool:
        for future in as_completed([pool.submit(work, i) for i in range(len(rows))]):
            future.result()

    summary = summarize(rows)
    table = []
    for row in rows:
        report = os.path.relpath(ROOT / "results" / row["run_id"] / "report.html", batch)
        score = f'{row["n_passed"]}/{row["n_criteria"]}' if row["status"] == "completed" else "—"
        verdict = ("PASS" if row["all_pass"] else "FAIL") if row["status"] == "completed" else row["status"]
        table.append(f'<tr><td><a href="{html.escape(report, quote=True)}">{html.escape(row["task"])}</a></td><td>{score}</td><td>{verdict}</td><td>{html.escape(row.get("error", ""))}</td></tr>')
    (batch / "report.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>LAB sample evaluation</title>'
        '<style>body{font:16px system-ui;max-width:1200px;margin:40px auto;padding:20px}td,th{text-align:left;padding:10px;border-bottom:1px solid #ddd}a{color:#176b59}</style>'
        f'<h1>{html.escape(manifest["name"])}</h1>'
        f'<p>Agent / judge: {html.escape(manifest["model"])} / {html.escape(manifest["judge"])}</p>'
        f'<p>{summary["graded"]}/{summary["selected"]} graded; {summary["all_pass_tasks"]} tasks all-pass; {summary["criteria_passed"]}/{summary["criteria_total"]} criteria passed.</p>'
        f'<p>{html.escape(manifest.get("selection", ""))}</p>'
        '<table><tr><th>Task / report</th><th>Criteria</th><th>All-pass</th><th>Error</th></tr>'
        + "".join(table) + '</table>', encoding="utf-8",
    )
    print(json.dumps({k: v for k, v in summary.items() if k != "tasks"}, indent=2), flush=True)
    print(f"Batch report: {batch / 'report.html'}", flush=True)
    return 0 if summary["graded"] == summary["selected"] else 1


if __name__ == "__main__":
    sys.exit(main())
