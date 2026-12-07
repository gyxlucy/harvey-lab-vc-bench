import re, sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = ['part1.txt', 'part2.txt', 'part3.txt']
OUT = sys.argv[1]
FONT = 'Times New Roman'

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.left_margin = sec.right_margin = Inches(0.9)
sec.top_margin = sec.bottom_margin = Inches(1)

st = doc.styles['Normal']
st.font.name = FONT
st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.08

# header
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = hp.add_run('B&C Draft — January 2025 — Privileged & Confidential — Subject to Board and Stockholder Approval')
r.font.size = Pt(8); r.font.name = FONT; r.italic = True

# footer with page number
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
def field(par, instr):
    r = par.add_run()
    b = OxmlElement('w:fldChar'); b.set(qn('w:fldCharType'), 'begin'); r._r.append(b)
    r2 = par.add_run()
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr; r2._r.append(it)
    r3 = par.add_run()
    e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), 'end'); r3._r.append(e)
    for x in (r, r2, r3): x.font.size = Pt(9); x.font.name = FONT
field(fp, 'PAGE')

TOK = re.compile(r'(\*\*.+?\*\*|\*[^*]+?\*)')
def add_inline(par, text, size=None, bold_all=False, italic_all=False):
    for part in TOK.split(text):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            run = par.add_run(part[2:-2]); run.bold = True
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            run = par.add_run(part[1:-1]); run.italic = True
        else:
            run = par.add_run(part)
        if bold_all: run.bold = True
        if italic_all: run.italic = True
        run.font.name = FONT
        if size: run.font.size = Pt(size)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def set_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:space'), '0'); el.set(qn('w:color'), '808080')
        borders.append(el)
    tblPr.append(borders)

def flush_table(rows):
    if not rows: return
    ncol = len(rows[0])
    header = rows[0][0].lower()
    if ncol == 5:
        widths = [0.45, 1.2, 1.75, 2.2, 1.1]; fs = 8
    elif ncol == 4:
        widths = [0.4, 3.9, 1.5, 1.0]; fs = 8.5
    elif header.startswith('source item'):
        widths = [2.5, 1.5, 2.7]; fs = 8.5
    elif header.startswith('item'):
        widths = [3.9, 1.1, 1.7]; fs = 8.5
    else:
        widths = [6.7 / ncol] * ncol; fs = 9
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    set_borders(t)
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(widths[j] * 1440)))
    for j, col in enumerate(t.columns):
        col.width = Inches(widths[j])
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            cell = t.cell(i, j)
            cell.width = Inches(widths[j])
            cell.paragraphs[0].paragraph_format.space_after = Pt(0)
            add_inline(cell.paragraphs[0], txt.strip(), size=fs, bold_all=(i == 0))
            if i == 0: shade(cell, 'D9E2F3')
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

rows = []
for fn in SRC:
    for raw in open(fn, encoding='utf-8').read().split('\n'):
        line = raw.rstrip()
        if line.startswith('#R '):
            cells = [c for c in line[3:].split(' | ')]
            rows.append(cells)
            continue
        flush_table(rows); rows = []
        if not line.strip():
            continue
        tag, _, text = line.partition(' ')
        if tag == '#PB':
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif tag == '#T':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(2)
            add_inline(p, text, size=13, bold_all=True)
        elif tag == '#C':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(p, text, size=10.5)
        elif tag == '#A':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(14); p.paragraph_format.keep_with_next = True
            add_inline(p, text, bold_all=True)
        elif tag == '#S':
            p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.keep_with_next = True
            add_inline(p, text, bold_all=True)
        elif tag == '#H1':
            p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.keep_with_next = True
            add_inline(p, text, size=11.5, bold_all=True)
        elif tag == '#P':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_inline(p, text)
        elif tag == '#I':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Inches(0.4)
            add_inline(p, text)
        elif tag == '#J':
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Inches(0.8)
            add_inline(p, text)
        else:
            raise SystemExit(f'unknown tag {tag!r} in {fn}: {line[:60]}')
flush_table(rows)
doc.save(OUT)
print('saved', OUT)
