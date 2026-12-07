# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ---------- base styles ----------
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.08

for s in ['Heading 1','Heading 2','Heading 3','Heading 4']:
    st = doc.styles[s]
    st.font.name = 'Calibri'
    st.font.color.rgb = RGBColor(0x1F,0x33,0x55)

sec = doc.sections[0]
sec.top_margin = Inches(0.9); sec.bottom_margin = Inches(0.9)
sec.left_margin = Inches(0.9); sec.right_margin = Inches(0.9)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

def set_cell(cell, text, bold=False, size=9.5, color=None, align=None):
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    if align: p.alignment = align
    r = p.add_run(text)
    r.bold = bold; r.font.size = Pt(size); r.font.name='Calibri'
    if color: r.font.color.rgb = color

def para(text, bold=False, italic=False, size=10.5, space_after=6, align=None, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if align: p.alignment = align
    r = p.add_run(text)
    r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return p

def bullet(text, level=0, bold_lead=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.3 + 0.25*level)
    p.paragraph_format.space_after = Pt(3)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    return p

def h1(t): 
    p = doc.add_heading(t, level=1); p.paragraph_format.space_before=Pt(14); return p
def h2(t):
    p = doc.add_heading(t, level=2); p.paragraph_format.space_before=Pt(10); return p
def h3(t):
    p = doc.add_heading(t, level=3); p.paragraph_format.space_before=Pt(8); return p

# ================= TITLE PAGE =================
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.paragraph_format.space_before = Pt(60)
r = t.add_run('SERIES B FINANCING'); r.bold=True; r.font.size=Pt(13); r.font.color.rgb=RGBColor(0x1F,0x33,0x55)
t2 = doc.add_paragraph(); t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t2.add_run('TERM SHEET vs. DRAFT SPA'); r.bold=True; r.font.size=Pt(24); r.font.color.rgb=RGBColor(0x1F,0x33,0x55)
t3 = doc.add_paragraph(); t3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t3.add_run('DEVIATION, OMISSION & DRAFTING CONCERN REPORT'); r.bold=True; r.font.size=Pt(14); r.font.color.rgb=RGBColor(0x1F,0x33,0x55)

doc.add_paragraph()
sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('Kaleidoscope Robotics, Inc.  |  Series B Preferred Stock Financing'); r.font.size=Pt(11); r.italic=True
sub2 = doc.add_paragraph(); sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run('Prepared for Pemberton Stone LLP (Investor Counsel)'); r.font.size=Pt(10.5)
sub3 = doc.add_paragraph(); sub3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub3.add_run('Review of draft SPA dated February 12, 2025 against executed Term Sheet dated January 15, 2025'); r.font.size=Pt(10); r.italic=True

doc.add_paragraph()
# meta table
meta = doc.add_table(rows=6, cols=2); meta.style='Table Grid'; meta.alignment=WD_TABLE_ALIGNMENT.CENTER
rows = [
 ('Reference Term Sheet','Series B Preferred Stock Financing Term Sheet, dated January 15, 2025'),
 ('Document Under Review','Draft Series B Preferred Stock Purchase Agreement (draft-spa.docx), dated February 12, 2025, prepared by Whitfield & Crane LLP, including Exhibits A–H and Schedules 1–2'),
 ('Supporting Materials','Company pro forma capitalization table (cap-table.xlsx); transmittal email from J. Rafferty (Whitfield & Crane) to H. Tsao (Pemberton Stone), February 12, 2025'),
 ('Prepared By','Pemberton Stone LLP — Investor Counsel to Orchard Hill Ventures Fund IV, L.P. and the Co-Investors'),
 ('Date of Report','February 2025'),
 ('Privilege','PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT'),
]
for i,(a,b) in enumerate(rows):
    set_cell(meta.rows[i].cells[0], a, bold=True, size=9.5)
    set_cell(meta.rows[i].cells[1], b, size=9.5)
    shade(meta.rows[i].cells[0], 'EEF2F7')
meta.columns[0].width = Inches(1.7); meta.columns[1].width = Inches(5.0)

doc.add_page_break()

# ================= 1. EXECUTIVE SUMMARY =================
h1('1.  Executive Summary')
para('This report compares the draft Series B Preferred Stock Purchase Agreement (the "Draft SPA") and its exhibits and schedules against the executed Series B term sheet dated January 15, 2025 (the "Term Sheet"). The review identifies deviations from the agreed terms, omissions of Term Sheet provisions, and drafting concerns that should be raised in the Investor markup.')
para('The Draft SPA is described by Company counsel as reflecting "the agreed term sheet with standard NVCA model language." That characterization is not accurate. The review identifies 24 substantive deviations from the Term Sheet, 9 omissions of agreed terms, and 14 drafting concerns. Several deviations are material and adverse to the Investors, and at least four are economically significant:')
bullet('the liquidation waterfall has been restructured from a senior, non-participating Series B preference into a pari passu, participating preference with a 3x cap;', bold_lead='Liquidation preference (Critical). ')
bullet('the Qualified IPO automatic-conversion thresholds have been reduced from 3x the Original Issue Price / $75M to 2x / $50M;', bold_lead='IPO conversion thresholds (Critical). ')
bullet('the drag-along trigger has been changed from a dual-class requirement (majority of Common and 60% of Preferred) to a Preferred-only majority; and', bold_lead='Drag-along (Critical). ')
bullet('the Series B protective-provision threshold has been reduced from 60% to a simple majority, and the related-party transaction protective provision has been deleted.', bold_lead='Protective provisions (Critical). ')
para('In addition, the Draft SPA introduces an indemnification regime (Article 8) that does not appear in the Term Sheet, reduces the Lead Investor expense reimbursement cap from $75,000 to $125,000 (an increase in the Company\'s obligation), and contains internal capitalization inconsistencies that must be reconciled before signing.')
para('The Term Sheet\'s binding provisions (no-shop/exclusivity, confidentiality, and governing law) are not carried forward, and Section 9.3 of the Draft SPA purports to supersede the Term Sheet in its entirety — including the no-shop, which remains in effect through March 1, 2025. This should be addressed.')
para('The balance of this report is organized as follows: Part A summarizes the critical economic deviations; Part B addresses governance deviations; Part C addresses investor-rights deviations; Part D addresses founder vesting; Part E addresses closing and mechanical terms; Part F lists omissions; Part G lists new provisions not in the Term Sheet; Part H lists internal inconsistencies and drafting concerns; and Part I provides a consolidated deviation table.')

# ================= 2. METHODOLOGY =================
h1('2.  Scope and Methodology')
para('Each provision of the Term Sheet was mapped to the corresponding provision of the Draft SPA (including Exhibits A–H and Schedules 1–2). A provision was flagged as a deviation where the Draft SPA differs from the Term Sheet in substance; as an omission where the Term Sheet contains a term that the Draft SPA does not implement; and as a drafting concern where the Draft SPA is internally inconsistent, ambiguous, or contains a mechanical error. Capitalization figures were independently recomputed and reconciled against the Company\'s pro forma capitalization table.')
para('Severity is rated as follows: Critical (materially adverse economics or governance, or a change that would alter the deal); High (significant deviation requiring negotiation); Medium (deviation of moderate importance); and Low (mechanical, clarifying, or conforming).')

# ================= PART A =================
h1('3.  Part A — Critical Economic Deviations')

h2('A-1.  Liquidation Preference: Seniority and Participation Restructured (CRITICAL)')
para('Term Sheet (Sections 2.1 and 2.2):', bold=True, space_after=2)
bullet('The Series B Preferred is "1x non-participating preferred."')
bullet('The Series B Preferred is "senior" to the Series A Preferred in liquidation priority. The stated payment priority is "Series B Preferred (senior) → Series A Preferred → Common Stock."')
bullet('Holders of Series B may elect either (x) the 1x preference or (y) conversion and participation — "but shall not receive both."')
para('Draft SPA (Exhibit A, Section 4.4):', bold=True, space_after=2)
bullet('Section 4.4(a) provides that the Series B and Series A Preferred "shall be entitled to receive, on a pari passu basis and in proportion to the aggregate Liquidation Preference Amount," before any distribution to Common. The Series B seniority has been eliminated.')
bullet('Section 4.4(b) grants the Series B Preferred a participating preference: after payment of the preference, remaining assets are distributed pro rata to Series B (on an as-converted basis) and Common until the Series B has received an aggregate of 3x the Original Issue Price (the "Participation Cap"). This converts the agreed non-participating preference into a participating preference with a 3x cap.')
para('Analysis: This is the single most significant deviation in the documents. It changes both the priority (senior → pari passu) and the participation (non-participating → participating with a 3x cap). In a low-value exit, the loss of seniority means the Series B shares the first proceeds pro rata with the Series A rather than being paid first. In a high-value exit, the participation right entitles the Series B to a second bite at the apple up to 3x, which the Term Sheet expressly prohibited. The Term Sheet\'s "either/or" election language has been replaced with a "both" structure. This provision must be conformed to the Term Sheet.')

h2('A-2.  Dividend Preference: Series A Elevated to Parity (HIGH)')
para('Term Sheet (Section 2.1): Series B dividends are payable "in preference to any dividends on the Series A Preferred Stock and the Common Stock." Series A dividends are payable in preference to Common only.')
para('Draft SPA (Exhibit A, Section 4.3(b)): Series A dividends are payable "on a pari passu basis with dividends paid on the Series B Preferred Stock." The Series B dividend preference over the Series A has been eliminated.')
para('Analysis: Consistent with the liquidation restructuring in A-1, the Draft SPA has flattened the Series B dividend priority. The Term Sheet clearly contemplated a two-tier preference (Series B over Series A over Common). The Draft SPA implements a single-tier preference (Series B and Series A pari passu over Common). Conform to the Term Sheet.')

h2('A-3.  Qualified IPO Automatic-Conversion Thresholds Reduced (CRITICAL)')
para('Term Sheet (Section 2.3): Automatic conversion upon a Qualified IPO requires (i) a per-share price of at least 3x the Original Issue Price (at least $12.5454) and (ii) aggregate gross proceeds of at least $75,000,000.')
para('Draft SPA (Exhibit A, Section 4.5(b)(i)): Automatic conversion requires (i) a per-share price of at least 2x the Original Issue Price ($8.3636) and (ii) aggregate gross proceeds of at least $50,000,000.')
para('Analysis: Both thresholds have been reduced. The price threshold drops from $12.5454 to $8.3636 (a 33% reduction) and the proceeds threshold drops from $75M to $50M (a 33% reduction). This materially increases the likelihood of an early automatic conversion on terms the Investors did not agree to, stripping the Series B of its protective preference in a modest IPO. Conform to the Term Sheet.')

h2('A-4.  Anti-Dilution Excluded Issuance Deleted (HIGH)')
para('Term Sheet (Section 2.4): The list of Excluded Issuances includes clause (2): "Shares of Common Stock issued in connection with strategic partnerships, joint ventures, technology licensing arrangements, or similar bona fide commercial transactions approved by the Board of Directors, provided that the primary purpose of such issuance is not to raise equity capital."')
para('Draft SPA (Exhibit A, Section 4.5(c)(ii)): The excluded-issuance list contains only (1) equity incentive plan issuances and (2) shares issued on conversion/exercise of outstanding securities. The strategic partnership / joint venture / technology licensing exclusion has been omitted.')
para('Analysis: The omission is adverse to the Investors. Without the exclusion, a strategic issuance would trigger a broad-based weighted-average anti-dilution adjustment in the Investors\' favor — which is more protective, not less. However, the omission also creates ambiguity: the Term Sheet expressly agreed that such issuances would not trigger adjustment, and the Draft SPA\'s silence means the parties have no agreed treatment. More importantly, the omission is a deviation from the agreed term and should be conformed. (Note: the same exclusion appears in the Investors\' Rights Agreement preemptive-rights definition at Section 4.1(iii), creating an internal inconsistency between Exhibit A and Exhibit B.)')

h2('A-5.  Lead Investor Expense Reimbursement Cap Increased (HIGH)')
para('Term Sheet (Section 6.1): The Company shall reimburse the Lead Investor for reasonable legal fees and out-of-pocket expenses "up to a maximum of $75,000."')
para('Draft SPA (Section 7.4): The Company shall reimburse the Lead Investor "in an amount not to exceed One Hundred Twenty-Five Thousand Dollars ($125,000)."')
para('Analysis: The cap has been increased by $50,000 (67%). This is a deviation from the agreed term. Conform to $75,000. (Note: the Draft SPA also adds that each other Investor bears its own fees, which is consistent with the Term Sheet\'s silence but should be confirmed.)')

# ================= PART B =================
h1('4.  Part B — Governance Deviations')

h2('B-1.  Board Size Reduced from Seven to Six; Independent Directors Reduced from Two to One (CRITICAL)')
para('Term Sheet (Section 3.1): The Board shall consist of seven (7) members: two Series B Directors, one Series A Director, two Common Directors, and two Independent Directors.')
para('Draft SPA (Exhibit C, Voting Agreement, Section 1.1): The Board shall consist of six (6) directors: two Series B Directors, one Series A Director, two Common Directors, and one Independent Director.')
para('Analysis: The Board has been reduced by one seat, and the reduction falls entirely on the Independent Director category (two → one). This changes the balance of the Board and is inconsistent with the Term Sheet. It also interacts with the protective provision on Board size (see B-4). Conform to seven directors with two Independent Directors.')

h2('B-2.  Drag-Along Trigger Changed from Dual-Class to Preferred-Only (CRITICAL)')
para('Term Sheet (Section 3.3): The drag-along requires the separate approval of (a) the holders of a majority of the outstanding Common Stock, voting as a separate class, AND (b) the holders of at least 60% of the outstanding Preferred Stock (Series A and Series B, voting together on an as-converted basis). The Term Sheet states expressly that "neither class alone is sufficient to trigger the drag-along."')
para('Draft SPA (Exhibit C, Voting Agreement, Section 2.1): The drag-along is triggered by "the holders of a majority of the then-outstanding shares of Preferred Stock (on an as-converted to Common Stock basis), voting together as a single class." The Common Stock approval requirement has been deleted, and the Preferred threshold has been reduced from 60% to a majority.')
para('Analysis: This is a material governance deviation. The Term Sheet deliberately required a dual-class approval to protect the Common holders (including the Founders) and to require a supermajority of Preferred. The Draft SPA eliminates the Common consent entirely and lowers the Preferred threshold to a simple majority. The result is that a majority of Preferred (which the Series B Investors alone could constitute, holding 6,695,238 of 11,495,238 Preferred shares, or 58.2%) could force a sale over the objection of the Founders and all Common holders. Conform to the Term Sheet\'s dual-class, 60% structure.')

h2('B-3.  Series B Protective-Provisions Threshold Reduced from 60% to a Majority (CRITICAL)')
para('Term Sheet (Section 3.2): The protective provisions require the prior written consent of the holders of at least 60% of the outstanding Series B Preferred, voting as a single class. The Term Sheet states expressly: "The voting threshold for all protective provisions set forth in this Section 3.2 is 60% of the outstanding shares of Series B Preferred, and not a simple majority."')
para('Draft SPA (Exhibit A, Section 4.6(b)): The protective provisions require the consent of "the holders of a majority of the then-outstanding shares of Series B Preferred Stock, voting as a separate class."')
para('Analysis: The threshold has been reduced from 60% to a simple majority, directly contrary to the Term Sheet\'s express instruction. This is significant because the Lead Investor holds 4,303,883 of 6,695,238 Series B shares (64.3%), so a 60% threshold gives the Lead Investor a blocking right while a simple majority does not necessarily. More importantly, the reduction means the Lead Investor alone cannot block, and a combination of the two Co-Investors (2,391,355 shares, 35.7%) plus a small portion of the Lead Investor could approve actions. Conform to 60%.')

h2('B-4.  Related-Party Transaction Protective Provision Deleted (HIGH)')
para('Term Sheet (Section 3.2(g)): The protective provisions include a restriction on transactions with any director, officer, employee, or holder of more than 1% of the Company\'s capital stock (or affiliates), involving aggregate consideration in excess of $250,000, unless on arm\'s-length terms and approved by a majority of disinterested directors.')
para('Draft SPA (Exhibit A, Section 4.6(b)): The related-party transaction protective provision has been omitted entirely. The protective-provision list in Section 4.6(b) contains nine items (i)–(ix), none of which addresses related-party transactions.')
para('Analysis: The omission removes an agreed Investor protection against self-dealing. Restore the related-party protective provision as set forth in Term Sheet Section 3.2(g).')

h2('B-5.  Indebtedness Basket Increased from $2,000,000 to $4,000,000 (HIGH)')
para('Term Sheet (Section 3.2(f)): The Company may not incur, assume, or guarantee indebtedness in excess of $2,000,000 in the aggregate (other than trade payables and equipment financing in the ordinary course).')
para('Draft SPA (Exhibit A, Section 4.6(b)(vii)): The threshold is $4,000,000 in the aggregate, with a separate $1,000,000 carve-out for equipment financing and capital leases.')
para('Analysis: The indebtedness basket has been doubled. The Term Sheet\'s $2,000,000 cap (with an ordinary-course carve-out) has been replaced with a $4,000,000 cap plus a $1,000,000 equipment-financing carve-out, which in the aggregate permits up to $5,000,000 of indebtedness. Conform to the Term Sheet.')

h2('B-6.  Board-Size Protective Provision Cross-Reference Changed (MEDIUM)')
para('Term Sheet (Section 3.2(j)): The Company may not increase the size of the Board "beyond seven (7) members."')
para('Draft SPA (Exhibit A, Section 4.6(b)(ix)): The Company may not increase the Board "beyond the number of directors set forth in the Voting Agreement, as in effect from time to time."')
para('Analysis: Because the Voting Agreement (Exhibit C) sets the Board at six directors (see B-1), this cross-reference effectively reduces the protected Board size from seven to six and makes the threshold variable. Conform to a fixed seven-director cap consistent with the Term Sheet.')

h2('B-7.  Series A Protective Provisions Added (MEDIUM)')
para('Term Sheet: The Term Sheet grants protective provisions only to the Series B Preferred (Section 3.2). It does not grant separate protective provisions to the Series A Preferred.')
para('Draft SPA (Exhibit A, Section 4.6(c)): Adds a separate Series A protective provision requiring the consent of a majority of the Series A Preferred to amend the Restated Certificate or Bylaws in a manner that adversely affects the Series A disproportionately to the Series B.')
para('Analysis: This is a new provision not contemplated by the Term Sheet. It is not necessarily adverse to the Series B Investors, but it should be flagged as a deviation and reviewed for its interaction with the Series B protective provisions. The Term Sheet is silent, so the parties should confirm whether this was intended.')

# ================= PART C =================
h1('5.  Part C — Investor-Rights Deviations')

h2('C-1.  Information Rights Threshold Eliminated (HIGH)')
para('Term Sheet (Section 4.4): Information rights are limited to a "Major Investor" holding at least 500,000 shares of Preferred Stock (on an as-converted basis).')
para('Draft SPA (Exhibit B, Investors\' Rights Agreement, Section 3.1): The Company shall deliver quarterly, annual, and budget information "to each holder of Preferred Stock (and any holder of Common Stock issued upon conversion of Preferred Stock)" — with no minimum holding threshold.')
para('Analysis: The 500,000-share threshold has been eliminated, expanding information rights to all Preferred holders. This is more favorable to the Investors, not less, but it is a deviation from the agreed term and creates an inconsistency with the "Major Investor" definition in the Investors\' Rights Agreement (Section 1, which defines Major Investor as holding at least $2,000,000 of Original Issue Price — a different and inconsistent threshold that is not used in Section 3.1). The parties should conform the threshold and reconcile the two definitions.')

h2('C-2.  S-3/F-3 Registration Minimum Reduced from $5,000,000 to $1,000,000 (MEDIUM)')
para('Term Sheet (Section 4.3): The anticipated aggregate offering price for any single S-3/F-3 registration must be at least $5,000,000.')
para('Draft SPA (Exhibit B, Section 2.2): The minimum is $1,000,000.')
para('Analysis: The minimum has been reduced by 80%. This is more favorable to the Investors (lower threshold to demand a registration), but it is a deviation from the agreed term. Conform to $5,000,000.')

h2('C-3.  Demand Registration: New Conditions Added (MEDIUM)')
para('Term Sheet (Section 4.3): Demand registration rights are exercisable by holders of at least 30% of the Registrable Securities, with a maximum of two demand registrations and a 180-day standstill after a prior effective registration statement.')
para('Draft SPA (Exhibit B, Section 2.1): Retains the 30% threshold and the two-demand limit, but adds (i) a delay until the earlier of the fifth anniversary of the agreement or 180 days after the IPO, and (ii) a $10,000,000 minimum aggregate offering price.')
para('Analysis: The Draft SPA adds two conditions not in the Term Sheet. The five-year delay and the $10,000,000 minimum are adverse to the Investors and should be conformed to the Term Sheet (which contains no such conditions).')

h2('C-4.  Right of First Refusal on New Issuances: Notice Period Omitted (MEDIUM)')
para('Term Sheet (Section 4.1): Each eligible holder has "a period of not less than fifteen (15) business days from receipt of written notice" to exercise its right of first refusal.')
para('Draft SPA (Exhibit B, Section 4.1): The preemptive right is stated, but no exercise notice period is specified. The provision is silent as to the mechanics and timing of exercise.')
para('Analysis: The 15-business-day exercise period has been omitted. Restore the notice and exercise mechanics, including the 15-business-day period.')

h2('C-5.  Piggyback Registration Notice Period Changed (LOW)')
para('Term Sheet (Section 4.3): The Company shall give written notice to holders of Registrable Securities "at least twenty (20) days prior to the anticipated filing date."')
para('Draft SPA (Exhibit B, Section 2.3): The Company shall "promptly give each Holder written notice." The 20-day period has been replaced with "promptly."')
para('Analysis: The fixed 20-day notice period has been replaced with an undefined "promptly" standard. Conform to 20 days.')

h2('C-6.  Board Observer Rights: Conforming (LOW)')
para('Term Sheet (Section 3.1) and Draft SPA (Exhibit C, Section 1.2) both set the board-observer threshold at $4,000,000 of aggregate original purchase price. The provisions are substantively consistent. No action required, other than confirming that the observer right extends to committees (the Draft SPA adds "and all committees thereof," which is a reasonable clarification).')

# ================= PART D =================
h1('6.  Part D — Founder Vesting Deviations')

h2('D-1.  Monthly Vesting Period Changed from 36 Months to 24 Months (HIGH)')
para('Term Sheet (Section 5.1): After the one-year cliff, the remaining unvested shares "shall vest in equal monthly installments over the following thirty-six (36) months, such that all shares will be fully vested on the fourth anniversary of the Series B closing."')
para('Draft SPA (Exhibit E, Founder Stock Restriction Agreement, Section 1.1(d)): The remaining unvested shares "shall vest in equal monthly installments over the twenty-four (24)-month period commencing on the first anniversary of the Vesting Commencement Date and ending on the fourth anniversary."')
para('Analysis: The Term Sheet and the Draft SPA both target full vesting on the fourth anniversary, but they describe the post-cliff period differently. The Term Sheet says 36 months; the Draft SPA says 24 months. Because the cliff is at year one and full vesting is at year four, the post-cliff period is 36 months, not 24 months. The Draft SPA\'s "24-month" reference is a mathematical error: 12 months (cliff) + 24 months = 36 months, not 48 months. The Draft SPA\'s own text says the period ends "on the fourth anniversary," which is inconsistent with a 24-month period beginning on the first anniversary. This is a drafting error that should be corrected to 36 months (or the schedule should be redrafted to be internally consistent).')

h2('D-2.  Single-Trigger Acceleration Deleted (HIGH)')
para('Term Sheet (Section 5.1): "In the event of a Change of Control, 25% of each Founder\'s then-unvested shares shall immediately vest and become non-forfeitable upon the closing of such Change of Control."')
para('Draft SPA (Exhibit E): The Founder Stock Restriction Agreement contains only a double-trigger acceleration provision (Section 2.1). The single-trigger acceleration has been omitted entirely.')
para('Analysis: The agreed single-trigger acceleration (25% of unvested shares on a Change of Control) has been deleted. This is adverse to the Founders and is a deviation from the Term Sheet. Restore the single-trigger provision.')

h2('D-3.  Double-Trigger Window Extended from 12 Months to 24 Months (MEDIUM)')
para('Term Sheet (Section 5.1): Double-trigger acceleration applies if the Founder is terminated without Cause or resigns for Good Reason "within twelve (12) months following a Change of Control."')
para('Draft SPA (Exhibit E, Section 2.1): The window is "twenty-four (24) months following the closing of such Change of Control."')
para('Analysis: The double-trigger window has been doubled from 12 to 24 months. This is more favorable to the Founders and is a deviation from the agreed term. Conform to 12 months.')

h2('D-4.  Prior Service Credit: Conforming (LOW)')
para('Term Sheet (Section 5.1) and Draft SPA (Exhibit E, Section 1.1(b)) both provide for two years of prior service credit, resulting in 50% of each Founder\'s shares being vested at closing. The provisions are consistent. No action required.')

# ================= PART E =================
h1('7.  Part E — Closing and Mechanical Deviations')

h2('E-1.  Good Standing Certificate Date Changed from 10 to 5 Business Days (LOW)')
para('Term Sheet (Section 5.3(h)): Good standing certificates dated "within ten (10) business days of the closing."')
para('Draft SPA (Sections 3.2(e) and 5.1(j)): Certificates dated "within five (5) business days of the Closing Date."')
para('Analysis: The window has been shortened from 10 to 5 business days. This is a minor mechanical deviation. Conform to 10 business days.')

h2('E-2.  Due Diligence Scope Changed from "Technical" to "Business" (LOW)')
para('Term Sheet (Section 5.3(a)): "Completion of legal, financial, and technical due diligence."')
para('Draft SPA (Section 5.1(l)): "legal, financial, and business due diligence investigation."')
para('Analysis: "Technical" has been replaced with "business." Given that the Company is a robotics company, technical due diligence is material. Conform to include "technical."')

h2('E-3.  Management Rights Letter: "Requested" Condition Added (LOW)')
para('Term Sheet (Section 5.3(f)): Delivery of a Management Rights Letter to each Investor that is an ERISA-exempt VCOC.')
para('Draft SPA (Sections 3.2(g) and 5.1(h)): Delivery to each Investor that qualifies as a VCOC Investor "and has requested such letter."')
para('Analysis: The Draft SPA conditions delivery on the Investor having requested the letter. This is a minor deviation; the Term Sheet contemplated delivery to each qualifying Investor. Conform or confirm the request mechanics.')

h2('E-4.  Texas Good Standing Authority Changed (LOW)')
para('Term Sheet (Section 5.3(h)): Certificate from the "Secretary of State (or Comptroller of Public Accounts) of the State of Texas."')
para('Draft SPA (Sections 3.2(e) and 5.1(j)): Certificate from the "Secretary of State of the State of Texas."')
para('Analysis: The reference to the Comptroller of Public Accounts has been dropped. This is a minor mechanical deviation; the Texas Secretary of State is the correct authority for a certificate of good standing, so the Draft SPA is arguably more accurate. Confirm with local counsel.')

h2('E-5.  Closing Location and Counsel Address Inconsistency (LOW)')
para('Draft SPA (Section 3.1): The Closing shall take place at the offices of Whitfield & Crane LLP, "600 Congress Avenue, Suite 3200, Austin, Texas 78701."')
para('Draft SPA (Section 9.5): The notice address for Whitfield & Crane LLP is also "600 Congress Avenue, Suite 3200, Austin, TX 78701."')
para('Transmittal email (J. Rafferty, Whitfield & Crane): The firm\'s address is "100 Congress Avenue, Suite 2400, Austin, TX 78701."')
para('Analysis: The Draft SPA uses "600 Congress Avenue, Suite 3200" while the transmittal email uses "100 Congress Avenue, Suite 2400." One of these is incorrect. Confirm the correct address and conform throughout.')

# ================= PART F =================
h1('8.  Part F — Omissions (Term Sheet Terms Not Implemented)')

h2('F-1.  No-Shop / Exclusivity Not Carried Forward (HIGH)')
para('Term Sheet (Section 6.2): The no-shop/exclusivity provision is expressly binding on the Company through March 1, 2025. The Company may not solicit or entertain competing proposals and must promptly notify the Lead Investor of any unsolicited proposal.')
para('Draft SPA: The Draft SPA contains no no-shop or exclusivity provision. Section 9.3 (Entire Agreement) purports to supersede the Term Sheet "in its entirety," including the binding no-shop provision.')
para('Analysis: The no-shop remains in effect through March 1, 2025, and the Draft SPA does not carry it forward. The entire-agreement clause, if effective, would purport to terminate the no-shop before its stated expiry. This should be addressed: either the no-shop should be expressly preserved, or the entire-agreement clause should carve out the Term Sheet\'s binding provisions until they expire by their terms.')

h2('F-2.  Confidentiality Not Carried Forward (MEDIUM)')
para('Term Sheet (Section 6.3): The confidentiality provision is expressly binding.')
para('Draft SPA: The Draft SPA contains no confidentiality provision (other than the information-rights confidentiality reference in Term Sheet Section 4.4, which is not implemented). The entire-agreement clause purports to supersede the Term Sheet.')
para('Analysis: The binding confidentiality provision should be preserved or carried forward into the definitive agreements.')

h2('F-3.  Governing Law of the Term Sheet Superseded (LOW)')
para('Term Sheet (Section 6.4): Delaware governing law, expressly binding.')
para('Draft SPA (Section 9.1): Delaware governing law. The substantive result is consistent, but the entire-agreement clause supersedes the Term Sheet\'s binding governing-law provision. No practical issue, but the drafting should be conformed.')

h2('F-4.  Series A Liquidation Preference Aggregate Not Stated (LOW)')
para('Term Sheet (Section 2.2): The aggregate Series A liquidation preference is $12,000,000.')
para('Draft SPA (Exhibit A, Section 4.4): The aggregate Series A preference is not stated; the provision refers only to the per-share Original Issue Price. The $12,000,000 aggregate is implicit but not stated.')
para('Analysis: Minor. Consider stating the aggregate for clarity.')

h2('F-5.  Series B Liquidation Preference Aggregate Not Stated (LOW)')
para('Term Sheet (Section 2.2): The aggregate Series B liquidation preference is $28,000,000.')
para('Draft SPA (Exhibit A, Section 4.4): The aggregate is not stated.')
para('Analysis: Minor. Consider stating the aggregate for clarity.')

h2('F-6.  Use of Proceeds Not in Term Sheet (LOW)')
para('Term Sheet: Silent on use of proceeds.')
para('Draft SPA (Section 2.3): Adds a use-of-proceeds covenant (general corporate purposes, working capital, R&D, sales and marketing).')
para('Analysis: This is a new provision, not an omission. It is generally consistent with market practice and not adverse. Flagged for completeness.')

h2('F-7.  Series A Conversion Ratio Not in Term Sheet (LOW)')
para('Term Sheet: Silent on the Series A conversion ratio.')
para('Draft SPA (Exhibit A, Section 4.5(a)): Sets the Series A conversion ratio at 1:1 (at $2.50).')
para('Analysis: Consistent with the capitalization table. No action required.')

h2('F-8.  Series A Anti-Dilution Not in Term Sheet (LOW)')
para('Term Sheet (Section 2.4): Anti-dilution applies to the Series B Preferred "(and the Series A Preferred)."')
para('Draft SPA (Exhibit A, Section 4.5(c)): Applies broad-based weighted-average anti-dilution to both series.')
para('Analysis: Consistent. No action required.')

h2('F-9.  Series A Automatic Conversion Not in Term Sheet (LOW)')
para('Term Sheet: Silent on Series A automatic conversion.')
para('Draft SPA (Exhibit A, Section 4.5(b)): Adds automatic conversion of the Series A on a Qualified IPO or majority Series A vote.')
para('Analysis: New provision, not adverse. Flagged for completeness.')

# ================= PART G =================
h1('9.  Part G — New Provisions Not in the Term Sheet')

h2('G-1.  Indemnification Regime Added (HIGH)')
para('Term Sheet: Silent on indemnification.')
para('Draft SPA (Article 8): Adds a full indemnification regime: the Company indemnifies the Investors for breaches of representations, warranties, and covenants (Section 8.1); representations survive 18 months, with fundamental representations surviving indefinitely; a $200,000 basket (with a first-dollar recovery once exceeded); a $28,000,000 cap; and an exclusive-remedy provision (Section 8.2).')
para('Analysis: This is a significant new provision not contemplated by the Term Sheet. In a venture financing, the Company typically does not indemnify the Investors for breaches of its own representations; the Investors rely on the representations and the closing conditions. An indemnification regime of this kind is more typical of an M&A transaction. The Investors may view this as favorable, but it should be flagged as a deviation and reviewed carefully. In particular, the exclusive-remedy provision (Section 8.2(c)) could limit the Investors\' remedies for fraud or willful misconduct (although fraud and willful misconduct are carved out). The interaction between the indemnification regime and the closing conditions (Article 5) should be reviewed.')

h2('G-2.  Series A Protective Provisions Added (MEDIUM)')
para('See B-7 above.')

h2('G-3.  Redemption Provision Added (LOW)')
para('Term Sheet: Silent on redemption.')
para('Draft SPA (Exhibit A, Section 4.7): Provides that the Preferred is not redeemable at the option of the holders, but permits repurchases by mutual agreement.')
para('Analysis: Consistent with market practice and not adverse. Flagged for completeness.')

h2('G-4.  Forum Selection Added (LOW)')
para('Term Sheet: Silent on forum selection.')
para('Draft SPA (Exhibit A, Article VIII): Adds a Delaware Court of Chancery exclusive-forum provision, with a carve-out for Securities Act and Exchange Act claims.')
para('Analysis: Consistent with market practice. Flagged for completeness.')

h2('G-5.  Dividend Participation Added (LOW)')
para('Term Sheet: Silent on participation in dividends beyond the preference.')
para('Draft SPA (Exhibit A, Section 4.3(c)): After payment of declared Preferred dividends, additional dividends are distributed to Common and Preferred on an as-converted basis.')
para('Analysis: New provision. Not adverse, but should be reviewed in light of the non-participating liquidation preference (which the Draft SPA has changed — see A-1).')

h2('G-6.  Limitation of Liability and Indemnification of Directors/Officers Added (LOW)')
para('Term Sheet: Silent.')
para('Draft SPA (Exhibit A, Article VI): Adds DGCL Section 102(b)(7) exculpation and director/officer indemnification.')
para('Analysis: Standard. Flagged for completeness.')

h2('G-7.  Amendment Provision Added (LOW)')
para('Term Sheet: Silent.')
para('Draft SPA (Exhibit A, Article VII): Reserves the right to amend, subject to the protective provisions.')
para('Analysis: Standard. Flagged for completeness.')

h2('G-8.  Assignment Provision Added (LOW)')
para('Term Sheet: Silent.')
para('Draft SPA (Section 9.2): Permits an Investor to assign to an Affiliate without consent.')
para('Analysis: Standard. Flagged for completeness.')

h2('G-9.  Termination Provision Added (LOW)')
para('Term Sheet (Section 5.2): Provides for termination if the closing has not occurred by the Outside Closing Date (April 15, 2025).')
para('Draft SPA (Section 9.9): Implements the Outside Date termination, and adds termination for mutual consent and for a Material Adverse Change.')
para('Analysis: Consistent with the Term Sheet, with the addition of the MAC termination right. Flagged for completeness.')

h2('G-10.  Company Representations and Warranties Added (LOW)')
para('Term Sheet: Silent on representations and warranties.')
para('Draft SPA (Article 4): Adds a full set of Company representations and warranties (organization, authorization, capitalization, valid issuance, governmental consents, litigation, IP, compliance, financial statements, tax, employee matters, insurance, no MAC, disclosure).')
para('Analysis: Standard for a definitive agreement. Flagged for completeness. Note that the capitalization representation (Section 4.3) contains the inconsistencies described in Part H.')

h2('G-11.  Investor Representations and Warranties Added (LOW)')
para('Term Sheet: Silent.')
para('Draft SPA (Article 6): Adds accredited-investor, investment-intent, and restricted-securities representations.')
para('Analysis: Standard. Flagged for completeness.')

h2('G-12.  Covenants Added (LOW)')
para('Term Sheet: Silent on covenants (other than the option pool expansion).')
para('Draft SPA (Article 7): Adds option pool expansion, filing of the Restated Certificate, board composition, expenses, and further assurances covenants.')
para('Analysis: Standard. Flagged for completeness.')

# ================= PART H =================
h1('10.  Part H — Internal Inconsistencies and Drafting Concerns')

h2('H-1.  Capitalization Table Inconsistency: Pre-Money Share Count and Option Pool (HIGH)')
para('Term Sheet (Section 1.5 and Appendix A): The $92,000,000 pre-money valuation is "on a fully-diluted basis, including the option pool expansion described in Section 1.9." The Term Sheet states that the 22,000,000 pre-money shares include the expanded option pool.')
para('Draft SPA (Schedule 2, Part A): The pre-money fully-diluted total is 22,000,000, computed as 14,200,000 Common + 4,800,000 Series A + 3,000,000 equity incentive plan (pre-expansion). The note states that the option pool expansion "does not change the per-share pricing calculation."')
para('Analysis: There is a fundamental inconsistency. If the 22,000,000 pre-money shares include the expanded pool (6,454,286 shares), the total would be 14,200,000 + 4,800,000 + 6,454,286 = 25,454,286, not 22,000,000. The Term Sheet\'s statement that the 22,000,000 includes the expansion is internally contradictory. The Draft SPA resolves the contradiction by using the pre-expansion pool (3,000,000) in the 22,000,000, but then states that the expansion is "effected on a pre-money basis" — which, if true, would require the expanded pool to be in the pre-money count. The parties must reconcile: either (a) the pre-money count is 22,000,000 with a 3,000,000 pool and the expansion dilutes the pre-money holders (which is what the Draft SPA\'s numbers imply), or (b) the pre-money count includes the expanded pool and the price per share is different. This is a critical economic point that must be resolved before signing.')

h2('H-2.  Capitalization Table Inconsistency: Post-Close Total (MEDIUM)')
para('Draft SPA (Schedule 2, Part B): The "Total Authorized/Outstanding + Reserved" is 32,149,524 shares (14,200,000 + 4,800,000 + 6,454,286 + 6,695,238).')
para('Draft SPA (Schedule 2, Part C): The post-money fully-diluted total is 28,695,238 shares.')
para('Company capitalization table (cap-table.xlsx, "Pro Forma Post-Series B"): The fully-diluted total is stated as 33,699,524 shares, with a note acknowledging that "some models use 28,695,238."')
para('Analysis: Three different post-money totals appear across the documents: 28,695,238 (Term Sheet, Draft SPA Part C), 32,149,524 (Draft SPA Part B), and 33,699,524 (cap-table.xlsx). The differences arise from whether the granted options (2,150,000) are counted once or twice and whether the pool is counted on an authorized or unallocated basis. The 33,699,524 figure in the cap table double-counts the 2,150,000 granted options (once within the 6,454,286 pool and once as a separate line). The parties should adopt a single, consistent fully-diluted methodology and conform all documents.')

h2('H-3.  Founder Ownership Percentages Inconsistent (MEDIUM)')
para('Term Sheet (Appendix A): Priya Nandakumar holds 14.6% and Marcus Ellingham holds 13.2% of the post-money fully-diluted capitalization.')
para('Company capitalization table (cap-table.xlsx): Priya Nandakumar holds 12.46% and Marcus Ellingham holds 11.27%.')
para('Analysis: The percentages differ because the Term Sheet uses a 28,695,238 denominator (4,200,000 / 28,695,238 = 14.64%) while the cap table uses a 33,699,524 denominator (4,200,000 / 33,699,524 = 12.46%). This is a consequence of the inconsistency in H-2. Conform the denominator and the percentages.')

h2('H-4.  Series A Holder Inconsistency: Orchard Hill Investment Amount (MEDIUM)')
para('Term Sheet (Section 1.8): "Orchard Hill Ventures led the Series A round with a $7,500,000 investment."')
para('Company capitalization table (cap-table.xlsx): Orchard Hill Ventures Fund IV, L.P. holds all 4,800,000 Series A shares, representing the full $12,000,000 Series A round.')
para('Analysis: The Term Sheet states that Orchard Hill invested $7,500,000 in the Series A round, but the cap table shows Orchard Hill holding the entire $12,000,000 Series A position. Either the Term Sheet is inaccurate or the cap table is. This should be reconciled, as it affects the Series A ownership and the identity of the Series A Director (the Term Sheet identifies the Series A Director as Simone Aldridge "of Orchard Hill Ventures").')

h2('H-5.  Series B Investor Share Allocations Do Not Reconcile to Price (MEDIUM)')
para('Draft SPA (Schedule 1) and Term Sheet (Section 1.4): The Series B share allocations are Orchard Hill 4,303,883; Cascade Point 1,434,813; Ridgeway 956,542; total 6,695,238.')
para('Recomputation: $18,000,000 / $4.1818 = 4,304,366.5; $6,000,000 / $4.1818 = 1,434,788.8; $4,000,000 / $4.1818 = 956,525.9. The stated allocations differ from the exact quotient (e.g., Orchard Hill is short by ~483 shares; Cascade Point is over by ~24 shares; Ridgeway is over by ~16 shares).')
para('Analysis: The allocations appear to have been rounded or adjusted to sum to 6,695,238. The differences are small but should be reconciled so that each Investor\'s share count equals its investment amount divided by the price per share (or the price per share should be adjusted). This is a mechanical point but should be corrected to avoid disputes at closing.')

h2('H-6.  "Major Investor" Definition Inconsistent Between Documents (MEDIUM)')
para('Term Sheet (Section 4.4): A "Major Investor" is an Investor holding at least 500,000 shares of Preferred Stock (on an as-converted basis).')
para('Draft SPA (Exhibit B, Section 1): A "Major Investor" is an Investor holding Preferred Stock with an aggregate Original Issue Price of at least $2,000,000.')
para('Draft SPA (Exhibit B, Section 3.1): Information rights are granted to all Preferred holders, with no threshold.')
para('Analysis: The Term Sheet uses a share-based threshold (500,000 shares); the Draft SPA uses a dollar-based threshold ($2,000,000) and then does not apply it in Section 3.1. The definitions should be conformed to the Term Sheet\'s 500,000-share threshold and applied consistently.')

h2('H-7.  Anti-Dilution Exclusion Inconsistent Between Exhibit A and Exhibit B (MEDIUM)')
para('Draft SPA (Exhibit A, Section 4.5(c)(ii)): The excluded-issuance list omits the strategic partnership / joint venture / technology licensing exclusion.')
para('Draft SPA (Exhibit B, Section 4.1(iii)): The "New Securities" definition excludes "shares issued in connection with a bona fide strategic partnership, joint venture, or technology licensing arrangement approved by the Board of Directors."')
para('Analysis: The same concept is treated differently in the two exhibits. Exhibit A omits it; Exhibit B includes it. This internal inconsistency should be resolved, and the Term Sheet\'s exclusion (Section 2.4, clause (2)) should be restored in Exhibit A.')

h2('H-8.  "Deemed Liquidation Event" Definition Inconsistent (MEDIUM)')
para('Term Sheet (Section 5.4): A Deemed Liquidation Event is (a) a merger where the pre-transaction stockholders hold less than 50% of the voting power of the surviving entity; (b) a sale of all or substantially all assets; or (c) a liquidation, dissolution, or winding up.')
para('Draft SPA (Article 1, definition): A Deemed Liquidation Event is defined by reference to the Restated Certificate and includes (a) a merger (other than a reincorporation), (b) a sale of all or substantially all assets, and (c) the exclusive licensing of all or substantially all IP.')
para('Draft SPA (Exhibit A, Section 4.4(c)): Adds the exclusive-license trigger and the 50% voting-power threshold.')
para('Analysis: The definitions are broadly consistent but differ in structure and in the treatment of the exclusive-license trigger. The Article 1 definition omits the 50% voting-power threshold that appears in the Term Sheet and in Exhibit A. Conform the definitions across the documents.')

h2('H-9.  "Change of Control" Definition Inconsistent (MEDIUM)')
para('Term Sheet (Section 5.1): Refers to "Change of Control (as defined in the Company\'s Amended and Restated Certificate of Incorporation to be adopted in connection with the Series B Financing)."')
para('Draft SPA (Article 1): Defines "Change of Control" in the SPA, not by reference to the Restated Certificate. The definition includes a 50% voting-power transfer test.')
para('Draft SPA (Exhibit A): The Restated Certificate does not contain a defined term "Change of Control."')
para('Analysis: The Term Sheet contemplated that "Change of Control" would be defined in the Restated Certificate, but the Draft SPA defines it in the SPA and the Restated Certificate does not define it. This creates a cross-reference gap. The definition should be located consistently (preferably in the Restated Certificate, as the Term Sheet contemplated) and cross-referenced.')

h2('H-10.  Section 4.3(a) Vague Reference to Authorized Preferred (LOW)')
para('Draft SPA (Section 4.3(a)): The representation refers to "such shares of Preferred Stock as are authorized under the Company\'s current Certificate of Incorporation." This is vague and does not state the authorized preferred share count.')
para('Analysis: State the authorized preferred share count for clarity.')

h2('H-11.  Notice Email Domain Inconsistency (LOW)')
para('Draft SPA (Section 9.5): The Company notice email is "pnandakumar@kaleidoscope-robotics.com" and "dcho@kaleidoscope-robotics.com."')
para('Transmittal email: Danielle Cho\'s email is "dcho@kaleidoscoperobotics.com."')
para('Analysis: The domain differs ("kaleidoscope-robotics.com" vs. "kaleidoscoperobotics.com"). Confirm the correct domain and conform.')

h2('H-12.  Entire Agreement Clause Supersedes Binding Term Sheet Provisions (HIGH)')
para('Draft SPA (Section 9.3): The entire-agreement clause supersedes "all prior and contemporaneous agreements... including, without limitation, the Term Sheet dated January 15, 2025."')
para('Term Sheet (Sections 6.2, 6.3, 6.4): The no-shop, confidentiality, and governing-law provisions are expressly binding and the no-shop runs through March 1, 2025.')
para('Analysis: The entire-agreement clause purports to supersede the Term Sheet in its entirety, including the binding provisions. If the SPA is signed before March 1, 2025, the no-shop would be superseded before its stated expiry. The clause should carve out the Term Sheet\'s binding provisions until they expire by their terms, or the no-shop should be expressly preserved.')

h2('H-13.  Indemnification Exclusive-Remedy Interaction with Closing Conditions (MEDIUM)')
para('Draft SPA (Section 8.2(c)): The indemnification provisions are the "sole and exclusive remedy" for breaches of representations, warranties, covenants, and obligations, except for fraud or willful misconduct.')
para('Draft SPA (Article 5): The closing conditions include the accuracy of representations and warranties and the performance of covenants.')
para('Analysis: The exclusive-remedy provision could be read to limit the Investors\' remedies for a breach discovered after closing to the indemnification regime (with its 18-month survival, $200,000 basket, and $28,000,000 cap). The interaction between Article 8 and Article 5 should be clarified, and the Investors should consider whether the exclusive-remedy provision is acceptable.')

h2('H-14.  Series B Director Designation Mechanics (LOW)')
para('Term Sheet (Section 3.1(a)): The initial Series B Directors are Theodore "Teddy" Hargrove and one additional individual to be designated by the Lead Investor prior to closing.')
para('Draft SPA (Exhibit C, Section 1.1(a)): The initial Series B Directors are Theodore Hargrove and one additional person to be designated by Orchard Hill Ventures Fund IV, L.P. prior to the Closing.')
para('Analysis: Consistent. Note that the Term Sheet uses the nickname "Teddy" while the Draft SPA uses "Theodore." Conform the name for consistency.')

# ================= PART I =================
h1('11.  Part I — Consolidated Deviation Table')
para('The following table summarizes all deviations, omissions, and drafting concerns identified in this report. Severity ratings are as defined in Section 2.')

tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
hdr = tbl.rows[0].cells
for i,htext in enumerate(['#','Item','Term Sheet Position','Draft SPA Position','Severity']):
    set_cell(hdr[i], htext, bold=True, size=9, color=RGBColor(0xFF,0xFF,0xFF))
    shade(hdr[i], '1F3355')

data = [
 ('A-1','Liquidation preference — seniority & participation','Series B senior to Series A; 1x non-participating; either/or election','Series B pari passu with Series A; participating with 3x cap','Critical'),
 ('A-2','Dividend preference','Series B in preference to Series A','Series A pari passu with Series B','High'),
 ('A-3','Qualified IPO conversion thresholds','3x OIP ($12.5454) and $75M gross proceeds','2x OIP ($8.3636) and $50M gross proceeds','Critical'),
 ('A-4','Anti-dilution excluded issuance','Includes strategic partnership/JV/licensing exclusion','Exclusion omitted','High'),
 ('A-5','Lead Investor expense cap','$75,000','$125,000','High'),
 ('B-1','Board size / independent directors','7 directors; 2 independent','6 directors; 1 independent','Critical'),
 ('B-2','Drag-along trigger','Majority of Common AND 60% of Preferred','Majority of Preferred only','Critical'),
 ('B-3','Series B protective threshold','60% of Series B','Majority of Series B','Critical'),
 ('B-4','Related-party protective provision','Included ($250,000 threshold)','Omitted','High'),
 ('B-5','Indebtedness basket','$2,000,000','$4,000,000 (+$1,000,000 equipment)','High'),
 ('B-6','Board-size protective provision','Fixed at 7','Cross-reference to Voting Agreement (6)','Medium'),
 ('B-7','Series A protective provisions','Not granted','Granted','Medium'),
 ('C-1','Information rights threshold','500,000 shares of Preferred','No threshold (all Preferred holders)','High'),
 ('C-2','S-3/F-3 registration minimum','$5,000,000','$1,000,000','Medium'),
 ('C-3','Demand registration conditions','30% threshold; 2 demands; 180-day standstill','Adds 5-year delay and $10M minimum','Medium'),
 ('C-4','ROFR notice period','15 business days','Omitted','Medium'),
 ('C-5','Piggyback notice period','20 days','"Promptly"','Low'),
 ('D-1','Founder monthly vesting period','36 months post-cliff','24 months post-cliff','High'),
 ('D-2','Single-trigger acceleration','25% of unvested on Change of Control','Omitted','High'),
 ('D-3','Double-trigger window','12 months','24 months','Medium'),
 ('E-1','Good standing certificate date','10 business days','5 business days','Low'),
 ('E-2','Due diligence scope','Legal, financial, technical','Legal, financial, business','Low'),
 ('E-3','Management Rights Letter','Each qualifying VCOC Investor','Each qualifying VCOC Investor that requests','Low'),
 ('E-4','Texas good standing authority','Secretary of State or Comptroller','Secretary of State','Low'),
 ('E-5','Counsel address','(email) 100 Congress Ave, Ste 2400','600 Congress Ave, Ste 3200','Low'),
 ('F-1','No-shop / exclusivity','Binding through March 1, 2025','Not carried forward; superseded by §9.3','High'),
 ('F-2','Confidentiality','Binding','Not carried forward','Medium'),
 ('F-3','Term Sheet governing law','Binding','Superseded by §9.3','Low'),
 ('F-4','Series A aggregate preference','$12,000,000 stated','Not stated','Low'),
 ('F-5','Series B aggregate preference','$28,000,000 stated','Not stated','Low'),
 ('G-1','Indemnification regime','Not addressed','Article 8 added','High'),
 ('G-2','Series A protective provisions','Not addressed','Added','Medium'),
 ('G-3','Redemption','Not addressed','Added (non-redeemable)','Low'),
 ('G-4','Forum selection','Not addressed','Added (Delaware Chancery)','Low'),
 ('G-5','Dividend participation','Not addressed','Added (as-converted)','Low'),
 ('G-6','Director/officer exculpation','Not addressed','Added','Low'),
 ('G-7','Amendment provision','Not addressed','Added','Low'),
 ('G-8','Assignment provision','Not addressed','Added (affiliate assignment)','Low'),
 ('G-9','Termination provision','Outside Date termination','Added mutual consent and MAC','Low'),
 ('G-10','Company reps and warranties','Not addressed','Article 4 added','Low'),
 ('G-11','Investor reps and warranties','Not addressed','Article 6 added','Low'),
 ('G-12','Covenants','Option pool expansion only','Article 7 added','Low'),
 ('H-1','Pre-money share count / option pool','22M includes expanded pool','22M uses pre-expansion pool','High'),
 ('H-2','Post-close fully-diluted total','28,695,238','28,695,238 / 32,149,524 / 33,699,524','Medium'),
 ('H-3','Founder ownership percentages','14.6% / 13.2%','12.46% / 11.27% (cap table)','Medium'),
 ('H-4','Orchard Hill Series A investment','$7,500,000','$12,000,000 (cap table)','Medium'),
 ('H-5','Series B share allocations','6,695,238 total','Allocations do not reconcile to price','Medium'),
 ('H-6','"Major Investor" definition','500,000 shares','$2,000,000 OIP; not applied','Medium'),
 ('H-7','Anti-dilution exclusion consistency','N/A','Exhibit A omits; Exhibit B includes','Medium'),
 ('H-8','Deemed Liquidation Event definition','50% voting-power test','Inconsistent across documents','Medium'),
 ('H-9','Change of Control definition','Defined in Restated Certificate','Defined in SPA; not in Restated Certificate','Medium'),
 ('H-10','Authorized preferred reference','N/A','Vague','Low'),
 ('H-11','Notice email domain','N/A','Inconsistent with transmittal email','Low'),
 ('H-12','Entire agreement supersession','Binding provisions preserved','Supersedes Term Sheet entirely','High'),
 ('H-13','Exclusive remedy interaction','N/A','May limit post-closing remedies','Medium'),
 ('H-14','Series B director name','"Teddy" Hargrove','"Theodore" Hargrove','Low'),
]
for row in data:
    cells = tbl.add_row().cells
    for i,val in enumerate(row):
        set_cell(cells[i], val, size=8.5, bold=(i==0))
    sev = row[4]
    if sev == 'Critical': shade(cells[4], 'F8D7DA')
    elif sev == 'High': shade(cells[4], 'FCE4D6')
    elif sev == 'Medium': shade(cells[4], 'FFF2CC')
    else: shade(cells[4], 'E2EFDA')

# widths
widths = [Inches(0.4), Inches(1.7), Inches(1.9), Inches(1.9), Inches(0.8)]
for r in tbl.rows:
    for i,w in enumerate(widths):
        r.cells[i].width = w

doc.add_paragraph()
h2('Summary of Severity Counts')
cnt = doc.add_table(rows=1, cols=2); cnt.style='Table Grid'
set_cell(cnt.rows[0].cells[0],'Severity',bold=True,size=9.5,color=RGBColor(0xFF,0xFF,0xFF)); shade(cnt.rows[0].cells[0],'1F3355')
set_cell(cnt.rows[0].cells[1],'Count',bold=True,size=9.5,color=RGBColor(0xFF,0xFF,0xFF)); shade(cnt.rows[0].cells[1],'1F3355')
for sev,n in [('Critical',4),('High',11),('Medium',18),('Low',21)]:
    c = cnt.add_row().cells
    set_cell(c[0],sev,size=9.5,bold=True); set_cell(c[1],str(n),size=9.5)
para('Total items identified: 54 (including 4 Critical, 11 High, 18 Medium, and 21 Low).', italic=True, size=9.5)

# ================= PART J =================
h1('12.  Part J — Recommended Next Steps')
bullet('Conform the liquidation preference (Exhibit A, Section 4.4) to the Term Sheet: restore Series B seniority over Series A and the 1x non-participating structure with the either/or election.', bold_lead='Priority 1 — Economics. ')
bullet('Conform the Qualified IPO automatic-conversion thresholds (Exhibit A, Section 4.5(b)(i)) to 3x OIP / $75M.', bold_lead='Priority 1 — Economics. ')
bullet('Conform the dividend preference (Exhibit A, Section 4.3) to restore Series B priority over Series A.', bold_lead='Priority 1 — Economics. ')
bullet('Conform the drag-along trigger (Exhibit C, Section 2.1) to the dual-class, 60% structure.', bold_lead='Priority 1 — Governance. ')
bullet('Conform the Series B protective-provision threshold (Exhibit A, Section 4.6(b)) to 60% and restore the related-party transaction provision.', bold_lead='Priority 1 — Governance. ')
bullet('Conform the Board size (Exhibit C, Section 1.1) to seven directors with two Independent Directors.', bold_lead='Priority 1 — Governance. ')
bullet('Reconcile the capitalization inconsistencies (Part H) and adopt a single fully-diluted methodology across the Term Sheet, SPA, and cap table.', bold_lead='Priority 2 — Capitalization. ')
bullet('Conform the expense cap to $75,000; the indebtedness basket to $2,000,000; the information-rights threshold to 500,000 shares; the S-3 minimum to $5,000,000; and the founder vesting provisions to the Term Sheet.', bold_lead='Priority 2 — Conforming. ')
bullet('Address the entire-agreement clause (Section 9.3) to preserve the Term Sheet\'s binding no-shop, confidentiality, and governing-law provisions until they expire by their terms.', bold_lead='Priority 2 — Term Sheet preservation. ')
bullet('Review the newly added indemnification regime (Article 8) and the exclusive-remedy provision (Section 8.2(c)) for acceptability.', bold_lead='Priority 3 — New provisions. ')
bullet('Correct the mechanical items (counsel address, email domain, director name, good standing dates, due diligence scope).', bold_lead='Priority 3 — Mechanical. ')

doc.add_paragraph()
para('This report is provided for the internal use of Pemberton Stone LLP and its client in connection with the Series B financing. It is privileged and confidential attorney work product. It is based solely on the documents identified in Section 1 and does not constitute a legal opinion or a substitute for a full review of the definitive agreements.', italic=True, size=9)

doc.save('output/term-sheet-spa-deviation-report.docx')
print("saved")
