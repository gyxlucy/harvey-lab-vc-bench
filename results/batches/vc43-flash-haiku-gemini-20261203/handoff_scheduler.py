"""Replace only idle controllers; leave all active model worker processes alive."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shlex
import shutil
import signal
import subprocess
import sys
import time

B = Path(__file__).resolve().parent
ROOT = B.parents[2]
CONTROLLERS = {93837: 'run_experiment.py', 95094: 'repair_failed.py'}
if '--balanced' in sys.argv:
    CONTROLLERS = {json.loads((B/'balanced-controller.json').read_text())['pid']: 'run_balanced.py'}

def processes():
    found = {}
    text = subprocess.check_output(['ps', '-axo', 'pid=,ppid=,command='], text=True)
    for line in text.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) != 3:
            continue
        pid, ppid, command = parts
        if B.name not in command:
            continue
        argv = shlex.split(command)
        found[int(pid)] = {'ppid': int(ppid), 'argv': argv, 'command': command}
    return found

def read(path):
    return json.loads(path.read_text())

def snapshot():
    progress = read(B/'progress.json')
    rows = {r['run_id']: r for r in progress['rows']}
    handoff = read(B/'scheduler_handoff.json') if (B/'scheduler_handoff.json').exists() else None
    for path in sorted((B/'repair_sessions').glob('*/progress.json')):
        repair = read(path)
        if not handoff or repair['started_at'] > handoff['at']:
            rows.update({r['run_id']: r for r in repair['rows']})
    return progress, rows

for attempt in range(12):
    current = processes()
    for pid, script in CONTROLLERS.items():
        assert pid in current and any(a.endswith('/'+script) for a in current[pid]['argv'])
        assert '--agent' not in current[pid]['argv']
    stopped = []
    transferred = False
    try:
        for pid in CONTROLLERS:
            os.kill(pid, signal.SIGSTOP)
            stopped.append(pid)
        time.sleep(0.15)
        progress, rows = snapshot()
        if any(r['status'] == 'grading' for r in rows.values()):
            print('Waiting for grading to finish before controller handoff.', flush=True)
            continue
        current = processes()
        workers = {}
        for pid, proc in current.items():
            argv = proc['argv']
            if '--agent' in argv and '--run-id' in argv:
                rid = argv[argv.index('--run-id')+1]
                if rid not in rows: continue
                assert rid not in workers
                assert os.getpgid(pid) == pid
                workers[rid] = {'pid': pid, 'command': proc['command']}
        for rid, row in rows.items():
            if row['status'] == 'agent_running':
                assert rid in workers or (ROOT/'results'/rid/'metrics.json').exists(), rid
        assert len(workers) <= 12
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        archive = B/'scheduler_handoffs'/stamp
        archive.mkdir(parents=True)
        shutil.copy2(B/'progress.json', archive/'primary-progress.json')
        shutil.copy2(B/'manifest.json', archive/'manifest-before.json')
        if (B/'balanced-controller.json').exists():
            shutil.copy2(B/'balanced-controller.json', archive/'controller-before.json')
        data = {'at': datetime.now(timezone.utc).isoformat(), 'controllers': CONTROLLERS,
                'started_at': progress['started_at'], 'rows': list(rows.values()),
                'workers': workers, 'grading_idle': True,
                'policy': 'Preserve all active workers, completed outputs, verdicts and checkpoints. Change scheduling only.'}
        (archive/'handoff.json').write_text(json.dumps(data, indent=2)+'\n')
        (B/'scheduler_handoff.json').write_text(json.dumps(data, indent=2)+'\n')
        for pid in CONTROLLERS:
            os.kill(pid, signal.SIGTERM)
            os.kill(pid, signal.SIGCONT)
        transferred = True
        print(json.dumps({'handoff':str(archive),'adopted_workers':len(workers),'completed':sum(r['status']=='completed' for r in rows.values())}))
        break
    finally:
        if not transferred:
            for pid in stopped:
                try: os.kill(pid, signal.SIGCONT)
                except ProcessLookupError: pass
            time.sleep(3)
else:
    raise SystemExit('Controllers remain unchanged; no safe grading-idle interval found.')
