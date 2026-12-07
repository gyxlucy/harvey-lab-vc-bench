"""Verify saved inputs/results and build a paired, coverage-aware comparison."""
from collections import Counter
from datetime import datetime
import hashlib
import html
import json
from pathlib import Path
import statistics
from zoneinfo import ZoneInfo
from build_reports import render_report, file_links, output_files, relative_link, rubric_details

B = Path(__file__).resolve().parent
ROOT = B.parents[2]
M = json.loads((B / 'manifest.json').read_text())
MODELS = list(M['models'])

def read(path):
    return json.loads(path.read_text())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def pct(value):
    return '—' if value is None else f'{100 * value:.2f}%'

def mean(values):
    return statistics.mean(values) if values else None

def report_link(run_id):
    from os.path import relpath
    return html.escape(relpath(ROOT / 'results' / run_id / 'report.html', B), quote=True)

assert len(M['tasks']) == 43
assert [t['task'] for t in M['tasks']] == [
    str(p.parent.relative_to(ROOT / 'tasks'))
    for p in sorted((ROOT / 'tasks' / M['category']).rglob('task.json'))]
assert len({r for t in M['tasks'] for r in t['runs'].values()}) == 86
assert all(sha(ROOT / p) == digest for p, digest in read(B / 'source_hashes.json').items())
assert sha(B / 'run_experiment.py') == M['runner_sha256']

progress = read(B / 'progress.json') if (B / 'progress.json').exists() else {'rows': []}
status = {r['run_id']: r for r in progress['rows']}
handoff = read(B/'scheduler_handoff.json') if (B/'scheduler_handoff.json').exists() else None
for path in sorted((B/'repair_sessions').glob('*/progress.json')):
    repair = read(path)
    if not handoff or repair['started_at'] > handoff['at']:
        status.update({r['run_id']:r for r in repair['rows']})
rows = []
all_scores = {m: [] for m in MODELS}
all_metrics = {m: [] for m in MODELS}
criterion_pairs = Counter()
for task in M['tasks']:
    path = ROOT / 'tasks' / task['task'] / 'task.json'
    assert sha(path) == task['task_sha256']
    config = read(path)
    documents = (path.parent / config.get('docs_dir', 'documents')).resolve()
    assert {str(p.relative_to(documents)): sha(p) for p in documents.rglob('*') if p.is_file()} == task['document_hashes']
    row = {k: task[k] for k in ('index', 'task', 'title', 'n_criteria')}
    row['criteria'] = config['criteria']
    row['models'] = {}
    paired_scores = {}
    for model in MODELS:
        run_id = task['runs'][model]
        run = ROOT / 'results' / run_id
        item = {'run_id': run_id, 'status': status.get(run_id, {}).get('status', 'pending')}
        item['output_files'] = [str(p.relative_to(run)) for p in output_files(run)]
        if (run / 'metrics.json').exists():
            cfg, metrics = read(run / 'config.json'), read(run / 'metrics.json')
            assert cfg['model'] == M['models'][model] and cfg['task'] == task['task']
            assert cfg['max_turns'] == M['max_turns'] and cfg['reasoning_effort'] is None
            assert cfg['enable_finish'] is True and cfg['max_result_chars'] is None
            assert metrics['model'] == cfg['model'] and metrics['task'] == cfg['task']
            assert (run / 'transcript.jsonl').exists()
            with (run / 'transcript.jsonl').open() as transcript:
                events = [json.loads(line) for line in transcript]
            metrics['responses_at_128000_output_tokens'] = sum(
                event.get('role') == 'assistant' and event.get('output_tokens') == 128000
                for event in events)
            log = B / f"{task['index']:02}-{model}-agent.log"
            metadata = []
            if log.exists():
                for line in log.read_text(errors='replace').splitlines():
                    if line.startswith('DeepSeek response metadata: '):
                        metadata.append(json.loads(line.split(': ', 1)[1]))
            metrics['provider_last_finish_reasons'] = metadata[-1]['finish_reasons'] if metadata else []
            all_metrics[model].append(metrics)
            item['metrics'] = {k: metrics[k] for k in ('turn_count', 'wall_clock_seconds', 'input_tokens', 'output_tokens', 'finished_cleanly', 'finish_reason')}
            item['metrics']['responses_at_128000_output_tokens'] = metrics['responses_at_128000_output_tokens']
            item['metrics']['provider_last_finish_reasons'] = metrics['provider_last_finish_reasons']
        if (run / 'scores.json').exists():
            scores = read(run / 'scores.json')
            assert scores['judge_model'] == M['judge'] and scores['task'] == task['task'] and scores['run_id'] == run_id
            assert [c['id'] for c in scores['criteria_results']] == [c['id'] for c in config['criteria']]
            assert len(scores['criteria_results']) == scores['n_criteria'] == task['n_criteria']
            assert scores['n_passed'] == sum(c['verdict'] == 'pass' for c in scores['criteria_results'])
            assert scores['n_grading_errors'] == sum(c['verdict'] == 'error' for c in scores['criteria_results'])
            if not scores['n_grading_errors']:
                assert all(c['verdict'] in ('pass', 'fail') for c in scores['criteria_results'])
                assert scores['all_pass'] == (scores['n_passed'] == scores['n_criteria'])
                assert (run / 'report.html').exists()
                item.update(status='completed', n_passed=scores['n_passed'], all_pass=scores['all_pass'],
                            rate=scores['n_passed']/scores['n_criteria'])
                item['missing_deliverable_criteria'] = sum(c['reasoning'].startswith('deliverable not found:') for c in scores['criteria_results'])
                all_scores[model].append(scores)
                paired_scores[model] = scores
            else:
                item['n_grading_errors'] = scores['n_grading_errors']
        row['models'][model] = item
    if len(paired_scores) == 2:
        row['delta_flash_minus_haiku'] = row['models'][MODELS[0]]['rate'] - row['models'][MODELS[1]]['rate']
        for first, second in zip(paired_scores[MODELS[0]]['criteria_results'], paired_scores[MODELS[1]]['criteria_results']):
            assert first['id'] == second['id']
            criterion_pairs[(first['verdict'], second['verdict'])] += 1
    rows.append(row)

