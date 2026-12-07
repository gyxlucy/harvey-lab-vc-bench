"""A batch must resume completed work and keep grading failures out of scores."""

import json

from scripts import run_eval_batch as batch


def test_summary_excludes_operational_failures():
    summary = batch.summarize([
        {"status": "completed", "n_criteria": 2, "n_passed": 2, "all_pass": True},
        {"status": "completed", "n_criteria": 8, "n_passed": 4, "all_pass": False},
        {"status": "error", "error": "judge unavailable"},
    ])
    assert summary["selected"] == 3
    assert summary["graded"] == 2
    assert summary["all_pass_rate"] == 0.5
    assert summary["criterion_pass_rate_pooled"] == 0.6
    assert summary["criterion_pass_rate_macro"] == 0.75


def test_batch_resumes_without_repeating_agent_or_successful_grading(tmp_path, monkeypatch):
    monkeypatch.setattr(batch, "ROOT", tmp_path)
    output = tmp_path / "results" / "batches" / "test"
    output.mkdir(parents=True)
    manifest = output / "manifest.json"
    spec = {
        "name": "test", "model": "agent", "judge": "judge", "max_turns": 60,
        "parallel": 1, "judge_parallel": 1,
        "tasks": [{"task": "area/task", "run_id": "area/task/model/run"}],
    }
    manifest.write_text(json.dumps(spec))
    monkeypatch.setattr(batch.sys, "argv", ["batch", "--manifest", str(manifest)])
    calls = []

    def fake_run(cmd, log_path):
        calls.append(cmd)
        run = tmp_path / "results" / cmd[cmd.index("--run-id") + 1]
        run.mkdir(parents=True, exist_ok=True)
        if "lab_core.harness.run" in cmd:
            (run / "config.json").write_text(json.dumps({
                "model": "agent", "task": "area/task", "max_turns": 60,
            }))
            (run / "metrics.json").write_text(json.dumps({
                "turn_count": 2, "finished_cleanly": True, "finish_reason": "finish_tool",
                "input_tokens": 100, "output_tokens": 10, "wall_clock_seconds": 3,
            }))
        else:
            (run / "scores.json").write_text(json.dumps({
                "judge_model": "judge", "n_grading_errors": 0,
                "n_criteria": 3, "n_passed": 2, "all_pass": False,
            }))
            (run / "report.html").write_text("report")
        return 0

    monkeypatch.setattr(batch, "run_command", fake_run)
    assert batch.main() == 0
    assert len(calls) == 2
    assert batch.main() == 0
    assert len(calls) == 2
    assert (output / "report.html").exists()

    # A judge outage should only retry grading; the agent work is retained.
    run = tmp_path / "results" / spec["tasks"][0]["run_id"]
    scores = batch.read_json(run / "scores.json")
    scores["n_grading_errors"] = 1
    (run / "scores.json").write_text(json.dumps(scores))
    assert batch.main() == 0
    assert len(calls) == 3
    assert "lab_core.evaluation.run_eval" in calls[-1]

    # A different model must not silently reuse a previous trajectory.
    spec["model"] = "different-agent"
    manifest.write_text(json.dumps(spec))
    assert batch.main() == 1
    assert len(calls) == 3
    summary = batch.read_json(output / "summary.json")
    assert summary["graded"] == 0
    assert "configuration differs" in summary["tasks"][0]["error"]
