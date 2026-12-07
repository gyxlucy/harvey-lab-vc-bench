#!/usr/bin/env python3
"""Build the prioritized issues memo as a .docx."""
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
    sec.left_margin = Inches(1.0)
    sec.right_margin = Inches(1.0)

def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def add_para(text, size=10.5, bold=False, italic=False, align=None,
             space_before=0, space_after=6, color=None, style=None):
    p = doc.add_paragraph(style=style)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if align:
        p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    return p

def add_rich(parts, size=10.5, space_before=0, space_after=6, align=None, style=None):
    """parts: list of (text, bold, italic) tuples."""
    p = doc.add_paragraph(style=style)
    for text, bold, italic in parts:
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
    if align:
        p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    return p

def add_bullet(text, level=0, size=10.5, bold_lead=None):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    if bold_lead:
        r = p.add_run(bold_lead)
        r.bold = True
        r.font.size = Pt(size)
    r = p.add_run(text)
    r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(3)
    return p

def h1(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor.from_string("1F3864")
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    # bottom border
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "1F3864")
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p

def h2(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor.from_string("2E5496")
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    return p

def issue_block(num, priority, title, body_paras, sub_bullets=None, rec=None):
    """Render one issue."""
    # Title line with priority tag
    p = doc.add_paragraph()
    r = p.add_run(f"{num}. {title}")
    r.bold = True
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor.from_string("000000")
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    # priority tag
    tag = doc.add_paragraph()
    tr = tag.add_run(f"[{priority}]")
    tr.bold = True
    tr.font.size = Pt(9)
    tr.font.color.rgb = RGBColor.from_string(priority_color(priority))
    tag.paragraph_format.space_after = Pt(3)
    for para in body_paras:
        if isinstance(para, tuple):
            add_rich(para, size=10.5, space_after=4)
        else:
            add_para(para, size=10.5, space_after=4)
    if sub_bullets:
        for b in sub_bullets:
            if isinstance(b, tuple):
                add_bullet(b[1], bold_lead=b[0])
            else:
                add_bullet(b)
    if rec:
        add_rich([("Recommendation: ", True, False), (rec, False, True)],
                 size=10.5, space_before=2, space_after=6)

def priority_color(p):
    return {"CRITICAL": "C00000", "HIGH": "C55A11",
            "MEDIUM": "BF8F00", "LOW": "548235"}.get(p, "000000")

# ============================================================
# COVER / HEADER
# ============================================================
p = doc.add_paragraph()
r = p.add_run("STONEBRIDGE & HARTWELL LLP")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor.from_string("1F3864")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(0)

p = doc.add_paragraph()
r = p.add_run("601 Lexington Avenue, 34th Floor, New York, NY 10022")
r.font.size = Pt(9)
r.italic = True
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
r = p.add_run("PRIVILEGED AND CONFIDENTIAL — ATTORNEY WORK PRODUCT")
r.bold = True
r.font.size = Pt(9)
r.font.color.rgb = RGBColor.from_string("C00000")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(10)

# Title
p = doc.add_paragraph()
r = p.add_run("PRIORITIZED ISSUES MEMORANDUM")
r.bold = True
r.font.size = Pt(15)
r.font.color.rgb = RGBColor.from_string("1F3864")
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)

p = doc.add_paragraph()
r = p.add_run("Draft Amended and Restated Stockholder Agreement")
r.bold = True
r.font.size = Pt(12)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(0)

p = doc.add_paragraph()
r = p.add_run("Covalent Health Technologies, Inc. — Series C Preferred Stock Financing")
r.font.size = Pt(11)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(12)

# Memo header table
hdr = doc.add_table(rows=4, cols=2)
hdr.alignment = WD_TABLE_ALIGNMENT.CENTER
hdr.autofit = False
labels = ["TO:", "FROM:", "DATE:", "RE:"]
values = [
    "Rebecca Thornton, Partner; Daniel Park, Associate (Stonebridge & Hartwell LLP)",
    "Stonebridge & Hartwell LLP — Series C Transaction Team",
    "April 30, 2025",
    "Prioritized issues in the draft Amended and Restated Stockholder Agreement circulated by Calloway Yates LLP on April 22, 2025",
]
for i, (lab, val) in enumerate(zip(labels, values)):
    c0 = hdr.cell(i, 0); c1 = hdr.cell(i, 1)
    c0.width = Inches(0.8); c1.width = Inches(5.7)
    r0 = c0.paragraphs[0].add_run(lab); r0.bold = True; r0.font.size = Pt(10)
    r1 = c1.paragraphs[0].add_run(val); r1.font.size = Pt(10)
    for c in (c0, c1):
        c.paragraphs[0].paragraph_format.space_after = Pt(2)

add_para("", space_after=4)

# ============================================================
# I. EXECUTIVE SUMMARY
# ============================================================
h1("I.  Executive Summary")

add_para(
    "This memorandum analyzes the draft Amended and Restated Stockholder Agreement (the "
    "\u201cDraft\u201d) for Covalent Health Technologies, Inc. (the \u201cCompany\u201d) circulated by "
    "Calloway Yates LLP on April 22, 2025, in connection with the proposed $47,500,000 Series C "
    "Preferred Stock financing by Whitfield Capital Partners III, LP (\u201cWhitfield\u201d). We have "
    "reviewed the Draft against the signed Series C term sheet dated March 15, 2025 (the \u201cTerm "
    "Sheet\u201d), the existing Stockholder Agreement dated September 8, 2023 (the \u201cPrior "
    "Agreement\u201d), the Meridian Advisory Partners capitalization table dated April 18, 2025 (the "
    "\u201cCap Table\u201d), the Whitfield Investment Committee memorandum dated March 10, 2025 (the "
    "\u201cIC Memo\u201d), and the transmittal email from Thomas Grafton dated April 22, 2025 (the "
    "\u201cTransmittal\u201d).",
    space_after=6)

add_para(
    "The Draft is a competent starting point and tracks the Term Sheet on many core economic terms "
    "(1x non-participating preference, broad-based weighted average anti-dilution, 8% non-cumulative "
    "dividends, $150,000,000 drag-along floor, and the ESOP expansion). However, it contains a number "
    "of material deviations from the Term Sheet, several internal inconsistencies, and a set of "
    "drafting gaps that would leave key provisions unenforceable or ambiguous. We have identified "
    "31 issues, prioritized below. The most significant are:",
    space_after=6)

add_bullet("the recital and Term Sheet misstate Whitfield\u2019s post-closing ownership as 22.4% when the "
           "correct figure is 17.35% (Issue 1);", bold_lead="Ownership misstatement — ")
