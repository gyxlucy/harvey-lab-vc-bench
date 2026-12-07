from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import json
import time

B = Path(__file__).resolve().parent
ROOT = B.parents[2]
M = json.loads((B/'manifest.json').read_text())
P = json.loads((B/'progress.json').read_text())
states = {r['run_id']:r for r in P['rows']}
handoff=json.loads((B/'scheduler_handoff.json').read_text()) if (B/'scheduler_handoff.json').exists() else None
for path in sorted((B/'repair_sessions').glob('*/progress.json')):
    repair=json.loads(path.read_text())
    if not handoff or repair['started_at']>handoff['at']:
        states.update({r['run_id']:r for r in repair['rows']})
print('elapsed_minutes', round((datetime.now(timezone.utc)-datetime.fromisoformat(P['started_at'])).total_seconds()/60,1))
for model in M['models']:
    counts=Counter()
    criteria=0
    for task in M['tasks']:
        rid=task['runs'][model]
        rd=ROOT/'results'/rid
        state=states.get(rid,{}).get('status','pending')
        if (rd/'scores.json').exists():
            s=json.loads((rd/'scores.json').read_text())
            if not s['n_grading_errors']:
                state='completed';criteria+=s['n_criteria']
        counts[state]+=1
    print(model,dict(counts),'graded_criteria',criteria)
print('judge_checkpoints',len(list((B/'judge_checkpoints').rglob('*.json'))))
if (B/'blocker.json').exists():print('BLOCKER', (B/'blocker.json').read_text())
for row in states.values():
    if row['status'].endswith('error'):
        rd=ROOT/'results'/row['run_id']
        if (rd/'scores.json').exists() and not json.loads((rd/'scores.json').read_text())['n_grading_errors']:continue
        log=B/f"{row['index']:02}-{row['model']}-agent.log"
        print('ERROR',row['index'],row['model'],row.get('error'),log.read_text(errors='replace').splitlines()[-1:] if log.exists() else '')
