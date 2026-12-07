#!/usr/bin/env python3
"""Build term-sheet-summary.docx — material terms of the Arcturus Stockholder
Agreement, cross-checked against the term sheet, cap table, and side letter."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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
    sec.left_margin = Inches(0.9)
    sec.right_margin = Inches(0.9)

ACCENT = RGBColor(0x1F, 0x3B, 0x63)
RED = RGBColor(0xB0, 0x1C, 0x1C)
GREEN = RGBColor(0x1E, 0x6B, 0x3A)
GREY = RGBColor(0x55, 0x55, 0x55)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def set_cell(cell, text, bold=False, color=None, size=9.5, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    if align:
        p.alignment = align
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = color
    return cell


def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = ACCENT
    return p


def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = ACCENT
    return p


def body(text, bold=False, italic=False, size=10.5, color=None, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = color
    return p


def bullet(text, bold_lead=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    if bold_lead:
        r = p.add_run(bold_lead)
        r.bold = True
        r.font.size = Pt(10.5)
    r2 = p.add_run(text)
    r2.font.size = Pt(10.5)
    return p


def make_table(headers, rows, widths=None, header_fill="1F3B63"):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, htext in enumerate(headers):
        set_cell(hdr[i], htext, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), size=9.5)
        shade(hdr[i], header_fill)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            if isinstance(val, tuple):
                txt, col = val
                set_cell(cells[i], txt, color=col, size=9.5)
            else:
                set_cell(cells[i], str(val), size=9.5)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths):
                r.cells[i].width = Inches(w)
    return t


# =====================================================================
# TITLE BLOCK
# =====================================================================
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(2)
tr = title.add_run("ARCTURUS THERAPEUTICS, INC.")
tr.bold = True
tr.font.size = Pt(18)
tr.font.color.rgb = ACCENT

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.paragraph_format.space_after = Pt(2)
sr = sub.add_run("Summary of Material Terms — Stockholder Agreement")
sr.bold = True
sr.font.size = Pt(13)

sub2 = doc.add_paragraph()
sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub2.paragraph_format.space_after = Pt(2)
s2r = sub2.add_run("Cross-Checked Against the Series C Term Sheet, Capitalization Table, and Brightfield Side Letter")
s2r.italic = True
s2r.font.size = Pt(10.5)
s2r.font.color.rgb = GREY

sub3 = doc.add_paragraph()
sub3.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub3.paragraph_format.space_after = Pt(10)
s3r = sub3.add_run("Series C Preferred Stock Financing  |  Closing Date: February 15, 2025  |  Prepared for internal review")
s3r.font.size = Pt(9.5)
s3r.font.color.rgb = GREY

# =====================================================================
# 1. PURPOSE & SCOPE
# =====================================================================
h1("1.  Purpose and Scope")
body(
    "This memorandum extracts and summarizes the material terms of the Stockholder Agreement, dated as of "
    "February 15, 2025 (the \u201cStockholder Agreement\u201d or \u201cSHA\u201d), among Arcturus Therapeutics, Inc. (the "
    "\u201cCompany\u201d), the Investors listed on Exhibit A, and the Founders listed on Exhibit B. It then cross-checks "
    "those terms against the Series C Preferred Stock Summary of Terms dated November 18, 2024 (the \u201cTerm Sheet\u201d), "
    "the final capitalization table (the \u201cCap Table\u201d), and the Brightfield Capital Partners III, LP side letter "
    "dated February 15, 2025 (the \u201cSide Letter\u201d), and against the closing-checklist email circulated by Company "
    "counsel on February 14, 2025 (the \u201cClosing Email\u201d)."
)
body(
    "The Stockholder Agreement is an omnibus instrument that consolidates and supersedes the prior Investor Rights "
    "Agreement, Voting Agreement, and Right of First Refusal and Co-Sale Agreement, each dated September 15, 2023 "
    "(SHA \u00a7\u00a7 10.4, Recitals). It is governed by Delaware law (SHA \u00a7 10.1)."
)
body(
    "Deviations from the Term Sheet, internal inconsistencies, and open issues are flagged in Section 9 (Deviation "
    "Register) and Section 10 (Open Issues and Recommendations). Items requiring attention are marked in red; items "
    "that reconcile cleanly are marked in green.",
    italic=True, color=GREY, size=10,
)

# =====================================================================
# 2. TRANSACTION OVERVIEW
# =====================================================================
h1("2.  Transaction Overview")
make_table(
    ["Item", "Term", "Source / Cross-Check"],
    [
        ["Issuer", "Arcturus Therapeutics, Inc. (Delaware; inc. March 14, 2019)", "SHA Preamble; Term Sheet \u00a7 1.1 \u2014 consistent"],
        ["Security", "Series C Preferred Stock, $0.0001 par value", "SHA Recitals; Term Sheet \u00a7 2.2 \u2014 consistent"],
        ["Price per share", "$8.75 (Series C Original Issue Price)", "SHA Recitals; Term Sheet \u00a7 2.2; Cap Table \u2014 consistent"],
        ["Shares issued", "7,999,999 shares of Series C Preferred Stock", "SHA Recitals; Term Sheet \u00a7 2.4; Cap Table \u2014 consistent"],
        ["Gross proceeds", "$69,999,991.25", "SHA Recitals; Term Sheet \u00a7 2.1; Cap Table \u2014 consistent"],
        ["Pre-money valuation", "$295,000,000", "SHA Recitals; Term Sheet \u00a7 2.3; Cap Table \u2014 consistent"],
        ["Post-money valuation", "$364,999,991.25", "SHA Recitals; Term Sheet \u00a7 2.3; Cap Table \u2014 consistent"],
        ["Placement agent", "Northbridge Securities, LLC", "SHA Recitals; Term Sheet \u00a7 11.6 \u2014 consistent"],
        ["Effective / Closing Date", "February 15, 2025", "SHA \u00a7 1.1; Term Sheet; Closing Email \u2014 consistent"],
    ],
    widths=[1.5, 2.6, 2.6],
)

h2("2.1  Allocation of Series C Shares")
make_table(
    ["Investor", "Series C Shares", "Aggregate Investment", "Cross-Check"],
    [
        ["Brightfield Capital Partners III, LP", "4,857,142", "$42,499,992.50", ("Reconciles", GREEN)],
        ["Aldersgate Health Innovation Fund, LP", "2,285,714", "$19,999,997.50", ("Reconciles", GREEN)],
        ["Helios BioCapital, LLC", "857,143", "$7,500,001.25", ("Reconciles", GREEN)],
        ["Total", "7,999,999", "$69,999,991.25", ("Reconciles", GREEN)],
    ],
    widths=[2.6, 1.3, 1.6, 1.2],
)
body(
    "The allocation in the Stockholder Agreement (Recitals), the Term Sheet (\u00a7 2.4), the Cap Table, and the Closing "
    "Email all agree. Brightfield holds 4,857,142 of 7,999,999 Series C shares, i.e. 60.71% of the Series C class.",
    size=10,
)

# =====================================================================
# 3. CAPITALIZATION
# =====================================================================
h1("3.  Capitalization (Post-Closing)")
body(
    "The Stockholder Agreement recites 22,000,000 shares of Common Stock outstanding and 20,157,141 shares of "
    "Preferred Stock outstanding (SHA Recitals; Exhibit A). These figures reconcile to the Term Sheet (\u00a7 2.5) and "
    "the Cap Table.",
    size=10,
)
make_table(
    ["Class / Series", "Shares Outstanding", "Original Issue Price", "Aggregate OIP", "Cross-Check"],
    [
        ["Common Stock", "22,000,000", "\u2014", "\u2014", ("Reconciles", GREEN)],
        ["Series A Preferred", "6,200,000", "$1.25", "$7,750,000.00", ("Reconciles", GREEN)],
        ["Series B Preferred", "5,957,142", "$3.50", "$20,849,997.00", ("Reconciles", GREEN)],
        ["Series C Preferred", "7,999,999", "$8.75", "$69,999,991.25", ("Reconciles", GREEN)],
        ["Total Preferred", "20,157,141", "\u2014", "$98,599,988.25", ("Reconciles", GREEN)],
        ["Total Shares Outstanding", "42,157,141", "\u2014", "\u2014", ("Reconciles", GREEN)],
    ],
    widths=[1.7, 1.4, 1.2, 1.4, 1.0],
)
body(
    "Fully diluted shares (including the 1,500,000 unissued option pool) total 43,657,141 per the Cap Table. The "
    "implied fully diluted price of $8.36 ($364,999,991.25 \u00f7 43,657,141) differs from the $8.75 Original Issue "
    "Price because of option-pool dilution; the Cap Table notes this expressly. This is a presentational point only "
    "and does not affect the stated Original Issue Price.",
    size=10,
)

h2("3.1  Equity Incentive Plan")
body(
    "6,000,000 shares reserved under the 2020 Equity Incentive Plan; 4,500,000 issued or subject to outstanding "
    "options; 1,500,000 available for future grant. No increase to the pool is contemplated in the Series C financing "
    "(SHA Exhibit B; Term Sheet \u00a7 11.3; Cap Table \u2014 consistent).",
    size=10,
)

# =====================================================================
# 4. GOVERNANCE
# =====================================================================
h1("4.  Governance \u2014 Board Composition")
body(
    "The Stockholder Agreement provides for a seven (7)-member Board (SHA \u00a7 2.1). The Term Sheet (\u00a7 3.1) "
    "provided for a five (5)-member Board. This is a material deviation and is discussed in Section 9.",
    size=10,
)
make_table(
    ["Seat", "Designation Right", "Initial Designee", "Term Sheet Position"],
    [
        ["Series C Director (1)", "Majority of Series C Preferred (SHA \u00a7 2.1(a))", "Thomas Whittaker", "Same (1 seat)"],
        ["Series A Director (1)", "Majority of Series A Preferred (SHA \u00a7 2.1(b))", "Samantha Cho", "Same (1 seat)"],
        ["Common Directors (2)", "Majority of Common Stock (SHA \u00a7 2.1(c))", "Dr. Priya Ramanathan; Dr. James Xu", "Same (2 seats)"],
        ["CEO Director (1)", "Then-serving CEO (SHA \u00a7 2.1(d))", "Dr. Priya Ramanathan", ("NOT in Term Sheet", RED)],
        ["Independent Directors (2)", "Mutually agreed by Series C Dir., Series A Dir. & CEO (SHA \u00a7 2.1(e))", "Dr. Anita Krishnamurthy; Robert Huang", ("Term Sheet: 1 seat", RED)],
        ["Total", "7 seats", "\u2014", ("Term Sheet: 5 seats", RED)],
    ],
    widths=[1.5, 2.4, 1.7, 1.1],
)

h2("4.1  Removal, Vacancies, and the CEO Seat")
bullet("Each director may be removed only by the person/group entitled to designate that director (SHA \u00a7 2.2(a)).", bold_lead="Removal. ")
bullet("Vacancies are filled only by the designating party (SHA \u00a7 2.2(b)).", bold_lead="Vacancies. ")
bullet(
    "The CEO Director seat is automatically vacated when the CEO ceases to serve as CEO, and is filled by the "
    "successor CEO; if no successor is appointed, the seat stays vacant (SHA \u00a7 2.2(c)).",
    bold_lead="CEO seat mechanics. ",
)
body(
    "Note: The Closing Email states that the SHA \u201cdoes not contain an explicit provision addressing what happens to "
    "the CEO Director seat if Dr. Ramanathan ceases to serve as CEO.\u201d That statement is inaccurate \u2014 SHA \u00a7 2.2(c) "
    "expressly addresses the automatic vacancy and successor-CEO succession. What the SHA does not address is whether "
    "Dr. Ramanathan would retain her separate Common Director seat in that scenario. See Section 10.",
    size=10, color=RED,
)

h2("4.2  Board Meetings, Quorum, and Committees")
bullet("Board meets at least quarterly; special meetings callable by the Chairman, CEO, or any two directors (SHA \u00a7 2.4(a)).", bold_lead="Frequency. ")
bullet("5 business days\u2019 notice for regular meetings; 2 business days\u2019 for special meetings (SHA \u00a7 2.4(b)).", bold_lead="Notice. ")
bullet(
    "Majority of directors then in office, provided the quorum includes at least one Investor Director (Series C or "
    "Series A) (SHA \u00a7 2.4(c)).",
    bold_lead="Quorum. ",
)
bullet(
    "Audit Committee must include at least one Independent Director; Compensation Committee must include at least one "
    "Independent Director and approves all equity grants (SHA \u00a7 2.5).",
    bold_lead="Committees. ",
)
bullet(
    "D&O insurance of not less than $5,000,000 per occurrence, maintainable for so long as any Investor holds "
    "Preferred Stock; cannot be reduced below $5,000,000 without Board consent including at least one Investor "
    "Director (SHA \u00a7 2.6(b)).",
    bold_lead="D&O insurance. ",
)

h2("4.3  Board Observer Rights")
body(
    "Each Major Investor not entitled to designate a director may appoint one non-voting observer with access to all "
    "materials furnished to directors (SHA \u00a7 2.3). Aldersgate (Marcus Ellenbogen) and Helios (David Okafor) are the "
    "designated observers. The Company may exclude an observer to preserve privilege or address a bona fide conflict.",
    size=10,
)
body(
    "Deviation: The Term Sheet (\u00a7 3.2) granted the observer right to Brightfield only. Under the SHA, Brightfield "
    "already holds the Series C Director seat and therefore is not a \u201cMajor Investor not entitled to designate a "
    "director,\u201d so it is not an observer under \u00a7 2.3. However, the Side Letter (\u00a7 3) separately grants Brightfield "
    "an additional observer right (see Section 8).",
    size=10, color=RED,
)

# =====================================================================
# 5. PROTECTIVE PROVISIONS
# =====================================================================
h1("5.  Protective Provisions")
h2("5.1  General Preferred Protective Provisions (SHA \u00a7 3.1)")
body(
    "For so long as any Preferred Stock is outstanding, the Company may not take the following actions without the "
    "written approval of the holders of a majority of all outstanding Preferred Stock, voting as a single class on an "
    "as-converted basis:",
    size=10,
)
for txt in [
    "amend the Certificate of Incorporation or Bylaws in a manner adverse to the Preferred Stock;",
    "increase or decrease the authorized number of shares of any class or series;",
    "create or issue any class senior to or on parity with the Preferred Stock;",
    "declare or pay dividends on Common Stock (other than stock dividends);",
    "redeem or repurchase capital stock (subject to customary employee repurchase and ROFR carve-outs);",
    "incur indebtedness in excess of $5,000,000 in the aggregate, excluding equipment financing up to $3,000,000;",
    "approve the annual operating budget or any material deviation exceeding 110% of budgeted expenditures;",
    "change the principal line of business; or",
    "effect a Deemed Liquidation Event.",
]:
    bullet(txt)

body(
    "Deviation \u2014 budget deviation threshold: The Term Sheet (\u00a7 3.3(g)) defined a material budget deviation as "
    "more than 10% of any line item or 5% of the aggregate budget. The SHA (\u00a7 3.1(g)) uses a single test: total "
    "expenditures exceeding 110% of the approved budget. The SHA standard is narrower and more permissive than the "
    "Term Sheet.",
    size=10, color=RED,
)
body(
    "Deviation \u2014 indebtedness basket: The Term Sheet (\u00a7 3.3(f)) states the $3,000,000 equipment-financing "
    "exception is additive, producing a maximum of $8,000,000 without consent. The SHA (\u00a7 3.1(f)) reads the "
    "$3,000,000 equipment financing as an exclusion from the $5,000,000 cap, which is consistent in effect but is "
    "drafted less clearly. Confirm intended aggregate basket of $8,000,000.",
    size=10, color=RED,
)

h2("5.2  Series C Specific Protective Provisions (SHA \u00a7 3.2)")
body(
    "In addition to the General Protective Provisions, and for so long as at least 2,000,000 Series C shares remain "
    "outstanding, the Company may not take the following actions without the approval of the holders of at least "
    "sixty percent (60%) of the outstanding Series C Preferred Stock, voting as a separate class:",
    size=10,
)
make_table(
    ["Action Requiring Series C Consent", "Threshold / Limit", "Term Sheet Position"],
    [
        ["Deemed Liquidation Event below 3.0x aggregate Series C OIP", "Below $209,999,973.75", "Same (but 50% consent)"],
        ["Down Round (issuance below $8.75 per share)", "Below $8.75", "Same (but 50% consent)"],
        ["Increase Board size beyond 7 members", "Above 7", "Above 5 (Term Sheet board size)"],
        ["Related Party transaction", "Above $250,000 in any 12 months", "Same (but 50% consent)"],
    ],
    widths=[2.9, 1.9, 1.9],
)
body(
    "MATERIAL DEVIATION \u2014 consent threshold: The Term Sheet (\u00a7 3.4) set the Series C specific consent threshold "
    "at 50% of the Series C class. The SHA (\u00a7 3.2) raises it to 60%. Because Brightfield holds 60.71% of the Series "
    "C class, Brightfield can satisfy (or block) the 60% threshold unilaterally, whereas at 50% Brightfield would also "
    "have controlled it. The practical effect of the change is to give Brightfield a blocking right that Aldersgate "
    "(28.57%) and Helios (10.71%) together (39.29%) cannot overcome. The Term Sheet itself flagged the threshold as "
    "\u201csubject to further negotiation.\u201d",
    size=10, color=RED,
)
body(
    "Note: The SHA \u00a7 3.2 requires both the General Preferred approval (\u00a7 3.1) and the Series C approval (\u00a7 3.2) "
    "where both apply; neither satisfies the other (SHA \u00a7 3.2, final paragraph).",
    size=10,
)

h2("5.3  Duration of Protective Provisions (SHA \u00a7 3.3)")
bullet("General Preferred Protective Provisions terminate on the earlier of an IPO or when no Preferred Stock remains outstanding.", bold_lead="General. ")
bullet("Series C Specific Protective Provisions terminate on the earliest of an IPO, fewer than 2,000,000 Series C shares outstanding, or written consent of 60% of the Series C class.", bold_lead="Series C. ")

# =====================================================================
# 6. TRANSFER RESTRICTIONS
# =====================================================================
h1("6.  Transfer Restrictions")
h2("6.1  General Restriction and Right of First Refusal (SHA \u00a7\u00a7 4.1\u20134.2)")
bullet("Transfers must comply with Article IV; non-compliant transfers are void and will not be registered (SHA \u00a7 4.1).", bold_lead="General. ")
bullet("Selling Stockholder must deliver a Transfer Notice with price, terms, and transferee identity (SHA \u00a7 4.2(a)).", bold_lead="Transfer Notice. ")
bullet("Company has 30 days to purchase all or part of the Offered Shares (SHA \u00a7 4.2(b)).", bold_lead="Company ROFR. ")
bullet("Investors have 15 days after the Company ROFR period to purchase their pro rata share of remaining shares (SHA \u00a7 4.2(c)).", bold_lead="Investor ROFR. ")
bullet("If not fully exercised, the Selling Stockholder may transfer to the Proposed Transferee within 90 days on terms no more favorable than the Transfer Notice (SHA \u00a7 4.2(d)).", bold_lead="Completion. ")
body("These mechanics match the Term Sheet (\u00a7 4.1).", size=10, color=GREEN)

h2("6.2  Co-Sale / Tag-Along (SHA \u00a7 4.3)")
bullet("If a Founder transfers shares and the ROFR is not fully exercised, each Investor may participate pro rata on the same terms (SHA \u00a7 4.3(a)).", bold_lead="Right. ")
bullet("Co-Sale Notice delivered within 5 business days after the Investor ROFR period; Investors have 15 days to elect (SHA \u00a7 4.3(b)).", bold_lead="Notice. ")
bullet("If oversubscribed, allocations are reduced pro rata (SHA \u00a7 4.3(c)).", bold_lead="Reduction. ")
body("Consistent with the Term Sheet (\u00a7 4.2).", size=10, color=GREEN)

h2("6.3  Founder Lock-Up (SHA \u00a7 4.4)")
body(
    "Each Founder may not transfer any Equity Securities during the Founder Lock-Up Period \u2014 from the Effective Date "
    "through August 15, 2026 (18 months) \u2014 except for Permitted Transfers. After the lock-up, transfers remain "
    "subject to the ROFR and Co-Sale provisions. This matches the Term Sheet (\u00a7 4.3), which set an 18-month lock-up "
    "from the Closing Date.",
    size=10, color=GREEN,
)

h2("6.4  Permitted Transfers (SHA \u00a7 4.5)")
bullet("Founder transfers to Immediate Family Members or to estate-planning trusts/entities for bona fide estate planning.", bold_lead="Founders. ")
bullet("Investor transfers to an Affiliate.", bold_lead="Investors. ")
body(
    "Each Permitted Transfer requires a joinder (Exhibit C), prior written notice to the Company and each Investor, "
    "and compliance with securities laws. The Term Sheet (\u00a7 4.4) also contemplated transfers to trusts and to "
    "affiliates; the SHA adds the notice requirement and the express anti-circumvention condition.",
    size=10,
)

h2("6.5  Market Standoff (SHA \u00a7 4.6)")
body(
    "Each Stockholder agrees not to transfer Equity Securities for 180 days after the IPO prospectus date, at the "
    "request of the Company or the managing underwriter. The restriction applies to all Stockholders holding at least "
    "1% of the Company on a fully diluted basis. Consistent with the Term Sheet (\u00a7 4.5).",
    size=10, color=GREEN,
)

# =====================================================================
# 7. DRAG-ALONG
# =====================================================================
h1("7.  Drag-Along (SHA Article V)")
body(
    "If a Deemed Liquidation Event is approved by (i) the Board, (ii) a majority of the Preferred Stock voting as a "
    "single class, and (iii) a majority of the Common Stock voting as a separate class (the \u201cDrag-Along Approval\u201d), "
    "each Stockholder must vote in favor, waive appraisal/dissenters\u2019 rights, execute transaction documents, and take "
    "necessary actions (SHA \u00a7 5.1(a)).",
    size=10,
)
body(
    "MATERIAL DEVIATION \u2014 Series C consent exemption: SHA \u00a7 5.1(b) provides that a Deemed Liquidation Event that "
    "has received the Drag-Along Approval does NOT require the separate 60% Series C consent under \u00a7 3.2(a), provided "
    "the aggregate consideration equals or exceeds 3.0x the aggregate Series C Original Issue Price ($209,999,973.75). "
    "SHA \u00a7 5.1(c) confirms that below that threshold, the 60% Series C consent is still required in addition to the "
    "Drag-Along Approval. The Term Sheet (\u00a7 5) contained no such exemption and no 3.0x carve-out; it required only "
    "the three-party approval. This is a substantive addition that interacts with the Series C protective provisions.",
    size=10, color=RED,
)
h2("7.1  Conditions to Drag-Along (SHA \u00a7 5.2)")
bullet("Consideration allocated in accordance with the Certificate of Incorporation liquidation preferences.", bold_lead="Allocation. ")
bullet("Each Stockholder receives the same form and per-share consideration as others of the same class/series.", bold_lead="Equal treatment. ")
bullet("Stockholders make only title, authority, and no-encumbrance representations.", bold_lead="Limited reps. ")
bullet("Indemnification capped at the lesser of the stockholder\u2019s pro rata share of the aggregate cap or net proceeds received (excluding fraud and title/authority reps).", bold_lead="Indemnity cap. ")

# =====================================================================
# 8. REGISTRATION, PREEMPTIVE, INFORMATION, VOTING
# =====================================================================
h1("8.  Registration Rights (SHA Article VI)")
make_table(
    ["Right", "Key Terms", "Term Sheet Cross-Check"],
    [
        ["Demand (S-1)", "Holders of \u2265 30% of Registrable Securities; exercisable after earlier of Feb. 15, 2028 or 180 days post-IPO; max 2 demands; $15,000,000 minimum offering size (SHA \u00a7 6.2)", "Consistent (Term Sheet \u00a7 6.1)"],
        ["Piggyback", "Notice 20 days before filing; holders have 10 days to request inclusion; customary underwriter cutback (SHA \u00a7 6.3)", "Consistent (Term Sheet \u00a7 6.2)"],
        ["Form S-3", "Holders of \u2265 10% of Registrable Securities; $5,000,000 minimum; max 2 per 12 months; unlimited over the term (SHA \u00a7 6.4)", "Consistent (Term Sheet \u00a7 6.3)"],
        ["Expenses", "Company bears registration expenses, including one counsel for holders capped at $50,000 per registration; selling holders bear underwriting discounts and commissions (SHA \u00a7 6.5)", ("Term Sheet \u00a7 6.4 silent on $50,000 cap", RED)],
        ["Registration lock-up", "No sales from 7 days before to 90 days after effectiveness (SHA \u00a7 6.6)", "Consistent (Term Sheet \u00a7 6.5)"],
        ["Termination", "Earlier of 5th anniversary of IPO or when holder can sell under Rule 144 without volume/manner limits (SHA \u00a7 6.8)", ("Term Sheet silent on termination", RED)],
    ],
    widths=[1.3, 3.4, 2.0],
)
body(
    "Registrable Securities: shares issuable on conversion of Preferred Stock plus Founder shares \u2014 20,157,141 + "
    "17,500,000 = 37,657,141 potential Registrable Securities (SHA \u00a7 6.1). Note the Term Sheet (\u00a7 10) defined "
    "Registrable Securities to include only Preferred-conversion shares, not Founder shares; the SHA adds Founder "
    "shares. This is a deviation favorable to the Founders.",
    size=10, color=RED,
)

h1("9.  Preemptive Rights / Right of First Offer (SHA Article VII)")
bullet("Applies only to Major Investors (holders of \u2265 1,000,000 shares of Preferred Stock) (SHA \u00a7\u00a7 1.1, 7.3).", bold_lead="Eligibility. ")
bullet("Issuance Notice at least 20 days before issuance; Major Investors have 15 days to elect their Pro Rata Share (SHA \u00a7 7.2(a)\u2013(b)).", bold_lead="Notice / exercise. ")
bullet("Unsubscribed shares offered to exercising investors for an additional 10 days, pro rata (SHA \u00a7 7.2(c)).", bold_lead="Over-allotment. ")
bullet("Unsubscribed shares may be issued within 90 days on terms no more favorable than the Issuance Notice (SHA \u00a7 7.2(d)).", bold_lead="Closing. ")
body(
    "Deviation \u2014 notice period: The Term Sheet (\u00a7 8) required the Issuance Notice at least 15 days before the "
    "proposed closing. The SHA (\u00a7 7.2(a)) requires at least 20 days before the proposed date of issuance. The SHA "
    "gives Major Investors a longer notice period.",
    size=10, color=RED,
)
body(
    "New Securities exclusions (SHA \u00a7 7.1) include equity-plan issuances, conversion of Preferred Stock, strategic "
    "partnerships up to 2% of fully diluted capital, exercise of existing options/warrants, debt-financing issuances, "
    "and stock splits/dividends. Consistent with the Term Sheet (\u00a7 8).",
    size=10, color=GREEN,
)
body(
    "Major Investors as of the Effective Date (SHA \u00a7 7.3): Brightfield (4,857,142 Series C); Ridgeline (9,300,000 "
    "combined Series A + B); Aldersgate (2,285,714 Series C); Helios (3,714,285 combined Series B + C). All four "
    "qualify and reconcile to the Cap Table.",
    size=10, color=GREEN,
)

h1("10.  Information Rights (SHA Article VIII)")
make_table(
    ["Deliverable", "Deadline", "Cross-Check"],
    [
        ["Audited annual financial statements (GAAP; auditor Aldermere & Thatch, P.C.)", "Within 120 days of fiscal year end (Dec. 31)", ("Reconciles", GREEN)],
        ["Unaudited quarterly financial statements", "Within 45 days of each of the first three fiscal quarters", ("Reconciles", GREEN)],
        ["Annual operating budget", "At least 30 days before the start of each fiscal year", ("Reconciles", GREEN)],
        ["Inspection rights", "Reasonable times, 5 business days\u2019 notice", ("Reconciles", GREEN)],
    ],
    widths=[3.0, 2.4, 1.3],
)
body(
    "Information rights are granted to Major Investors and terminate on an IPO (SHA \u00a7\u00a7 8.1, 8.3). Confidentiality "
    "obligations apply (SHA \u00a7 8.2). The Side Letter grants Brightfield enhanced monthly information rights (see "
    "Section 11).",
    size=10,
)

h1("11.  Voting Agreement (SHA Article IX)")
bullet("Each Party votes all shares to elect and maintain the Board as constituted under \u00a7 2.1, to approve enabling charter/bylaw amendments, and on other implementing matters (SHA \u00a7 9.1).", bold_lead="Voting covenant. ")
bullet("Each Party grants the Company an irrevocable proxy, coupled with an interest, to vote shares if the Party fails to vote as required (SHA \u00a7 9.2).", bold_lead="Irrevocable proxy. ")
bullet("Terminates on the earliest of an IPO, a Deemed Liquidation Event, or written consent of the Company, a majority of Preferred, and a majority of Common (SHA \u00a7 9.3).", bold_lead="Termination. ")
body("Consistent with the Term Sheet (\u00a7 9).", size=10, color=GREEN)

# =====================================================================
# 12. SIDE LETTER
# =====================================================================
h1("12.  Brightfield Side Letter \u2014 Additional Rights")
body(
    "The Side Letter is a bilateral agreement between the Company and Brightfield. It supplements the SHA and, as "
    "between those two parties, controls in the event of conflict (Side Letter \u00a7 8.1). It does not amend the SHA as "
    "among all parties.",
    size=10,
)
make_table(
    ["Right", "Side Letter Term", "Interaction with SHA / Term Sheet"],
    [
        ["Monthly financials", "Unaudited monthly statements within 30 days of month end (\u00a7 2.1)", ("Beyond SHA \u00a7 8.1; not in Term Sheet", RED)],
        ["Monthly management narrative", "CEO/CFO narrative on business, KPIs, budget variance, cash runway (\u00a7 2.2)", ("Beyond SHA; not in Term Sheet", RED)],
        ["Quarterly board materials", "All board materials at the same time as directors (\u00a7 2.3)", ("Beyond SHA; not in Term Sheet", RED)],
        ["Board observer", "Brightfield may designate an observer in addition to its Series C Director (\u00a7 3.1)", ("Term Sheet \u00a7 3.2 gave observer to Brightfield; SHA \u00a7 2.3 does not", RED)],
        ["Committee observer", "Observer may attend all committees, including compensation, audit, and special committees (\u00a7 3.2)", ("Broader than Term Sheet \u00a7 3.2", RED)],
        ["Amendment consent", "No amendment/waiver of the Series C Specific Protective Provisions without Brightfield\u2019s consent (\u00a7 4.1)", ("Personal right; beyond SHA \u00a7 10.5(b)", RED)],
        ["MFN", "If the Company grants more favorable rights to another stockholder, Brightfield may elect equivalent rights (\u00a7 5)", ("Not in SHA or Term Sheet", RED)],
    ],
    widths=[1.5, 3.0, 2.2],
)
body(
    "Side Letter termination (\u00a7 8.9): terminates on the earliest of a Qualified IPO, a Deemed Liquidation Event, "
    "written agreement, or when Brightfield holds fewer than 500,000 Series C shares. Critically, Section 4 (the "
    "amendment consent right) survives termination and continues for so long as Brightfield holds any Series C shares "
    "\u2014 including after an IPO or a Deemed Liquidation Event.",
    size=10, color=RED,
)

# =====================================================================
# 13. DEVIATION REGISTER
# =====================================================================
h1("13.  Deviation Register \u2014 Term Sheet vs. Stockholder Agreement")
body(
    "The following table consolidates every material deviation identified between the Term Sheet and the executed "
    "Stockholder Agreement, together with the related Side Letter and Cap Table observations.",
    size=10,
)
make_table(
    ["#", "Topic", "Term Sheet", "Stockholder Agreement / Other", "Assessment"],
    [
        ["1", "Board size", "5 members (\u00a7 3.1)", "7 members (\u00a7 2.1)", ("Material deviation", RED)],
        ["2", "CEO Director seat", "Not contemplated", "Added as 7th seat (\u00a7 2.1(d))", ("Material deviation", RED)],
        ["3", "Independent Directors", "1 seat (\u00a7 3.1(d))", "2 seats (\u00a7 2.1(e))", ("Material deviation", RED)],
        ["4", "Series C consent threshold", "50% (\u00a7 3.4)", "60% (\u00a7 3.2)", ("Material deviation", RED)],
        ["5", "Series C consent exemption for drag-along", "None", "3.0x carve-out (\u00a7 5.1(b)\u2013(c))", ("Material deviation", RED)],
        ["6", "Budget deviation test", ">10% line item or >5% aggregate (\u00a7 3.3(g))", ">110% of total expenditures (\u00a7 3.1(g))", ("Narrower in SHA", RED)],
        ["7", "Preemptive notice period", "15 days (\u00a7 8)", "20 days (\u00a7 7.2(a))", ("Longer in SHA", RED)],
        ["8", "Registrable Securities", "Preferred-conversion shares only (\u00a7 10)", "Includes Founder shares (\u00a7 6.1)", ("Broader in SHA", RED)],
        ["9", "Registration expense cap", "Silent", "$50,000 holder-counsel cap (\u00a7 6.5)", ("New term", RED)],
        ["10", "Registration termination", "Silent", "5-year / Rule 144 sunset (\u00a7 6.8)", ("New term", RED)],
        ["11", "Board observer", "Brightfield only (\u00a7 3.2)", "All Major Investors (\u00a7 2.3); Brightfield also via Side Letter \u00a7 3", ("Expanded", RED)],
        ["12", "Enhanced information rights", "Not contemplated", "Monthly financials/narrative via Side Letter \u00a7 2", ("New term", RED)],
        ["13", "MFN", "Not contemplated", "Side Letter \u00a7 5", ("New term", RED)],
        ["14", "Amendment consent (Series C)", "50% (\u00a7 11.4)", "60% (\u00a7 10.5(b)); plus Brightfield personal consent (Side Letter \u00a7 4)", ("Material deviation", RED)],
        ["15", "Cap table / share counts", "12,157,142 pre-closing Preferred; 20,157,141 post-closing", "Same", ("Reconciles", GREEN)],
        ["16", "Valuation", "$295M pre / $364,999,991.25 post", "Same", ("Reconciles", GREEN)],
        ["17", "Founder lock-up", "18 months from Closing", "18 months from Effective Date (Aug. 15, 2026)", ("Reconciles", GREEN)],
        ["18", "ROFR / Co-Sale mechanics", "30-day Company; 15-day Investor; 15-day co-sale", "Same", ("Reconciles", GREEN)],
    ],
    widths=[0.35, 1.5, 1.7, 2.0, 1.15],
)

# =====================================================================
# 14. OPEN ISSUES
# =====================================================================
h1("14.  Open Issues, Inconsistencies, and Recommendations")

h2("14.1  Board Composition \u2014 Three Conflicting Accounts")
body(
    "There are three inconsistent descriptions of the board size across the deal record:",
    size=10,
)
bullet("The Term Sheet (\u00a7 3.1) provides for a five (5)-member board (1 Series C, 1 Series A, 2 Common, 1 Independent).", bold_lead="Term Sheet: 5 members. ")
bullet("The Closing Email states the \u201coriginal term sheet\u201d contemplated a six (6)-member board with two Independent Directors and no CEO seat. This mischaracterizes the Term Sheet, which says five members and one Independent Director.", bold_lead="Closing Email: 6 members. ", )
bullet("The Stockholder Agreement (\u00a7 2.1) provides for a seven (7)-member board (adds the CEO Director and a second Independent Director).", bold_lead="SHA: 7 members. ")
body(
    "Recommendation: Confirm the intended board size and reconcile the Term Sheet, the Closing Email narrative, and "
    "the SHA. If seven is intended, the Term Sheet and the Closing Email should be corrected for the record.",
    size=10, color=RED,
)

h2("14.2  Dr. Ramanathan\u2019s Dual Board Seats")
body(
    "Dr. Ramanathan simultaneously holds the Common Director seat (designated by the Common majority, which she and "
    "Dr. Xu control at 62.27%) and the CEO Director seat. She therefore occupies two of seven seats. The SHA does not "
    "address whether she would retain the Common Director seat if she ceased to be CEO, nor whether the Common "
    "stockholders\u2019 right to designate two Common Directors should be adjusted in that scenario. The Closing Email "
    "flags this as an open question and recommends a clarifying amendment. The SHA \u00a7 2.2(c) does address the CEO "
    "seat\u2019s automatic vacancy and successor succession, contrary to the Closing Email\u2019s statement that the SHA is "
    "silent on the point.",
    size=10, color=RED,
)

h2("14.3  Cross-Reference Errors in the Side Letter and Closing Email")
body(
    "The Side Letter and the Closing Email cite section numbers that do not exist in the Stockholder Agreement. These "
    "should be corrected to avoid ambiguity in enforcement.",
    size=10,
)
make_table(
    ["Document", "Cited Reference", "Correct SHA Reference"],
    [
        ["Side Letter \u00a7 1 (definition)", "Series C Specific Protective Provisions = \u201cSections 5.2\u20135.5\u201d", "SHA \u00a7 3.2 (and \u00a7\u00a7 3.2(a)\u2013(d))"],
        ["Side Letter \u00a7 2.4", "Information rights under \u201cSection 7.1\u201d", "SHA Article VIII / \u00a7 8.1"],
        ["Side Letter \u00a7 4.1", "Amendments under \u201cSection 11.5\u201d", "SHA \u00a7 10.5"],
        ["Side Letter \u00a7 8.4", "Dispute resolution under \u201cSection 11.8\u201d", "SHA \u00a7 10.2"],
        ["Closing Email \u00a7 II", "CEO seat at \u201cSection 3.1(e)\u201d", "SHA \u00a7 2.1(d) / \u00a7 2.2(c)"],
        ["Closing Email \u00a7 III.3", "Observer rights at \u201cSection 4.7\u201d", "SHA \u00a7 2.3"],
        ["Closing Email \u00a7 IV", "Budget protective provision at \u201cSection 5.3\u201d", "SHA \u00a7 3.1(g)"],
    ],
    widths=[1.6, 2.6, 2.5],
)

h2("14.4  Indemnification Agreements \u2014 Count Mismatch")
body(
    "The Closing Email states there are seven (7) indemnification agreements but lists only six (6) names, explaining "
    "that Dr. Ramanathan\u2019s dual designation results in a single agreement covering both capacities. Confirm whether "
    "six or seven agreements are intended and that the count is consistent with the seven-member board.",
    size=10, color=RED,
)

h2("14.5  MFN and Undisclosed Side Letters")
body(
    "Side Letter \u00a7 5.4 contains a representation that the Company has not entered into any other side letter or "
    "similar arrangement in connection with the Series C financing or any prior financing that has not been disclosed "
    "to Brightfield. The MFN clause (\u00a7 5) is triggered by any more favorable rights granted to another stockholder, "
    "with exclusions for a new lead investor investing at least $25,000,000 and for customary registration rights. "
    "Confirm that no other side letters exist and that the representation is accurate as of closing.",
    size=10, color=RED,
)

h2("14.6  Series C Consent Threshold \u2014 Negotiation History")
body(
    "The Term Sheet (\u00a7 3.4) expressly noted the 50% threshold was \u201csubject to further negotiation\u201d and that "
    "\u201cexisting investors may seek a higher threshold.\u201d The SHA settled at 60%. Because Brightfield holds 60.71% of "
    "the Series C class, the 60% threshold gives Brightfield a unilateral blocking right. Confirm that Aldersgate and "
    "Helios (who together hold 39.29% and cannot reach 60%) accepted this outcome, and that the corresponding "
    "amendment threshold in SHA \u00a7 10.5(b) (also 60%) is intended to track it.",
    size=10, color=RED,
)

h2("14.7  Side Letter Survival of Amendment Consent")
body(
    "Side Letter \u00a7 8.9 provides that the Section 4 amendment-consent right survives termination of the Side Letter "
    "and continues for so long as Brightfield holds any Series C shares, including after an IPO or a Deemed "
    "Liquidation Event. This is a perpetual, personal right that outlasts the SHA\u2019s own protective provisions (which "
    "terminate on an IPO under SHA \u00a7 3.3). Confirm this is intended and that it is consistent with the SHA\u2019s "
    "termination and amendment provisions.",
    size=10, color=RED,
)

h2("14.8  Cap Table Observations")
bullet("The Cap Table reconciles to the SHA and Term Sheet on all share counts, prices, and valuations.", bold_lead="Reconciles. ")
bullet("The Cap Table notes the implied fully diluted price of $8.36 versus the $8.75 Original Issue Price, attributable to option-pool dilution. This is a presentational note, not an error.", bold_lead="FD price. ")
bullet("The Cap Table confirms all four investors qualify as Major Investors (\u2265 1,000,000 Preferred shares).", bold_lead="Major Investors. ")
bullet("The Cap Table confirms Brightfield holds 60.71% of Series C, exceeding the 60% consent threshold.", bold_lead="Series C control. ")

# =====================================================================
# 15. SUMMARY OF KEY DATES
# =====================================================================
h1("15.  Key Dates and Thresholds")
make_table(
    ["Item", "Value / Date"],
    [
        ["Effective Date / Closing", "February 15, 2025"],
        ["Founder Lock-Up expiration", "August 15, 2026 (18 months)"],
        ["Demand registration first exercisable", "February 15, 2028 (or 180 days post-IPO)"],
        ["Series C 3.0x threshold", "$209,999,973.75"],
        ["Series C consent threshold", "60% of Series C (4,800,000 shares)"],
        ["Series C protective provision floor", "2,000,000 Series C shares outstanding"],
        ["Related Party transaction threshold", "$250,000 in any 12 months"],
        ["Indebtedness basket", "$5,000,000 general + $3,000,000 equipment financing"],
        ["D&O insurance minimum", "$5,000,000 per occurrence"],
        ["Market standoff", "180 days post-IPO"],
        ["Registration lock-up", "7 days before to 90 days after effectiveness"],
    ],
    widths=[3.0, 3.7],
)

# =====================================================================
# DISCLAIMER
# =====================================================================
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(14)
r = p.add_run(
    "This summary is prepared for internal review and negotiation purposes only. It summarizes material terms and "
    "flags deviations and open issues; it is not legal advice and does not modify, amend, or interpret the "
    "Stockholder Agreement, the Term Sheet, the Side Letter, or any other transaction document. In the event of any "
    "conflict between this summary and the underlying documents, the underlying documents control."
)
r.italic = True
r.font.size = Pt(9)
r.font.color.rgb = GREY

doc.save("output/term-sheet-summary.docx")
print("Saved output/term-sheet-summary.docx")