add_bullet("the Draft\u2019s Series C protective provisions terminate if Whitfield\u2019s holdings fall below "
           "50% of the Series C, whereas the Term Sheet provides for consent rights \u201cso long as any "
           "shares\u201d remain outstanding (Issue 2);", bold_lead="Series C protective threshold — ")
add_bullet("the Draft omits four of the four all-Preferred protective provisions specified in Term Sheet "
           "Section 4.2 (new class/series, changes to authorized shares, amendment of the Stockholder "
           "Agreement, and ESOP increases) (Issue 3);", bold_lead="Missing all-Preferred protections — ")
add_bullet("the right of first refusal in Draft Section 4.2 contains no exercise periods, no "
           "over-allotment procedure, and no completion deadline, rendering it effectively "
           "unenforceable (Issue 4);", bold_lead="Unenforceable ROFR — ")
add_bullet("the Draft requires the affirmative vote of two Investor Directors to waive the lock-up, "
           "whereas the Term Sheet requires only one (Issue 5); and", bold_lead="Lock-up consent threshold — ")
add_bullet("the 24-month Founder non-competes raise serious enforceability concerns given the "
           "Company\u2019s La Jolla, California presence and California Business & Professions Code "
           "Sections 16600 and 16600.5 (Issue 6).", bold_lead="Non-compete enforceability — ")

add_para(
    "We also note that the Transmittal contains several characterizations of the Draft that are not "
    "accurate — most notably the statement that the information-rights delivery timelines \u201cremain as "
    "in the existing agreement\u201d (they do not; they have been relaxed from 90/30 days to 120/45 days) "
    "and the statement that the non-competition provisions were included \u201cat the Founders\u2019 "
    "request\u201d (the duration has been doubled from 12 to 24 months). These points are addressed in "
    "Part IV below.",
    space_after=6)

# Priority legend
h2("Priority Legend")
leg = doc.add_table(rows=4, cols=2)
leg.style = "Table Grid"
legdata = [
    ("CRITICAL", "Deal-level risk: must be resolved before signing; affects core economics, "
                 "enforceability, or investor protections."),
    ("HIGH", "Material deviation from the Term Sheet or Prior Agreement; should be resolved in "
             "the first comment round."),
    ("MEDIUM", "Meaningful drafting or consistency issue; resolve during negotiation."),
    ("LOW", "Clean-up, conforming, or stylistic item."),
]
for i, (tag, desc) in enumerate(legdata):
    c0 = leg.cell(i, 0); c1 = leg.cell(i, 1)
    c0.width = Inches(1.1); c1.width = Inches(5.4)
    r0 = c0.paragraphs[0].add_run(tag); r0.bold = True; r0.font.size = Pt(9.5)
    r0.font.color.rgb = RGBColor.from_string(priority_color(tag))
    r1 = c1.paragraphs[0].add_run(desc); r1.font.size = Pt(9.5)
    for c in (c0, c1):
        c.paragraphs[0].paragraph_format.space_after = Pt(1)

add_para("", space_after=4)

# ============================================================
# II. ISSUES BY PRIORITY
# ============================================================
h1("II.  Prioritized Issues")

# ---------------- CRITICAL ----------------
h2("A.  Critical")

issue_block(
    1, "CRITICAL",
    "Whitfield\u2019s post-closing ownership is misstated as 22.4% (correct figure: 17.35%)",
    [
        "The Draft recital states that \u201cfollowing the closing \u2026 Whitfield will hold approximately "
        "22.4% of the Company\u2019s Fully Diluted Capitalization.\u201d The Term Sheet (Section 1.4) and the "
        "IC Memo repeat the 22.4% figure. The Cap Table (Post-Money tab) computes Whitfield\u2019s ownership "
        "as 17.35% (5,000,000 \u00f7 28,825,000).",
        "The 22.4% figure is arithmetically wrong. It appears to have been derived by dividing "
        "Whitfield\u2019s 5,000,000 shares by the pre-money fully diluted count of 22,325,000 "
        "(5,000,000 \u00f7 22,325,000 = 22.4%), which excludes both the Series C shares and the 1,500,000-share "
        "ESOP expansion. The correct post-closing denominator is 28,825,000 fully diluted shares, "
        "yielding 17.35%.",
        "This is not a cosmetic error. The ownership percentage is a defined concept (Fully Diluted "
        "Capitalization) used throughout the Draft, and an incorrect recital creates a latent "
        "interpretation risk and undermines the accuracy of the disclosure record. It also matters "
        "because the ESOP expansion is being counted in the pre-money denominator — meaning the "
        "existing holders, not Whitfield, bear that dilution. That allocation should be confirmed "
        "as intended.",
    ],
    rec="Correct the recital to 17.35% (or \u201capproximately 17.3%\u201d) and confirm with Meridian that the "
        "1,500,000-share ESOP expansion is properly treated as pre-money. Ask the Company to correct the "
        "Term Sheet and IC Memo figures for the record.")

issue_block(
    2, "CRITICAL",
    "Series C protective provisions terminate at a 50% ownership threshold, contrary to the Term Sheet",
    [
        "Term Sheet Section 4.1 grants the Series C consent rights \u201c[s]o long as any shares of Series C "
        "Preferred Stock remain outstanding.\u201d Draft Section 3.2 instead conditions those rights on "
        "\u201cat least 2,500,000 shares of Series C Preferred Stock\u201d remaining outstanding — i.e., 50% of "
        "the 5,000,000 shares issued.",
        "The 50% threshold is materially narrower than the Term Sheet. Under the Draft, Whitfield would "
        "lose every Series C protective right (including the CEO consent right, the Deemed Liquidation "
        "Event veto, and the senior-securities veto) the moment it sells down below 2,500,000 shares. "
        "The Term Sheet preserves those rights for so long as Whitfield holds a single share.",
        "The 50% construct appears to have been carried over from the Prior Agreement, which used 50% "
        "thresholds for the Series A and Series B protective provisions. That is not what the Term Sheet "
        "negotiated for the Series C.",
    ],
    rec="Conform Draft Section 3.2 to the Term Sheet: the Series C protective provisions should apply "
        "\u201cso long as any shares of Series C Preferred Stock remain outstanding.\u201d If the Company resists, "
        "negotiate a lower threshold (e.g., 1,000,000 shares) rather than 50%.")