models = {}
for model in MODELS:
    scores, metrics = all_scores[model], all_metrics[model]
    passed = sum(s['n_passed'] for s in scores)
    criteria = sum(s['n_criteria'] for s in scores)
    models[model] = {
        'selected_tasks': 43, 'agent_runs_completed': len(metrics), 'graded_tasks': len(scores),
        'all_pass_tasks': sum(s['all_pass'] for s in scores),
        'all_pass_rate': mean([s['all_pass'] for s in scores]),
        'criterion_pass_rate_macro': mean([s['n_passed']/s['n_criteria'] for s in scores]),
        'criteria_passed': passed, 'criteria_total': criteria,
        'criterion_pass_rate_pooled': passed / criteria if criteria else None,
        'agent_median_seconds': statistics.median(m['wall_clock_seconds'] for m in metrics) if metrics else None,
        'agent_mean_seconds': mean([m['wall_clock_seconds'] for m in metrics]),
        'input_tokens': sum(m['input_tokens'] for m in metrics),
        'output_tokens': sum(m['output_tokens'] for m in metrics),
        'responses_at_128000_output_tokens': sum(m['responses_at_128000_output_tokens'] for m in metrics),
        'runs_ending_at_output_limit': sum('length' in m['provider_last_finish_reasons'] for m in metrics),
        'tasks_with_missing_deliverables': sum(any(c['reasoning'].startswith('deliverable not found:') for c in s['criteria_results']) for s in scores),
        'criteria_failed_for_missing_deliverables': sum(c['reasoning'].startswith('deliverable not found:') for s in scores for c in s['criteria_results']),
        'finished_cleanly': sum(m['finished_cleanly'] for m in metrics),
        'finish_reasons': dict(Counter(m['finish_reason'] for m in metrics)),
    }
paired = [r for r in rows if 'delta_flash_minus_haiku' in r]
deltas = [r['delta_flash_minus_haiku'] for r in paired]
judge_models, judge_finishes, usage = Counter(), Counter(), Counter()
for p in (B / 'judge_checkpoints').rglob('*.json'):
    entry = read(p)
    assert entry['model'] == M['judge']
    for call in entry['calls']:
        judge_models[call['response_model']] += 1
        judge_finishes.update(call['finish_reasons'])
        for key in ('prompt_token_count', 'candidates_token_count', 'thoughts_token_count', 'cached_content_token_count'):
            usage[key] += call['usage'].get(key, 0) or 0
