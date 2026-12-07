import sys, json, shutil, os, zipfile, re
sys.path.insert(0, '.')
from redline_lib import Redliner, q
from lxml import etree

AUTH = 'Fernwood & Hale LLP'
DATE = '2025-03-03T09:00:00Z'
R = Redliner('draft/word/document.xml', AUTH, DATE)
P = R.P
TS = 'TERM SHEET CONFORMING'
CP = 'COMPANY PROTECTIVE'

def C(key, cat, text):
    return {'key': key, 'cat': cat, 'text': text}

# ---------- Note to draft (not numbered) ----------
R.edit(P[0], [], comment=C('note', None,
 'INTERNAL NOTE TO DRAFT (privileged; delete before external circulation). First-pass Fernwood & Hale markup of the Ridgecrest/Cascadia draft, '
 'checked line-by-line against the executed Term Sheet dated Feb. 10, 2025 ("TS"), the Series A IRA excerpts ("IRA") and the firm Convertible Bridge Note Markup Playbook ("Playbook"). '
 'Comments cite internal Playbook sections and category labels for partner review. Strip or rewrite them in external form before the markup goes to Ridgecrest. '
 'Every numbered comment is cross-referenced in the accompanying summary memo.'))

# ---------- Recitals ----------
R.edit(P[17], [('rep', 'was non-binding except with respect to confidentiality and exclusivity provisions contained therein',
   'is non-binding except with respect to Sections 8.3 (Governing Law), 8.4 (Expenses), 8.5 (Exclusivity), and 8.6 (Confidentiality) thereof')],
   comment=C('recital', TS,
 'Basis: TS Section 10 (Binding / Non-Binding Provisions). Only TS 8.3 (governing law), 8.4 (expenses), 8.5 (exclusivity) and 8.6 (confidentiality) are binding. The recital as drafted omits governing law and expenses. Recital-only correction; no economic effect.'))

# ---------- Article 1 definitions ----------
R.edit(P[27], [
 ('rep', '(a) any merger, consolidation, share exchange, or other business combination transaction involving the Company following which the holders of the Company\'s outstanding voting securities immediately prior to such transaction hold less than forty percent (40%) of the total voting power of all outstanding voting securities of the surviving or resulting entity (or its parent) immediately after such transaction',
   '(a) any transaction or series of related transactions resulting in any Person or group of related Persons (other than the Company\'s current stockholders and their Affiliates, in their capacities as such) acquiring more than fifty percent (50%) of the outstanding voting power of the Company'),
 ('rep', '; (b) the sale, transfer, exclusive license, or other disposition of a material portion of the Company\'s assets (including intellectual property) in a single transaction or series of related transactions; or (c) the granting of an exclusive license to substantially all of the Company\'s intellectual property to any third party.',
   '; or (b) a sale, lease, exclusive license, or other disposition of all or substantially all of the assets of the Company, in a single transaction or series of related transactions. For the avoidance of doubt, the foregoing does not include the licensing of individual Company Intellectual Property assets that do not constitute all or substantially all of the assets of the Company.'),
], comment=C('coc', TS,
 'Basis: TS 5.3 (Change of Control) and Playbook 5.1. The draft used a 40% voting-power test, a "material portion" asset test, and a stand-alone IP-licensing prong (c). The TS defines the term by (a) acquisition of more than 50% of voting power by persons other than current stockholders and (b) disposition of all or substantially all assets, and expressly excludes licensing of individual IP assets. Conformed to the TS and deleted prong (c). Impact: as drafted, a Series B lead taking 35-40% of voting power would be a Change of Control and an Event of Default under 6.1(f). Draft prong (b) also reaches any exclusive license of a "material portion" of assets, so a field-of-use license to a pharma partner could be swept in.'))

R.edit(P[41], [('rep', 'at least sixty-six and two-thirds percent (66.67%)', 'more than fifty percent (50%)')],
 comment=C('majority', TS,
 'Basis: TS 3.4 defines Majority Lenders as holders of more than 50% of outstanding Note principal. The draft used 66.67%. The definition controls acceleration (6.2), conversion elections (2.4, 3.2, 3.3), CoC consent (6.1(f)) and amendments and waivers (10.4). Polaris participation is unconfirmed, so at a 50% threshold Cascadia alone may control these votes. See memo, Part 3.'))

R.edit(P[44], [
 ('rep', 'shares of its Preferred Stock resulting', 'equity securities of the Company resulting'),
 ('rep', '(excluding the conversion of any Notes or other convertible securities)', '(excluding amounts raised through the conversion of any Notes or other convertible instruments outstanding as of the Closing Date)'),
 ('rep', 'the Qualified Financing Threshold', 'Ten Million Dollars ($10,000,000)'),
], comment=C('nqf', TS,
 'Basis: TS 3.2 (Non-Qualified Financing = $5,000,000 to $9,999,999 of new equity capital). The draft referred to an undefined term ("Qualified Financing Threshold"). Replaced with the $10,000,000 threshold from TS 3.1 and conformed the security-type scope to "equity securities" as in the TS.'))

