import re, copy
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = '/workspace/documents/series-a-board-consent.docx'
OUT = '/workspace/output/series-b-board-consent.docx'

d = docx.Document(SRC)
body = d.element.body
for el in list(body):
    if el.tag != qn('w:sectPr'):
        body.remove(el)

# header / footer text (keep style, update wording)
hp = d.sections[0].header.paragraphs[0]
for r in hp.runs[1:]:
    r._r.getparent().remove(r._r)
hp.runs[0].text = 'Meridian Bioworks, Inc. — Series B Board Consent — DRAFT'

FONT = 'Times New Roman'
def fmt_run(r, bold=None, italic=None):
    r.font.name = FONT
    r._r.get_or_add_rPr()
    rf = r._r.rPr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); r._r.rPr.insert(0, rf)
    rf.set(qn('w:ascii'), FONT); rf.set(qn('w:hAnsi'), FONT); rf.set(qn('w:cs'), FONT)
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0, 0, 0)
    if bold is not None: r.bold = bold
    if italic is not None: r.italic = italic

def add_rich(p, text, base_bold=False, base_italic=False):
    # supports **bold** and *italic*
    parts = re.split(r'(\*\*.+?\*\*|\*[^*]+?\*)', text)
    for part in parts:
        if not part: continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); fmt_run(r, bold=True, italic=base_italic)
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            r = p.add_run(part[1:-1]); fmt_run(r, bold=base_bold, italic=True)
        else:
            r = p.add_run(part); fmt_run(r, bold=base_bold, italic=base_italic)

def para(align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=None, after=6, before=0):
    p = d.add_paragraph()
    pf = p.paragraph_format
    p.alignment = align
    pf.space_after = Pt(after); pf.space_before = Pt(before)
    pf.line_spacing = 1.15
    if indent is not None: pf.left_indent = Inches(indent)
    return p

def set_cell_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'000000')
        borders.append(el)
    tblPr.append(borders)

def cell_text(cell, text, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ''
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    add_rich(p, text, base_bold=bold)

def table(rows, widths, header=True, right_cols=()):
    t = d.add_table(rows=len(rows), cols=len(rows[0]))
    set_cell_borders(t)
    t.autofit = False
    for j,w in enumerate(widths):
        t.columns[j].width = Inches(w)
    tblPr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = Inches(widths[j])
            al = WD_ALIGN_PARAGRAPH.RIGHT if (j in right_cols and i > 0) else WD_ALIGN_PARAGRAPH.LEFT
            cell_text(c, val, bold=(header and i == 0) or (row[0].startswith('Total') and i>0), align=al)
    # spacer
    para(after=6)
    return t

def page_break():
    p = d.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)
    p.paragraph_format.space_after = Pt(0)

