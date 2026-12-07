"""Retry only terminal infrastructure errors alongside the primary batch."""
from datetime import datetime, timezone
import fcntl
import json
import shutil
import sys
import run_experiment as runner

B = runner.BATCH
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
progress = runner.read(B / 'progress.json')
failed = {r['run_id'] for r in progress['rows'] if r['status'] == 'agent_error'}
runner.rows = [r for r in runner.rows if r['run_id'] in failed]
runner.manifest['agent_parallel'] = 4
runner.manifest['judge_workers'] = 2
archive = B / 'repair_sessions' / stamp
archive.mkdir(parents=True)
for row in runner.rows:
    log = B / f"{row['index']:02}-{row['model']}-agent.log"
    if log.exists():
        shutil.copy2(log, archive / log.name)
runner.write(archive / 'selected.json', runner.rows)
original_write = runner.write
def repair_write(path, data):
    if path.name in ('progress.json', 'summary.json'):
        path = archive / path.name
    return original_write(path, data)
runner.write = repair_write
if __name__ == '__main__':
    with (B / 'repair.lock').open('w') as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        print(f'Repairing {len(runner.rows)} infrastructure failures; progress: {archive}', flush=True)
        sys.exit(runner.main())