R.edit(P[49], [
 ('rep', 'an equity financing of the Company', 'a bona fide equity financing of the Company'),
 ('rep', 'shares of its Preferred Stock resulting', 'equity securities of the Company resulting'),
 ('rep', '(excluding the conversion of the Notes and any other convertible securities)', '(excluding amounts raised through the conversion of the Notes and any other convertible instruments outstanding as of the Closing Date)'),
 ('rep', 'Fifteen Million Dollars ($15,000,000)', 'Ten Million Dollars ($10,000,000)'),
], comment=C('qf', TS,
 'Basis: TS 3.1 (Qualified Financing = bona fide equity financing of at least $10,000,000 of new equity capital, excluding conversions of the Notes and other convertible instruments outstanding at Closing). The draft set the threshold at $15,000,000 and limited the financing to Preferred Stock. Corrected the threshold and scope. Related conforming edits to "Conversion Shares", "Non-Qualified Financing", "Qualified Financing Price", 3.1 and 3.2 follow the same TS language. Impact: at $15M, a $10M-$15M round would not trigger automatic conversion, so the Notes would keep accruing interest or be pushed into the maturity election.'))

R.edit(P[50], [('rep', 'the price per share of the Preferred Stock sold', 'the price per share of the equity securities sold')])

R.delete_para(P[51])
R.delete_para(P[52])

R.edit(P[56], [('rep', 'the Security Documents (if any), ', '')])

R.edit(P[34], [
 ('rep', 'shares of the Preferred Stock of the Company', 'shares of the equity securities of the Company'),
 ('ins_after', 'in accordance with Article 3 of this Agreement', ' (including shares of Series A Preferred Stock issued pursuant to Section 3.3)'),
])

R.edit(P[37], [('ins_after', '(whether vested or unvested)', ', but excluding the Warrants issued pursuant to this Agreement')],
 comment=C('fdc', CP,
 'Basis: TS 9 uses 9,559,000 as the fully diluted reference count, which does not include the bridge Warrants (none were outstanding at signing). As drafted, the 155,786 Warrant Shares would enter the denominator of the Cap Price at the Qualified Financing, lowering the cap price from about $6.80 to about $6.69 and giving the Lenders about 1.6% more Conversion Shares on the same Notes. Counting the bridge Warrants in the price that prices the bridge is circular. Excluded. Priority 3; can be traded.'))

# ---------- Article 2 ----------
R.edit(P[64], [('rep', 'subject to the security interest set forth in Section 5.2 and the subordination provisions set forth in Section 5.1.',
   'subject to the subordination provisions set forth in Section 5.1. The Notes are unsecured.')])

R.edit(P[66], [
 ('rep', 'at a rate of eight percent (8%) per annum. Interest shall be compounded quarterly on the last Business Day of each calendar quarter, with the first compounding date being June 30, 2025. For the avoidance of doubt, on each compounding date, any accrued and unpaid interest as of such date shall be added to the outstanding principal balance of the applicable Note and shall thereafter accrue interest at the same rate.',
   'at a rate of six percent (6%) per annum, simple interest, accruing from the date of funding. Interest shall not be compounded, and accrued and unpaid interest shall not be added to the outstanding principal balance of any Note except as expressly provided in Article 3.'),
 ('rep', '360-day year', '365-day year'),
], comment=C('interest', TS,
 'Basis: TS 2.2 (6% per annum, simple, not compounded, 365-day year; no cash interest during the term). The draft used 8%, quarterly compounding from June 30, 2025, and a 360-day year. Impact on the TS dates (Mar. 15, 2025 to Sept. 15, 2026, 549 days): TS simple interest is about $315,900; the draft structure accrues about $449,300, a difference of about $133,400. That difference converts into equity (about 19,600 additional shares at the $6.80 cap-price illustration). The same change is conformed in Exhibit A, paragraph 1.'))

R.edit(P[69], [('rep', 'delivered at least thirty (30) days prior to the Maturity Date', 'delivered at least fifteen (15) days prior to the Maturity Date')],
 comment=C('maturity', TS,
 'Basis: TS 2.3 (Maturity Election: Majority Lenders\' written notice no later than 15 days before the Maturity Date). The draft required 30 days here and in 3.3. Conformed in both sections.'))

R.edit(P[72], [
 ('rep', 'solely for general working capital and operating expenses', 'for general corporate purposes, including working capital, research and development, operating expenses, and capital expenditures'),
 ('rep', ', consistent with the Company\'s operating plan and budget as reviewed by the Board of Directors', ''),
], comment=C('uop', CP,
 'Basis: no TS provision; Playbook 2.4 and general market practice. The draft limited proceeds "solely" to working capital and operating expenses, consistent with the budget. The Company\'s plan includes R&D and laboratory equipment, which could fall outside that wording and create a technical default. Conformed to a general corporate purposes formulation and removed the budget tie-in (the budget covenant already sits in IRA 3.1(c)). Restrictions on insider loan repayment, dividends and unlawful uses are kept. Priority 3.'))

# New Section 2.6 Prepayment and Section 2.7 Conditions to Funding (after 2.5 body)
h_tpl, b_tpl, item_tpl = P[71], P[72], P[117]
n26h = R.new_para_after(P[72], h_tpl, 'Section 2.6 — Prepayment')
n26 = R.new_para_after(n26h, b_tpl,
 'The Company may, at its option, prepay all or any portion of the outstanding principal and accrued and unpaid interest under the Notes, in whole or in part, without premium or penalty, upon not less than fifteen (15) days\' prior written notice to the Lender(s). Any partial prepayment shall be applied first to accrued and unpaid interest and then to outstanding principal.',
 comment=C('prepay', TS,
 'Basis: TS 2.4 (Prepayment: whole or part, without premium or penalty, on 15 days\' written notice; partial prepayments applied first to interest, then principal). The draft is silent on prepayment, which under default contract principles would prevent the Company from retiring the Notes before conversion. Language inserted from the TS and mirrored in Exhibit A, paragraph 3A. Playbook 2.4.'))
