set -e
cd $WORKSPACE_DIR/scratch/md
cat p1.md p2.md p3.md p4.md > full.md
python3 - <<'PY'
import re
s=open('full.md').read()
def conv(m):
    inner=m.group(1).strip().replace('\\[','[').replace('\\]',']')
    inner=inner.replace('[','\\[').replace(']','\\]').replace('*','\\*')
    return '[\\[NTD: '+inner+'\\]]{custom-style="NTD"}'
s2,n=re.subn(r'<<NTD:(.*?)>>',conv,s,flags=re.S)
print("NTD",n)
open('full_conv.md','w').write(s2)
PY
pandoc -f markdown-fancy_lists-tex_math_dollars-smart full_conv.md -o draft_raw.docx
