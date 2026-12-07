from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# Base styles
st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(8)
st.paragraph_format.line_spacing = 1.0

for s in doc.sections:
    s.top_margin = Inches(1); s.bottom_margin = Inches(1)
    s.left_margin = Inches(1); s.right_margin = Inches(1)

def para(text='', bold=False, italic=False, align=None, size=None, space_after=None, underline=False):
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.bold = bold; r.italic = italic; r.underline = underline
        if size: r.font.size = Pt(size)
    return p

def rich(parts, align=None, space_after=None):
    """parts: list of (text, bold, italic, underline)"""
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    for t in parts:
        text = t[0]; b = t[1] if len(t)>1 else False
        i = t[2] if len(t)>2 else False; u = t[3] if len(t)>3 else False
        r = p.add_run(text); r.bold=b; r.italic=i; r.underline=u
    return p

def heading(text, size=12):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text); r.bold=True; r.underline=True; r.font.size=Pt(size)
    return p

def hrule():
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'6')
    bottom.set(qn('w:space'),'1'); bottom.set(qn('w:color'),'000000')
    pbdr.append(bottom); pPr.append(pbdr)
    return p

# ---------- TITLE ----------
para('MERIDIAN AI SYSTEMS, INC.', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=2)
para('2023 EQUITY INCENTIVE PLAN', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=2)
para('STOCK OPTION GRANT NOTICE', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=10)

rich([('This Stock Option Grant Notice (this "', False), ('Grant Notice', True), ('") is made and entered into as of the Date of Grant set forth below, by and between ', False),
      ('Meridian AI Systems, Inc.', True), (', a Delaware corporation (the "', False), ('Company', True),
      ('"), and the individual named below (the "', False), ('Optionee', True),
      ('"), pursuant to the Meridian AI Systems, Inc. 2023 Equity Incentive Plan (the "', False), ('Plan', True),
      ('") and the Stock Option Agreement to which this Grant Notice is attached (the "', False), ('Agreement', True),
      ('"). Capitalized terms used but not defined in this Grant Notice have the meanings given to them in the Agreement or, if not defined therein, in the Plan.', False)])

rich([('The Company hereby grants to the Optionee an option (the "', False), ('Option', True),
      ('") to purchase the number of shares of the Company\'s common stock, par value $0.0001 per share (the "', False), ('Common Stock', True),
      ('"), set forth below, at the exercise price per share set forth below, subject to the terms and conditions of this Grant Notice, the Agreement, and the Plan.', False)])

# ---------- GRANT TERMS TABLE ----------
heading('GRANT TERMS')

rows = [
    ("Optionee:", "Dr. Priya Ramaswamy"),
    ("Address of Optionee:", "47 Garfield Avenue, Somerville, MA 02144"),
    ("Date of Grant:", "June 2, 2025 (the Optionee's first day of active employment with the Company)"),
    ("Number of Shares Subject to Option:", "350,000 shares of Common Stock"),
    ("Exercise Price per Share:", "$3.85 (equal to the Fair Market Value of a share of Common Stock on the Date of Grant, as determined by the Administrator)"),
    ("Type of Option:", "Incentive Stock Option to the maximum extent permitted under Section 422 of the Code; Non-Qualified Stock Option as to the remainder"),
    ("Vesting Commencement Date:", "June 2, 2025"),
    ("Vesting Schedule:", "25% of the shares (87,500 shares) vest on June 2, 2026 (the first anniversary of the Vesting Commencement Date); the remaining 75% of the shares (262,500 shares) vest in 36 equal monthly installments thereafter, on the same day of each month (or, if such day does not exist in a given month, on the last day of such month), such that the Option is fully vested on June 2, 2029. Vesting is subject to the Optionee's Continuous Service through each applicable vesting date."),
    ("Expiration Date:", "June 2, 2035 (the tenth anniversary of the Date of Grant), unless earlier terminated in accordance with the Plan and the Agreement."),
    ("Post-Termination Exercise Period:", "90 days following the Optionee's termination of Continuous Service, as provided in Section 10.1 of the Plan and Section 4(a) of the Agreement (subject to the longer periods for death and Disability set forth in the Plan and the Agreement)."),
    ("Change of Control Acceleration:", "None (the Option shall be treated in accordance with Section 12 of the Plan and Section 8 of the Agreement)."),
    ("Additional Terms:", "See \"Additional Terms and Drafting Notes\" below."),
]

table = doc.add_table(rows=0, cols=2)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER
for label, val in rows:
    cells = table.add_row().cells
    cells[0].width = Inches(2.3); cells[1].width = Inches(4.2)
    p0 = cells[0].paragraphs[0]; r0 = p0.add_run(label); r0.bold = True; r0.font.size = Pt(10)
    p0.paragraph_format.space_after = Pt(2)
    p1 = cells[1].paragraphs[0]; r1 = p1.add_run(val); r1.font.size = Pt(10)
    p1.paragraph_format.space_after = Pt(2)

para('', space_after=4)

# ---------- ADDITIONAL TERMS ----------
heading('ADDITIONAL TERMS AND DRAFTING NOTES')

rich([('1. ', True), ('ISO / NSO Designation. ', True),
      ('The Option is designated as an Incentive Stock Option ("ISO") to the maximum extent permitted under Section 422 of the Code, and as a Non-Qualified Stock Option ("NSO") as to the remainder. Because the aggregate Fair Market Value (determined as of the Date of Grant) of the shares with respect to which the Option first becomes exercisable in any calendar year exceeds $100,000, only a portion of the Option will qualify as an ISO. Based on a Fair Market Value of $3.85 per share, no more than approximately 25,974 shares may be treated as an ISO in the first calendar year in which any portion of the Option becomes exercisable, and the balance of the Option will be treated as an NSO. The Company makes no representation or guarantee that any portion of the Option will qualify as an ISO.', False)])