issue_block(
    3, "CRITICAL",
    "All-Preferred protective provisions omit all four Term Sheet Section 4.2 items",
    [
        "Term Sheet Section 4.2 requires the consent of a majority of all Preferred Stock (voting as a "
        "single class on an as-converted basis) for four specific actions: (a) creating any new class or "
        "series of equity securities; (b) increasing or decreasing the authorized number of shares of "
        "any class or series; (c) amending, modifying, or terminating the existing Stockholder "
        "Agreement; and (d) increasing the ESOP beyond the agreed expansion.",
        "Draft Section 3.1 (the all-Preferred protective provisions) contains none of these four items. "
        "Instead, it lists a different set of actions (charter amendments, senior/pari passu issuances, "
        "Deemed Liquidation Events, dividends, redemptions, board size, indebtedness, capital "
        "expenditures, and related-party transactions).",
        "The omission of item (c) — consent to amend the Stockholder Agreement — is particularly "
        "significant, because it is the mechanism by which the investor group protects the agreement "
        "itself. The omission of items (a) and (b) would allow the Company to create a new senior series "
        "or increase authorized shares without an all-Preferred vote (subject only to the Series C "
        "consent right in Section 3.2(b), which does not cover increases in authorized shares of "
        "existing classes).",
        "Conversely, Draft Section 3.1 grants the Series A and Series B holders consent rights over "
        "matters (dividends, redemptions, board size, indebtedness, capital expenditures, related-party "
        "transactions) that the Term Sheet reserved to the Series C alone. This over-broad grant creates "
        "the inter-series friction the IC Memo expressly warned against (IC Memo Section V, "
        "\u201cMulti-series alignment\u201d).",
    ],
    rec="Add the four Term Sheet Section 4.2 items to Draft Section 3.1, and add the Term Sheet\u2019s "
        "carve-out language (\u201cto the extent not already covered by the Series C-specific protective "
        "provisions\u201d). Re-scope the remaining Section 3.1 items so that Series A and Series B do not "
        "obtain vetoes the Term Sheet did not grant them.")

issue_block(
    4, "CRITICAL",
    "Right of first refusal has no exercise periods, no over-allotment, and no completion deadline",
    [
        "Draft Section 4.2 establishes a Company right of first refusal and a secondary Investor right "
        "of first refusal, but it omits every timing mechanic. Section 4.2(b) states only that \u201c[t]he "
        "Company may exercise such right by delivering written notice\u201d — with no deadline. Section "
        "4.2(c) gives the Investors a secondary right with no exercise period. Section 4.2(d) permits "
        "the Transferring Holder to sell the remaining shares with no completion deadline and no "
        "requirement that the sale be on the same terms.",
        "The Term Sheet (Section 6.1) expressly contemplated that \u201c[s]pecific exercise periods, pricing "
        "mechanics, notice requirements, and over-allotment procedures shall be set forth in the "
        "definitive \u2026 Agreement.\u201d The Prior Agreement (Section 4.1) supplied all of these: a 15-business-"
        "day Company period, a 10-business-day Investor period, a 5-business-day over-allotment period, "
        "and a 60-day completion window. The Draft drops them all.",
        "As drafted, the ROFR is unenforceable in practice: the Company could sit on a Transfer Notice "
        "indefinitely, and the Transferring Holder would have no ability to force a determination. The "
        "Transmittal\u2019s statement that the ROFR is \u201clargely consistent with the existing agreement\u201d is "
        "not accurate.",
    ],
    rec="Restore the Prior Agreement Section 4.1 timing mechanics in full: 15-business-day Company "
        "period, 10-business-day Investor period, 5-business-day over-allotment, and a 60-day completion "
        "window with a same-price/same-terms condition and a re-trigger if the sale does not close.")

issue_block(
    5, "CRITICAL",
    "Lock-up waiver requires two Investor Directors; the Term Sheet requires only one",
    [
        "Term Sheet Section 6.3 permits transfers during the lock-up with \u201cthe prior written consent of "
        "the Board of Directors (including at least one Investor Director).\u201d Draft Sections 4.4(a) and "
        "4.4(b) instead require \u201cthe affirmative vote of at least two (2) Investor Directors.\u201d",
        "The two-Investor-Director requirement is a material change. It gives any two of the three "
        "Investor Directors a blocking position over lock-up waivers and, more importantly, creates a "
        "situation in which Whitfield alone cannot consent to a waiver. It also conflicts with the "
        "one-Investor-Director standard used elsewhere in the Draft (Sections 2.5(a) and 4.5(b)).",
        "The Transmittal states that the enhanced lock-up structure was included \u201cat the Founders\u2019 "
        "request.\u201d The durations (180 days general, 365 days Founder) do match the Term Sheet; it is the "
        "consent threshold that deviates.",
    ],
    rec="Conform Draft Sections 4.4(a) and 4.4(b) to the Term Sheet: \u201cat least one (1) Investor "
        "Director.\u201d Confirm with the Company whether the two-director threshold was intentional.")

issue_block(
    6, "CRITICAL",
    "24-month Founder non-competes present serious enforceability risk (California)",
    [
        "Draft Sections 7.1 and 7.2 impose 24-month post-termination non-competition and "
        "non-solicitation covenants on each Founder, with a nationwide geographic scope and a broad "
        "definition of \u201ccompetitive\u201d business (clinical decision support, healthcare analytics, and "
        "digital health applications).",
        "The IC Memo (Section V, \u201cNon-compete enforceability\u201d) flags that the Company\u2019s La Jolla, "
        "California office may present enforceability challenges. That concern is well founded. "
        "California Business & Professions Code Section 16600 voids non-competition covenants, and "
        "Section 16600.5 (effective January 1, 2024) voids such covenants even where the employment "
        "relationship is maintained outside California, and creates a private right of action. A "
        "nationwide 24-month non-compete is also likely overbroad under the law of most states, "
        "including Texas, which enforces only reasonable restraints tied to a legitimate interest.",
        "The Draft also narrows the Founder carve-outs relative to the Prior Agreement: it drops the "
        "Prior Agreement\u2019s \u201cseparate division\u201d carve-out (Prior Agreement Section 6.1(ii)) and the "
        "\u201cmaterial contact\u201d limitation on customer non-solicitation (Prior Agreement Section 6.2(ii)). "
        "The result is a broader restraint that is both more likely to be challenged and less likely to "
        "be enforced.",
        "Note also that the Draft applies these covenants only to the Founders, whereas the Prior "
        "Agreement applied them to all Key Holders. That narrowing is consistent with the Term Sheet "
        "(Section 8) but should be confirmed as intentional.",
    ],
    rec="Advise the Company that the 24-month nationwide non-compete is at significant risk of being "
        "held unenforceable, particularly as to any California-based activity. Recommend (i) reducing "
        "the duration to 12 months (consistent with the Prior Agreement), (ii) restoring the "
        "\u201cseparate division\u201d and \u201cmaterial contact\u201d carve-outs, (iii) adding a California choice-of-law "
        "and severability savings clause, and (iv) confirming the Founders\u2019 work locations. Consider "
        "whether the covenant should be relocated to the Founders\u2019 employment/PIIA agreements, where it "
        "is more customary and more defensible.")

# ---------------- HIGH ----------------
h2("B.  High")

