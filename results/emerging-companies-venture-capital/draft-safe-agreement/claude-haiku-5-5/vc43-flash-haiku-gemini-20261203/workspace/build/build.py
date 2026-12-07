import subprocess, re, os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

WS=os.environ['WORKSPACE_DIR']; B=WS+'/build'
PB='```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```'

# 1. reference doc
subprocess.run(['pandoc','-o','ref.docx','--print-default-data-file','reference.docx'],check=True)
ref=Document('ref.docx')
def setfont(style,size=None,bold=None,color=True):
    st=ref.styles[style]
    st.font.name='Times New Roman'
    rpr=st.element.get_or_add_rPr()
    rf=rpr.find(qn('w:rFonts'))
    if rf is None:
        rf=OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ['w:ascii','w:hAnsi','w:cs','w:eastAsia']:
        rf.set(qn(a),'Times New Roman')
    for a in ['w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme']:
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    if size: st.font.size=Pt(size)
    if bold is not None: st.font.bold=bold
    if color: st.font.color.rgb=RGBColor(0,0,0)
for s in ['Normal','Body Text','First Paragraph','Compact','Block Text','Table']:
    try: setfont(s,11)
    except KeyError: pass
for s,sz in [('Title',14),('Subtitle',11),('Heading 1',12),('Heading 2',11),('Heading 3',11)]:
    try: setfont(s,sz,True)
    except KeyError: pass
for s in ['Body Text','First Paragraph']:
    try:
        pf=ref.styles[s].paragraph_format; pf.space_after=Pt(6); pf.space_before=Pt(0); pf.line_spacing=1.08
        pf.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    except KeyError: pass
ref.save('ref.docx')


def size_tables(d, total_in=6.5):
    from docx.shared import Inches
    for t in d.tables:
        ncol=len(t.columns)
        if ncol==0: continue
        avg=[]
        for ci in range(ncol):
            lens=[]
            for row in t.rows:
                try: txt=row.cells[ci].text
                except IndexError: txt=''
                lens.append(len(txt))
            a=sum(lens)/max(len(lens),1)
            longest=0
            for row in t.rows:
                try: txt=row.cells[ci].text
                except IndexError: txt=''
                for tok in txt.split():
                    longest=max(longest,len(tok))
            avg.append(min(max(a,longest*1.15,12),60))
        tot=sum(avg)
        widths=[total_in*a/tot for a in avg]
        hdr=t.rows[0].cells[0].text.strip()
        override={('#',6):[0.3,1.0,1.8,1.9,0.8,0.7],
                  ('Scenario',5):[1.9,0.9,0.8,0.8,2.1],
                  ('Source',3):[1.2,3.0,2.3],
                  ('Holder / Item',2):[2.0,4.5],
                  ('Holder',5):[1.5,1.0,0.9,1.5,1.6],
                  ('Component',6):[1.5,0.8,1.2,0.9,1.2,0.9],
                  ('Promisee',5):[1.2,1.4,1.6,1.4,0.9],
                  ('Item',2):[2.0,4.5]}
        if (hdr,ncol) in override: widths=override[(hdr,ncol)]
        t.autofit=False
        tblPr=t._tbl.tblPr
        lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
        grid=t._tbl.tblGrid
        for gi,gc in enumerate(grid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'),str(int(widths[gi]*1440)))
        for row in t.rows:
            for ci,c in enumerate(row.cells):
                c.width=Inches(widths[ci])

def convert(md,out,title_footer):
    src=open(md).read().replace('\\newpage',PB)
    tmp=md.replace('.md','_c.md')
    open(tmp,'w').write(src)
    subprocess.run(['pandoc','-f','markdown-fancy_lists-auto_identifiers','--reference-doc','ref.docx',tmp,'-o',out],check=True)
    d=Document(out)
    # table borders + font size
    for t in d.tables:
        tblPr=t._tbl.tblPr
        b=OxmlElement('w:tblBorders')
        for e in ['top','left','bottom','right','insideH','insideV']:
            el=OxmlElement(f'w:{e}'); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:color'),'808080'); b.append(el)
        tblPr.append(b)
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    p.paragraph_format.space_after=Pt(2)
                    p.alignment=WD_ALIGN_PARAGRAPH.LEFT
                    for r in p.runs: r.font.size=Pt(9)
    size_tables(d)
    # header/footer
    sec=d.sections[0]
    sec.left_margin=sec.right_margin=Pt(72); sec.top_margin=sec.bottom_margin=Pt(72)
    hp=sec.header.paragraphs[0]; hp.text=title_footer; hp.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    for r in hp.runs: r.font.size=Pt(8); r.font.name='Times New Roman'; r.italic=True
    fp=sec.footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    run=fp.add_run(); run.font.size=Pt(9)
    for tag,txt in [('begin',None),(None,'PAGE'),('end',None)]:
        if tag:
            fc=OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'),tag); run._r.append(fc)
        else:
            it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=txt; run._r.append(it)
    d.save(out)
    os.remove(tmp)
    print('built',out)

out=WS+'/output'
os.makedirs(out,exist_ok=True)
convert(f'{B}/safe.md',f'{out}/safe-agreement-brightloom-canopy.docx','Ferndale & Hale Draft [Feb. __, 2025] — Privileged & Confidential — Not Binding Until Executed')
convert(f'{B}/side.md',f'{out}/side-letter-canopy.docx','Ferndale & Hale Draft [Feb. __, 2025] — Privileged & Confidential — Not Binding Until Executed')
convert(f'{B}/memo.md',f'{out}/drafting-issues-memo.docx','Privileged & Confidential — Attorney Work Product')
