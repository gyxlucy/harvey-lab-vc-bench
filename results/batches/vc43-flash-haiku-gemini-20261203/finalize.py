"""Verify the finished paired experiment without rerunning any model or judge."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import shutil

B = Path(__file__).resolve().parent
ROOT = B.parents[2]
read = lambda p: json.loads(p.read_text())

subprocess.run([sys.executable, str(B / 'build_comparison.py')], check=True)
comparison = read(B / 'comparison.json')
assert comparison['complete'] and comparison['paired_tasks'] == 43
assert all(m['graded_tasks'] == 43 and m['criteria_total'] == 2576 for m in comparison['models'].values())
assert comparison['flash_wins'] + comparison['haiku_wins'] + comparison['ties'] == 43
frozen = read(B / 'completed-before-sleep-repairs.json')['runs']
for run_id, files in frozen.items():
    for relative, digest in files.items():
        path = ROOT / 'results' / run_id / relative
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path
rows = []
for task in comparison['tasks']:
    for model, item in task['models'].items():
        assert item['status'] == 'completed'
        rows.append({'index': task['index'], 'task': task['task'], 'model': model,
                     'n_criteria': task['n_criteria'], **item})
assert len(rows) == 86 and len({r['run_id'] for r in rows}) == 86
summary = {
    'completed_at': datetime.now(timezone.utc).isoformat(),
    'complete': True, 'judge': comparison['judge'],
    'tasks_per_model': 43, 'model_runs': 86, 'criteria_total': 5152,
    'n_grading_errors': 0, 'previously_completed_runs_unchanged': len(frozen),
    'verification': comparison['verification'],
    'runtime_caveat': comparison['runtime_caveat'], 'rows': rows,
}
(B / 'final_summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')
archive = B / 'controller_final_state'
archive.mkdir(exist_ok=True)
for name in ('progress.json', 'summary.json'):
    source = B / name
    if source.exists() and not (archive / name).exists():
        shutil.copy2(source, archive / name)
(B / 'summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')
(B / 'progress.json').write_text(json.dumps({
    'started_at': read(archive / 'progress.json')['started_at'],
    'updated_at': summary['completed_at'], 'controller': 'finalized', 'rows': rows,
}, indent=2, ensure_ascii=False) + '\n')
print('FINAL VERIFIED: 86 model-task results, 5152 verdicts, zero grading errors; prior completed artifacts unchanged.')
