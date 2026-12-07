"""Render saved VC results with original rubric prompts and portable artifact links.

Presentation only: no judge calls and no changes to scores or run artifacts.
"""
from html import escape
import json
from os.path import relpath
from pathlib import Path
from urllib.parse import quote

B = Path(__file__).resolve().parent
ROOT = B.parents[2]


def relative_link(path, base):
    return escape(quote(relpath(path, base), safe="/"), quote=True)


def output_files(run):
    return sorted(p for p in (run / "output").rglob("*") if p.is_file())


def file_links(run, base, files=None):
    files = output_files(run) if files is None else files
    if not files:
        return '<p class="missing">未生成 output memo / 交付文件（原始运行结果）</p>'
    return '<ul class="files">' + ''.join(
        f'<li><a href="{relative_link(p, base)}">{escape(str(p.relative_to(run / "output")))}</a></li>'
        for p in files) + '</ul>'


def rubric_details():
    template = ROOT / 'lab_core/evaluation/prompts/rubric_criterion.txt'
    return ('<details class="rubric-template"><summary>通用 Judge prompt 模板</summary>'
            '<p>以下是原始模板；每条 criteria 的 match_criteria 原文在对应评分项内。'
            '实际评分时还会填入任务标题和相关交付文件的提取文本。交付文件缺失的评分项由框架直接判 fail。</p>'
            f'<pre>{escape(template.read_text())}</pre></details>')


def render_report(task, model):
    run = ROOT / 'results' / task['runs'][model]
    config_path = ROOT / 'tasks' / task['task'] / 'task.json'
    config = json.loads(config_path.read_text())
    scores = json.loads((run / 'scores.json').read_text())
    rubric = {c['id']: c for c in config['criteria']}
    assert set(rubric) == {c['id'] for c in scores['criteria_results']}
    blocks = []
    for result in scores['criteria_results']:
        c = rubric[result['id']]
        expected = ', '.join(c.get('deliverables', [])) or '全部 output 文件'
        blocks.append(f'''<details class="criterion" id="{escape(c['id'], quote=True)}">
<summary><span class="badge {escape(result['verdict'])}">{escape(result['verdict'].upper())}</span>
<strong>{escape(c['title'])}</strong><span>{escape(c['id'])}</span></summary>
<div class="inner"><h3>原始评分 prompt · match_criteria</h3>
<pre class="original-prompt">{escape(c['match_criteria'])}</pre>
<p>预期交付文件：<code>{escape(expected)}</code></p>
<h3>Judge reasoning</h3><div class="reasoning">{escape(result.get('reasoning', ''))}</div></div></details>''')
    cov = scores.get('doc_coverage', {})
    links = ' · '.join(f'<a href="{name}">{name}</a>' for name in
                       ('scores.json', 'metrics.json', 'config.json', 'transcript.jsonl'))
    page = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(config['title'])} — {escape(model)}</title>
<style>
body{{font:15px/1.6 system-ui,sans-serif;max-width:1100px;margin:40px auto;padding:0 24px;color:#172c38;background:#fbfcfc}}
h1{{font-size:26px}}h2{{font-size:20px;margin-top:32px}}h3{{font-size:14px}}a{{color:#087b75}}
.meta,.note{{color:#536775;overflow-wrap:anywhere}}.stats{{display:flex;gap:16px;flex-wrap:wrap}}
.stats div{{background:#edf3f5;padding:14px 20px;border-radius:8px}}details{{border:1px solid #dbe3e7;border-radius:6px;margin:10px 0}}
summary{{padding:12px;cursor:pointer}}summary strong{{margin:0 10px}}.inner{{padding:0 16px 16px}}
pre,.reasoning{{white-space:pre-wrap;overflow-wrap:anywhere;background:#edf3f5;padding:14px;border-radius:4px;font:14px/1.6 system-ui,sans-serif}}
.rubric-template pre,.rubric-template p{{margin:16px}}.badge{{display:inline-block;padding:2px 8px;border-radius:4px;font-size:12px}}
.pass{{background:#d4edda;color:#155724}}.fail,.error,.missing{{color:#8a2630}}.fail,.error{{background:#f8d7da}}
.files{{padding-left:22px;overflow-wrap:anywhere}}code{{overflow-wrap:anywhere}}:target{{outline:2px solid #087b75}}
</style></head><body>
<a href="{relative_link(B / 'comparison.html', run)}">← 返回 43 题比较总览</a>
<h1>{escape(config['title'])}</h1><p class="meta">模型：{escape(model)} · 裁判：{escape(scores['judge_model'])}<br>
Run: {escape(scores['run_id'])}<br>评分时间：{escape(scores['scored_at'])}</p>
<div class="stats"><div>评分项通过：<strong>{scores['n_passed']}/{scores['n_criteria']}</strong></div>
<div>全部通过：<strong>{'是' if scores['all_pass'] else '否'}</strong></div>
<div>读取输入文件：{cov.get('documents_read', '—')}/{cov.get('total_documents', '—')}</div></div>
<h2>Output memo / 交付文件</h2>{file_links(run, run)}
<p>{links} · <a href="{relative_link(config_path, run)}">原始任务与全部 criteria</a></p>
<details><summary>原始任务说明</summary><pre>{escape(config['instructions'])}</pre></details>
{rubric_details()}
<h2>Criteria · {scores['n_passed']}/{scores['n_criteria']} passed</h2>
<p class="note">点击评分项查看原始 prompt 与判分理由。Prompt 来自原始 task.json，分数沿用本次已完成测评。</p>
{''.join(blocks)}
<script>function reveal(){{const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el)el.open=true}}addEventListener('hashchange',reveal);reveal();</script>
</body></html>'''
    (run / 'report.html').write_text(page)


if __name__ == '__main__':
    manifest = json.loads((B / 'manifest.json').read_text())
    for task in manifest['tasks']:
        for model in manifest['models']:
            render_report(task, model)
    print('Rendered 86 reports from saved scores; no evaluations rerun.')
