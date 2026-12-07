"""Retry the eight incomplete attempts interrupted by documented host sleep."""
from datetime import datetime, timezone
import fcntl
import shutil
import sys
import run_experiment as runner

B = runner.BATCH
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
indices = {5, 20, 21, 22, 24, 25, 26, 31}
prior = runner.read(B / 'progress.json')
selected = [r for r in prior['rows'] if r['model'] == 'deepseek-4.1-flash' and r['index'] in indices]
assert len(selected) == len(indices)
assert all(r['status'] == 'agent_error' for r in selected)
assert all(not (runner.ROOT / 'results' / r['run_id'] / 'metrics.json').exists() for r in selected)
runner.rows = [r for r in runner.rows if r['model'] == 'deepseek-4.1-flash' and r['index'] in indices]
runner.manifest['agent_parallel'] = 8
runner.manifest['judge_workers'] = 2
archive = B / 'repair_sessions' / stamp
archive.mkdir(parents=True)
for row in selected:
    log = B / f"{row['index']:02}-{row['model']}-agent.log"
    if log.exists():
        shutil.copy2(log, archive / log.name)
runner.write(archive / 'selected.json', selected)
runner.write(archive / 'reason.json', {
    'reason': 'Host clamshell sleep began 2026-12-03T17:20:23+08:00 before all three wall deadlines; five other attempts failed with ReadTimeout during the sleep interval. Retry infrastructure interruptions, preserving completed outcomes.',
    'indices': sorted(indices), 'agent_parallel': 8, 'max_turns': runner.manifest['max_turns'],
    'source_evidence': 'host-sleep-evidence.txt',
})
original_write = runner.write
def repair_write(path, data):
    if path.name in ('progress.json', 'summary.json'):
        path = archive / path.name
    return original_write(path, data)
runner.write = repair_write
if __name__ == '__main__':
    with (B / 'repair.lock').open('w') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        print(f'Repairing eight sleep-interrupted attempts; progress: {archive}', flush=True)
        sys.exit(runner.main())
