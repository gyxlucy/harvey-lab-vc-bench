import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from datetime import date

OUT = os.path.join(os.environ['OUTPUT_DIR'], 'stock-option-grant-notice-draft.docx')
d = new_doc()
footer_text(d, 'DRAFT — Privileged & Confidential — Not for execution — Subject to resolution of open items in cover memo')

para(d, '**DRAFT FOR INTERNAL REVIEW — NOT FOR DELIVERY OR SIGNATURE**', align='c', size=10)
para(d, 'Highlighted bracketed items are open. Each refers to an item in the accompanying cover memorandum (cover-memo-grant-issues.docx). Do not deliver until all Blocking items are resolved.', align='c', size=9, italic=True, space_after=12)

para(d, '**MERIDIAN AI SYSTEMS, INC.**', align='c', size=13, space_after=0)
para(d, '**2023 EQUITY INCENTIVE PLAN**', align='c', size=12, space_after=8)
para(d, '**STOCK OPTION GRANT NOTICE**', align='c', size=14, space_after=12)

para(d, 'Meridian AI Systems, Inc., a Delaware corporation (the "**Company**"), pursuant to its 2023 Equity Incentive Plan (the "**Plan**"), hereby grants to the Optionee named below an option (the "**Option**") to purchase shares of the Company\'s Common Stock, par value $0.0001 per share, on the terms set forth in this Stock Option Grant Notice (this "**Grant Notice**") and in the Stock Option Agreement attached hereto as Attachment 1 (the "**Agreement**"). This Grant Notice is Exhibit A to the Agreement. Capitalized terms used but not defined in this Grant Notice have the meanings given to them in the Agreement or, if not defined therein, in the Plan.', align='j')

rows = [
 ('Optionee', 'Dr. Priya Ramaswamy'),
 ('Optionee Address', '47 Garfield Avenue, Somerville, MA 02144 [[Confirm current address with HR; Agreement §15 notice address]]'),
 ('Date of Grant', 'June 2, 2025 [[Item 10: must be Optionee\'s first day of active employment; date fixed by Committee Consent §1(a). Re-confirm if start date moves]]'),
 ('Number of Shares Subject to Option', '350,000 shares of Common Stock [[Item 1: Committee approved 350,000 (Consent §1(c), §3). Offer letter §2.3 states 375,000. Do not change without Committee action]]'),
 ('Exercise Price per Share', '$3.85 [[Items 2–3: NOT YET FIXED BY ADMINISTRATOR. $3.85 is Pinnacle\'s conclusion as of Feb. 28, 2025; subject to reconciliation of the valuation, bring-down to the Date of Grant, and Committee determination of FMV on the Date of Grant]]'),
 ('Type of Option', 'Incentive Stock Option to the maximum extent permitted under Section 422 of the Code (including the $100,000 limitation of Section 422(d) of the Code and Section 2(b) of the Agreement); Nonqualified Stock Option as to the remainder.'),
 ('Vesting Commencement Date', 'June 2, 2025'),
 ('Vesting Schedule', '(a) 87,500 shares (25%) vest on June 2, 2026 (the "**Cliff Date**"), subject to Continuous Service through such date.\n(b) The remaining 262,500 shares vest in thirty-six (36) monthly installments, subject to Continuous Service through each vesting date, as follows: 7,291 shares on the 2nd day of each month from July 2, 2026 through June 2, 2029, except that the final installment on June 2, 2029 is 7,315 shares (the 24 shares of rounding remainder under Plan §6.4(d) and Agreement §3(d) vest on the final date).\n(c) Schedule 1 sets out each vesting date and installment. No fractional shares vest or are issuable.'),
 ('Expiration Date', 'June 2, 2035 (the tenth anniversary of the Date of Grant), unless earlier terminated under the Plan or the Agreement.'),
 ('Post-Termination Exercise Period', '[[six (6) months]] following the date of termination of Continuous Service for any reason other than Cause, death, or Disability [[Item 4: Plan default is 90 days (Plan §10.1; Agreement §4(a)). Any ISO portion exercised more than three months after termination of employment may be treated as an NSO (Agreement §4(e); Code §422(a)(2)). Termination for Cause forfeits the Option (Plan §10.2; Agreement §4(c)), which the offer letter does not reflect]]. Following death or Disability, the period is twelve (12) months (Agreement §4(b)). In no event after the Expiration Date.'),
 ('Change of Control Acceleration', 'None. Treatment of the Option upon a Change of Control is governed by Section 12 of the Plan and Section 8 of the Agreement. [[Item 12: Confirm no acceleration was promised in negotiations. Offer letter is silent; Committee Consent §1(g) defers to Plan]]'),
 ('Governing Law; Forum', '[[Item 7: Option A: Delaware law and exclusive Delaware courts (Plan §13.4), with Section 7 of the Agreement governed by Massachusetts law (Agreement §7(g)). Option B: Massachusetts courts (Agreement §17; Offer Letter §7). Select one and conform the Agreement]]'),
]
t = table(d, ['Grant Term', 'Details'], rows, [1.9, 4.6], size=10)

