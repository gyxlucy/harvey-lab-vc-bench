# -*- coding: utf-8 -*-
"""Build series-b-spa-markup-commentary.docx"""
import copy
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/workspace/output/series-b-spa-markup-commentary.docx"

NAVY = RGBColor(0x1F, 0x33, 0x55)
DARKRED = RGBColor(0x9C, 0x1B, 0x1B)
GREEN = RGBColor(0x1B, 0x5E, 0x20)
GREY = RGBColor(0x55, 0x55, 0x55)
BLACK = RGBColor(0x00, 0x00, 0x00)

doc = Document()

# ---------- base styles ----------
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.08

for sec in doc.sections:
    sec.top_margin = Inches(0.9)
    sec.bottom_margin = Inches(0.9)
    sec.left_margin = Inches(1.0)
    sec.right_margin = Inches(1.0)

def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=90, right=90):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("bottom", bottom), ("start", left), ("end", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)

def no_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "none")
        e.set(qn("w:sz"), "0")
        borders.append(e)
    tblPr.append(borders)

def add_borders(table, color="BFBFBF", sz=4):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color)
        borders.append(e)
    tblPr.append(borders)

def keep_with_next(p):
    p.paragraph_format.keep_with_next = True

def para(text="", size=10.5, bold=False, italic=False, color=None, align=None,
         space_before=0, space_after=6, style=None, indent=None):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if indent is not None:
        p.paragraph_format.left_indent = Inches(indent)
    if text:
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        if color is not None:
            r.font.color.rgb = color
    return p

def runs(p, parts):
    """parts: list of (text, dict-of-attrs). attrs: bold, italic, color, size, strike, underline, highlight"""
    for text, a in parts:
        r = p.add_run(text)
        r.font.size = Pt(a.get("size", 10.5))
        r.bold = a.get("bold", False)
        r.italic = a.get("italic", False)
        if a.get("color") is not None:
            r.font.color.rgb = a["color"]
        if a.get("strike"):
            r.font.strike = True
        if a.get("underline"):
            r.font.underline = True
        if a.get("highlight"):
            r.font.highlight_color = a["highlight"]
    return p

def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = NAVY
    # bottom border
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "1F3355")
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p

def h2(text, color=NAVY):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = color
    return p

def h3(text, color=NAVY):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(10.5)
    r.font.color.rgb = color
    return p

def bullet(text, level=0, size=10.5, bold_lead=None):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    p.paragraph_format.space_after = Pt(3)
    if bold_lead:
        r = p.add_run(bold_lead)
        r.bold = True
        r.font.size = Pt(size)
    r = p.add_run(text)
    r.font.size = Pt(size)
    return p

