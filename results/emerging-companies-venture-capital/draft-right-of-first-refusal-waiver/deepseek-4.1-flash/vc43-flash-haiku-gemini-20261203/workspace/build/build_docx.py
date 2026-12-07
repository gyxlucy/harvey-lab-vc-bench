import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def set_cell_border(cell, **kwargs):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn('w:tcBorders'))
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for edge in ('top','left','bottom','right'):
        if edge in kwargs:
            ed = OxmlElement(f'w:{edge}')
            for k,v in kwargs[edge].items():
                ed.set(qn(f'w:{k}'), str(v))
            tcBorders.append(ed)

def build(blocks, out_path, base_font="Times New Roman", base_size=11):
    doc = Document()
    # Base style
    style = doc.styles['Normal']
    style.font.name = base_font
    style.font.size = Pt(base_size)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'):
        rfonts.set(qn(a), base_font)
    pf = style.paragraph_format
    pf.space_after = Pt(8)
    pf.line_spacing = 1.15

    for m in doc.sections:
        m.top_margin = Inches(1); m.bottom_margin = Inches(1)
        m.left_margin = Inches(1); m.right_margin = Inches(1)

    num_count = 1
    for kind, val in blocks:
        if kind == "h1":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val); r.bold = True; r.font.size = Pt(15)
            p.paragraph_format.space_after = Pt(10)
        elif kind == "h2":
            p = doc.add_paragraph()
            r = p.add_run(val); r.bold = True; r.font.size = Pt(12)
            p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
        elif kind == "h3":
            p = doc.add_paragraph()
            r = p.add_run(val); r.bold = True; r.italic = True; r.font.size = Pt(11)
            p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
        elif kind == "center":
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(val)
        elif kind == "center_bold":
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val); r.bold = True; r.font.size = Pt(10)
            p.paragraph_format.space_after = Pt(2)
        elif kind == "p":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for i, line in enumerate(val.split("\n")):
                if i: p.add_run().add_break()
                p.add_run(line)
        elif kind == "bullet":
            p = doc.add_paragraph(style='List Bullet')
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.add_run(val)
            p.paragraph_format.space_after = Pt(6)
        elif kind == "num":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Inches(0.35)
            p.paragraph_format.first_line_indent = Inches(-0.35)
            p.add_run(f"{num_count}.\t")
            p.add_run(val)
            p.paragraph_format.space_after = Pt(6)
            num_count += 1
        elif kind == "numreset":
            num_count = 1
        elif kind == "sig":
            p = doc.add_paragraph()
            for i, line in enumerate(val.split("\n")):
                if i: p.add_run().add_break()
                p.add_run(line)
            p.paragraph_format.space_before = Pt(18)
        elif kind == "table":
            rows = val
            t = doc.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = 'Table Grid'
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for ri, row in enumerate(rows):
                for ci, cellval in enumerate(row):
                    cell = t.cell(ri, ci)
                    cell.text = ""
                    para = cell.paragraphs[0]
                    run = para.add_run(cellval)
                    run.font.size = Pt(10)
                    if ri == 0:
                        run.bold = True
                    para.paragraph_format.space_after = Pt(2)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif kind == "pagebreak":
            doc.add_page_break()

    doc.save(out_path)
    print("wrote", out_path)

if __name__ == "__main__":
    which = sys.argv[1]
    out = sys.argv[2]
    if which == "memo":
        from memo_content import MEMO as B
    else:
        from letter_content import LETTER as B
    build(B, out)
