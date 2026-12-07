# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from content import *
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
SEV_FILL = {"Critical": "C00000", "High": "F4B183", "Medium": "FFE699", "Low": "E2EFDA"}
SEV_FONT = {"Critical": RGBColor(0xFF, 0xFF, 0xFF)}

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for m in ("left_margin", "right_margin"):
    setattr(sec, m, Inches(1))
sec.top_margin = Inches(0.9); sec.bottom_margin = Inches(0.9)

st = doc.styles["Normal"]
st.font.name = "Calibri"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(4)
st.paragraph_format.line_spacing = 1.08
for name, size in (("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 10.5)):
    h = doc.styles[name]
    h.font.name = "Calibri"; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = NAVY
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    h.paragraph_format.space_before = Pt(10 if name != "Heading 3" else 8)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

def shade(cell, hexfill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexfill)
    tcPr.append(shd)

def cell_text(cell, text, bold=False, size=9, color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    if align: p.alignment = align
    r = p.add_run(text); r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = color

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true"); trPr.append(el)

def set_widths(t, widths):
    tbl = t._tbl
    grid = tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn('w:gridCol'))):
        if i < len(widths): gc.set(qn('w:w'), str(int(widths[i] * 1440)))
    tblPr = tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    for i, col in enumerate(t.columns):
        if i < len(widths): col.width = Inches(widths[i])
    for row in t.rows:
        for i, w in enumerate(widths):
            if i < len(row.cells): row.cells[i].width = Inches(w)

def table(headers, rows, widths, sev_col=None, size=8.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = doc.styles["Table Grid"]
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        cell_text(hdr.cells[i], h, bold=True, size=size, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(hdr.cells[i], "1F3A5F")
    for row in rows:
        rc = t.add_row().cells
        for i, v in enumerate(row):
            if sev_col is not None and i == sev_col and v in SEV_FILL:
                cell_text(rc[i], v, bold=True, size=size,
                          color=SEV_FONT.get(v, None), align=WD_ALIGN_PARAGRAPH.CENTER)
                shade(rc[i], SEV_FILL[v])
            else:
                cell_text(rc[i], str(v), size=size)
    set_widths(t, widths)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def para(text, bold_lead=None, italic=False, size=None, after=None):
    p = doc.add_paragraph()
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
        if size: r.font.size = Pt(size)
    r = p.add_run(text); r.italic = italic
    if size: r.font.size = Pt(size)
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def bullet(text, level=0, bold_lead=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.25 + 0.25 * level)
    p.paragraph_format.space_after = Pt(2)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    return p

def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    for el in (f1, it, f2, t, f3): r._r.append(el)
    r.font.size = Pt(8)

# header / footer
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hr = hp.add_run("CONFIDENTIAL — DRAFT FOR DISCUSSION  |  Meridian Bolt / Hale Secondary Transfer")
hr.font.size = Pt(8); hr.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Page "); r.font.size = Pt(8)
add_field(fp, "PAGE")
r = fp.add_run(" of "); r.font.size = Pt(8)
add_field(fp, "NUMPAGES")

# ---------- Title block ----------
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = t.add_run("MEMORANDUM"); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = NAVY
t.paragraph_format.space_after = Pt(6)

tb = doc.add_table(rows=0, cols=2)
tb.autofit = False
for k, v in [
    ("TO:", "Transaction Working Group — Meridian Bolt Technologies, Inc. / Hale secondary sale"),
    ("FROM:", "[Reviewer name / firm]"),
    ("DATE:", "[Insert date] (review based on documents dated through January 10, 2025)"),
    ("RE:", "Issue memorandum: proposed sale of 425,000 shares of Common Stock by Marcus Hale to Verdana Growth Partners III, L.P. (scheduled closing January 24, 2025)"),
]:
    rc = tb.add_row().cells
    cell_text(rc[0], k, bold=True, size=10)
    cell_text(rc[1], v, size=10)
set_widths(tb, [0.8, 5.7])
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
pPr = p._p.get_or_add_pPr()
bdr = OxmlElement("w:pBdr"); bot = OxmlElement("w:bottom")
bot.set(qn("w:val"), "single"); bot.set(qn("w:sz"), "12"); bot.set(qn("w:space"), "1"); bot.set(qn("w:color"), "1F3A5F")
bdr.append(bot); pPr.append(bdr)

# ---------- 1. Bottom line ----------
doc.add_heading("1. Purpose, Scope, and Bottom Line", level=1)
para("This memorandum identifies the legal, procedural, and cross-document issues in the secondary transfer of 425,000 shares of Common Stock from Marcus Hale (co-founder, CTO, and Common Director) to Verdana Growth Partners III, L.P. (Series B Investor, with a Board designee). It reviews the Certificate of Incorporation, Bylaws, Right of First Refusal and Co-Sale Agreement (ROFR Agreement), the Stock Transfer Agreement (STA), the Transfer Notice, the Company's and Verdana's waivers, the cap table, and the 409A valuation summary. Section 2 lists the documents reviewed and the documents that are missing.")
para("Bottom line. ", bold_lead=None)
doc.paragraphs[-1].runs[0].bold = True
doc.paragraphs[-1].add_run("The transfer should not close on January 24, 2025 on the current papers. Several approvals required by the Charter, the Bylaws, and the ROFR Agreement have not been obtained, the notice and waiver process has gaps, and the STA contains a price error and representations that the record does not support. The problems can be fixed, but doing so requires a corrected notice, new waivers, Board and Preferred approvals, and a later closing date.")

para("Gating issues (each must be resolved before closing):", after=2).runs[0].bold = True
gates = [
 ("GOV-1 (Critical). ", "No Board approval. Charter §9.1 and Bylaws §7.2 require it. The STA asks only for an \"acknowledgment\" and \"commercially reasonable efforts.\""),
 ("GOV-2 (Critical). ", "No Preferred majority consent under Bylaws §7.3. The transfer is 5.18% of Common, above the 5% threshold. Verdana alone holds exactly 50% of Preferred, which is not a majority. Ridgeline's consent is needed."),
 ("ROFR-1 (Critical). ", "Ridgeline Ventures, the other Series A Investor, has neither waived nor been served. It can exercise its Secondary ROFR and its over-allotment right, and its co-sale right could reduce Verdana's purchase by up to 269,307 shares."),
 ("ROFR-2 (Critical). ", "The STA is dated December 1, 2024, before the December 20 Transfer Notice. It is arguably a pre-notice \"Proposed Transfer\" under ROFR §§1.12 and 5.1."),
 ("STA-1 (Critical). ", "The STA aggregate is $2,653,125. The notice, waiver, and email all say $2,656,250, which is 425,000 × $6.25. The STA figure is below the noticed price."),
 ("STA-2 (Critical). ", "The STA is dated December 1 but recites events through January 10, 2025. Its signature blocks are blank, so its actual execution date is unknown."),
 ("ROFR-3 to ROFR-6 (High). ", "The Transfer Notice omits the STA. The Company waiver is unsigned and limited in scope. The Verdana email is not a formal waiver. A January 24 closing falls inside the Investor over-allotment window."),
 ("STA-3 to STA-8 (High). ", "The Seller's representations (free of ROFR, no consents required, all waivers obtained) are inaccurate. Closing conditions do not match the approvals required. Texas spousal consent is not addressed. The STA's $6.25 \"fair market value\" statement conflicts with the 409A's $4.82. Information asymmetry is not managed."),
 ("CAP-1 to CAP-3, DOC-1 (High). ", "The cap table's option ledger does not reconcile. The 409A has internal inconsistencies, including the business description, which conflicts with the STA. Option grants after the secondary price should be frozen pending an updated valuation."),
]
for lead, txt in gates:
    bullet(txt, bold_lead=lead)

para("Recommended course: ", after=2).runs[0].bold = True
doc.paragraphs[-1].add_run("(1) Move the closing and extend the Outside Date. (2) Correct and re-execute the STA, including the price, its dating, its representations, and its conditions. (3) Serve a corrected Transfer Notice on the Company and each Investor, with the final STA attached. (4) Obtain formal written waivers from Ridgeline and Verdana. (5) Obtain Board approval at a properly noticed meeting, with interested directors recused. (6) Obtain Preferred majority consent. (7) Reconcile the cap table and 409A before any further option grant. Section 8 sets out the sequence.")

# ---------- 2. Documents ----------
doc.add_heading("2. Documents Reviewed and Gaps", level=1)
table(["Document", "Date / status observed"], FILES, [2.6, 3.9], size=8.5)
para("Documents referenced in the transaction but not in the file:", after=2).runs[0].bold = True
for m in MISSING:
    bullet(m)

# ---------- 3. Snapshot ----------
doc.add_heading("3. Transaction Snapshot (as stated in the documents)", level=1)
snap = [
 ("Seller", "Marcus Hale; 1,850,000 Common (fully vested); Austin, TX; co-founder, CTO, and Common Director", "ROFR Exh. A; STA; Transfer Notice; Charter §5.2(c)"),
 ("Buyer", "Verdana Growth Partners III, L.P. (Delaware LP), GP Verdana Capital Management LLC; holds 3,200,000 Series B", "STA preamble; ROFR Exh. B"),
 ("Shares", "425,000 Common (5.18% of 8,200,000 Common outstanding)", "STA §2.1; cap table"),
 ("Price", "$6.25 per share; aggregate stated as $2,656,250 (notice) and $2,653,125 (STA) - see STA-1", "Transfer Notice §3; STA §2.1"),
 ("Consideration", "Cash at closing; no escrow or holdback; Lone Star National Bank (Seller)", "STA §2.2; Exh. B"),
 ("Closing", "January 24, 2025 (remote); Outside Date February 28, 2025", "STA §§6.1, 9.1(b)"),
 ("Indemnity", "Cap = purchase price; 24-month survival; $5,000 de minimis; $25,000 tipping basket; fraud carve-out", "STA §8"),
 ("Governing law", "New York law; AAA arbitration in New York (ROFR and Charter: Delaware)", "STA §§10.4-10.5"),
 ("Company valuation", "409A FMV $4.82 per share as of June 15, 2024 (Winterhaven Colton & Associates)", "409A; cap table"),
 ("Preferred", "Series A 3,200,000 (Ridgeline; $1.50; 1x non-participating); Series B 3,200,000 (Verdana; $3.75; 1x non-participating)", "Charter §§4.3, 4.4; cap table"),
 ("Board", "Nakamura (Series A); Chandrasekaran (Series B); Fong and Hale (Common); Dominguez (Independent)", "Charter §5.2; Bylaws §3.2"),
]
table(["Item", "Term", "Source"], snap, [1.2, 3.6, 1.7], size=8.5)

# ---------- 4. Timeline ----------
doc.add_heading("4. Key Timeline", level=1)
para("Dates marked \"computed\" assume the Transfer Notice was received on December 20, 2024. Weekday and holiday adjustments are shown.", italic=True, size=9)
table(["Date", "Event", "Source"], TIMELINE, [1.45, 3.45, 1.6], size=8)

# ---------- 5. Register ----------
doc.add_heading("5. Issue Register", level=1)
para("Severity: Critical = blocks closing or may void the transfer; High = must be corrected before closing; Medium = fix or disclose before closing; Low = clean-up. \"Gates closing\" means the item must be resolved before the transfer can close.", italic=True, size=9)
reg_rows = [(i["id"], i["title"], i["sev"], i["gate"]) for i in ISSUES]
table(["ID", "Issue", "Severity", "Gates closing"], reg_rows, [0.85, 4.15, 0.85, 0.65], sev_col=2, size=8)
crit = sum(1 for i in ISSUES if i["sev"] == "Critical")
high = sum(1 for i in ISSUES if i["sev"] == "High")
med = sum(1 for i in ISSUES if i["sev"] == "Medium")
low = sum(1 for i in ISSUES if i["sev"] == "Low")
para(f"Totals: {len(ISSUES)} issues — {crit} Critical, {high} High, {med} Medium, {low} Low.", size=9)

# ---------- 6. Detailed ----------
doc.add_heading("6. Detailed Findings", level=1)
groups = [
 ("6.1 Corporate Governance and Approvals", "GOV-"),
 ("6.2 ROFR Agreement, Notices, and Co-Sale Process", "ROFR-"),
 ("6.3 Stock Transfer Agreement", "STA-"),
 ("6.4 Capitalization Table and 409A Valuation", "CAP-"),
 ("6.5 Document Integrity, Securities, and Tax", "DOC-"),
]
for title, prefix in groups:
    doc.add_heading(title, level=2)
    for it in [i for i in ISSUES if i["id"].startswith(prefix)]:
        h = doc.add_heading(f'{it["id"]}  {it["title"]}', level=3)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run("Severity: "); r.bold = True; r.font.size = Pt(9)
        r = p.add_run(it["sev"]); r.bold = True; r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0xC0, 0x00, 0x00) if it["sev"] == "Critical" else NAVY
        r = p.add_run(f'     Gates closing: {it["gate"]}     Sources: '); r.font.size = Pt(9); r.bold = True
        r = p.add_run(it["sources"]); r.font.size = Pt(9); r.italic = True
        p.paragraph_format.keep_with_next = True
        for f in it["finding"]:
            bullet(f)
        pa = doc.add_paragraph()
        pa.paragraph_format.space_before = Pt(2)
        r = pa.add_run("Recommended action: "); r.bold = True
        if len(it["action"]) == 1:
            pa.add_run(it["action"][0])
        else:
            for a in it["action"]:
                bullet(a)

# ---------- 7. Cross-document ----------
doc.add_heading("7. Cross-Document Discrepancies and Consistency Checks", level=1)
doc.add_heading("7.1 Discrepancies (including those not discussed above)", level=2)
table(["Subject", "Discrepancy", "Cross-reference"], MINOR, [1.5, 3.8, 1.2], size=8)
doc.add_heading("7.2 Items checked and found consistent", level=2)
table(["Item", "Consistency confirmed"], CONSISTENT, [1.7, 4.8], size=8)

# ---------- 8. Action plan ----------
doc.add_heading("8. Recommended Path to Closing", level=1)
para("The sequence below is designed to avoid any closing before the Board, Preferred, and Investor requirements are met. Owners are indicative and should be confirmed by the transaction team.", size=9, italic=True)
table(["#", "Action", "Owner (indicative)", "Timing"], ACTIONS, [0.35, 3.45, 1.40, 1.30], size=8)
doc.add_heading("Revised timing (illustrative)", level=3)
para("If a corrected Transfer Notice is received by the Company on January 21, 2025, the calculations are approximately as follows: Company Notice Period ends February 5; forwarding to Investors by February 7; Investor periods end about February 22 (a Saturday); the over-allotment period ends about February 28; the earliest closing that satisfies the 30-day notice requirement is February 20; and the 90-day window after the over-allotment period runs to about May 29, 2025.")
para("The February 28, 2025 Outside Date is therefore too early. We recommend extending it to at least April 30, 2025, and confirming that the 409A valuation (which expires June 15, 2025) remains valid for any grant made in the interim. A new notice can be issued at any time, but any change to price, transferee, or closing date after the notice is served will restart the periods (ROFR-3).")

# ---------- 9. Open requests ----------
doc.add_heading("9. Open Information Requests", level=1)
para("In addition to the missing documents in Section 2, the following questions need written answers from the parties:", after=2)
qs = [
 "When and how was the Transfer Notice delivered to the Company, and when was it received?",
 "Did the Company forward the Transfer Notice to Ridgeline or any other Investor? If so, when, and by what method?",
 "When was the STA signed by each party, and what drafts or amendments preceded it?",
 "Did the Board discuss or approve the transfer before January 6, 2025? Are there minutes or consents?",
 "Is the January 17, 2025 meeting a regular or special meeting? Who called it, and what notice was given?",
 "What is the Common Stock outstanding as of December 20, 2024 and as of today? Have any options been exercised since October 1, 2024?",
 "Who prepared the 409A and how was the business described to the valuer? Who signed it?",
 "Were any option grants made in the period October 2024 to date at $4.82? Was any grant discussed while the secondary price was under negotiation?",
 "Is the Seller married? If so, what is the property characterization of the shares?",
 "Does the Company or any director know of any financing, sale, or other transaction under negotiation?",
 "Which firm represents which party, and does Darnell & Whitaker represent the Company only?",
]
for q in qs:
    bullet(q)

# ---------- Appendix A ----------
doc.add_heading("Appendix A — Calculations", level=1)
calc = [
 ("Aggregate price", "425,000 × $6.25 = $2,656,250 (notice, waiver, email, cap table)", "Verified"),
 ("STA aggregate", "$2,653,125 ÷ $6.25 = 424,500 shares; difference from correct figure $3,125", "STA-1"),
 ("Premium to 409A", "$6.25 ÷ $4.82 − 1 = 29.7%", "STA-7"),
 ("5% of Common (Bylaws §7.3)", "8,200,000 × 5% = 410,000; transfer = 5.18%; not triggered only if Common ≥ 8,500,000", "GOV-2"),
 ("Preferred majority", "6,400,000 total; majority requires more than 3,200,000; Verdana holds 3,200,000 = 50.0%", "GOV-2"),
 ("Ridgeline pro rata (Secondary ROFR)", "3,200,000 ÷ 6,400,000 = 50% of 425,000 = 212,500 shares", "ROFR-1"),
 ("Over-allotment exposure", "If Verdana waives, Ridgeline may take up to 425,000 shares ($2,656,250)", "ROFR-1"),
 ("Ridgeline co-sale (range)", "3.2M ÷ (1.85M + 3.2M) × 425,000 = 269,307; 3.2M ÷ (1.85M + 3.2M + 3.2M) × 425,000 = 164,848", "ROFR-1, ROFR-7"),
 ("Hale ownership", "1,850,000 ÷ 8,200,000 Common = 22.56%; ÷ 14,600,000 Common + Preferred = 12.67%", "CAP-5"),
 ("Verdana post-transfer", "3,200,000 Preferred + 425,000 Common = 3,625,000; 24.83% of outstanding; 21.20% fully diluted", "Cap table pro forma (verified)"),
 ("Company Notice Period", "December 20, 2024 + 15 days = January 4, 2025 (Saturday)", "ROFR §2.1(b)"),
 ("Forwarding deadline", "Two business days after January 4 = January 7, 2025", "ROFR §2.1(b)"),
 ("Investor period", "Forwarded January 6: ends January 21. Forwarded January 7: ends January 22", "ROFR §2.2(a)"),
 ("Over-allotment", "Five business days after Investor period (excl. Jan. 20 holiday): ends January 28 or January 29", "ROFR §2.2(b)"),
 ("30-day notice lead time", "December 20, 2024 to January 24, 2025 = 35 days; latest receipt for compliance = December 25, 2024", "ROFR §2.1(a)"),
 ("Option grant totals", "Grant rows sum to 2,025,000 (summary: 1,800,000); pool remaining 475,000 (summary: 700,000)", "CAP-1"),
 ("Option vested totals", "Grant rows: 1,028,542 vested / 996,458 unvested; totals row 978,542 / 821,458; summary 1,200,000 / 600,000", "CAP-1"),
 ("Recalculated vesting (as of Oct. 1, 2024)", "OPT-001: 203,125 vs 250,000 shown; OPT-002: 154,167 vs 200,000; OPT-003: 96,875 vs 150,000; OPT-013: 54,688 vs 75,000; OPT-014: 35,000 vs 60,000; OPT-015: 27,083 vs 50,000; OPT-017: 33,333 vs 50,000; OPT-019: 31,250 vs 46,875", "CAP-1"),
 ("409A arithmetic", "$6.43 × (1 − 0.25) = $4.8225, rounds to $4.82 (arithmetic correct; methodology questioned in CAP-2)", "CAP-2"),
 ("Section 83(b)", "Grant April 1, 2020; election filed April 28, 2020 = 27 days (deadline May 1, 2020)", "DOC-6"),
]
table(["Calculation", "Result", "Reference"], calc, [1.7, 3.9, 0.9], size=8)

# ---------- Appendix B ----------
doc.add_heading("Appendix B — Assumptions and Limitations", level=1)
for a in ASSUMPTIONS:
    bullet(a)
para("This memorandum is based solely on the documents listed in Section 2. It is not a legal opinion, and the conclusions should be confirmed by counsel licensed in the relevant jurisdictions (Delaware, New York, Texas, and California) before they are relied on for any closing decision.", italic=True, size=9)

out = os.environ.get("OUT", "/tmp/issue-memorandum.docx")
doc.save(out)
print("saved", out)