issue_block(
    7, "HIGH",
    "Board approval matters in Draft Section 2.5 are narrower than Term Sheet Section 3.2",
    [
        "Term Sheet Section 3.2 requires the approval of the full Board, including at least one "
        "Investor Director, for four categories of action: (a) the annual operating budget; (b) hiring, "
        "termination, or material change in compensation of the CEO or any other C-suite executive "
        "officer; (c) related-party transactions with any officer, director, or 5%+ holder; and (d) "
        "acquisitions or dispositions of assets exceeding $5,000,000.",
        "Draft Section 2.5 covers only the CEO and CFO (Section 2.5(a)) and general Board oversight of "
        "other officers (Section 2.5(b)). It does not address the annual budget, related-party "
        "transactions, or acquisitions/dispositions at the Board level.",
        "The result is that three of the four Term Sheet Section 3.2 categories are missing from the "
        "Board-approval framework. The budget appears only as an information right (Draft Section "
        "6.1(c)); related-party transactions appear only as a protective provision with a $120,000 "
        "threshold (Draft Section 3.1(i)); and acquisitions/dispositions are not addressed at all.",
    ],
    rec="Add the Term Sheet Section 3.2 categories to Draft Section 2.5, including the annual budget, "
        "related-party transactions (using the Term Sheet\u2019s 5%-holder formulation), and "
        "acquisitions/dispositions above $5,000,000. Confirm whether the CFO should be added to the "
        "C-suite consent right (the Term Sheet says \u201cany other C-suite executive officer\u201d).")

issue_block(
    8, "HIGH",
    "Draft drops the separate Series A and Series B protective provisions",
    [
        "The Prior Agreement contained separate protective provisions for the Series B (Section 3.1) "
        "and the Series A (Section 3.2), each requiring the consent of a majority of that series voting "
        "as a separate class. The Draft collapses these into a single all-Preferred provision (Section "
        "3.1) plus a Series C-only provision (Section 3.2).",
        "As a result, the Series A and Series B holders lose their separate class vetoes. For example, "
        "the Prior Agreement gave the Series B a veto over indebtedness exceeding $2,000,000 and capital "
        "expenditures exceeding $1,500,000; the Draft gives them no separate veto over those matters.",
        "This is a material reduction in the existing investors\u2019 rights. It requires the consent of "
        "Ridgeline and Summit Ridge, and it should be confirmed that they have agreed to it. The "
        "disproportionate-effect protection in Draft Section 8.2(b) does not cure the issue, because it "
        "applies only to amendments that affect one series disproportionately relative to the others.",
    ],
    rec="Confirm with Ridgeline and Summit Ridge that they intend to surrender their separate class "
        "protective provisions. If not, restore the Prior Agreement Sections 3.1 and 3.2 (as conformed "
        "to the Series C structure).")

issue_block(
    9, "HIGH",
    "Information-rights delivery timelines have been relaxed, contrary to the Transmittal",
    [
        "The Transmittal states that the information-rights provisions were \u201ccarried forward from the "
        "existing agreement with minor modifications \u2014 specifically, the Major Investor threshold has "
        "been updated \u2026 and delivery timelines remain as in the existing agreement.\u201d That is not "
        "accurate.",
        "The Prior Agreement (Section 5.1) required annual audited financial statements within 90 days "
        "and quarterly financial statements within 30 days. Draft Section 6.1 requires annual audited "
        "statements within 120 days and quarterly statements within 45 days. The Draft timelines match "
        "the Term Sheet (Section 7.2), not the Prior Agreement.",
        "The Draft also removes the Prior Agreement\u2019s twice-per-calendar-year limit on inspection "
        "rights (Prior Agreement Section 5.2), which is an expansion of investor rights.",
    ],
    rec="Confirm which timeline is intended. If the Term Sheet controls (120/45 days), accept it but "
        "correct the Transmittal\u2019s characterization. If the Prior Agreement\u2019s 90/30-day timelines are "
        "preferred, restore them.")

issue_block(
    10, "HIGH",
    "Draft omits the Term Sheet\u2019s Board-approved permitted-transfer catch-all",
    [
        "Term Sheet Section 6.5 lists three categories of permitted transfers: (a) Founder family/trust "
        "transfers; (b) institutional investor transfers to affiliates; and (c) \u201cother transfers "
        "approved by the Board of Directors (including at least one Investor Director).\u201d",
        "Draft Section 4.6(a) includes categories (a) and (b) but omits category (c) entirely. There is "
        "no mechanism for the Board to approve a transfer outside the enumerated categories.",
        "Separately, Draft Section 4.6(a)(vi) permits an Investor to transfer to \u201cany limited partner of "
        "such Investor or any member or partner of the general partner of such Investor.\u201d This is "
        "broader than the Term Sheet\u2019s \u201caffiliated entity under common control\u201d and could allow "
        "transfers to passive limited partners, which may not be intended.",
    ],
    rec="Add the Term Sheet Section 6.5(c) Board-approved transfer category. Narrow Draft Section "
        "4.6(a)(vi) to transfers to entities under common control with the Investor, or confirm that "
        "transfers to limited partners are intended.")

issue_block(
    11, "HIGH",
    "Drag-along consideration floor uses \u201cexceeds\u201d rather than \u201cequals or exceeds\u201d",
    [
        "Term Sheet Section 6.4 provides that the drag-along applies to a Qualified Sale in which the "
        "aggregate consideration \u201cequals or exceeds $150,000,000.\u201d Draft Section 4.5(a) defines a "
        "Qualified Sale as a transaction in which the consideration \u201cexceeds $150,000,000.\u201d",
        "The difference matters at the margin: a transaction at exactly $150,000,000 would trigger the "
        "drag under the Term Sheet but not under the Draft. This is a small but easily corrected "
        "discrepancy.",
        "We also note that Draft Section 4.5(a) defines a Qualified Sale by reference to \u201cChange of "
        "Control\u201d (a new definition in Draft Section 1.1 that includes a 50% voting-power test), "
        "whereas the Term Sheet and the Prior Agreement used \u201cDeemed Liquidation Event.\u201d The Change of "
        "Control formulation is broader and should be confirmed as intended.",
    ],
    rec="Change \u201cexceeds\u201d to \u201cequals or exceeds\u201d in Draft Section 4.5(a). Confirm whether the "
        "drag-along trigger should be \u201cChange of Control\u201d or \u201cDeemed Liquidation Event.\u201d")