n27h = R.new_para_after(n26, h_tpl, 'Section 2.7 — Conditions to Funding')
n27 = R.new_para_after(n27h, b_tpl,
 'The obligation of the Lender(s) to fund the Loan on the Closing Date is subject to the satisfaction (or written waiver by the Lender(s)) of the following conditions:',
 comment=C('conditions', TS,
 'Basis: TS 8.1 (Closing Conditions). The draft omitted the TS closing conditions. Items (a), (b), (c) and (e) restate TS 8.1. Item (d), the legal opinion of Company Counsel, is bracketed. It is in the TS, but Fernwood & Hale would be the opinion giver, so the firm-level risk and scope need partner sign-off before circulation. The rest of the TS 8.1 package is deliverable in the ordinary course.'))
ia = R.new_para_after(n27, item_tpl, '(a) execution and delivery of this Agreement, the Notes, and the Warrants, in form and substance reasonably acceptable to the Company and the Lender(s);')
ib = R.new_para_after(ia, item_tpl, '(b) the representations and warranties of the Company in Article 9 being true and correct in all material respects as of the Closing Date;')
ic = R.new_para_after(ib, item_tpl, '(c) delivery of a secretary\'s certificate, Board resolutions authorizing the Loan and the issuance of the Notes and the Warrants, and certificates of good standing of the Company from the State of Delaware and the Commonwealth of Massachusetts;')
idd = R.new_para_after(ic, item_tpl, '[(d) delivery of a legal opinion of Company Counsel in customary form, subject to customary assumptions, qualifications, and exceptions;]')
ie = R.new_para_after(idd, item_tpl, '(e) payment or reimbursement of the Lender\'s legal fees and expenses in accordance with Section 10.8.')

# ---------- Article 3 ----------
R.edit(P[76], [('rep', 'the Preferred Stock issued and sold', 'the equity securities issued and sold')])
R.edit(P[79], [('rep', ', multiplied by 0.80.', '.')], comment=C('doubledip', TS,
 'Basis: TS 3.1, which states that the 20% discount "applies solely to the Discounted Price ... and does not apply to or modify the Cap Price." Playbook 2.2 (the "double-dip"). The draft multiplied the Cap Price by 0.80. Worked example at a $10.00 Qualified Financing price, the TS $65M cap and 9,559,000 fully diluted shares: Discounted Price $8.00; Cap Price $6.80; correct conversion price $6.80 (the lesser). Draft result: $5.44. On $3.5M of principal alone that is about 643,400 shares versus 514,700, roughly 128,700 extra shares borne by existing holders. Clause (b) corrected. Because the TS itself says the discount does not touch the cap, this is TS-conforming. Playbook 2.2 labels it Company Protective because it treats the point as market convention.'))
R.edit(P[80], [('ins_after', 'such that the Lenders shall receive the more favorable conversion rate.', ' For the further avoidance of doubt, the twenty percent (20%) discount in clause (a) applies solely to the Qualified Financing Price and does not apply to, or modify, the quotient described in clause (b).')])
R.edit(P[81], [('rep', 'the shares of Preferred Stock issued to the other investors', 'the equity securities issued to the other investors')])

R.edit(P[83], [('rep',
 'Such election shall be made by written notice from the Majority Lenders to the Company delivered at least five (5) Business Days prior to the expected closing date of such Non-Qualified Financing.',
 'The Company shall deliver written notice of any proposed Non-Qualified Financing to the Lenders, and the Majority Lenders may make such election by written notice to the Company delivered within fifteen (15) days following the Lenders\' receipt of such notice from the Company.')],
 comment=C('nqf_mech', TS,
 'Basis: TS 3.2 (election "within 15 days following written notice from the Company of the proposed Non-Qualified Financing"). The draft required the election at least five Business Days before closing, with no Company notice obligation, which the Company could not reliably meet. Added the Company notice step and the 15-day window.'))

R.edit(P[86], [('rep', 'at least thirty (30) days prior to the Maturity Date', 'at least fifteen (15) days prior to the Maturity Date')],
 comment=C('mat_conv', TS, 'Basis: TS 2.3 and 3.3 (maturity election on 15 days\' notice). Conformed from 30 days. See comment on Section 2.4.'))

