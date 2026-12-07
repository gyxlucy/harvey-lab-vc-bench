import sys
sys.path.insert(0, '.')
from register import SECTIONS, CONFORMING
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from collections import Counter

NAVY = RGBColor(0x1F, 0x38, 0x64)
SEV_FILL = {"Critical": ("C00000", "FFFFFF"), "High": ("F4B183", "000000"),
            "Medium": ("FFE699", "000000"), "Low": ("E2EFDA", "000000")}

doc = Document()

# ---------- base styles ----------
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.08
for name, size in [('Heading 1', 14), ('Heading 2', 12), ('Heading 3', 10.5)]:
    h = doc.styles[name]
    h.font.name = 'Calibri'
    h.font.size = Pt(size)
    h.font.bold = True
    h.font.color.rgb = NAVY
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    h.paragraph_format.space_before = Pt(12 if name == 'Heading 1' else 9)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for m in ('left_margin', 'right_margin'):
    setattr(sec, m, Inches(1))
sec.top_margin = sec.bottom_margin = Inches(0.9)

def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t'); t.text = "1"
    f3 = OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'), 'end')
    for el in (f1, it, f2, t, f3):
        r._r.append(el)
    r.font.size = Pt(8)

def set_header_footer(section):
    hp = section.header.paragraphs[0]
    hp.text = "PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — DRAFT FOR ATTORNEY REVIEW"
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in hp.runs:
        r.font.size = Pt(7.5); r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("Kaleidoscope Robotics Series B — SPA vs. Term Sheet Deviation Report — Page ")
    r.font.size = Pt(8)
    add_field(fp, 'PAGE')

set_header_footer(sec)

def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hex_fill)
    tcPr.append(shd)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true')
    trPr.append(th)

def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    cs = OxmlElement('w:cantSplit'); cs.set(qn('w:val'), 'true')
    trPr.append(cs)