issue_block(
    12, "HIGH",
    "Draft replaces arbitration with litigation and drops the non-compete survival provision",
    [
        "The Prior Agreement (Section 9.2) required binding arbitration in Wilmington, Delaware under "
        "the AAA Commercial Rules, with a carve-out permitting injunctive relief in the Delaware courts "
        "for transfer-restriction and non-compete disputes. Draft Sections 8.4 and 8.5 instead provide "
        "for exclusive jurisdiction in the Delaware Court of Chancery and a jury-trial waiver, with no "
        "arbitration.",
        "The Prior Agreement (Section 9.10(b)) expressly provided that the non-competition and "
        "non-solicitation covenants survive termination of the agreement. Draft Section 8.1(c) lists "
        "only the registration rights, indemnification, and confidentiality provisions as surviving; "
        "the non-compete and non-solicit covenants are not included.",
        "The loss of the non-compete survival provision is significant: if the agreement terminates "
        "(for example, on an IPO), the Founders\u2019 restrictive covenants would arguably lapse even though "
        "their post-termination periods had not run.",
    ],
    rec="Confirm whether the shift from arbitration to litigation is intended (it may be, given the "
        "Delaware forum preference). In all events, add the non-competition and non-solicitation "
        "covenants to the survival list in Draft Section 8.1(c).")

issue_block(
    13, "HIGH",
    "No fallback mechanism for the seventh (Independent) director; no quorum or deadlock provisions",
    [
        "Draft Section 2.1(f) provides that the second Independent Director \u201cshall be mutually agreed "
        "upon by the Founders and the Investors,\u201d but it contains no fallback if the parties cannot "
        "agree. The Transmittal acknowledges this is an open item and proposes to address it in a side "
        "letter or during final negotiations.",
        "The IC Memo (Section IV) expressly requests \u201ca clear process for selecting the second "
        "Independent Director, including a fallback mechanism if the parties cannot agree within a "
        "reasonable timeframe,\u201d and \u201cadequate quorum and deadlock provisions given the expanded board "
        "size.\u201d The Draft contains neither.",
        "Draft Section 2.2(a) provides that the Board acts by majority of directors present at a meeting "
        "at which a quorum is present, but the Draft never defines a quorum. Draft Section 2.2(b) "
        "requires the unanimous written consent of all directors for action without a meeting, which is "
        "an unusual and potentially deadlock-prone requirement.",
    ],
    rec="Add (i) a fallback mechanism for the seventh director (e.g., selection by the existing "
        "Independent Director, or by an independent search firm, or a default to a director selected by "
        "the Investor Directors), (ii) a defined quorum (e.g., a majority of directors then in office, "
        "including at least one Investor Director), and (iii) a deadlock-resolution provision. Reconsider "
        "the unanimous-written-consent requirement in Section 2.2(b).")

# ---------------- MEDIUM ----------------
h2("C.  Medium")

issue_block(
    14, "MEDIUM",
    "Cross-references to the Series A, B, and C Director definitions are off by one subsection",
    [
        "Draft Section 1.1 defines \u201cSeries A Director\u201d by reference to \u201cSection 2.1(b),\u201d \u201cSeries B "
        "Director\u201d by reference to \u201cSection 2.1(c),\u201d and \u201cSeries C Director\u201d by reference to \u201cSection "
        "2.1(d).\u201d In the operative text, however, the Series A Director is designated in Section "
        "2.1(c), the Series B Director in Section 2.1(d), and the Series C Director in Section 2.1(e).",
        "Each definition cross-reference is therefore off by one subsection. This is a clean-up item, "
        "but it should be corrected to avoid ambiguity.",
    ],
    rec="Correct the cross-references in Draft Section 1.1 to Sections 2.1(c), 2.1(d), and 2.1(e), "
        "respectively.")

issue_block(
    15, "MEDIUM",
    "Founder Director seats are recharacterized and given share-ownership thresholds not in the Term Sheet",
    [
        "The Prior Agreement (Section 2.1) provided for a \u201cCEO Director\u201d seat (held by the person "
        "serving as CEO) and a \u201cKey Holder Director\u201d seat. The Term Sheet (Section 3.1) describes the "
        "two Founder seats as the \u201cCo-Founder/CEO seat\u201d and the \u201cCo-Founder/CTO seat.\u201d",
        "Draft Section 2.1(b) instead creates two \u201cFounder Director\u201d seats, each conditioned on the "
        "relevant Founder holding at least 1,000,000 shares of Common Stock. The Draft also contains an "
        "internal tension: it says the seats are designated by \u201cthe holders of a majority of the shares "
        "of Common Stock then held by the Founders\u201d (a collective standard) but then says each Founder "
        "designates one seat individually if he or she holds 1,000,000 shares.",
        "The recharacterization matters because it decouples the board seat from the CEO office. Under "
        "the Draft, Dr. Ramachandran would keep a board seat even if she ceased to be CEO, so long as "
        "she held 1,000,000 shares. That may or may not be intended.",
    ],
    rec="Confirm whether the Founder seats should be tied to the CEO/CTO offices (as in the Prior "
        "Agreement and Term Sheet) or to share ownership (as in the Draft). Resolve the collective-vs.-"
        "individual designation tension in Section 2.1(b).")

issue_block(
    16, "MEDIUM",
    "Series A, B, and C Director designation rights now carry 50% ownership thresholds",
    [
        "The Prior Agreement (Section 2.1) gave the Series A and Series B holders a director designation "
        "right with no ownership threshold. The Term Sheet (Section 3.1) likewise states no threshold.",
        "Draft Sections 2.1(c), (d), and (e) condition each Investor Director designation right on the "
        "relevant Investor holding at least 50% of its series (Ridgeline 2,750,000; Summit Ridge "
        "2,375,000; Whitfield 2,500,000).",
        "The 50% threshold for Whitfield is consistent with the Series C protective-provision threshold "
        "in Draft Section 3.2, but it is not what the Term Sheet provides. It should be confirmed, and "
        "it should be aligned with whatever threshold is negotiated for the protective provisions "
        "(see Issue 2).",
    ],
    rec="Confirm the intended thresholds. If the Series C protective provisions are conformed to the "
        "Term Sheet (Issue 2), consider whether the board designation right should also be conformed.")

issue_block(
    17, "MEDIUM",
    "Draft Section 3.1(i) related-party threshold ($120,000) does not match the Term Sheet",
    [
        "Term Sheet Section 3.2(c) requires Board (including Investor Director) approval for any "
        "transaction with an officer, director, or 5%+ holder, with no dollar threshold. Draft Section "
        "3.1(i) instead requires all-Preferred consent for related-party transactions \u201cinvolving "
        "consideration in excess of $120,000.\u201d",
        "The two provisions use different mechanisms (Board approval vs. preferred consent) and "
        "different thresholds (none vs. $120,000). The $120,000 figure does not appear in any of the "
        "source documents.",
    ],
    rec="Reconcile Draft Section 3.1(i) with Term Sheet Section 3.2(c). Confirm the source of the "
        "$120,000 threshold.")