# New Section 3.6 MFN after 3.5 body
h35 = P[91]
n36h = R.new_para_after(P[92], P[91], 'Section 3.6 — Most Favored Nation')
n36 = R.new_para_after(n36h, P[92],
 'If, after the date hereof and prior to the conversion or repayment in full of the Notes, the Company issues any convertible promissory notes, simple agreements for future equity, or other convertible debt or equity securities (collectively, "Subsequent Convertible Securities") to any third party on terms that are, taken as a whole, more favorable to the holders thereof than the terms of the Notes (including, without limitation, a lower valuation cap, a greater conversion discount, a higher interest rate, or additional rights or protections not provided to the Lenders hereunder), then the terms of the Notes shall automatically be amended to incorporate such more favorable terms, effective as of the date of issuance of such Subsequent Convertible Securities. The Company shall provide the Lenders with prompt written notice of any such issuance, and in any event within ten (10) Business Days thereafter, together with copies of the relevant documentation evidencing the terms thereof. Notwithstanding the foregoing, this Section 3.6 shall not apply to (a) stock options, restricted stock, or other equity awards granted under the Company\'s Board-approved equity incentive plan; (b) shares issued upon conversion or exercise of the Notes, the Warrants, or other convertible securities outstanding as of the Closing Date; or (c) equity securities issued in the Qualified Financing.',
 comment=C('mfn', TS,
 'Basis: TS 3.5 (Most Favored Nation). The clause is missing from the draft. Language follows the Playbook 6.2 model, adapted to the TS formulation (lower cap, greater discount, higher interest rate, or added rights). The three exclusions (equity plan awards, conversions of existing securities, and the Qualified Financing itself) and the 10-Business-Day notice period are Company-protective additions within market practice. Without the clause, a later bridge on better terms would not flow through to these Notes.'))

# ---------- Article 4 ----------
R.edit(P[97], [('rep_all', 'Common Stock', 'Series A Preferred Stock')],
 comment=C('warrantclass', TS,
 'Basis: TS 4 (Warrant Shares = Series A Preferred Stock with the same rights as the existing Series A). The draft used Common Stock here and throughout Exhibit B. Conformed. The Series A warrant class is economically material because it carries the liquidation preference and other rights. Share count checked: $525,000 / $3.37 = 155,786.35, rounded down to 155,786. Exercise price ($3.37), 15% coverage and 10-year term (to March 15, 2035) match TS 4 and need no change.'))
R.edit(P[100], [('rep', 'providing for proportional adjustment of the Exercise Price and the number of Warrant Shares.',
 'providing for proportional adjustment of the Exercise Price and the number of Warrant Shares, and a broad-based weighted average adjustment to the Exercise Price for dilutive issuances, subject to customary exclusions.')],
 comment=C('wa', TS,
 'Basis: TS 4 ("Other Terms": customary anti-dilution including broad-based weighted average adjustment for dilutive issuances). The draft provided only split-type proportional adjustments. Added the broad-based weighted average here and as new Exhibit B Section 4(d), with customary exclusions (equity plan grants, conversion shares, and split-type adjustments).'))

# ---------- Article 5 ----------
R.edit(P[102], [('rep', 'SECURITY AND SUBORDINATION', 'SUBORDINATION')])
R.edit(P[104], [
 ('rep', 'equipment financing facility, venture debt facility, or similar credit facility', 'equipment financing and/or venture debt facility'),
 ('ins_after', 'payable in respect thereof.', ' No other indebtedness of the Company ranking senior to the Notes shall be permitted without the prior written consent of the Majority Lenders.'),
], comment=C('sub', TS,
 'Basis: TS 2.5 (Subordination to up to $2,000,000 of equipment financing and/or venture debt approved by the Board; no other senior indebtedness without Majority Lenders\' consent). The draft\'s "similar credit facility" language is broader than the TS. Conformed, and added the TS limit on other senior debt. Consistent with IRA 5.1(d) (equipment financing up to $2M with Cascadia Director approval).'))

R.delete_para(P[106], comment=C('security', TS,
 'Basis: TS 2.6 ("Security Interest: None. The Bridge Loan shall be unsecured. No lien, pledge, or security interest ... including ... any intellectual property ... shall be granted"); Playbook 3.1 (delete the security package in its entirety; do not offer a partial lien or equipment-only lien absent partner instruction). Section 5.2 granted a first-priority lien on all assets, including all Company IP, plus UCC-1 authorization, a power of attorney and foreclosure remedies. Deleted in full. Conforming deletions: Art. 1 ("Secured Obligations," "Security Documents," and "Transaction Documents"); 2.2; 6.2 (foreclosure); 7.1(b); Exhibit A paragraph 5 (now "Unsecured"). Impact: keeps the platform IP free of liens ahead of the Series B and any licensing or sale, and leaves room for the venture debt the TS permits. Expect strong pushback; the TS language is explicit.'))
for i in range(107, 113):
    R.delete_para(P[i])

# ---------- Article 6 ----------
R.edit(P[117], [
 ('rep', 'any principal amount under any Note', 'any principal, interest, or other amount due under any Note or this Agreement'),
 ('rep', '; or the Company fails to pay any interest or other amount due under any Note or this Agreement when due and payable and such failure continues for five (5) Business Days after the date such payment was due.',
   ', and, in the case of any failure that is not willful, such failure continues for five (5) Business Days after the date such payment was due.'),
], comment=C('eod_pay', TS,
 'Basis: TS 7(a) (payment default subject to a 5-business-day grace period for non-willful payment failures). The draft gave principal no grace period and applied the grace only to interest and other amounts. Conformed so the grace applies to all non-willful payment failures.'))

