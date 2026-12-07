import sys
from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def paras(path, mode):
    t=etree.parse(path); body=t.getroot().find(W+'body')
    res=[]
    for p in body.iter(W+'p'):
        s=''
        for el in p.iter():
            anc=[a.tag for a in el.iterancestors()]
            if el.tag==W+'t':
                if mode=='reject' and W+'ins' in anc: continue
                s+=el.text or ''
            elif el.tag==W+'delText':
                if mode=='reject': s+=el.text or ''
        s=s.strip()
        if s: res.append(s)
    return res
if __name__=='__main__':
    import json
    path,mode=sys.argv[1],sys.argv[2]
    for x in paras(path,mode): print(x); print()