issue_block(
    18, "MEDIUM",
    "Draft Section 7.4 dividend provision is stricter than the Term Sheet",
    [
        "Term Sheet Section 2.1 provides that no dividends may be declared on Common Stock \u201cunless "
        "equivalent dividends (on an as-converted basis) are simultaneously declared, paid, or set "
        "aside\u201d on the Series C. Draft Section 7.4 instead provides that no dividends may be declared "
        "or paid on Common Stock \u201cunless and until dividends on all outstanding shares of Preferred "
        "Stock have been declared and paid in full.\u201d",
        "The Draft\u2019s \u201cpaid in full\u201d formulation is stricter than the Term Sheet\u2019s \u201csimultaneously "
        "declared\u201d formulation and could be read to prohibit a simultaneous declaration that is not "
        "immediately paid.",
    ],
    rec="Conform Draft Section 7.4 to the Term Sheet\u2019s \u201csimultaneously declared, paid, or set aside\u201d "
        "formulation.")

issue_block(
    19, "MEDIUM",
    "Draft Section 8.1(b) terminates the agreement on any IPO and drops the dissolution trigger",
    [
        "The Prior Agreement (Section 9.10) terminated on a \u201cQualified IPO\u201d (defined as an offering "
        "raising at least $50,000,000 at a price of at least $15.00 per share), on a Deemed Liquidation "
        "Event, on written consent, or on dissolution/liquidation/winding up. Draft Section 8.1(b) "
        "terminates on \u201cthe closing of the Company\u2019s initial public offering\u201d (with no qualified "
        "threshold), on a Deemed Liquidation Event, or on written consent.",
        "The Draft therefore terminates the agreement on any IPO, however small, and drops the "
        "dissolution/liquidation trigger. The loss of the qualified-IPO threshold is a meaningful "
        "change to the Founders\u2019 and investors\u2019 rights.",
    ],
    rec="Restore the \u201cQualified IPO\u201d concept (or confirm that termination on any IPO is intended) and "
        "add the dissolution/liquidation trigger back to Draft Section 8.1(b).")

issue_block(
    20, "MEDIUM",
    "Draft drops the Prior Agreement\u2019s PIIA, vesting, and spousal-consent provisions",
    [
        "The Prior Agreement required (i) each employee, consultant, and contractor with access to "
        "confidential information to execute a proprietary information and inventions assignment "
        "agreement (Section 8.1(a)), (ii) board-approved vesting schedules for equity awards (Section "
        "8.1(b)), and (iii) a form of spousal consents for Key Holders (Exhibit D).",
        "The Draft contains none of these. The loss of the PIIA and vesting covenants is a meaningful "
        "reduction in the Company\u2019s protective covenants, and the loss of the spousal consents weakens "
        "the transfer restrictions as to any community-property interest.",
    ],
    rec="Restore the PIIA and vesting covenants (Draft Article 7) and the spousal-consent requirement "
        "(as an exhibit). Confirm whether the Founders are married and, if so, obtain spousal consents.")

issue_block(
    21, "MEDIUM",
    "Draft Section 5.1 expands \u201cRegistrable Securities\u201d to include Key Holder Common Stock",
    [
        "The Prior Agreement (Section 1.1) defined \u201cRegistrable Securities\u201d as shares of Common Stock "
        "issuable or issued upon conversion of Preferred Stock, plus related distributions. Draft "
        "Section 5.1 adds \u201call shares of Common Stock held by Key Holders.\u201d",
        "The effect is to give the Founders and the Schedule A Key Holders registration rights they did "
        "not previously have. The Term Sheet (Section 9) is silent on the scope of Registrable "
        "Securities.",
    ],
    rec="Confirm whether the Founders and Key Holders should have registration rights. If not, remove "
        "clause (b) from the Draft Section 5.1 definition.")

issue_block(
    22, "MEDIUM",
    "Draft Section 5.2 adds a $10,000,000 minimum offering size for demand registrations",
    [
        "Term Sheet Section 9.1 permits up to two demand registrations but states no minimum offering "
        "size. Draft Section 5.2(e) adds a $10,000,000 minimum (net of underwriting discounts and "
        "commissions).",
        "The Prior Agreement (Section 7.1) had no minimum offering size for demand registrations "
        "(although it had a $2,000,000 minimum for S-3 registrations). The $10,000,000 figure is new.",
    ],
    rec="Confirm whether the $10,000,000 minimum is intended. If not, remove it or reduce it to a "
        "market-standard level.")

issue_block(
    23, "MEDIUM",
    "Draft Section 5.4 makes S-3 registrations unlimited; the Prior Agreement capped them",
    [
        "Term Sheet Section 9.3 provides for an unlimited number of S-3 registrations with a "
        "$3,000,000 minimum. Draft Section 5.4 follows the Term Sheet. The Prior Agreement (Section "
        "7.3) had capped S-3 registrations at two per twelve-month period with a $2,000,000 minimum.",
        "The change is consistent with the Term Sheet, but it is a meaningful expansion of investor "
        "rights and should be confirmed.",
    ],
    rec="Confirm the unlimited S-3 right is intended (it is consistent with the Term Sheet).")

issue_block(
    24, "MEDIUM",
    "Draft Section 4.3 co-sale allocation formula differs from the Term Sheet",
    [
        "Term Sheet Section 6.2 provides that co-sale rights are \u201cexercisable on a pro rata basis "
        "based on each participating holder\u2019s fully diluted ownership percentage.\u201d Draft Section "
        "4.3(c) instead uses a fraction equal to the participating Investor\u2019s as-converted Common Stock "
        "divided by the as-converted Common Stock of all electing Investors plus the transferring "
        "Founder\u2019s shares.",
        "The Draft formula follows the Prior Agreement (Section 4.2(a)) rather than the Term Sheet. The "
        "two formulas produce different results, particularly where the Founders hold a large block.",
    ],
    rec="Confirm which formula is intended. If the Term Sheet controls, revise Draft Section 4.3(c) to "
        "use fully diluted ownership percentages.")

issue_block(
    25, "MEDIUM",
    "Draft Section 4.3(b) co-sale exercise period is undefined",
    [
        "Draft Section 4.3(b) requires an electing Investor to deliver notice \u201cwithin the time period "
        "specified in the applicable Transfer Notice.\u201d But the Transfer Notice is defined in Section "
        "4.2(a) as a notice given 30 days before the proposed transfer, and it does not itself specify "
        "a co-sale exercise period.",
        "The Prior Agreement (Section 4.2(b)) specified a 10-business-day period measured from the "
        "expiration of the ROFR exercise periods. The Draft should do the same.",
    ],
    rec="Specify a fixed co-sale exercise period (e.g., 10 business days after the expiration of the "
        "ROFR periods) in Draft Section 4.3(b).")