R.edit(P[118], [('rep', '(to the extent susceptible of cure) within thirty (30) days after the earlier of (i) the date on which the Company becomes aware of such breach or (ii) the date on which the Lender provides written notice to the Company of such breach',
  '(to the extent reasonably susceptible of cure) within thirty (30) days after written notice thereof from the Majority Lenders to the Company')],
  comment=C('eod_cure', TS,
  'Basis: TS 7(b) (material breach of representation, warranty or covenant; 30-day cure following written notice from the Majority Lenders, to the extent curable). The draft started the cure clock when the Company became aware of a breach (earlier and less favorable to the Company). Conformed to the TS notice trigger.'))
R.edit(P[119], [
 ('rep', 'The Company breaches or fails to perform', 'The Company materially breaches or fails to perform'),
 ('rep', 'continues for thirty (30) days after the earlier of (i) the date on which the Company becomes aware of such breach or failure or (ii) the date on which the Lender provides written notice to the Company of such breach or failure',
   'is not cured (to the extent reasonably susceptible of cure) within thirty (30) days after written notice thereof from the Majority Lenders to the Company'),
], comment=C('eod_cov', TS,
 'Basis: TS 7(b) (covenant breach must be material and is subject to the same notice-triggered cure). The draft dropped the materiality qualifier for covenants and used the awareness trigger. Conformed.'))

R.edit(P[123], [('rest', '(g) ', '[Reserved.]')], comment=C('eod_del', CP,
 'Basis: TS 7 lists the Events of Default (payment; covenant and representation breach; insolvency; Change of Control) and says "the following shall constitute" them, so the list is closed. Three draft EoDs are outside it and are deleted: (g) MAE acceleration (subjective and with no cure); (h) cross-default at $100,000 (would sweep in a permitted $2M equipment loan and cut against TS 2.5); and (i) financial covenant breach (tied to the minimum cash covenant that TS 5.1 rules out, so TS-conforming). Fallback for (h): cross-acceleration only, at a threshold of at least $500,000 (the IRA 2.3(h) figure).'))
R.edit(P[124], [('rest', '(h) ', '[Reserved.]')])
R.edit(P[125], [('rest', '(i) ', '[Reserved.]')])

R.edit(P[128], [('rep', 'In addition, upon the occurrence and during the continuance of an Event of Default, interest shall accrue on all outstanding amounts under the Notes at a default rate equal to the lesser of (x) twelve percent (12%) per annum and (y) the maximum rate permitted by applicable law, in each case from the date of the occurrence of such Event of Default until such Event of Default is cured or waived or all outstanding amounts have been paid in full.', '')],
 comment=C('defint', CP,
 'Basis: no TS provision (TS Sections 2 to 7 have no default rate). A 12% default rate on all outstanding amounts would roughly double the cost of the Notes (about $210,000 per year more on $3.5M, before any compounding). Deleted, along with the parallel default rate in Exhibit A paragraph 7. Fallback: default interest at 2% over the Note rate, applied only to overdue payment amounts and only after the 6.1(a) grace period. Priority 2.'))

R.edit(P[129], [('rep', 'the Notes, the Security Documents, and applicable law, including without limitation the right to foreclose upon the Collateral in accordance with the Uniform Commercial Code as in effect in the relevant jurisdiction.', 'the Notes, and applicable law.')])

# ---------- Article 7 ----------
R.edit(P[134], [('rep', 'any indebtedness for borrowed money of any kind, whether direct or contingent.',
 'any indebtedness for borrowed money (including capital lease obligations) in an aggregate principal amount in excess of Two Million Dollars ($2,000,000) (inclusive of Senior Indebtedness), other than: (i) the Loan and the Notes; (ii) Senior Indebtedness approved by the Board of Directors in accordance with Section 5.1; (iii) trade payables and credit card obligations incurred in the ordinary course of business consistent with past practice; (iv) indebtedness existing as of the Closing Date and set forth on Schedule 7.1(a); (v) intercompany indebtedness between the Company and any Subsidiary; and (vi) capital lease obligations and equipment financing not exceeding Two Hundred Fifty Thousand Dollars ($250,000) in the aggregate at any time outstanding.')],
 comment=C('indebt', 'TERM SHEET CONFORMING (i)-(iv); COMPANY PROTECTIVE (v)-(vi)',
 'Basis: TS 5.2(a) (no indebtedness above $2,000,000 in aggregate, subject to carve-outs for the Bridge Loan, Board-approved equipment financing/venture debt up to $2,000,000, ordinary-course trade payables and credit cards, and scheduled existing debt). The draft prohibited all borrowed money without consent, so the Company would breach on any vendor credit or card charge. Carve-outs (i) to (iv) restate the TS. Carve-outs (v) (intercompany) and (vi) (capital leases up to $250,000) are Playbook 4.1 additions; the IRA 5.1(b)-(e) baskets show Series A holders already accept similar limits. Schedule 7.1(a) added as a placeholder. Company must confirm existing debt (IRA Schedule 2.3(h) listed none at March 17, 2023).'))