def label_para(label, text, label_color=NAVY, size=10.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(label)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = label_color
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    return p

print("helpers loaded")

# =====================================================================
# COVER PAGE
# =====================================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(60)
r = p.add_run("PRIVILEGED AND CONFIDENTIAL")
r.bold = True
r.font.size = Pt(11)
r.font.color.rgb = DARKRED

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT")
r.bold = True
r.font.size = Pt(9)
r.font.color.rgb = DARKRED

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(48)
r = p.add_run("BRIGHTFIELD THERAPEUTICS, INC.")
r.bold = True
r.font.size = Pt(20)
r.font.color.rgb = NAVY

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Series B Preferred Stock Purchase Agreement")
r.bold = True
r.font.size = Pt(15)
r.font.color.rgb = NAVY

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Company-Side Markup and Commentary")
r.bold = True
r.font.size = Pt(13)
r.font.color.rgb = GREY

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(6)
r = p.add_run("Review of the Investor Draft circulated by Breckenridge Sloane LLP\non behalf of Cascade Frontier Ventures Fund IV, L.P. (January 6, 2025)")
r.italic = True
r.font.size = Pt(10.5)
r.font.color.rgb = GREY

# divider
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(24)
r = p.add_run("— — —")
r.font.color.rgb = GREY

# cover table
tbl = doc.add_table(rows=0, cols=2)
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
no_borders(tbl)
cover_rows = [
    ("Prepared by:", "Thornwall & Keene LLP — 75 Federal Street, Floor 40, Boston, MA 02110"),
    ("Prepared for:", "Dr. Amara Osei (CEO & Co-Founder); Dr. Raj Venkatesh (CTO & Co-Founder)"),
    ("Copy:", "James Okoro, Associate (T&K); Theresa Linden, CFO (Brightfield)"),
    ("Date:", "January 17, 2025"),
    ("Re:", "Company markup of the investor-side Series B SPA — positions, redline language, and commentary"),
    ("Status:", "Privileged & confidential. Not for distribution to Cascade Frontier, Breckenridge Sloane LLP, or any third party."),
]
for k, v in cover_rows:
    row = tbl.add_row().cells
    row[0].width = Inches(1.35)
    row[1].width = Inches(4.9)
    pk = row[0].paragraphs[0]; pk.paragraph_format.space_after = Pt(2)
    rk = pk.add_run(k); rk.bold = True; rk.font.size = Pt(10); rk.font.color.rgb = NAVY
    pv = row[1].paragraphs[0]; pv.paragraph_format.space_after = Pt(2)
    rv = pv.add_run(v); rv.font.size = Pt(10)

doc.add_page_break()
print("cover done")

# =====================================================================
# I. EXECUTIVE SUMMARY
# =====================================================================
h1("I.  Executive Summary")

para("This document is the Company's markup and commentary on the investor-side Series B Preferred Stock "
     "Purchase Agreement (the \u201cSPA\u201d or the \u201cDraft\u201d) circulated by Breckenridge Sloane LLP on January 6, 2025 "
     "on behalf of Cascade Frontier Ventures Fund IV, L.P. (\u201cCascade Frontier\u201d or the \u201cLead Investor\u201d). It implements the "
     "negotiation strategy set out in the Company's internal strategy memorandum dated January 10, 2025 (the \u201cStrategy Memo\u201d) "
     "and is prepared for return to investor counsel by the January 17, 2025 markup deadline.")

para("The Draft is based on the NVCA model forms but departs from them in numerous respects that are materially "
     "investor-favorable and inconsistent with a healthy up-round at a $118,000,000 pre-money valuation. We have identified "
     "fourteen principal commercial and governance issues requiring markup, together with a series of additional technical, "
     "mechanical, and internal-consistency defects \u2014 including computational errors in the Draft's own illustrative "
     "calculations and a share-allocation discrepancy on Schedule A \u2014 that we address in this markup.")

h2("Summary of the transaction")
tbl = doc.add_table(rows=0, cols=2)
add_borders(tbl)
txn = [
    ("Series B pre-money valuation", "$118,000,000"),
    ("Series B aggregate raise", "$42,000,000"),
    ("Post-money valuation", "$160,000,000"),
    ("Price per share (Series B)", "$8.034"),
    ("Pre-money fully diluted shares", "14,687,500"),
    ("Series B shares to be issued", "5,228,775 (per Schedule A) \u2014 see discrepancy at \u00a7 2.2 / Schedule A"),
    ("Lead Investor commitment", "$28,000,000 (3,485,686 shares; ~66.67% of Series B)"),
    ("Other Series B purchasers", "Helix Seed ($5.0M); Ridgeway ($6.0M); Dr. Marsh ($1.5M); Emerald Point ($1.5M)"),
    ("Option pool expansion (pre-closing)", "1,500,000 \u2192 3,000,000 unallocated shares (accepted)"),
    ("Investor counsel fee cap", "$175,000 (accepted)"),
    ("Target signing / closing", "February 3, 2025 / February 28, 2025"),
]
for k, v in txn:
    row = tbl.add_row().cells
    row[0].width = Inches(2.5); row[1].width = Inches(3.75)
    set_cell_margins(row[0]); set_cell_margins(row[1])
    pk = row[0].paragraphs[0]; pk.paragraph_format.space_after = Pt(1)
    rk = pk.add_run(k); rk.bold = True; rk.font.size = Pt(9.5)
    pv = row[1].paragraphs[0]; pv.paragraph_format.space_after = Pt(1)
    rv = pv.add_run(v); rv.font.size = Pt(9.5)

para("", space_after=2)
h2("Overall assessment")
para("The Draft reflects an attempt to secure control-level governance rights and above-market economic protections. "
     "The most serious concerns are: (i) a 1.5x liquidation preference with 8% cumulative compounding dividends; "
     "(ii) a redemption right at 2x payable in a single lump sum on the fourth anniversary; (iii) full revesting of all "
     "founder shares with no credit for prior service; (iv) drag-along rights exercisable by Cascade Frontier alone; and "
     "(v) a seven-member board on which a single fund could control or block four seats. Each of these is addressed below "
     "with proposed redline language and supporting rationale.")

para("We believe most issues are negotiable. Cascade Frontier is a sophisticated, reputable firm, and our positions are "
     "well supported by market norms and by the terms the Company's existing lead investor, Helix Seed Partners Fund II, L.P. "
     "(\u201cHelix Seed\u201d), accepted in the Series A. We recommend presenting the Tier 1 items as firm and framing the remainder "
     "as alignment with market and with the Series A precedent.")

h2("How to read this markup")
para("Each issue below is presented in a consistent format:")
bullet("the relevant Section of the Draft;", bold_lead="Reference \u2014 ")
bullet("the investor's proposed language, quoted or summarized;", bold_lead="Investor position \u2014 ")
bullet("the Company's proposed redline, with deletions shown in strikethrough and insertions shown underlined;", bold_lead="Company markup \u2014 ")
bullet("the negotiation rationale and, where applicable, the fallback position from the Strategy Memo;", bold_lead="Commentary \u2014 ")
bullet("the source document(s) relied upon (Strategy Memo, Series A SPA excerpts, cap table, or transmittal email).", bold_lead="Cross-reference \u2014 ")

para("Priority designations (CRITICAL / HIGH / SIGNIFICANT / MODERATE) track the ranking in Section III of the Strategy Memo. "
     "Tier 1 (no-concession) items are flagged as \u201cFIRM LINE.\u201d", italic=True, color=GREY, size=9.5)

doc.add_page_break()
print("exec summary done")

# =====================================================================
# II. PRIORITY RANKING TABLE
# =====================================================================
h1("II.  Priority Ranking of Issues")

para("The following table summarizes the issues requiring markup, ranked by strategic importance consistent with "
     "Section III of the Strategy Memo. \u201cTier\u201d reflects the concession strategy in Section VI of the Strategy Memo.")

tbl = doc.add_table(rows=1, cols=5)
add_borders(tbl)
hdr = tbl.rows[0].cells
headers = ["#", "Issue", "SPA Section", "Priority", "Tier"]
widths = [Inches(0.35), Inches(2.85), Inches(1.15), Inches(0.95), Inches(0.95)]
for c, htext, w in zip(hdr, headers, widths):
    c.width = w
    set_cell_bg(c, "1F3355")
    set_cell_margins(c)
    pp = c.paragraphs[0]; pp.paragraph_format.space_after = Pt(0)
    rr = pp.add_run(htext); rr.bold = True; rr.font.size = Pt(9.5); rr.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)

