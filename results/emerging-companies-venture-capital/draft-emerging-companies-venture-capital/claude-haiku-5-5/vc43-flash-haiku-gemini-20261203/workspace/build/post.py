import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH

def set_font(style, name="Times New Roman", size=None, bold=None, color=True):
    style.font.name = name
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts'); rpr.append(rfonts)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'):
        rfonts.set(qn(a), name)
    for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'):
        if rfonts.get(qn(a)) is not None:
            del rfonts.attrib[qn(a)]
    if size: style.font.size = Pt(size)
    if bold is not None: style.font.bold = bold
    if color: style.font.color.rgb = RGBColor(0,0,0)

def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text = instr
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'separate')
    t = OxmlElement('w:t'); t.text = "1"
    f3 = OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'),'end')
    for el in (f1,it,f2,t,f3): r._r.append(el)

def borders(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{e}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'808080')
        b.append(el)
    tblPr.append(b)

def run(path_in, path_out, header_text, footer_label):
    d = Document(path_in)
    for sec in d.sections:
        sec.left_margin = sec.right_margin = Inches(1)
        sec.top_margin = sec.bottom_margin = Inches(1)
        hp = sec.header.paragraphs[0] if sec.header.paragraphs else sec.header.add_paragraph()
        hp.text = header_text
        hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in hp.runs: r.font.size = Pt(8); r.font.name="Times New Roman"; r.italic=True
        fp = sec.footer.paragraphs[0] if sec.footer.paragraphs else sec.footer.add_paragraph()
        fp.text = footer_label + "  |  Page "
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in fp.runs: r.font.size = Pt(8); r.font.name="Times New Roman"
        add_field(fp, 'PAGE')
    styles = d.styles
    for name in ['Normal','Body Text','First Paragraph','Compact']:
        if name in [s.name for s in styles]:
            set_font(styles[name], size=10.5)
            styles[name].paragraph_format.space_after = Pt(6)
            styles[name].paragraph_format.line_spacing = 1.08
    for name,size in [('Title',16),('Heading 1',12),('Heading 2',11),('Heading 3',10.5)]:
        if name in [s.name for s in styles]:
            set_font(styles[name], size=size, bold=True)
            styles[name].paragraph_format.space_before = Pt(12)
            styles[name].paragraph_format.space_after = Pt(6)
            styles[name].paragraph_format.keep_with_next = True
    for tbl in d.tables:
        borders(tbl)
        for row in tbl.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs: r.font.size = Pt(9)
    d.save(path_out)

if __name__ == '__main__':
    run(*sys.argv[1:5])