R.edit(P[135], [('rep', 'except for liens securing the Secured Obligations under Section 5.2 of this Agreement.',
 'except (i) liens securing Senior Indebtedness permitted under Section 7.1(a)(ii), provided that no such lien attaches to Company Intellectual Property; (ii) purchase-money liens and liens securing capital lease or equipment financing obligations permitted under Section 7.1(a)(vi), in each case solely on the specific equipment financed or leased; (iii) statutory liens for taxes not yet delinquent and other statutory or inchoate liens arising in the ordinary course of business; and (iv) liens arising by operation of law in the ordinary course of business.')],
 comment=C('liens', CP,
 'Basis: no TS provision; Playbook 3.2 and 4.1 (carve-outs needed so the negative covenant does not block the equipment financing and venture debt the TS permits). The draft\'s only lien exception was the Section 5.2 security package, now deleted. Without carve-outs the Company could not give purchase-money liens on financed equipment or pay statutory liens. The IP exclusion in clause (i) goes beyond the TS; the TS does not address venture-debt collateral. Partner decision: whether to hold this position or concede it.'))

R.edit(P[137], [('ins_after', 'at cost (or, if lower, at fair market value)', ', or pursuant to contractual rights of repurchase upon termination of service')],
 comment=C('repurch', TS,
 'Basis: TS 5.2(c) (repurchase exception includes "pursuant to contractual rights of repurchase upon termination of service"). The draft omitted this exception. Conformed.'))

R.edit(P[138], [('rest', '(e) ', '[Reserved.]')], comment=C('affil', CP,
 'Basis: not in TS 5.2, which lists four negative covenants only. Deleted 7.1(e) (affiliate transactions with any holder of more than 5%): IRA 2.3(j) already requires Series A consent for related-party deals above $50,000, and this clause would reach Cascadia\'s own affiliate dealings. Deleted 7.1(h) (acquisitions and JVs above $250,000): it would restrict ordinary collaboration agreements, which matter to a synthetic biology business. Fallback for (h): accept if the threshold is at least $1,000,000 and ordinary-course collaboration agreements are carved out.'))
R.edit(P[140], [
 ('rep', 'all or any material portion of its assets (including intellectual property), whether in a single transaction or a series of related transactions, outside the ordinary course of business.',
  'all or substantially all of its assets (including intellectual property), whether in a single transaction or a series of related transactions, other than (i) non-exclusive licenses and exclusive field-of-use licenses granted in the ordinary course of business (including to collaboration, development, or licensing partners), (ii) dispositions of obsolete, worn-out, or surplus equipment, and (iii) other dispositions in the ordinary course of business.')],
 comment=C('dispos', CP,
 'Basis: no TS provision; Playbook 5.1 (IP licensing triggers are a recurring overreach for biotech companies). Retained at partner-instructed scope with carve-outs. The threshold was narrowed from "any material portion" to "all or substantially all" to match the CoC standard, and carve-outs were added for non-exclusive and ordinary-course field-of-use licenses (the core of a synthetic biology licensing model) and for equipment disposals. Fallback: delete subsection (g) entirely, since CoC already covers a sale of substantially all assets.'))
R.edit(P[141], [('rest', '(h) ', '[Reserved.]')])
R.edit(P[149], [('rest', '(f) ', '[Reserved.]')], comment=C('inspect', CP,
 'Basis: IRA 3.2 already gives each Major Investor inspection rights "at any time" (subject to IRA 6.1 confidentiality). TS Section 5 contains no inspection covenant. Deleted to avoid a second, separately enforceable inspection right; the IRA right covers the Lender.'))
R.edit(P[150], [
 ('rep', 'Notice of Defaults and Material Events.', 'Notice of Defaults.'),
 ('rep', 'of (i) the occurrence', 'of the occurrence'),
 ('rep', ', (ii) any litigation, proceeding, or governmental investigation pending or threatened against the Company that could reasonably be expected to result in a Material Adverse Effect, and (iii) any other event or development that could reasonably be expected to result in a Material Adverse Effect.', '.'),
], comment=C('notice', CP,
 'Basis: no TS provision; MAE-based notice triggers are removed with the MAE Event of Default. Kept the customary duty to notify of Events of Default and incipient defaults. Priority 3.'))

R.edit(P[151], [('rep', 'Financial Covenants', '[Reserved]')], comment=C('fincov', TS,
 'Basis: TS 5.1 (Financial Covenants: "None. No minimum cash balance, revenue, profitability, or other financial maintenance covenants shall apply"). The draft added a $750,000 minimum unrestricted cash covenant at Pacific Commerce Bank (7.3), a 10-Business-Day cure, a monthly CFO cash certificate, and an Event of Default (6.1(i)). Deleted in full (7.3 reserved; 6.1(i) reserved). Impact: a minimum-cash test would cut usable proceeds from $3.5M to $2.75M and could trip in the weeks before a Qualified Financing, when cash is lowest (Playbook 4.2). No fallback recommended. Priority 1.'))
R.delete_para(P[152]); R.delete_para(P[153]); R.delete_para(P[154])

R.edit(P[162], [
 ('ins_before', '(c) the Company\'s monthly burn rate', 'and '),
 ('rep', ' and trailing-three-month average burn rate, and (d) the Company\'s updated runway projections based on its current operating plan and budget', ''),
], comment=C('mgmt', CP,
 'Basis: TS 6.1(c) (monthly management report: cash balance, monthly burn rate, narrative summary). The draft added a trailing three-month average burn and a runway projection. Both go beyond the TS and overlap the IRA 3.1(d) monthly report. Deleted. Priority 3: the trailing average can be conceded.'))

