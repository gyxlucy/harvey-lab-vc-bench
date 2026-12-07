"""Resume the exact experiment with twelve slots and balanced model scheduling."""
from collections import Counter
import concurrent.futures as cf
from datetime import datetime, timezone
import fcntl
import json
import os
import signal
import shutil
import time
import run_experiment as runner

B, ROOT = runner.BATCH, runner.ROOT
CAPACITY = 12
original_write = runner.write
def tagged_write(path, data):
    if path.name == 'progress.json': data['controller'] = 'balanced'
    return original_write(path, data)
runner.write = tagged_write

def choose_next(pending, active):
    """Choose the least represented model, preserving task order within a model."""
    if not pending or len(active) >= CAPACITY:
        return None
    counts = Counter(row['model'] for row in active)
    return min(pending, key=lambda row: (counts[row['model']], row['index'], row['model']))

def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False

def adopt(row, worker):
    """Observe an existing worker; never start another attempt for the same run."""
    pid = worker['pid']
    metrics = ROOT/'results'/row['run_id']/'metrics.json'
    deadline = datetime.fromisoformat(row['agent_started_at']).timestamp() + 7200
    runner.update(row, status='agent_running', adopted_pid=pid)
    while True:
        if metrics.exists():
            return runner.agent(row)  # Validates and reuses completed metrics; no API call.
        if not alive(pid):
            log = B/f"{row['index']:02}-{row['model']}-agent.log"
            tail = log.read_text(errors='replace')[-12000:]
            runner.check_blocker(tail)
            runner.update(row, status='agent_error', error='Adopted worker exited without metrics; see agent log')
            return False
        if time.time() >= deadline:
            os.killpg(pid, signal.SIGTERM)
            time.sleep(5)
            if alive(pid): os.killpg(pid, signal.SIGKILL)
            runner.update(row, status='agent_error', error='Agent exceeded the original 7200-second wall limit')
            return False
        time.sleep(2)

def recover_legacy_parser_failure(row):
    """Only retry the identified, fixed SDK transport-parser crash."""
    rd = ROOT/'results'/row['run_id']
    log = B/f"{row['index']:02}-{row['model']}-agent.log"
    if (rd/'metrics.json').exists() or (rd/'scores.json').exists() or not log.exists():
        return False
    if 'openai.LengthFinishReasonError:' not in log.read_text(errors='replace')[-16000:]:
        return False
    if row.get('legacy_parser_restarted'):
        return False
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    archive = B/'interrupted_attempts'/stamp
    archive.mkdir(parents=True)
    if rd.exists(): shutil.move(str(rd), str(archive/f"{row['index']:02}-{row['model']}"))
    shutil.copy2(log, archive/log.name)
    row.pop('error', None)
    row['legacy_parser_restarted'] = True
    row['legacy_parser_archive'] = str(archive.relative_to(B))
    runner.update(row, status='pending')
    return True

def main():
    snapshot = runner.read(B/'scheduler_handoff.json')
    runner.rows = snapshot['rows']
    runner.started = snapshot['started_at']
    if (B/'balanced-controller.json').exists():
        marker = runner.read(B/'balanced-controller.json')
        if marker['started_at'] > snapshot['at']:
            progress = runner.read(B/'progress.json')
            if progress.get('controller') == 'balanced': runner.rows = progress['rows']
    runner.write(B/'balanced-controller.json', {'pid':os.getpid(), 'started_at':runner.now(),
        'capacity':CAPACITY, 'policy':'Prefer the model with fewer active workers; preserve per-model task order.'})
    pending = []
    grading = []
    futures = {}
    with cf.ThreadPoolExecutor(max_workers=CAPACITY) as agents, cf.ThreadPoolExecutor(max_workers=8) as judges:
        for row in runner.rows:
            rd = ROOT/'results'/row['run_id']
            if (rd/'metrics.json').exists():
                cfg = runner.read(rd/'config.json')
                assert cfg['model'] == runner.manifest['models'][row['model']]
                assert cfg['task'] == row['task'] and cfg['max_turns'] == runner.manifest['max_turns']
                if (rd/'scores.json').exists():
                    scores = runner.read(rd/'scores.json')
                    assert scores['judge_model'] == runner.manifest['judge'] and scores['task'] == row['task']
                    if not scores['n_grading_errors']:
                        runner.update(row, status='completed', n_passed=scores['n_passed'],
                                      n_criteria=scores['n_criteria'], all_pass=scores['all_pass'], n_grading_errors=0)
                        continue
                if runner.agent(row): grading.append(judges.submit(runner.grade, row))
            elif row['run_id'] in snapshot['workers']:
                future = agents.submit(adopt, row, snapshot['workers'][row['run_id']])
                futures[future] = row
            elif row['status'] == 'agent_error':
                if recover_legacy_parser_failure(row): pending.append(row)
            else:
                assert not rd.exists(), f'Unclaimed partial run requires inspection: {rd}'
                row['status'] = 'pending'
                pending.append(row)
        while pending or futures:
            while not runner.halted.is_set():
                row = choose_next(pending, list(futures.values()))
                if row is None: break
                pending.remove(row)
                assert row['run_id'] not in {r['run_id'] for r in futures.values()}
                futures[agents.submit(runner.agent, row)] = row
                assert len(futures) <= CAPACITY
            if runner.halted.is_set():
                for row in pending:
                    runner.update(row, status='blocked', error='Gateway budget/auth blocker')
                pending.clear()
            if not futures: break
            done, _ = cf.wait(futures, timeout=5, return_when=cf.FIRST_COMPLETED)
            for future in done:
                row = futures.pop(future)
                if future.result():
                    grading.append(judges.submit(runner.grade, row))
                elif recover_legacy_parser_failure(row):
                    pending.append(row)
        for future in cf.as_completed(grading): future.result()
    complete = all(r['status']=='completed' for r in runner.rows)
    runner.write(B/'summary.json', {'started_at':runner.started,'completed_at':runner.now(),
                                   'rows':runner.rows,'complete':complete})
    print(f'EXPERIMENT FINISHED complete={complete}', flush=True)
    return 0 if complete else 1

if __name__ == '__main__':
    with (B/'runner.lock').open('w') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        raise SystemExit(main())
