import re,sys
def set_widths(path, header_prefix, widths):
    lines=open(path).read().split('\n')
    for i,l in enumerate(lines):
        if l.startswith(header_prefix) and i+1<len(lines) and re.match(r'^\|(-+\|)+\s*$', lines[i+1]):
            cells=[ '-'*w for w in widths]
            lines[i+1]='|'+'|'.join(cells)+'|'
            open(path,'w').write('\n'.join(lines)); return True
    raise SystemExit('not found: '+header_prefix)