R.edit(P[163], [('rep', 'Board Observer Right', '[Reserved]')], comment=C('observer', TS,
 'Basis: TS 6.2 ("Board Observer Right: None"). Cascadia\'s existing board seat (Rachel Morin, IRA 2.1(a)) is expressly unaffected. Draft 8.4 granted a non-voting observer with full board-package delivery. Deleted in full. An observer would duplicate the seat Cascadia already holds and adds privilege and confidentiality exposure (Playbook 7.1). Do not offer as a concession.'))
R.delete_para(P[164]); R.delete_para(P[165])

R.edit(P[167], [
 ('rep', '(based on the ratio of such Lender\'s outstanding principal amount under its Note to the aggregate outstanding principal amount of all Notes)', '(based on such Lender\'s as-converted ownership of the Company\'s equity securities)'),
 ('rep', 'delivered at least five (5) Business Days prior to the expected closing date.', 'delivered within the response period set forth in Section 4.2 of the Investors\' Rights Agreement.'),
], comment=C('prorata', 'TERM SHEET CONFORMING (basis); COMPANY PROTECTIVE (timing)',
 'Basis: TS 6.3 (pro rata rights based on "as-converted ownership of the Company\'s equity securities"). The draft measured the share by Note principal, which gives a different answer. Conformed. The election window is also aligned to the IRA 4.2 response period so the bridge does not create a shorter, conflicting timetable for the same Qualified Financing.'))

R.edit(P[174], [('rep', 'The execution', 'Except for the consents and waivers listed on Schedule 9.1(c) (which the Company will obtain at or prior to the Closing), the execution')],
 comment=C('consents', CP,
 'Basis: IRA 4.1 (Major Investors\' right of first offer on "New Securities," which expressly includes convertible securities and warrants; the 4.1 exclusions do not clearly cover a convertible bridge from a Major Investor). IRA 2.3(c) and 2.3(h) also require Series A majority consent to parity securities and to debt over $500,000. Cascadia holds about 80% of the Series A and can deliver the consent. Polaris (712,000 Series A shares, a Major Investor) must waive its ROFO, or the Company must serve a 15-day Issuance Notice under IRA 4.2. Without these items the Company would be in breach at signing. Schedule 9.1(c) added. Priority 1 (timing; see memo).'))

R.edit(P[201], [], comment=C('email', 'CONFIRM',
 'Company to confirm. The notice email in this draft (lvasquez@meridianbio.com) does not match the IRA 7.3 notice address for Dr. Vasquez (lvasquez@meridian-bio.com). No change made pending confirmation.'))

# ---------- Article 10 ----------
R.edit(P[223], [
 ('rep', 'negotiation, preparation, due diligence, and execution of this Agreement and the other Transaction Documents', 'negotiation, documentation, and closing of the Loan'),
 ('rep', 'Fifty Thousand Dollars ($50,000)', 'Twenty-Five Thousand Dollars ($25,000)'),
 ('rep', 'be paid at the Closing by deduction from the Loan proceeds or, if not yet invoiced at the time of Closing, within thirty (30) days of receipt by the Company of an invoice from the Lender or Lender Counsel,',
   'be payable at the Closing by deduction from the Loan proceeds, against invoices delivered to the Company at least two (2) Business Days prior to the Closing Date,'),
], comment=C('expenses', TS,
 'Basis: TS 8.4 (reimbursement of reasonable, documented out-of-pocket legal fees "not to exceed $25,000 in the aggregate," payable at Closing). TS Section 10 makes 8.4 BINDING. The draft set a $50,000 cap, added "due diligence" to the scope, and allowed 30-day post-closing payment. Conformed to $25,000, the TS scope and payment at Closing. Because 8.4 is binding under the TS, this is the firmest position in the markup.'))

R.edit(P[226], [('rep', 'Indemnification', '[Reserved]')], comment=C('indemn', CP,
 'Basis: not in TS. Section 10.10 would require the Company to indemnify the Lender and all its affiliates for any breach of any covenant or obligation, plus any third-party claim relating to use of proceeds, surviving 18 months after repayment or conversion. A lender-only, uncapped indemnity is off-market for a bridge note and has no TS basis. Deleted in full. Fallback: indemnity limited to third-party claims arising from the Company\'s fraud or willful misconduct, capped at the Loan Amount, surviving 12 months.'))
R.delete_para(P[227])

# ---------- Exhibit A (Promissory Note) ----------
R.edit(P[274], [
 ('rep', 'eight percent (8%) per annum, compounded quarterly on the last Business Day of each calendar quarter, commencing June 30, 2025,', 'six percent (6%) per annum, simple interest, not compounded,'),
 ('rep', '360-day year', '365-day year'),
])
n3a = R.new_para_after(P[276], P[276], '**3A. Prepayment.** The Maker may prepay all or any portion of the outstanding principal and accrued and unpaid interest on this Note at any time, without premium or penalty, upon not less than fifteen (15) days\' prior written notice to the Holder. Any partial prepayment shall be applied first to accrued and unpaid interest and then to outstanding principal.')
R.edit(P[278], [('rest', '5. ', '**Unsecured.** This Note is unsecured. No lien or security interest in any asset of the Maker is granted under this Note or the Agreement.')])
R.edit(P[280], [('rest', '7. ', '[Reserved.]')], comment=C('exA7', CP,
 'Conforming to the deletion of default interest in Section 6.2 (not in TS). See that comment.'))

