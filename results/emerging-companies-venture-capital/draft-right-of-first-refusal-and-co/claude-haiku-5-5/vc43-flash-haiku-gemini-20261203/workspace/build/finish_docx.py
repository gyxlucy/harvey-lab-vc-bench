import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_field(run, instr):
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t'); t.text = "1"
    f3 = OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'), 'end')
    for el in (f1, it, f2, t, f3):
        run._r.append(el)

def set_borders(tbl):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'808080')
        borders.append(el)
    tblPr.append(borders)

def main(src, dst, footer_text, header_text=None):
    d = Document(src)
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(1)
        fp = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        fp.text = ""
        r = fp.add_run(footer_text + "   |   Page "); r.font.size = Pt(8); r.font.name = "Times New Roman"
        r2 = fp.add_run(); r2.font.size = Pt(8); add_field(r2, "PAGE")
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if header_text:
            hp = s.header.paragraphs[0] if s.header.paragraphs else s.header.add_paragraph()
            hp.text = ""
            hr = hp.add_run(header_text); hr.font.size = Pt(8); hr.italic = True; hr.font.name = "Times New Roman"
            hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    # base fonts
    for name in ['Normal','Body Text','First Paragraph','Compact','Block Text']:
        try:
            st = d.styles[name]
            st.font.name = 'Times New Roman'; st.font.size = Pt(11)
            st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman') if st.element.rPr is not None and st.element.rPr.rFonts is not None else None
            st.paragraph_format.space_after = Pt(6)
        except KeyError:
            pass
    for name, size in [('Title',18),('Heading 1',12),('Heading 2',11),('Heading 3',11)]:
        try:
            st = d.styles[name]
            st.font.name = 'Times New Roman'; st.font.size = Pt(size); st.font.bold = True
            st.font.color.rgb = RGBColor(0,0,0)
            st.paragraph_format.space_before = Pt(12); st.paragraph_format.space_after = Pt(6)
            st.paragraph_format.keep_with_next = True
        except KeyError:
            pass
    for p in d.paragraphs:
        for r in p.runs:
            r.font.name = 'Times New Roman'
    for t in d.tables:
        set_borders(t)
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs:
                        r.font.size = Pt(9); r.font.name = 'Times New Roman'
    d.save(dst)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