issue_block(
    26, "MEDIUM",
    "Draft Section 2.1(g) changes the consequence of losing a designation right",
    [
        "The Prior Agreement (Section 2.2(b)) provided that a vacancy in a designated seat is filled by "
        "the same group that was entitled to designate the director. Draft Section 2.1(g) provides that "
        "if an Investor\u2019s holdings fall below the threshold, the seat becomes vacant and is filled by "
        "a majority vote of the remaining directors.",
        "The Draft therefore transfers the seat to the remaining board rather than leaving it vacant or "
        "reallocating it. This is a meaningful governance change and should be confirmed.",
    ],
    rec="Confirm the intended consequence of a threshold breach. Consider whether the seat should "
        "instead be eliminated (reducing board size) or reallocated to the other Investors.")

issue_block(
    27, "MEDIUM",
    "Draft Section 2.2(b) requires unanimous written consent of all directors",
    [
        "Draft Section 2.2(b) permits board action without a meeting only \u201cif the consent in writing of "
        "all members of the Board is obtained.\u201d The Prior Agreement did not contain a written-consent "
        "provision.",
        "A unanimous-written-consent requirement is unusual and can create deadlock risk, particularly "
        "on a seven-member board with three Investor Directors and two Independent Directors. It also "
        "sits awkwardly with the majority-vote standard in Section 2.2(a).",
    ],
    rec="Consider conforming Draft Section 2.2(b) to the Delaware default (majority of directors then "
        "in office) or to a supermajority standard, rather than unanimity.")

issue_block(
    28, "MEDIUM",
    "Draft Section 6.1(b) quarterly reporting excludes the fourth fiscal quarter",
    [
        "Draft Section 6.1(b) requires quarterly financial statements \u201cwithin forty-five (45) days "
        "after the end of each of the first three fiscal quarters of each fiscal year (i.e., each "
        "fiscal quarter other than the last fiscal quarter of the fiscal year).\u201d",
        "The Term Sheet (Section 7.2(ii)) requires quarterly statements \u201cwithin forty-five (45) days "
        "after the end of each fiscal quarter.\u201d The Prior Agreement (Section 5.1(b)) also excluded the "
        "last quarter, on the theory that the annual audit covers it.",
        "The Draft follows the Prior Agreement rather than the Term Sheet. The difference is minor but "
        "should be confirmed.",
    ],
    rec="Confirm whether the fourth-quarter exclusion is intended. If the Term Sheet controls, remove "
        "the exclusion.")

# ---------------- LOW ----------------
h2("D.  Low / Conforming")

issue_block(
    29, "LOW",
    "Draft Section 1.1 \u201cMajor Investor\u201d definition drops the \u201cas-converted\u201d qualifier",
    [
        "Term Sheet Section 7.1 defines a Major Investor by reference to shares of Preferred Stock \u201con "
        "an as-converted basis.\u201d Draft Section 1.1 refers to \u201c500,000 shares of Preferred Stock (as "
        "adjusted for stock splits, stock dividends, combinations, recapitalizations, and similar "
        "events)\u201d and omits the \u201cas-converted\u201d qualifier.",
        "The omission is minor but should be corrected for consistency with the Term Sheet and with the "
        "other definitions in the Draft.",
    ],
    rec="Add \u201con an as-converted-to-Common-Stock basis\u201d to the Major Investor definition in Draft "
        "Section 1.1.")

issue_block(
    30, "LOW",
    "Signature-page and notice-block addresses are blank; GP names should be verified",
    [
        "Draft Section 8.6 directs notices to Ridgeline and Summit Ridge \u201cat the address set forth on "
        "the signature page hereto,\u201d but the signature pages contain blank address lines. The Prior "
        "Agreement (Exhibit A) contained the investors\u2019 addresses (Ridgeline: 101 California Street, "
        "Suite 3600, San Francisco, CA 94111; Summit Ridge: 745 Fifth Avenue, 22nd Floor, New York, NY "
        "10151).",
        "The Draft signature block for Summit Ridge identifies the general partner as \u201cSummit Ridge "
        "Capital GP, LLC,\u201d whereas the Prior Agreement identified it as \u201cSummit Ridge Capital "
        "Management, LLC.\u201d The general-partner name should be verified.",
        "The Draft also does not include a form of spousal consents (see Issue 20) or a registration-"
        "rights exhibit (the Transmittal refers to an \u201cExhibit B\u201d registration schedule, but the Draft\u2019s "
        "only exhibit is the Joinder).",
    ],
    rec="Fill in the notice addresses and verify the Summit Ridge general-partner name. Add the "
        "spousal-consent exhibit and confirm whether a separate registration-rights exhibit is needed.")

issue_block(
    31, "LOW",
    "Draft Schedule A names five Key Holders not appearing in any source document",
    [
        "Draft Schedule A lists five individuals as Key Holders (Sarah M. Delgado, 425,000 shares; Dr. "
        "James R. Nakamura, 375,000 shares; Elena V. Kowalski, 300,000 shares; Robert T. Finch, "
        "200,000 shares; Dr. Anita Chakraborty, 100,000 shares), totaling 1,400,000 shares.",
        "The 1,400,000-share total matches the Term Sheet\u2019s \u201cOther employees and early advisors\u201d line, "
        "but the individual names and share amounts do not appear in the Term Sheet, the Cap Table, the "
        "IC Memo, or the Prior Agreement. They should be verified against the Company\u2019s stock ledger.",
        "Note also that making these individuals Key Holders subjects them to the ROFR, co-sale, and "
        "lock-up provisions, which is a meaningful change from the Prior Agreement (where only the "
        "Founders were Key Holders).",
    ],
    rec="Verify the Schedule A names and share amounts against the Company\u2019s stock ledger. Confirm "
        "whether these individuals should be Key Holders subject to the transfer restrictions.")

# ============================================================
# III. CROSS-REFERENCE TABLE
# ===========================================================
h1("III.  Term Sheet Conformance Summary")

add_para("The following table summarizes the principal Term Sheet terms and whether the Draft "
         "conforms. \u201cConforms\u201d means the Draft matches the Term Sheet; \u201cDeviation\u201d means it does not; "
         "\u201cGap\u201d means the Term Sheet term is absent from the Draft.", space_after=6)