EXA = [
 ['Investor', 'Investment Amount', 'Shares of Series B Preferred Stock', '% of Round'],
 ['Catalyze Ventures Fund III, L.P. (Lead Investor)', '$25,000,000', '3,125,000', '62.5%'],
 ['Helix Capital Partners, LLC (Existing Investor — pro rata participation)', '$8,000,000', '1,000,000', '20.0%'],
 ['Northvale Growth Equity, LP', '$4,000,000', '500,000', '10.0%'],
 ['Trestle Bridge Ventures, LLC', '$3,000,000', '375,000', '7.5%'],
 ['Total', '$40,000,000', '5,000,000', '100.0%'],
]
EXB = [
 ['Term', 'Series B Preferred Stock'],
 ['Authorized shares; par value', '5,000,000 shares of Series B Preferred Stock, par value $0.0001 per share, newly designated in the Restated Certificate. Series A Preferred Stock remains at 5,000,000 authorized shares; Common Stock increases from 30,000,000 to 45,000,000 authorized shares.'],
 ['Original Issue Price', '$8.00 per share.'],
 ['Dividends', 'Non-cumulative dividends at 6% per annum of the Original Issue Price ($0.48 per share per annum), when and if declared by the Board out of funds legally available therefor. Payable in preference to any dividends on Common Stock and pari passu with dividends on Series A Preferred Stock. No dividends on Common Stock in any fiscal year unless equivalent dividends (as-converted) have been declared and paid on the Series B Preferred Stock and Series A Preferred Stock for such year.'],
 ['Liquidation preference', 'On any Liquidation Event, holders receive, before any distribution to Common Stock and pari passu with Series A Preferred Stock (ratably, until each series receives its full preference), the greater of (a) 1x the Original Issue Price ($8.00 per share) plus declared but unpaid dividends, or (b) the amount payable had all Series B Preferred Stock converted to Common Stock. Non-participating. Aggregate preference: $40,000,000.'],
 ['Deemed Liquidation Event', 'Merger, consolidation, or sale of all or substantially all assets, unless the holders of a majority of the outstanding Series B Preferred Stock elect otherwise by written notice to the Company prior to the closing of the event.'],
 ['Optional conversion', 'Convertible at any time at the holder\'s option into Common Stock at the Original Issue Price divided by the Conversion Price. Initial Conversion Price $8.00 (initial ratio 1:1), subject to adjustment.'],
 ['Automatic conversion', 'Converts upon the earlier of (a) a firm-commitment underwritten public offering at a price of at least $24.00 per share (3x the Original Issue Price) with aggregate gross proceeds to the Company of at least $75,000,000 (a "Qualified IPO"), or (b) the date or event specified by the holders of a majority of the outstanding Series B Preferred Stock, voting as a single class on an as-converted basis.'],
 ['Anti-dilution', 'Proportional adjustment for splits, dividends, combinations, and similar events; broad-based weighted average adjustment for issuances below the Conversion Price. Exclusions: (i) Plan issuances approved by the Board (including the affirmative vote of at least one Preferred Director) and within the Plan reserve; (ii) conversion of Preferred Stock; (iii) strategic transactions approved by the Board (including at least one Preferred Director); (iv) equipment leasing, bank financing, or similar debt transactions approved by the Board; (v) sponsored research, collaboration, technology licensing, or other partnering arrangements approved by the Board; and (vi) events for which proportional adjustment is made.'],
 ['Voting', 'Votes equal to the number of shares of Common Stock into which the Series B Preferred Stock is convertible (initially 1:1), voting together with Common Stock and Series A Preferred Stock as a single class, except as required by law or the Restated Certificate.'],
 ['Protective provisions', 'For so long as Series B Preferred Stock is outstanding, the approval of the holders of a majority of the outstanding Series B Preferred Stock, voting as a separate class, is required for: (a) alteration of Series B rights; (b) increase or decrease of authorized Series B shares; (c) creation of any senior or parity security; (d) any Liquidation Event or Deemed Liquidation Event; (e) adverse amendments to the Restated Certificate or Bylaws; (f) change in the authorized size of the Board; (g) dividends or distributions on Common Stock or other junior stock; (h) redemptions or repurchases, other than repurchases of unvested shares at cost or repurchases approved by the Board (including at least one Preferred Director); (i) indebtedness in excess of $500,000 in the aggregate outstanding, other than ordinary-course trade payables and accrued liabilities; and (j) issuances of equity securities other than as permitted by the Term Sheet. These approvals are in addition to any approvals required for the Series A Preferred Stock.'],
 ['Board of Directors', 'Six (6) directors: two (2) Common Stock Directors (initially Dr. Anisha Patel and Dr. Samuel Okonkwo); one (1) Series A Director (initially Diane Chowdhury); one (1) Series B Director, designated by the Lead Investor as holder of a majority of the Series B Preferred Stock (initially Marcus Yoon); and two (2) Independent Directors, mutually acceptable to the Common Stock Directors and the Preferred Directors (initially Professor Linda Hartwell and James Fielding).'],
]

def render(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    for raw in lines:
        if not raw.strip(): continue
        code, _, text = raw.partition('|')
        if code == 'T':
            add_rich(para(WD_ALIGN_PARAGRAPH.CENTER, after=6), text, base_bold=True)
        elif code == 'C':
            add_rich(para(WD_ALIGN_PARAGRAPH.CENTER, after=6), text)
        elif code == 'P':
            add_rich(para(), text)
        elif code == 'I':
            add_rich(para(indent=0.3), text)
        elif code == 'PB':
            page_break()
        elif code == 'SIG':
            p = para(WD_ALIGN_PARAGRAPH.LEFT, after=1, before=18)
            add_rich(p, '_' * 40)
        elif code == 'SN':
            name, title = text.split('|')
            p = para(WD_ALIGN_PARAGRAPH.LEFT, after=6)
            p.paragraph_format.line_spacing = 1.0
            add_rich(p, name)
            r = p.add_run(); r.add_break()
            add_rich(p, title)
            r = p.add_run(); r.add_break()
            add_rich(p, 'Date: ______________________')
        elif code == 'TABLE':
            if text == 'A':
                table(EXA, [2.9, 1.3, 1.45, 0.85], right_cols=(1,2,3))
            elif text == 'B':
                table(EXB, [1.6, 4.4])
        else:
            raise ValueError(raw[:50])

render('/workspace/scratch/consent.txt')

# remove trailing empty paragraph spacing issues: nothing else
d.core_properties.title = 'Written Consent of the Board of Directors — Series B Financing (Draft)'
d.core_properties.author = 'Ashford, Kessler & Vance LLP (draft)'
d.save(OUT)
print('saved', OUT)
