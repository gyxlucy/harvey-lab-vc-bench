import sys
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def add_field(par, instr):
    r=par.add_run()
    f1=OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin'); r._r.append(f1)
    r2=par.add_run()
    it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr; r2._r.append(it)
    r3=par.add_run()
    f2=OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'separate'); r3._r.append(f2)
    r4=par.add_run('1')
    r5=par.add_run()
    f3=OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'),'end'); r5._r.append(f3)
    for rr in (r,r2,r3,r4,r5): rr.font.size=Pt(8); rr.font.name='Times New Roman'

def run(path, header_text, out):
    d=Document(path)
    for t in d.tables:
        tbl=t._tbl
        tblPr=tbl.tblPr
        borders=OxmlElement('w:tblBorders')
        for edge in ('top','left','bottom','right','insideH','insideV'):
            e=OxmlElement(f'w:{edge}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:space'),'0'); e.set(qn('w:color'),'808080')
            borders.append(e)
        for old in tblPr.findall(qn('w:tblBorders')): tblPr.remove(old)
        tblPr.append(borders)
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.space_after=Pt(2)
                    for r in p.runs:
                        r.font.size=Pt(8.5); r.font.name='Times New Roman'
        # repeat header row
        if t.rows:
            trPr=t.rows[0]._tr.get_or_add_trPr()
            h=OxmlElement('w:tblHeader'); h.set(qn('w:val'),'true'); trPr.append(h)
    for s in d.sections:
        s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=Inches(1)
        hp=s.header.paragraphs[0] if s.header.paragraphs else s.header.add_paragraph()
        hp.text=header_text; hp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
        for r in hp.runs: r.font.size=Pt(8); r.font.italic=True; r.font.name='Times New Roman'
        fp=s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
        r=fp.add_run('Page '); r.font.size=Pt(8)
        add_field(fp,' PAGE ')
        r=fp.add_run(' of '); r.font.size=Pt(8)
        add_field(fp,' NUMPAGES ')
    for p in d.paragraphs:
        if p.style.name in ('Title','Subtitle'):
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    d.core_properties.title = 'Stock Transfer Agreement (Draft)' if 'stock' in out else 'Cover Memorandum'
    d.core_properties.author = 'Birchwood & Hale LLP (Draft)'
    d.save(out)
    print('saved', out, 'tables', len(d.tables))

if __name__=='__main__':
    run(sys.argv[1], sys.argv[2], sys.argv[3])

def fix_widths(path, out, total_in=6.5):
    d=Document(path)
    for t in d.tables:
        ncol=len(t.columns)
        mx=[4]*ncol; mw=[0]*ncol
        for row in t.rows:
            for i,c in enumerate(row.cells[:ncol]):
                words=max([len(x) for x in c.text.split()] or [4])
                mw[i]=max(mw[i], words)
                mx[i]=max(mx[i], min(len(c.text), 40), words)
        w=[max(a,9)**0.9 for a in mx]
        minw=[0.25+0.078*m for m in mw]
        tot=sum(w)
        widths=[max(total_in*x/tot, mn) for x,mn in zip(w,minw)]
        s=sum(widths)
        if s>total_in:
            # shrink only the columns above their minimum
            extra=s-total_in
            flex=[max(0.0, x-mn) for x,mn in zip(widths,minw)]
            fs=sum(flex) or 1
            widths=[x-extra*f/fs for x,f in zip(widths,flex)]
        tbl=t._tbl; tblPr=tbl.tblPr
        for el in tblPr.findall(qn('w:tblW')): tblPr.remove(el)
        tw=OxmlElement('w:tblW'); tw.set(qn('w:w'),str(int(total_in*1440))); tw.set(qn('w:type'),'dxa'); tblPr.append(tw)
        for el in tblPr.findall(qn('w:tblLayout')): tblPr.remove(el)
        lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
        grid=tbl.find(qn('w:tblGrid'))
        if grid is not None:
            for gc,wd in zip(grid.findall(qn('w:gridCol')),widths):
                gc.set(qn('w:w'),str(int(wd*1440)))
        for row in t.rows:
            for c,wd in zip(row.cells,widths):
                c.width=Inches(wd)
    d.save(out)
    print('widths fixed', out)