assert set(judge_models) <= {M['judge']}
assert not any('MAX_TOKENS' in reason for reason in judge_finishes)
summary = {
    'complete': all(x['graded_tasks'] == 43 for x in models.values()),
    'updated_at': datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(),
    'judge': M['judge'], 'models': models, 'paired_tasks': len(paired),
    'flash_wins': sum(d > 0 for d in deltas), 'haiku_wins': sum(d < 0 for d in deltas),
    'ties': sum(d == 0 for d in deltas), 'paired_macro_delta_flash_minus_haiku': mean(deltas),
    'criterion_pair_counts': {'/'.join(k): v for k, v in criterion_pairs.items()},
    'judge_response_models': dict(judge_models), 'judge_finish_reasons': dict(judge_finishes),
    'checkpoint_judge_usage': dict(usage),
    'runtime_caveat': 'The host slept overnight. Saved wall-clock durations include suspension and are not a controlled model-speed comparison. Eight incomplete sleep-interrupted attempts were archived and restarted with the same model and task settings; completed outcomes were preserved.',
    'verification': 'Task list, source/document hashes, run settings, score identities, criterion IDs, totals, verdicts, and judge response model verified.',
    'tasks': rows,
}
(B / 'comparison.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2)+'\n')

stats = [
    ('已评分任务', [f"{models[m]['graded_tasks']}/43" for m in MODELS]),
    ('全项通过任务（主指标）', [f"{models[m]['all_pass_tasks']}/{models[m]['graded_tasks']} · {pct(models[m]['all_pass_rate'])}" for m in MODELS]),
    ('逐题平均通过率', [pct(models[m]['criterion_pass_rate_macro']) for m in MODELS]),
    ('评分项合并通过率', [f"{models[m]['criteria_passed']}/{models[m]['criteria_total']} · {pct(models[m]['criterion_pass_rate_pooled'])}" for m in MODELS]),
    ('存在交付文件缺失的任务', [str(models[m]['tasks_with_missing_deliverables']) for m in MODELS]),
    ('最后响应达到输出上限（原始日志可确认）', [str(models[m]['runs_ending_at_output_limit']) for m in MODELS]),
    ('记录的耗时中位数（受主机休眠影响）', [f"{models[m]['agent_median_seconds']/60:.1f} 分钟" if models[m]['agent_median_seconds'] is not None else '—' for m in MODELS]),
    ('API 报告的输入 / 输出 token（完成的运行）', [f"{models[m]['input_tokens']:,} / {models[m]['output_tokens']:,}" for m in MODELS]),
]
table = ''.join('<tr><th>'+label+'</th>'+''.join('<td>'+v+'</td>' for v in values)+'</tr>' for label, values in stats)
task_table = []
for row in rows:
    cells = []
    for model in MODELS:
        item = row['models'][model]
        if item['status'] == 'completed':
            text = f"{item['n_passed']}/{row['n_criteria']} · {pct(item['rate'])}"
            if item['all_pass']:
                text += ' ✓ 全通过'
            if item.get('missing_deliverable_criteria'):
                text += f"<small>文件缺失导致 {item['missing_deliverable_criteria']} 项失败</small>"
            if 'length' in item.get('metrics', {}).get('provider_last_finish_reasons', []):
                text += '<small>最后响应达到输出长度上限</small>'
            run = ROOT / 'results' / item['run_id']
            cells.append(f'<td><a href="{report_link(item["run_id"])}">{text}</a><small>Output memo / 交付文件</small>{file_links(run, B)}</td>')
        else:
            cells.append('<td>'+html.escape(item['status'])+'</td>')
    delta = row.get('delta_flash_minus_haiku')
    diff = f'{delta*100:+.2f} pp' if delta is not None else '—'
    task_table.append(f'<tr><td>{row["index"]:02}</td><td>{html.escape(row["title"])}<small>{html.escape(row["task"])}</small></td>'+''.join(cells)+f'<td>{diff}</td></tr>')
    rubric_rows = []
    for criterion in row['criteria']:
        links = ' · '.join(f'<a href="{report_link(row["models"][m]["run_id"])}#{criterion["id"]}">{html.escape(m)} 判分理由</a>' for m in MODELS)
        rubric_rows.append(f'<details class="criterion-prompt"><summary>{html.escape(criterion["id"])} · {html.escape(criterion["title"])}</summary><pre class="original-prompt">{html.escape(criterion["match_criteria"])}</pre><p>预期交付文件：{html.escape(", ".join(criterion.get("deliverables", [])))}</p><p>{links}</p></details>')
    task_table.append(f'<tr><td colspan="5"><details class="task-criteria"><summary>任务 {row["index"]:02} · 原始评分 prompts（{row["n_criteria"]} criteria）</summary>'+''.join(rubric_rows)+'</details></td></tr>')
state = '完整结果' if summary['complete'] else '运行中 / 部分结果'
page = '''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>创业公司与风险投资 · 43 题评测</title><style>
body{font:15px/1.6 system-ui,sans-serif;max-width:1200px;margin:40px auto;padding:0 24px;color:#172c38;background:#fbfcfc}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.6 system-ui,sans-serif;background:#edf3f5;padding:14px;border-radius:4px}details{margin:8px 0}summary{cursor:pointer}.criterion-prompt{padding:8px 14px;border:1px solid #dbe3e7;border-radius:4px}.files{padding-left:16px;font-size:12px;overflow-wrap:anywhere}.missing{font-size:12px;color:#8a2630}td:nth-child(3),td:nth-child(4){min-width:180px}
h1{font-size:30px}p,small{color:#536775}table{border-collapse:collapse;width:100%;margin:24px 0}td,th{border-bottom:1px solid #dbe3e7;padding:12px;text-align:left;vertical-align:top}th{background:#edf3f5}small{display:block;font-size:11px;overflow-wrap:anywhere}a{color:#087b75}td:first-child{white-space:nowrap}.notice{background:#edf3f5;padding:16px;border-radius:8px}
</style>'''
page += f'<h1>创业公司与风险投资 · 43 题评测</h1><p>{state} · {html.escape(summary["updated_at"])}<br>统一裁判：{html.escape(M["judge"])}</p>'
page += '<table><tr><th>指标</th><th>DeepSeek 4.1 Flash</th><th>Claude Haiku 5.5</th></tr>'+table+'</table>'
page += f'<p>已配对 {len(paired)}/43 题：Flash 胜 {summary["flash_wins"]} 题，Haiku 胜 {summary["haiku_wins"]} 题，持平 {summary["ties"]} 题。胜负按同题评分项通过率计算。</p>'
page += '<p class="notice">覆盖 emerging-companies-venture-capital 全部 43 题，每模型 2,576 个评分项；每题计入一个完成的尝试，最多 200 轮。基础设施中断可补跑，已完成的结果不重跑择优。所有评分项通过才算该任务通过；缺失交付文件按框架规则直接判 fail，其余内容由 Gemini 逐项评分。宏平均每题等权，合并通过率每个评分项等权。错误或未评分运行不计入质量指标分母；部分结果的模型覆盖范围可能不同。只反映本类别、本次运行及此裁判。</p>'
page += '<p>主机在 12 月 3 日 17:20 起休眠，12 月 4 日恢复运行。八条未完成任务的网络超时或墙钟时限受休眠影响，已归档原尝试并按相同设置补跑。记录的耗时含休眠、并发网络和工具等待，不作为模型速度比较。<a href="host-sleep-evidence.txt">休眠日志证据</a></p>'
page += '<p>运行经项目配置的 Kumo 网关。早期 DeepSeek 非流式请求因断连中断，相关尝试已归档并改用流式接收补跑。另观察到部分响应报告 128,000 个输出 token、结束原因为 tool_calls，但工具参数为空对象；这些轨迹原样保留。用量为 API 报告值，未换算成费用。</p>'
page += '<p><a href="manifest.json">完整配置与输入指纹</a> · <a href="comparison.json">机器可读结果及验证信息</a></p>'
page += '<p>每题可展开全部 criteria 的原始评分 prompt（task.json 中的 match_criteria）；点击模型得分进入逐项判分理由。Output memo 链接指向本次运行实际生成的全部交付文件，缺失文件会明确标注。</p>'
page += rubric_details()
page += '<table><tr><th>#</th><th>任务</th><th>DeepSeek</th><th>Haiku</th><th>Flash − Haiku</th></tr>'+''.join(task_table)+'</table></html>'
(B / 'comparison.html').write_text(page)
for task in M['tasks']:
    for model in MODELS:
        render_report(task, model)
print(json.dumps({k:v for k,v in summary.items() if k!='tasks'},ensure_ascii=False,indent=2))
