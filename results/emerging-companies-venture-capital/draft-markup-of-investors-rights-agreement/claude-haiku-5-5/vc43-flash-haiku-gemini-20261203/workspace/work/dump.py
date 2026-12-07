from lxml import etree
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
MAP={'__SQ_LDQ__':'"','__SQ_RDQ__':'"','__SQ_LSQ__':"'",'__SQ_RSQ__':"'",'__SQ_MDASH__':'—','__SQ_NDASH__':'–','__SQ_HELLIP__':'…'}
def ptext(p):
    s=''.join(x.text or '' for x in p.iter(W+'t'))
    for k,v in MAP.items(): s=s.replace(k,v)
    return s
if __name__=='__main__':
    t=etree.parse('ira/word/document.xml')
    ps=t.getroot().find(W+'body').findall('.//'+W+'p')
    with open('paras.txt','w') as f:
        for i,p in enumerate(ps):
            f.write(f"[{i}] {ptext(p)}\n")
