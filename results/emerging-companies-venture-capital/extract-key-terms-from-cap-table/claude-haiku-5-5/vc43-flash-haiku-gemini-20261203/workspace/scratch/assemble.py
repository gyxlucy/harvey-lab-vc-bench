import io, contextlib, runpy, sys
sys.path.insert(0,'scratch')
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    g=runpy.run_path('scratch/build_md.py')
s=open('scratch/template.md').read()
for k in ['PF','WF','SC','NT','AU','LP','PR']:
    assert '@@%s@@'%k in s, k
    s=s.replace('@@%s@@'%k, g[k])
assert '@@' not in s
open('scratch/memo.md','w').write(s)
print(len(s.split()), "words")