rows = [
    ("Term Sheet Term", "Term Sheet Ref.", "Draft Ref.", "Status"),
    ("1x non-participating liquidation preference", "\u00a7 2.2", "\u00a7 7.4 / charter", "Conforms"),
    ("Broad-based weighted average anti-dilution", "\u00a7 2.4", "charter", "Conforms"),
    ("8% non-cumulative dividends", "\u00a7 2.1", "\u00a7 7.4", "Deviation (stricter)"),
    ("7-member board (2 Founder, 3 Investor, 2 Indep.)", "\u00a7 3.1", "\u00a7 2.1", "Deviation (Founder seats)"),
    ("Board matters incl. 1 Investor Director", "\u00a7 3.2", "\u00a7 2.5", "Deviation (narrower)"),
    ("Series C protective: \u201cany shares\u201d", "\u00a7 4.1", "\u00a7 3.2", "Deviation (50% threshold)"),
    ("All-Preferred protective (4 items)", "\u00a7 4.2", "\u00a7 3.1", "Gap (all 4 missing)"),
    ("ROFR: company then preferred", "\u00a7 6.1", "\u00a7 4.2", "Gap (no periods)"),
    ("Co-sale on Founder transfers >50,000", "\u00a7 6.2", "\u00a7 4.3", "Deviation (formula)"),
    ("Lock-up 180d / Founder 365d", "\u00a7 6.3", "\u00a7 4.4", "Conforms (durations)"),
    ("Lock-up waiver: 1 Investor Director", "\u00a7 6.3", "\u00a7 4.4", "Deviation (2 directors)"),
    ("Drag-along floor $150,000,000", "\u00a7 6.4", "\u00a7 4.5", "Deviation (\u201cexceeds\u201d)"),
    ("Permitted transfers (3 categories)", "\u00a7 6.5", "\u00a7 4.6", "Gap (category c)"),
    ("Major Investor: 500k / 250k Series C", "\u00a7 7.1", "\u00a7 1.1", "Conforms"),
    ("Info rights: 120d / 45d / 30d", "\u00a7 7.2", "\u00a7 6.1", "Conforms"),
    ("Non-compete / non-solicit: 24 months", "\u00a7 8", "\u00a7 7.1\u20137.2", "Conforms (but CA risk)"),
    ("Demand registration: 2, after 5 years", "\u00a7 9.1", "\u00a7 5.2", "Conforms"),
    ("S-3: unlimited, $3,000,000 min.", "\u00a7 9.3", "\u00a7 5.4", "Conforms"),
    ("ESOP expansion: +1,500,000", "\u00a7 5.1(d)", "\u00a7 7.3", "Conforms"),
]
tbl = doc.add_table(rows=len(rows), cols=4)
tbl.style = "Table Grid"
widths = [Inches(2.5), Inches(0.9), Inches(1.1), Inches(2.0)]
for i, row in enumerate(rows):
    for j, val in enumerate(row):
        cell = tbl.cell(i, j)
        cell.width = widths[j]
        p = cell.paragraphs[0]
        r = p.add_run(val)
        r.font.size = Pt(8.5)
        if i == 0:
            r.bold = True
            r.font.color.rgb = RGBColor.from_string("FFFFFF")
            set_cell_bg(cell, "1F3864")
        p.paragraph_format.space_after = Pt(1)

add_para("", space_after=4)

# ===========================================================
# IV. TRANSMITTAL ACCURACY
# ===========================================================
h1("IV.  Accuracy of the Transmittal Email")

add_para("The Transmittal contains several characterizations of the Draft that are not accurate. We "
         "flag them because they may affect the negotiation posture and the record:", space_after=6)

add_bullet("\u201cThe information rights provisions \u2026 were carried forward from the existing agreement "
           "with minor modifications \u2026 and delivery timelines remain as in the existing agreement.\u201d "
           "In fact, the timelines were relaxed from 90/30 days to 120/45 days (see Issue 9).",
           bold_lead="Information rights \u2014 ")
add_bullet("\u201cThe non-competition and non-solicitation provisions \u2026 were included at the Founders\u2019 "
           "request and reflect terms both Founders were comfortable with.\u201d The duration was doubled "
           "from 12 to 24 months relative to the Prior Agreement, and the Founders\u2019 carve-outs were "
           "narrowed (see Issue 6).",
           bold_lead="Non-compete \u2014 ")
add_bullet("\u201cThe co-sale and right of first refusal provisions \u2026 are largely consistent with the "
           "existing agreement.\u201d The ROFR exercise periods, over-allotment procedure, and completion "
           "deadline are all missing (see Issue 4), and the co-sale formula differs (see Issue 24).",
           bold_lead="Transfer restrictions \u2014 ")
add_bullet("\u201cThe recitals currently reflect ownership percentages from the term sheet.\u201d The term "
           "sheet\u2019s 22.4% figure is itself incorrect; the correct figure is 17.35% (see Issue 1).",
           bold_lead="Ownership percentages \u2014 ")
add_bullet("\u201cThe registration rights schedule (Exhibit B) is in substantially final form.\u201d The "
           "Draft contains no Exhibit B registration schedule; its only exhibit is the Joinder (Exhibit "
           "A). Registration rights are folded into Article 5.",
           bold_lead="Registration rights exhibit \u2014 ")

add_para("We recommend that the Company be asked to correct these characterizations in the next "
         "circulation, so that the negotiation record is accurate.", space_after=6)

# ===========================================================
# V. RECOMMENDED NEXT STEPS
# ===========================================================
h1("V.  Recommended Next Steps")

add_bullet("Circulate a first-round comment letter addressing the six Critical issues (Issues 1\u20136) and "
           "the seven High issues (Issues 7\u201313) before the May 5, 2025 comment deadline.", bold_lead="1. ")
add_bullet("Request the Company\u2019s Amended and Restated Certificate of Incorporation and the Series C "
           "Purchase Agreement, so that the defined terms (Deemed Liquidation Event, liquidation "
           "waterfall, anti-dilution) can be conformed across documents.", bold_lead="2. ")
add_bullet("Request a corrected capitalization table from Meridian confirming (i) the 17.35% ownership "
           "figure, (ii) the treatment of the ESOP expansion as pre-money, and (iii) the Schedule A "
           "Key Holder names and share amounts.", bold_lead="3. ")
add_bullet("Confirm with Ridgeline and Summit Ridge whether they intend to surrender their separate "
           "class protective provisions (Issue 8).", bold_lead="4. ")
add_bullet("Obtain the Founders\u2019 work locations and confirm the California non-compete analysis "
           "(Issue 6).", bold_lead="5. ")
add_bullet("Resolve the seventh-director selection mechanism and the quorum/deadlock provisions "
           "(Issue 13) in the first round rather than deferring them to a side letter.", bold_lead="6. ")

add_para("", space_after=6)
add_para("This memorandum is prepared for the internal use of Stonebridge & Hartwell LLP and its "
         "client, Whitfield Capital Partners III, LP, and is protected by the attorney-client privilege "
         "and the work-product doctrine. It should not be disclosed to any third party without the "
         "prior written consent of the author.", size=9, italic=True, space_after=0)

doc.save("output/stockholder-agreement-issues-memo.docx")
print("Saved.")