rows = [
    ("1", "Liquidation preference (1.5x \u2192 1x)", "\u00a7 2.3", "CRITICAL", "Tier 1"),
    ("2", "Cumulative compounding dividends (8% \u2192 eliminate / 6% non-cum.)", "\u00a7 2.4", "CRITICAL", "Tier 2"),
    ("3", "Founder revesting / acceleration", "\u00a7 5.7", "CRITICAL", "Tier 1"),
    ("4", "Redemption right (2x lump sum \u2192 1x installments, 5th anniv.)", "\u00a7 2.7", "CRITICAL", "Tier 2"),
    ("5", "Drag-along voting threshold", "\u00a7 5.5", "CRITICAL", "Tier 1"),
    ("6", "Board composition (7 \u2192 5 members)", "\u00a7 5.2", "HIGH", "Tier 2"),
    ("7", "Anti-dilution (remove full-ratchet override)", "\u00a7 2.5(d)", "HIGH", "Tier 2"),
    ("8", "Non-compete scope (24 mo. / worldwide \u2192 12 mo. / narrow)", "\u00a7 5.8", "HIGH", "Tier 2"),
    ("9", "Rep & warranty survival / indemnification", "\u00a7\u00a7 3.34, 7.1", "HIGH", "Tier 2"),
    ("10", "ROFR / co-sale secondary carve-out", "\u00a7 5.4(c)", "SIGNIFICANT", "Tier 1"),
    ("11", "Protective provision thresholds", "\u00a7 5.1", "SIGNIFICANT", "Tier 3"),
    ("12", "Information rights / inspection", "\u00a7 5.3", "SIGNIFICANT", "Tier 3"),
    ("13", "Pay-to-play cure period / de minimis", "\u00a7 2.8", "MODERATE", "Tier 3"),
    ("14", "No-shop period (90 \u2192 30 days)", "\u00a7 5.9", "MODERATE", "Tier 3"),
]
for num, issue, sec, pri, tier in rows:
    cells = tbl.add_row().cells
    for c, val, w in zip(cells, [num, issue, sec, pri, tier], widths):
        c.width = w
        set_cell_margins(c)
        pp = c.paragraphs[0]; pp.paragraph_format.space_after = Pt(0)
        rr = pp.add_run(val); rr.font.size = Pt(9)
        if pri == "CRITICAL":
            rr.bold = True
            rr.font.color.rgb = DARKRED
        elif pri == "HIGH":
            rr.font.color.rgb = RGBColor(0xB0,0x5A,0x00)

para("", space_after=2)
para("In addition to the fourteen issues above, this markup addresses a set of technical, mechanical, and "
     "internal-consistency defects in the Draft (Part IV below), including computational errors in the Draft's own "
     "illustrative calculations, a share-allocation discrepancy on Schedule A, and several provisions that conflict "
     "with the Series A SPA or with the Company's existing governance framework.", size=10)

doc.add_page_break()
print("priority table done")