heading(d, 'ADDITIONAL TERMS')
items = [
 '1. **Plan and Agreement.** The Option is granted under, and is subject in all respects to, the Plan and the Agreement, each of which is incorporated by reference. If this Grant Notice conflicts with the Agreement, this Grant Notice controls as to the grant-specific terms set forth above (Agreement §9(b)). If it conflicts with the Plan, the Plan controls except as the Plan permits otherwise (Plan §10.5; Agreement §9(b)).',
 '2. **Restrictive Covenants.** The Optionee acknowledges the covenants in Section 7 of the Agreement. [[Item 8: Hold. Section 7(a) (12-month non-compete) is under review for Massachusetts (M.G.L. c. 149, §24L) and California (Bus. & Prof. Code §16600) compliance and for delivery timing. Do not deliver with Section 7(a) unchanged until employment counsel signs off]]',
 '3. **Supersession of Offer Letter Equity Terms.** [[Item 1 / Item 4 / Item 13 decision: Option A (recommended if the Company intends the Offer Letter option terms to be fully replaced by this Grant Notice): "This Grant Notice and the Agreement supersede Section 2.3 of the offer letter dated April 22, 2025 with respect to the Option." Option B (if the offer letter terms, including the 375,000 share number, are to remain in effect): delete this paragraph and resolve the share-number and post-termination discrepancies before delivery]]',
 '4. **Clawback.** The Option and any Shares acquired upon exercise are subject to Plan §13.8 and Section 13 of the Agreement.',
 '5. **Section 409A and ISO Status.** The Exercise Price is intended to equal the fair market value of a share of Common Stock on the Date of Grant. The Company makes no representation as to ISO qualification, and the Optionee should consult her own tax advisor (Agreement §§2(c), 20(c)).',
]
for it in items:
    para(d, it, align='j', indent=0.2)

heading(d, 'ACKNOWLEDGMENT')
para(d, 'By signing below (or by accepting this Grant Notice electronically through the Company\'s equity administration platform), the Optionee acknowledges receipt of, and agrees to be bound by, the terms of this Grant Notice, the Agreement, and the Plan. The Optionee further acknowledges that the Optionee has reviewed each of these documents in their entirety and has had an opportunity to obtain the advice of counsel prior to executing this Grant Notice.', align='j')

para(d, '')
sig = d.add_table(rows=1, cols=2)
sig.autofit = False
left = ['**MERIDIAN AI SYSTEMS, INC.**', '', 'By: ______________________________', 'Name: Marcus Ellison', 'Title: Co-Founder & Chief Executive Officer', 'Date: ____________________', '[[Authority: Committee Consent §2 (CEO authorized to execute). Confirm Committee action on price and share number first]]']
right = ['**OPTIONEE**', '', '_________________________________', 'Dr. Priya Ramaswamy', '', 'Date: ____________________']
for cell, lines in zip(sig.rows[0].cells, [left, right]):
    cell.text = ''
    for i, line in enumerate(lines):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        runs(p, line, size=10.5)

# Schedule 1
d.add_page_break()
heading(d, 'SCHEDULE 1 — VESTING SCHEDULE', align='c')
para(d, 'Vesting Commencement Date: June 2, 2025. Shares subject to Option: 350,000 [[Item 1]]. Each installment is subject to Continuous Service through the applicable date.', size=10, align='c')

def add_months(y, m, n):
    m += n
    y += (m - 1) // 12
    m = (m - 1) % 12 + 1
    return y, m
rows = [('1 (Cliff)', 'June 2, 2026', '87,500', '87,500')]
cum = 87500
for i in range(1, 37):
    y, m = add_months(2026, 6, i)
    amt = 7315 if i == 36 else 7291
    cum += amt
    rows.append((str(i+1), date(y, m, 2).strftime('%B %d, %Y'), f'{amt:,}', f'{cum:,}'))
rows.append(('**Total**', '', '**350,000**', ''))
assert cum == 350000
table(d, ['Installment', 'Vesting Date', 'Shares Vesting', 'Cumulative Vested'], rows, [1.2, 2.2, 1.6, 1.6], size=9.5)
para(d, 'Installment 1 is the Cliff. Installments 2–37 are the 36 monthly installments. The Option is an ISO only to the extent of the $100,000 limit of Section 422(d) of the Code (Agreement §2(b)); the ISO and NSO portions are determined when shares first become exercisable in each calendar year.', size=9, italic=True)

d.add_page_break()
heading(d, 'ATTACHMENT 1', align='c')
para(d, '[[Stock Option Agreement (Standard Form — 2023 Equity Incentive Plan) to be attached. Before attaching: (i) conform the Agreement\'s signature-page placeholders (Name, Title, Printed Name, Address); (ii) conform the forum and governing-law provisions (Agreement §§16–17) per Item 7; (iii) do not deliver §7 without employment-counsel review (Item 8); (iv) the Agreement\'s Exhibit A grant-notice form is superseded by this Grant Notice.]]', align='j')

d.save(OUT)
print('saved', OUT)
