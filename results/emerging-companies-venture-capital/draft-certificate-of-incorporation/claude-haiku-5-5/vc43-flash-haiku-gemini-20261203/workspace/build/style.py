import docx, os, sys
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def style_doc(path, out, header_text, is_memo=False):
    d = docx.Document(path)
    for sname in ['Normal','Body Text','First Paragraph','Compact']:
        try:
            st = d.styles[sname]
            st.font.name = 'Times New Roman'; st.font.size = Pt(11)
            st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
        except KeyError: pass
    for sname,size in [('Heading 1',13),('Heading 2',11.5),('Title',14)]:
        try:
            st=d.styles[sname]; st.font.name='Times New Roman'; st.font.size=Pt(size)
            st.font.bold=True; st.font.color.rgb=RGBColor(0,0,0)
        except KeyError: pass
    for p in d.paragraphs:
        if p.style.name in ('Heading 1','Heading 2'):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (not is_memo or p.style.name=='Heading 1') else WD_ALIGN_PARAGRAPH.LEFT
        elif p.style.name in ('Body Text','First Paragraph'):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(6)
    for t in d.tables:
        tblPr = t._tbl.tblPr
        borders = OxmlElement('w:tblBorders')
        for edge in ('top','left','bottom','right','insideH','insideV'):
            el = OxmlElement(f'w:{edge}')
            el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:color'),'808080')
            borders.append(el)
        tblPr.append(borders)
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs: r.font.size = Pt(9.5)
    for s in d.sections:
        hp = s.header.paragraphs[0] if s.header.paragraphs else s.header.add_paragraph()
        hp.text = header_text; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for r in hp.runs: r.font.size = Pt(8); r.font.name='Times New Roman'; r.italic=True
        fp = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = fp.add_run()
        for tag,txt in [('begin',None),(None,'PAGE'),('end',None)]:
            if tag:
                el=OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'),tag); run._r.append(el)
            else:
                el=OxmlElement('w:instrText'); el.set(qn('xml:space'),'preserve'); el.text=txt; run._r.append(el)
        run.font.size=Pt(9)
    d.save(out)

out=os.environ['OUTPUT_DIR']
style_doc('charter_raw.docx', out+'/amended-restated-certificate-of-incorporation.docx',
          'PRELIMINARY DRAFT — PRIVILEGED AND CONFIDENTIAL — NOT FOR FILING')
style_doc('memo_raw.docx', out+'/drafting-memorandum.docx',
          'PRIVILEGED AND CONFIDENTIAL — ATTORNEY WORK PRODUCT', is_memo=True)
print('styled')