rich([('2. ', True), ('Exercise Price / 409A Valuation. ', True),
      ('The Exercise Price equals the Fair Market Value of a share of Common Stock on the Date of Grant, as determined by the Administrator in reliance on the independent valuation of Pinnacle Valuation Group, LLC dated February 28, 2025 (Engagement No. PVG-2025-0347), which established a Fair Market Value of $3.85 per share. The valuation is within the twelve (12) month period preceding the Date of Grant.', False)])

rich([('3. ', True), ('Number of Shares — Open Item. ', True),
      ('The number of shares stated above (350,000) reflects the number of shares approved and authorized by the Compensation Committee of the Board of Directors in its Written Consent effective May 8, 2025. The Offer Letter dated April 22, 2025 and the Chief Executive Officer\'s email instructions dated May 12, 2025 reference 375,000 shares. The Company cannot grant more shares than have been authorized by the Compensation Committee. This discrepancy must be resolved before this Grant Notice is executed. See the accompanying Cover Memorandum for a full discussion.', False)])

rich([('4. ', True), ('Post-Termination Exercise Period — Open Item. ', True),
      ('The Post-Termination Exercise Period stated above (90 days) is the default period under Section 10.1 of the Plan and Section 4(a) of the Agreement. The Offer Letter dated April 22, 2025 states a six (6) month post-termination exercise period. A period longer than three (3) months following termination of employment will cause the ISO portion of the Option to be treated as an NSO for federal income tax purposes. This discrepancy must be resolved before this Grant Notice is executed. See the accompanying Cover Memorandum.', False)])

rich([('5. ', True), ('Vesting. ', True),
      ('The Option is subject to a four-year vesting schedule consisting of a one-year cliff followed by thirty-six (36) months of monthly vesting, as approved by the Compensation Committee and as described in the Offer Letter. No fractional shares shall vest; any fractional share resulting from a vesting calculation shall be rounded down and accumulated, and shall vest on the final vesting date, in accordance with Section 3(d) of the Agreement and Section 6.4(d) of the Plan.', False)])

rich([('6. ', True), ('Continuous Service. ', True),
      ('Vesting of the Option requires the Optionee\'s Continuous Service through each applicable vesting date. Vesting ceases upon the Optionee\'s termination of Continuous Service for any reason, except as otherwise expressly provided in this Grant Notice, the Agreement, or the Plan.', False)])

rich([('7. ', True), ('Entire Agreement. ', True),
      ('This Grant Notice, together with the Agreement and the Plan, constitutes the entire agreement between the Optionee and the Company with respect to the Option. In the event of any conflict between this Grant Notice and the Agreement, this Grant Notice controls as to the grant-specific terms set forth herein; in the event of any conflict between this Grant Notice or the Agreement and the Plan, the Plan controls, except to the extent this Grant Notice expressly provides otherwise as permitted by the Plan.', False)])

rich([('8. ', True), ('Tax Matters. ', True),
      ('The Optionee is solely responsible for the tax consequences of the Option. The Company makes no representations or warranties regarding the tax treatment of the Option, including whether any portion of the Option qualifies as an ISO. The Optionee is advised to consult the Optionee\'s own tax advisor.', False)])

rich([('9. ', True), ('Restrictive Covenants. ', True),
      ('The Option is subject to the restrictive covenants set forth in Section 7 of the Agreement, including non-competition, non-solicitation, non-disparagement, and confidentiality covenants, the enforceability of which is governed by the laws of the Commonwealth of Massachusetts.', False)])

rich([('10. ', True), ('Clawback. ', True),
      ('The Option and any shares acquired upon exercise are subject to any clawback, recoupment, or forfeiture policy adopted by the Company from time to time, as described in Section 13 of the Agreement and Section 13.8 of the Plan.', False)])

para('', space_after=4)

# ---------- ACKNOWLEDGMENT ----------
heading('ACKNOWLEDGMENT AND ACCEPTANCE')

rich([('By signing below (or by electronically accepting this Grant Notice through the Company\'s equity administration platform), the Optionee acknowledges receipt of, and agrees to be bound by, the terms of this Grant Notice, the Agreement, and the Plan. The Optionee further acknowledges that the Optionee has reviewed each of these documents in their entirety and has had an opportunity to obtain the advice of counsel prior to executing this Grant Notice.', False)])

para('', space_after=6)

# Signature blocks
def sig_block(party_lines):
    for line in party_lines:
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
        r = p.add_run(line[0]); r.bold = line[1] if len(line)>1 else False

para('MERIDIAN AI SYSTEMS, INC.', bold=True, space_after=4)
para('By: ______________________________', space_after=2)
para('Name: Marcus Ellison', space_after=2)
para('Title: Co-Founder & Chief Executive Officer', space_after=2)
para('Date: ______________________________', space_after=10)

para('OPTIONEE', bold=True, space_after=4)
para('______________________________________', space_after=2)
para('Printed Name: Dr. Priya Ramaswamy', space_after=2)
para('Date: ______________________________', space_after=2)
para('Address: 47 Garfield Avenue, Somerville, MA 02144', space_after=10)

hrule()
para('Attachment: Stock Option Agreement (Standard Form — 2023 Equity Incentive Plan), including Exhibit A (Stock Option Grant Notice) thereto.', italic=True, size=9, space_after=2)
para('DRAFT — Prepared for review. Subject to resolution of the open items identified in the accompanying Cover Memorandum. Not for execution until the open items are resolved.', italic=True, size=9)

doc.save('output/stock-option-grant-notice-draft.docx')
print("saved notice")
