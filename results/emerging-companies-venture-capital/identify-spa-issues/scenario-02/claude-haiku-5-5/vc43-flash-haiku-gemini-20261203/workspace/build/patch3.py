src=open('memo.py',encoding='utf-8').read()
old='''    t.autofit = False
    hdr = t.rows[0]'''
new='''    t.autofit = False
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    hdr = t.rows[0]'''
assert src.count(old)==1; src=src.replace(old,new)
old2='''hb = doc.add_table(rows=5, cols=2)
hb.autofit = False'''
new2='''hb = doc.add_table(rows=5, cols=2)
hb.autofit = False
hb.columns[0].width = Inches(1.5); hb.columns[1].width = Inches(5.0)'''
assert src.count(old2)==1; src=src.replace(old2,new2)
open('memo.py','w',encoding='utf-8').write(src); print("ok")