# ---------- Exhibit B (Warrant) and Annex 1 ----------
R.edit(P[290], [('rep_all', 'COMMON STOCK', 'SERIES A PREFERRED STOCK')])
for i in range(295, 343):
    txt = R.para_text(P[i])
    if 'Common Stock' in txt:
        R.edit(P[i], [('rep_all', 'Common Stock', 'Series A Preferred Stock')],
               comment=(C('exB', TS, 'Basis: TS 4 (Warrant Shares = Series A Preferred Stock). Conforming changes throughout Exhibit B and Annex 1 (warrant title, preamble, net-exercise formula, adjustments, subscription form). See comment on Section 4.1.') if i == 295 else None))
R.new_para_after(P[312], P[312],
 '**(d) Broad-Based Weighted Average Adjustment.** If the Company issues additional shares of capital stock, or securities convertible into or exercisable for capital stock (other than Exempted Securities), at a price per share less than the Exercise Price then in effect, the Exercise Price shall be reduced to the price determined by multiplying the Exercise Price by a fraction, (x) the numerator of which is the number of shares of capital stock of the Company deemed outstanding on a fully diluted basis immediately prior to such issuance plus the number of shares that the aggregate consideration received would purchase at the Exercise Price, and (y) the denominator of which is the number of shares of capital stock of the Company deemed outstanding on a fully diluted basis immediately prior to such issuance plus the number of shares actually so issued. "Exempted Securities" means (i) shares issued under the Company\'s Board-approved equity incentive plan, (ii) shares issued upon conversion or exercise of the Notes, the Warrants, or other securities outstanding on the Closing Date, and (iii) shares issued in a stock split or dividend for which an adjustment is made under Section 4(a).')

# ---------- Schedules ----------
R.edit(P[264], [('rep', 'Except as set forth above,', 'Except as set forth above and in the Investors\' Rights Agreement dated as of March 17, 2023 (including the rights of first offer under Article IV thereof and the board designation and consent rights under Article II and Section 2.3 thereof) and the Company\'s Voting Agreement,')],
 comment=C('capsched', CP,
 'Basis: Section 9.1(e) says there are no preemptive or similar rights except as scheduled. The IRA grants Major Investors rights of first offer (Art. IV), board designation rights (Art. II) and consent rights (2.3), and TS 6.2 refers to the Voting Agreement. Without scheduling these, the 9.1(e) representation would be untrue at signing. Company to confirm the full list against the complete IRA and Voting Agreement (only excerpts were reviewed).'))

sch_h = P[266]
s71h = R.new_para_after(P[267], P[266], 'SCHEDULE 7.1(a) — EXISTING INDEBTEDNESS')
s71 = R.new_para_after(s71h, P[267], '[To be provided by the Company prior to signing. IRA Schedule 2.3(h) reported no material indebtedness as of March 17, 2023; Company to confirm current balances, including any equipment financing and corporate card programs.]')
s91h = R.new_para_after(s71, P[266], 'SCHEDULE 9.1(c) — CONSENTS AND WAIVERS')
s91a = R.new_para_after(s91h, P[267], '1. Written consent of the holders of a majority of the outstanding Series A Preferred Stock under Sections 2.3(c) and 2.3(h) of the Investors\' Rights Agreement dated as of March 17, 2023, to the issuance of the Notes and the Warrants and the incurrence of indebtedness thereunder.')
s91b = R.new_para_after(s91a, P[267], '2. Written waiver by each Major Investor (as defined therein) of its right of first offer under Article IV of such Investors\' Rights Agreement with respect to the Notes, the Warrants, and the Conversion Shares and Warrant Shares issuable thereunder, to the extent applicable.')

# ---------- Finalize comments: order & numbering ----------
body_children = list(R.body)
for c in R.comments:
    c['pos'] = body_children.index(c['anchor'])
ordered = sorted(R.comments, key=lambda c: c['pos'])
n = 0
meta = []
for c in ordered:
    if c['cat'] is None:
        label = 'Note to draft'
    else:
        n += 1
        label = 'Comment %d' % n
    c['num'] = n if c['cat'] is not None else None
    c['label'] = label
    tag = '' if c['cat'] is None else ' [%s]' % c['cat']
    c['full'] = '%s%s: %s' % (label, tag, c['text'])
    meta.append({'key': c['key'], 'num': c['num'], 'cat': c['cat'], 'text': c['text']})
json.dump(meta, open('comments_meta.json', 'w'), indent=1, ensure_ascii=False)
for c in R.comments:
    pass

# ---------- Write document.xml ----------
R.save('out_document.xml')
# comments.xml
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
root = etree.Element(q('comments'), nsmap={'w': W_NS})
for c in ordered:
    ce = etree.SubElement(root, q('comment'))
    ce.set(q('id'), c['id']); ce.set(q('author'), AUTH); ce.set(q('date'), DATE); ce.set(q('initials'), 'FH')
    p = etree.SubElement(ce, q('p'))
    r = etree.SubElement(p, q('r'))
    etree.SubElement(r, q('annotationRef'))
    r2 = etree.SubElement(p, q('r'))
    t = etree.SubElement(r2, q('t')); t.text = c['full']
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
etree.ElementTree(root).write('out_comments.xml', xml_declaration=True, encoding='UTF-8', standalone=True)
print('comments:', len(R.comments), 'numbered:', n)