def cell_text(cell, text, size=8.5, bold=False, color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    if align: p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color

def make_table(headers, rows, widths, size=8.5, sev_col=None, bold_first=False):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = doc.styles['Table Grid']
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        cell_text(hdr.cells[i], h, size=size, bold=True)
        shade(hdr.cells[i], "1F3864")
        hdr.cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for row in rows:
        rr = t.add_row()
        no_split(rr)
        for i, val in enumerate(row):
            c = rr.cells[i]
            if sev_col is not None and i == sev_col and val in SEV_FILL:
                fill, fg = SEV_FILL[val]
                cell_text(c, val, size=size, bold=True,
                          color=RGBColor.from_string(fg), align=WD_ALIGN_PARAGRAPH.CENTER)
                shade(c, fill)
            else:
                cell_text(c, str(val), size=size, bold=(bold_first and i == 0))
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    # set grid widths too
    tblGrid = t._tbl.find(qn('w:tblGrid'))
    if tblGrid is not None:
        for i, gc in enumerate(tblGrid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(widths[i] * 1440)))
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def para(text, bold_lead=None, size=None, italic=False, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
        if size: r.font.size = Pt(size)
    r = p.add_run(text); r.italic = italic
    if size: r.font.size = Pt(size)
    return p

def bullet(text, bold_lead=None, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    if level: p.paragraph_format.left_indent = Inches(0.5 + 0.25 * level)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    return p

def numbered(text, bold_lead=None):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.space_after = Pt(3)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    return p

# ---------- counts ----------
all_items = [it for _, items in SECTIONS for it in items]
sev_counts = Counter(it[3] for it in all_items)
total = len(all_items)

# ================= COVER / TITLE =================
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(18)
r = p.add_run("SERIES B PREFERRED STOCK FINANCING"); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = NAVY
p = doc.add_paragraph()
r = p.add_run("Deviation Report: Draft Series B Preferred Stock Purchase Agreement\nand Ancillary Exhibits compared against the January 15, 2025 Term Sheet")
r.bold = True; r.font.size = Pt(16); r.font.color.rgb = NAVY
p.paragraph_format.space_after = Pt(10)

info = [
 ("Issuer", "Kaleidoscope Robotics, Inc. (Delaware), Austin, Texas"),
 ("Lead Investor / Co-Investors", "Orchard Hill Ventures Fund IV, L.P. (Lead); Cascade Point Capital, LLC; Ridgeway Growth Partners, LP"),
 ("Baseline document", "Series B Preferred Stock Financing Term Sheet dated January 15, 2025 (the \"TS\")"),
 ("Document reviewed", "Draft Series B Preferred Stock Purchase Agreement, 'DRAFT — February 12, 2025', prepared by Whitfield & Crane LLP, with Exhibits A–H (draft-spa.docx) (the \"SPA\" or \"draft\")"),
 ("Other sources reviewed", "W&C transmittal email from James Rafferty to Helen Tsao dated February 12, 2025; capitalization workbook (cap-table.xlsx), three tabs"),
 ("Perspective", "Investor side. The report is framed from the Series B investors' perspective, based on the transmittal addressed to Pemberton Stone LLP (Helen Tsao). The 'Direction' column states which party each deviation favors."),
 ("Status", "Working draft for attorney review. Not for distribution to the Company or its counsel in this form."),
]
t = doc.add_table(rows=0, cols=2); t.style = doc.styles['Table Grid']; t.autofit = False
for k, v in info:
    rr = t.add_row()
    cell_text(rr.cells[0], k, size=9, bold=True); shade(rr.cells[0], "D9E2F3")
    cell_text(rr.cells[1], v, size=9)
for row in t.rows:
    row.cells[0].width = Inches(1.8); row.cells[1].width = Inches(4.7)
tblGrid = t._tbl.find(qn('w:tblGrid'))
for i, gc in enumerate(tblGrid.findall(qn('w:gridCol'))):
    gc.set(qn('w:w'), str(int([1.8, 4.7][i] * 1440)))
doc.add_paragraph()

# ================= 1. EXECUTIVE SUMMARY =================
doc.add_heading("1. Executive Summary", level=1)
para(f"The draft SPA is not a faithful implementation of the Term Sheet. The transmittal describes it as reflecting 'the agreed term sheet with standard NVCA model language' and says the changes address 'mechanical and administrative matters'. That description does not hold. This review logs {total} items. Of these, {sev_counts['Critical']} are Critical, {sev_counts['High']} High, {sev_counts['Medium']} Medium and {sev_counts['Low']} Low. Most of the Critical and High items change economics, control or investor protection rather than form.")
para("The most important findings are below. Items marked 'decision' need a client instruction before the markup goes to Whitfield & Crane.", after=4)

top = [
 ("1", "Pricing basis and option pool expansion (A-1, A-2)", "The $4.1818 price is computed on 22,000,000 shares, which excludes the 3,454,286-share pool expansion the TS says is pre-money. On the draft's own count, the Series B owns 20.8%, not 23.3%, and the unallocated pool is 13.4%, not 15%. A consistent pre-money price is about $3.4988 (about 1.31M more Series B shares).", "Decision"),
 ("2", "Liquidation seniority (B-1)", "The TS makes Series B senior to Series A. RC §4.4(a) makes them pari passu. In a $30M sale, that moves $7M from Series B to Series A.", "Conform"),
 ("3", "Participation (B-2)", "The TS says Series B is non-participating. RC §4.4(b) gives a 3x-capped participation. This favors the investors but contradicts the signed TS and will be contested.", "Decision"),
 ("4", "Qualified IPO thresholds (B-3)", "The RC lowers the automatic-conversion threshold from 3x/$75M to 2x/$50M, so Series B converts in smaller IPOs.", "Conform"),
 ("5", "Protective provisions (C-4 to C-7)", "The threshold drops from 60% to majority. The consent right over a DLE is carved out whenever Series B is paid its preference. Debt basket doubles to $4M. The related-party covenant is omitted.", "Conform"),
 ("6", "Board and drag-along (C-1, C-3)", "Board is 6 seats with one independent, not 7 with two. Drag-along drops the separate Common approval and lowers the Preferred threshold from 60% to majority.", "Conform"),
 ("7", "Exclusivity and confidentiality (G-1, G-2)", "TS exclusivity lapses March 1, before the March 14 target closing. The SPA has no interim no-shop, and SPA §9.3 supersedes the binding TS provisions on signing. This is the most urgent item.", "Decision / urgent"),
 ("8", "Founder vesting and acceleration (E-1 to E-4)", "Single-trigger acceleration is omitted. Double-trigger window is 24 months, not 12. The cliff is 25% of total rather than 25% of unvested. The monthly period is stated as 24 months but runs 36.", "Conform"),
 ("9", "Investor rights (D-1, D-2, D-10)", "The Company lock-up is replaced with a lock-up on investors. Demand rights are delayed five years. The preemptive right has no exercise period.", "Conform"),
 ("10", "Missing items (H-1, F-3, C-10)", "No Disclosure Schedule. No form of legal opinion. No Series A consents or waivers, which a senior Series B requires under the existing charter.", "Request"),
 ("11", "Lead expense cap (G-3)", "The Lead's expense cap is $125,000 against $75,000 in the TS, and the reimbursement survives termination.", "Decision"),
]
make_table(["#", "Issue", "Why it matters", "Action"],
           top, [0.3, 1.7, 3.8, 0.9], size=8.5)

doc.add_heading("Severity profile", level=3)
rows = [(s, sev_counts[s]) for s in ["Critical", "High", "Medium", "Low"]]
make_table(["Severity", "Count", "Meaning"],
           [(s, n, m) for (s, n), m in zip(rows, [
               "Changes pricing, the liquidation stack, control rights or the investors' ability to exit; must be resolved before signing.",
               "Material investor protection or governance deviation, or a drafting error with economic effect; resolve before signing.",
               "Deviation or omission with limited economic effect, or one that is easily fixed; resolve in the markup.",
               "Conforming, administrative or drafting point; clean up in the next turn."])],
           [1.0, 0.7, 4.8], size=8.5, sev_col=0)

doc.add_heading("Decisions needed from the client this week", level=3)
for lead, txt in [
 ("Pricing basis (A-1). ", "Whether the pre-money count includes the full pool expansion. This drives the share count and the price."),
 ("Liquidation structure (B-1, B-2). ", "Whether the TS (senior, non-participating) governs, or whether the RC's pari passu, participating structure was agreed."),
 ("Exclusivity (G-1). ", "Whether to demand an interim SPA no-shop, a written TS extension, or both."),
 ("Fees and vesting (G-3, E-3). ", "Whether to hold the $75,000 cap and the TS vesting reading, or accept the draft."),
 ("Indemnity (H-2). ", "Whether to press the Company indemnity, which the TS does not contemplate."),
 ("Co-investor alignment (C-4, C-11, H-13). ", "Whether Cascade and Ridgeway want to press the 60% threshold, a co-investor board seat, and amendment protections before the markup goes out."),
]:
    bullet(txt, bold_lead=lead)

# ================= 2. SCOPE =================
doc.add_heading("2. Scope, Method and Limitations", level=1)
doc.add_heading("2.1 Documents compared", level=2)
for lead, txt in [
 ("Term Sheet (Jan 15, 2025). ", "Binding only as to §6.2 (no-shop), §6.3 (confidentiality) and §6.4 (governing law). All other terms are non-binding. Nonetheless the TS is the agreed commercial baseline, and this report measures the draft against it."),
 ("Draft SPA (Feb 12, 2025). ", "Articles 1–9, Schedules 1–2, and Exhibits A (Restated Certificate), B (Investors' Rights Agreement), C (Voting Agreement), D (ROFR and Co-Sale Agreement), E (Founder Stock Restriction Agreement), F (form of legal opinion, placeholder), G (Secretary's Certificate) and H (Management Rights Letter)."),
 ("W&C transmittal (Feb 12, 2025). ", "Used for the characterization of the draft, timing, and open requests."),
 ("Capitalization workbook. ", "Pre-Series B, Pro Forma Post-Series B, and Option Pool Detail tabs. Arithmetic re-performed; see Section 6."),
]:
    bullet(txt, bold_lead=lead)

doc.add_heading("2.2 Classification used", level=2)
para("Each item is classified by severity (Critical, High, Medium, Low) and by direction. Direction is stated from the investors' perspective: 'Investor-adverse' means the draft is worse for the Series B investors than the TS; 'Investor-favorable' means the draft is better for them (and is likely to be contested by the Company); 'Mixed' means it cuts both ways; 'Conforming' means it matches the TS.")

doc.add_heading("2.3 Method and limitations", level=2)
for txt in [
 "Each TS term was matched against the SPA body, the Schedules, and each Exhibit. Where an exhibit is a form, the operative terms of the exhibit were compared, not just its existence.",
 "Arithmetic was re-performed independently, including the pricing, pool, ownership, and vesting calculations (Appendix A). Figures are rounded and can differ by a share depending on the rounding convention.",
 "The following were not produced and were not reviewed: the Company's current certificate of incorporation, bylaws, the Series A purchase and investor agreements, the seed documents, the Disclosure Schedule, the 2020 Equity Incentive Plan, option agreements, the Redwood Alliance audit reports, and the form of legal opinion. Findings that depend on those documents are marked as open.",
 "Delaware law points (survival periods, DGCL class-vote and class-election mechanics, and ERISA VCOC status) are flagged for confirmation by Delaware and ERISA counsel. They are not concluded here.",
 "The report does not model tax consequences, including §83(b) elections and §409A.",
]:
    bullet(txt)

# ================= 3. PRICING & CAP =================
doc.add_heading("3. Pricing and Capitalization", level=1)
para("The TS and the draft both state a $92M pre-money valuation and a $4.1818 price, but the share counts behind those figures do not reconcile with the pool expansion that both documents require. The core problem is that the 22,000,000 pre-money fully-diluted count already uses the existing 3,000,000-share pool. The 3,454,286-share expansion is then described as 'pre-money' without being added to that count.")
para("Under the draft's pricing, the expansion is borne by the investors in part. The TS intends the expansion to dilute only existing holders (TS §1.9). The table compares the two readings.")
make_table(
 ["Measure", "As drafted (price $4.1818)", "Consistent with TS intent (pool in pre-money)"],
 [
  ("Price per share", "$4.1818", "≈ $3.4988"),
  ("Pre-money FD shares used for pricing", "22,000,000 (pool 3,000,000)", "≈ 26,294,595 (pool ≈ 7,294,595, incl. 2,150,000 granted)"),
  ("Series B shares", "6,695,238", "≈ 8,002,703 (+1,307,465)"),
  ("Post-money FD shares", "32,149,524 (SPA shows 28,695,238)", "≈ 34,297,297"),
  ("Series B ownership, post-money FD", "20.8% (TS/SPA imply 23.3%)", "23.3%"),
  ("Unallocated pool, post-money FD", "13.4% (TS target 15%)", "15.0%"),
  ("Implied post-money at the Series B price", "≈ $134.4M (TS: $120M)", "$120M"),
  ("Series B shares needed for $28M at exact price", "6,695,652 (draft says 6,695,238)", "n/a"),
 ],
 [2.2, 2.1, 2.2], size=8.5, bold_first=True)
para("Source and method: Appendix A. The consistent-with-intent column solves the two TS conditions jointly: pre-money valuation of $92M on the pool-inclusive fully-diluted count, and an unallocated pool equal to 15% of post-money fully-diluted shares. The result is that the Series B holds 23.3% of post-money fully-diluted shares, which is $28M/$120M. The Company will argue that repricing reallocates value from the Common and Series A. That is the point of the pre-money pool: it is paid by existing holders, not by new money.", size=9, italic=True)

# ================= 4. REGISTER (landscape) =================
new = doc.add_section(WD_SECTION.NEW_PAGE)
new.orientation = WD_ORIENT.LANDSCAPE
new.page_width, new.page_height = Inches(11), Inches(8.5)
new.left_margin = new.right_margin = Inches(0.6)
new.top_margin = new.bottom_margin = Inches(0.7)
doc.add_heading("4. Deviation, Omission and Drafting Register", level=1)
para("Each item states the TS term, the draft provision, the deviation or concern, its severity, which party it favors, and the recommended action. Section references are to the TS unless marked 'SPA', 'RC' (Restated Certificate, Exh. A), 'IRA' (Exh. B), 'VA' (Voting Agreement, Exh. C), 'Exh. D' (ROFR and Co-Sale), or 'Exh. E' (Founder Stock Restriction Agreement).", size=9)

WIDTHS = [0.45, 1.55, 3.9, 0.7, 1.05, 2.15]
for title, items in SECTIONS:
    doc.add_heading(title, level=2)
    make_table(["ID", "TS / Draft reference", "Deviation, omission or concern", "Severity", "Direction", "Recommended action"],
               items, WIDTHS, size=7.5, sev_col=3, bold_first=True)

# ================= 5. CONFORMING =================
doc.add_heading("5. Provisions Verified as Conforming", level=1)
para("These TS terms were checked and carried into the draft as stated. Listing them shows the coverage of the review and helps frame the response to the transmittal.", size=9)
make_table(["TS term", "TS / draft reference", "Status"],
           CONFORMING, [3.6, 2.6, 3.6], size=8)

# ---------- back to portrait ----------
pt = doc.add_section(WD_SECTION.NEW_PAGE)
pt.orientation = WD_ORIENT.PORTRAIT
pt.page_width, pt.page_height = Inches(8.5), Inches(11)
pt.left_margin = pt.right_margin = Inches(1)
pt.top_margin = pt.bottom_margin = Inches(0.9)

# ================= 6. CAP TABLE WORKBOOK =================
doc.add_heading("6. Capitalization Workbook Discrepancies", level=1)
para("The workbook was circulated as the Company's pro forma cap table. Its totals and percentages do not tie to one another or to the TS and SPA. It should not be relied on until reconciled.")
make_table(["ID", "Tab / cell area", "Discrepancy", "Consequence"],
 [
  ("W-1", "Pro Forma: GRAND TOTAL (Fully-Diluted) 33,699,524", "Components sum to 32,149,524 (14,200,000 + 4,800,000 + 6,695,238 + 2,150,000 granted + 4,304,286 unallocated). Difference of 1,550,000. A footnote concedes that some models use 28,695,238.", "Three different post-money totals appear across the documents (33,699,524; 32,149,524; 28,695,238)."),
  ("W-2", "Pro Forma: Fully-diluted % for Series B (12.77%, 4.26%, 2.84%; subtotal 19.86%)", "Computed on the 33,699,524 denominator. They do not tie to 28,695,238 (Series B 23.33%) or to 32,149,524 (Series B 20.83%).", "The workbook cannot support the ownership figures the investors are relying on."),
  ("W-3", "Option Pool Detail: 'Unallocated / Post-Money FD 15.00%'", "Uses 28,695,238 as the denominator, which excludes the expansion. On 32,149,524 the figure is 13.39%.", "Same circularity as A-2. The 15% target is not met on the workbook's own totals."),
  ("W-4", "Pre-Series B and Pro Forma: Orchard Hill Ventures Fund IV (Series A) 4,800,000 sh / $12,000,000", "TS §1.8 says Orchard led the Series A with $7,500,000 (about 3,000,000 shares). The workbook shows all Series A held by Orchard, and no other Series A holders.", "Affects Preferred class-vote and designation analysis (A-5, C-11)."),
  ("W-5", "Pre-Series B: no seed line", "The $6,500,000 seed financing (TS §1.8; SPA §4.3(e)) is not shown. Other Common holders (6,200,000) include 'early angels' with no detail.", "Capitalization is incomplete until the seed instruments are reconciled (A-4)."),
  ("W-6", "Option Pool Detail: Total Granted weighted-average exercise price $2.03", "Recomputed from the category rows: (1.2M × $1.85 + 0.45M × $2.20 + 0.3M × $2.10 + 0.2M × $2.50) ÷ 2.15M = $2.0186, which rounds to $2.02.", "Minor, but it should be corrected before the workbook is attached to any schedule."),
  ("W-7", "Pro Forma: Founder percentages (e.g., Nandakumar 12.46% FD; Ellingham 11.27% FD)", "Computed on 33,699,524. TS Appendix A shows 14.6% and 13.2%, which are computed on 28,695,238 (4,200,000 ÷ 28,695,238 = 14.6%).", "The Founder percentages in the workbook do not match the TS Appendix A figures."),
 ], [0.45, 1.75, 2.8, 1.5], size=7.5, bold_first=True)

# ================= 7. OPEN QUESTIONS =================
doc.add_heading("7. Open Questions for Whitfield & Crane and the Company", level=1)
para("These should go to Whitfield & Crane with the markup, or on the call proposed for the week of February 17. Items 1–4 should be answered before the markup is delivered.", size=9.5)
qs = [
 "Pricing: Is $4.1818 intended to be computed on a pre-money count that includes the full 3,454,286-share pool expansion? If so, reconcile the 22,000,000 figure. If not, explain how the 15% post-money pool and the 23.3% Series B ownership are both achieved.",
 "Liquidation: Why does RC §4.4 provide pari passu treatment with Series A, and why does it give Series B participation with a 3x cap, when TS §2.2 says senior and non-participating?",
 "Qualified IPO: Why are the RC thresholds 2x and $50M when the TS says 3x ($12.5454) and $75M?",
 "Protective provisions: Why was the threshold changed from 60% to majority, the debt basket increased to $4M, the related-party covenant dropped, and a price-based carve-out added to the DLE consent right (RC §4.6(b)(iv))?",
 "Board and drag-along: Why does the Voting Agreement provide six seats with one independent director, and a single-class drag-along on a Preferred majority?",
 "Series A: Who holds the Series A (the cap table shows Orchard holding all 4,800,000 shares, against a TS reference to a $7.5M Orchard investment)? Please produce the stock ledger and the current charter.",
 "Seed: What instruments made up the $6.5M seed financing, and how were they converted or cancelled?",
 "Audit: Were FY2023 and FY2024 audited? If so, why does SPA §4.9 describe the statements as unaudited? Please produce the Redwood Alliance engagement letter and reports.",
 "Disclosure Schedule: When will the Disclosure Schedule be delivered? The representations cannot be reviewed without it.",
 "Form of legal opinion: When will the Exhibit F form be provided?",
 "Exclusivity: Will the Company agree to an interim no-shop running to Closing, or to a written extension of TS §6.2?",
 "Lead expenses: What is the basis for the $125,000 cap in SPA §7.4, against $75,000 in TS §6.1?",
 "Vesting: Is the cliff intended as 25% of total or 25% of then-unvested (TS §5.1)? Is the monthly period 24 months or 36? Is single-trigger acceleration intentionally omitted, and is the double-trigger window 12 or 24 months?",
 "VCOC: Which investors are VCOCs under 29 C.F.R. §2510.3-101(d)? Will the Management Rights Letter be delivered to all of them, without a request condition?",
 "Notices: Confirm the correct email domain for Danielle Cho and the correct Whitfield & Crane address.",
 "Authorized Common: Confirm the increase from 30M to 50M is sufficient once the pool and conversions are final (about 32.1M needed on the draft's numbers, more if repriced).",
]
for q in qs:
    numbered(q)

# ================= 8. NEXT STEPS =================
doc.add_heading("8. Recommended Next Steps and Timetable", level=1)
para("W&C has asked for comments by Friday, February 21, and for a call in the week of February 17. Signing is targeted for February 28, the TS exclusivity lapses March 1, closing is targeted for March 14, and the outside date is April 15.", size=9.5)
make_table(["When", "Action", "Suggested owner"],
 [
  ("Now (week of Feb 10)", "Obtain client decisions on the 'Decisions needed' list (Section 1): pricing basis, liquidation structure, exclusivity approach, fee cap, vesting reading, indemnity.", "Pemberton Stone deal lead; Orchard Hill"),
  ("Now", "Raise the exclusivity gap (G-1) with W&C. Propose an SPA interim no-shop or written TS extension running to Closing.", "Pemberton Stone"),
  ("By Feb 14", "Send W&C a preliminary issues list (Sections 1 and 4) and the open-questions list (Section 7). Request the Disclosure Schedule, the Exhibit F form, IRA Schedule A, the current charter, Series A documents, seed documents, and the audit reports.", "Pemberton Stone"),
  ("Feb 17–20", "Call with W&C. Agree on the approach to each TS deviation: conform, or treat as a stated new term.", "Pemberton Stone; Whitfield & Crane"),
  ("By Feb 21", "Deliver the full markup: SPA, and redlines of Exhibits A (RC), B (IRA), C (VA), D (ROFR), E (FSRA), F (opinion), G (Secretary's Certificate), H (MRL). Include a redline against the TS.", "Pemberton Stone"),
  ("By ~Feb 24", "Align with Cascade Point and Ridgeway on thresholds (C-4), board designation (C-11), amendment consents (H-13), and any side letter.", "Pemberton Stone; co-investors"),
  ("Before Feb 28 signing", "Interim no-shop and confidentiality in the SPA; Disclosure Schedule reviewed; Series A consents identified; VCOC status confirmed for each investor; corrected Schedule 2 and cap table reconciled.", "All"),
  ("Mar 1", "TS exclusivity lapses. The SPA no-shop (or a written extension) must be in force before this date.", "All"),
  ("Before Mar 14 closing", "Good standing certificates (within 5 or 10 business days of closing, per the final text); Management Rights Letters; Secretary's Certificate with Series A and Common class approvals; legal opinion; Founders' Restricted Stock Agreements.", "W&C; Company"),
  ("Within 30 days of RSA signing", "Founder §83(b) elections. Confirm each Founder has filed. Calendar the filing.", "Founders; Company counsel"),
  ("Within 15 days of first sale", "Form D (Regulation D). State notice filings for each investor state (confirm for CA, WA and TX).", "Company counsel"),
  ("Apr 15", "Outside date. Any party may terminate under SPA §9.9(b) if closing has not occurred.", "All"),
 ], [1.35, 3.85, 1.3], size=8)

# ================= APPENDIX A =================
doc.add_heading("Appendix A. Calculations", level=1)
doc.add_heading("A.1 Pricing scenarios", level=2)
para("Inputs: pre-money valuation $92,000,000; new money $28,000,000; post-money $120,000,000; existing Common 14,200,000; existing Series A 4,800,000; existing granted options 2,150,000; existing unallocated pool 850,000; target unallocated pool 15% of post-money fully-diluted.", size=9)
make_table(["Item", "Draft (A)", "Pool in pre-money (B)", "Notes"],
 [
  ("Pre-money FD shares for pricing", "22,000,000", "≈ 26,294,595", "B: $92M ÷ price"),
  ("Total pool shares (granted + unallocated)", "6,454,286", "≈ 7,294,595", "B solves 92M/p − 19M"),
  ("Unallocated pool", "4,304,286", "≈ 5,144,595", "B: 15% of 120M/p"),
  ("Price per share", "$4.1818 (exact 4.181818…)", "≈ $3.4988", "B: p = 74M ÷ 21.15M"),
  ("Series B shares", "6,695,238", "≈ 8,002,703", "B: $28M ÷ p"),
  ("Post-money FD shares", "32,149,524", "≈ 34,297,297", "A: 14.2M+4.8M+6.454M+6.695M"),
  ("Series B % post-money FD", "20.83%", "23.33%", "Target: $28M ÷ $120M"),
  ("Unallocated pool % post-money FD", "13.39%", "15.00%", "Target: 15%"),
  ("Implied post-money at Series B price", "≈ $134.4M", "$120.0M", "A: price × post FD"),
 ], [2.2, 1.45, 1.6, 1.25], size=8, bold_first=True)
para("Derivation for B: let p be the price. The pre-money FD count is 19,000,000 plus total pool P, so p × (19,000,000 + P) = 92,000,000. The unallocated pool is P − 2,150,000 = 15% × (120,000,000 ÷ p) = 18,000,000 ÷ p. Substituting gives p = 74,000,000 ÷ 21,150,000 ≈ 3.498818.", size=8.5, italic=True)
para("Per-investor check at $4.1818 (draft): Orchard 4,303,883 × $4.1818 = $17,997,978 (implied price $4.18227); Cascade 1,434,813 × $4.1818 = $6,000,101 (implied $4.18173); Ridgeway 956,542 × $4.1818 = $4,000,067 (implied $4.18173). Aggregate 6,695,238 × $4.1818 = $27,998,146.", size=8.5, italic=True)

doc.add_heading("A.2 Founder vesting: TS reading and draft", level=2)
para("Founder holdings: Nandakumar 4,200,000; Ellingham 3,800,000; total 8,000,000. Two-year prior-service credit gives 50% vested at closing in both readings.", size=9)
make_table(["Date", "TS reading (25% of then-unvested at cliff)", "Draft as written (25% of total at cliff)", "Difference (total Founders)"],
 [
  ("Closing", "4,000,000 (50%)", "4,000,000 (50%)", "—"),
  ("1st anniversary", "5,000,000 (62.5%); cliff 1,000,000", "6,000,000 (75%); cliff 2,000,000", "+1,000,000 (draft)"),
  ("Monthly to 4th anniversary", "Remaining 3,000,000 over 36 months (≈83,333/mo)", "Remaining 2,000,000 over 24 months as written (≈83,333/mo); 36 months would be ≈55,556/mo", "Draft is front-loaded; period inconsistent (E-4)"),
  ("4th anniversary", "8,000,000 (100%)", "8,000,000 (100%)", "—"),
 ], [1.4, 1.9, 2.1, 1.1], size=8, bold_first=True)
para("Per founder, cumulative vested shares at the first anniversary (before any acceleration): Nandakumar TS 2,625,000 (cliff 525,000) vs draft 3,150,000 (cliff 1,050,000); Ellingham TS 2,375,000 (cliff 475,000) vs draft 2,850,000 (cliff 950,000).", size=8.5, italic=True)

doc.add_heading("A.3 Liquidation illustration (no conversion; $30M net proceeds)", level=2)
make_table(["Class", "TS §2.2 (Series B senior)", "RC §4.4(a) (pari passu)", "Shift"],
 [
  ("Series B ($28M preference)", "$28,000,000", "$21,000,000", "−$7,000,000"),
  ("Series A ($12M preference)", "$2,000,000", "$9,000,000", "+$7,000,000"),
  ("Common", "$0", "$0", "—"),
 ], [2.2, 1.6, 1.6, 1.1], size=8.5, bold_first=True)
para("Illustrative only. It assumes the Series B greater-of test resolves to the preference and that no class converts. Participation under RC §4.4(b) would add further Series B value in higher-value exits (B-2).", size=8.5, italic=True)

doc.add_heading("A.4 Qualified IPO thresholds", level=2)
make_table(["Test", "TS §2.3", "RC §4.5(b)(i)"],
 [
  ("Per-share IPO price", "≥ 3x OIP = $12.5454", "≥ 2x OIP = $8.3636"),
  ("Gross proceeds to Company", "≥ $75,000,000", "≥ $50,000,000"),
 ], [2.2, 2.15, 2.15], size=8.5, bold_first=True)

doc.add_heading("A.5 Other figures used", level=2)
for txt in [
 "Investor ownership of Series B: Orchard 64.28%; Cascade 21.43%; Ridgeway 14.29%.",
 "Series B share of all Preferred (if Series A is as shown in the cap table): Series B 58.2%, Series A 41.8%; Orchard alone would hold about 79% of all Preferred.",
 "3x participation cap in RC §4.4(b): $84,000,000 aggregate on $28,000,000 invested.",
 "Exclusivity: 45 days from January 15, 2025 is March 1, 2025 (TS §6.2). Target closing March 14 is 14 days after target signing February 28.",
 "Dividend: 8% × $4.1818 = $0.3345 per share (TS §2.1); 8% × $2.50 = $0.20 per Series A share.",
]:
    bullet(txt)

out = "/mnt/user-data/outputs/term-sheet-spa-deviation-report.docx"
import os
os.makedirs(os.path.join(os.environ.get('WORKSPACE_DIR', '.'), 'output'), exist_ok=True)
dest = os.path.join(os.environ.get('WORKSPACE_DIR', '.'), 'output', 'term-sheet-spa-deviation-report.docx')
doc.save(dest)
print("saved", dest, "items", total, dict(sev_counts))
