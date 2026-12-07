from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
doc=Document('draft_raw.docx')
for sec in doc.sections:
    sec.left_margin=sec.right_margin=Inches(1); sec.top_margin=sec.bottom_margin=Inches(1)
def setfont(style, size=None, bold=None, italic=None, color=None, name='Times New Roman'):
    f=style.font; f.name=name
    rpr=style.element.get_or_add_rPr()
    rfonts=rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts=OxmlElement('w:rFonts'); rpr.append(rfonts)
    for a in ['w:ascii','w:hAnsi','w:cs','w:eastAsia']: rfonts.set(qn(a),name)
    if size: f.size=Pt(size)
    if bold is not None: f.bold=bold
    if italic is not None: f.italic=italic
    if color is not None: f.color.rgb=color
styles=doc.styles; names=[s.name for s in styles]
for nm in ['Normal','Body Text','First Paragraph','Compact']:
    if nm in names:
        st=styles[nm]; setfont(st,11); st.paragraph_format.space_after=Pt(6)
        st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
for nm,size in [('Heading 1',12),('Heading 2',11),('Heading 3',11)]:
    if nm in names:
        st=styles[nm]; setfont(st,size,bold=True,italic=False,color=RGBColor(0,0,0))
        st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
        st.paragraph_format.space_before=Pt(12); st.paragraph_format.space_after=Pt(6)
        st.paragraph_format.keep_with_next=True
if 'Center' in names:
    st=styles['Center']; setfont(st,11); st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
if 'Legend' in names:
    st=styles['Legend']; setfont(st,9,bold=True); st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
if 'NTD' in names:
    st=styles['NTD']; setfont(st,10,bold=True,italic=False,color=RGBColor(0x1F,0x3A,0x93))
    rpr=st.element.get_or_add_rPr()
    hl=OxmlElement('w:highlight'); hl.set(qn('w:val'),'lightGray'); rpr.append(hl)
def set_borders(tbl):
    tblPr=tbl._tbl.tblPr
    borders=OxmlElement('w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        el=OxmlElement(f'w:{edge}'); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'808080'); borders.append(el)
    old=tblPr.find(qn('w:tblBorders'))
    if old is not None: tblPr.remove(old)
    tblPr.append(borders)
for t in doc.tables:
    set_borders(t)
    for row in t.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.space_after=Pt(2)
                for r in p.runs: r.font.size=Pt(8.5); r.font.name='Times New Roman'
sec=doc.sections[0]
hp=sec.header.paragraphs[0]
hp.text="ASHFORD & McKENNA LLP — BUYER DRAFT [●], 2025 — PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT"
hp.alignment=WD_ALIGN_PARAGRAPH.CENTER
for r in hp.runs: r.font.size=Pt(7.5); r.font.name='Times New Roman'
fp=sec.footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
def add_field(par, instr):
    r=par.add_run(); f1=OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin'); r._r.append(f1)
    r2=par.add_run(); it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr; r2._r.append(it)
    r3=par.add_run(); f2=OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'end'); r3._r.append(f2)
    for x in (r,r2,r3): x.font.size=Pt(9)
rr=fp.add_run("Crestline / Veridia — Agreement and Plan of Merger — Page "); rr.font.size=Pt(9)
add_field(fp,'PAGE')
doc.save('merger-agreement.docx')
print("saved")
