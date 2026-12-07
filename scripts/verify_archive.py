"""Verify the portable VC archive without model calls or third-party packages."""
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
B = ROOT / 'results/batches/vc43-flash-haiku-gemini-20261203'


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.prompts = []
        self.ids = set()
        self.current = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'href' in attrs:
            self.links.append(attrs['href'])
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, f'Duplicate ID: {attrs["id"]}'
            self.ids.add(attrs['id'])
        if tag == 'pre' and attrs.get('class') == 'original-prompt':
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == 'pre' and self.current is not None:
            self.prompts.append(''.join(self.current))
            self.current = None


def main():
    m = read(B / 'manifest.json')
    assert len(m['tasks']) == 43
    assert len(list((ROOT / 'tasks').rglob('task.json'))) == 43
    for name in ['source_hashes.json', 'artifact_hashes_before_presentation_update.json']:
        for path, digest in read(B / name).items():
            assert sha(ROOT / path) == digest, f'Changed original artifact: {path}'
    assert sha(B / 'run_experiment.py') == m['runner_sha256']
    pages = {ROOT / 'index.html': Page((ROOT / 'index.html').read_text())}
    all_prompts = []
    counts = {'tasks': 43, 'runs': 0, 'criteria_results': 0, 'output_files': 0,
              'missing_output_runs': 0, 'local_links': 0}
    for task in m['tasks']:
        task_path = ROOT / 'tasks' / task['task'] / 'task.json'
        assert sha(task_path) == task['task_sha256']
        config = read(task_path)
        docs = (task_path.parent / config.get('docs_dir', 'documents')).resolve()
        assert {str(p.relative_to(docs)): sha(p) for p in docs.rglob('*') if p.is_file()} == task['document_hashes']
        prompts = [c['match_criteria'] for c in config['criteria']]
        all_prompts.extend(prompts)
        for model, run_id in task['runs'].items():
            run = ROOT / 'results' / run_id
            scores = read(run / 'scores.json')
            assert scores['run_id'] == run_id and scores['task'] == task['task']
            assert scores['judge_model'] == m['judge'] and scores['n_grading_errors'] == 0
            assert len(scores['criteria_results']) == scores['n_criteria'] == len(prompts)
            assert scores['n_passed'] == sum(c['verdict'] == 'pass' for c in scores['criteria_results'])
            page_path = run / 'report.html'
            page = pages[page_path] = Page(page_path.read_text())
            assert page.prompts == prompts, f'Prompt mismatch: {run_id}'
            assert page.ids == {c['id'] for c in config['criteria']}
            outputs = [p for p in (run / 'output').rglob('*') if p.is_file()]
            linked = {(run / unquote(urlsplit(link).path)).resolve() for link in page.links if urlsplit(link).path}
            assert all(p.resolve() in linked for p in outputs)
            counts['runs'] += 1
            counts['criteria_results'] += len(prompts)
            counts['output_files'] += len(outputs)
            counts['missing_output_runs'] += not outputs
    main_page = B / 'comparison.html'
    pages[main_page] = Page(main_page.read_text())
    assert pages[main_page].prompts == all_prompts
    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            assert target.is_relative_to(ROOT), f'Link escapes archive: {link}'
            assert target.exists(), f'Broken link from {path}: {link}'
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids
            counts['local_links'] += 1
    for name, count in [('criteria.csv', 5152), ('outputs.csv', 161), ('runs.csv', 86)]:
        with (ROOT / 'data' / name).open() as f:
            assert len(list(csv.DictReader(f))) == count
    assert counts['runs'] == 86 and counts['criteria_results'] == 5152
    assert counts['output_files'] == 161 and counts['missing_output_runs'] == 5
    print(json.dumps({'status': 'PASS', **counts}, indent=2))


if __name__ == '__main__':
    main()
