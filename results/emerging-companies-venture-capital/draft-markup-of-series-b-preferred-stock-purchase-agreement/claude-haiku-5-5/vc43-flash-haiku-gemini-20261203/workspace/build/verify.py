import sys, zipfile, re
from lxml import etree
sys.path.insert(0,'/workspace/build')
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
import docx, edits
def texts(path, mode):
    z=zipfile.ZipFile(path); root=etree.fromstring(z.read('word/document.xml'))
    body=root.find(W+'body')
    out=[]
    for p in body.findall(W+'p'):
        ppr=p.find(W+'pPr')
        mark_ins = ppr is not None and ppr.find(W+'rPr') is not None and ppr.find(W+'rPr').find(W+'ins') is not None
        mark_del = ppr is not None and ppr.find(W+'rPr') is not None and ppr.find(W+'rPr').find(W+'del') is not None
        s=''
        for el in p.iter():
            if el.tag==W+'t':
                anc=[a.tag for a in el.iterancestors()]
                if W+'ins' in anc and mode=='reject': continue
                s+=el.text or ''
            elif el.tag==W+'delText':
                if mode=='accept': continue
                s+=el.text or ''
        if mode=='reject' and mark_ins: continue
        if mode=='accept' and mark_del: continue
        out.append(s)
    return out
orig=[p.text for p in docx.Document('/workspace/documents/series-b-spa-investor-draft.docx').paragraphs]
# front matter paragraphs are absent in this test build; compare the tail
rej=texts(sys.argv[1],'reject')
acc=texts(sys.argv[1],'accept')
n=len(orig)
print('orig paras',len(orig),'reject paras',len(rej),'accept paras',len(acc))
rej_tail=rej[-n:]
bad=[(i,orig[i][:60],rej_tail[i][:60]) for i in range(n) if orig[i]!=rej_tail[i]]
print('reject mismatches:',len(bad)); [print(b) for b in bad[:10]]
