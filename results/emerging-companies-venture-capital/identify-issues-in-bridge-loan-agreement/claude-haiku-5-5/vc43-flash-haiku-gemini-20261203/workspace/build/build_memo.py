import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from helpers import *
from docx.enum.section import WD_ORIENT

OUT = os.path.join(os.environ.get('OUTPUT_DIR', '/workspace/output'), 'bridge-loan-issue-memorandum.docx')

doc = Document()
sec = doc.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
sec.left_margin = sec.right_margin = Inches(0.7)
sec.top_margin = Inches(0.7); sec.bottom_margin = Inches(0.7)

st = doc.styles['Normal']
st.font.name = 'Calibri'; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.08
for name, size in (('Heading 1', 13), ('Heading 2', 11), ('Heading 3', 10)):
    h = doc.styles[name]
    h.font.name = 'Calibri'; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = NAVY
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    h.paragraph_format.space_before = Pt(10 if name == 'Heading 1' else 7)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

# header / footer
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
add_runs(hp, 'PRIVILEGED & CONFIDENTIAL \u2014 DRAFT FOR COUNSEL REVIEW', size=7.5, color=RGBColor(0x7F, 0x7F, 0x7F))
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_runs(fp, 'Greenfield Robotics, Inc. \u2014 Bridge Loan Issue Memorandum \u2014 Page ', size=8, color=RGBColor(0x7F, 0x7F, 0x7F))
add_page_number_field(fp)

def P(text, size=None, space_after=None, italic=False, align=None, indent=None):
    p = doc.add_paragraph()
    add_runs(p, text, size=size, italic=italic)
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if align: p.alignment = align
    if indent: p.paragraph_format.left_indent = Inches(indent)
    return p

def B(text, level=0, size=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.25 + 0.25 * level)
    p.paragraph_format.first_line_indent = Inches(-0.18)
    p.paragraph_format.space_after = Pt(3)
    add_runs(p, text, size=size)
    return p

def N(text):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    p.paragraph_format.space_after = Pt(3)
    add_runs(p, text)
    return p

# ---------------- Title block ----------------
t = doc.add_paragraph()
add_runs(t, 'MEMORANDUM', size=18, bold_all=True, color=NAVY)
t.paragraph_format.space_after = Pt(2)
P('Prioritized Issue Memorandum \u2014 Draft Bridge Loan and Security Agreement', size=11.5, space_after=8)

tb = doc.add_table(rows=0, cols=2)
tb.autofit = False
meta = [
    ('To', 'Dr. Priya Anand, Chief Executive Officer; Marcus Chen, Chief Financial Officer \u2014 Greenfield Robotics, Inc.'),
    ('Copy', 'Sarah Kessler, Esq., Ashworth & Bellamy LLP (Company counsel)'),
    ('From', 'Transaction review team (AI-assisted draft; for counsel review before any use with Lender or its counsel)'),
    ('Date', '[Insert date] \u2014 based on documents dated through June 30, 2025'),
    ('Re', 'Ridgeline Growth Credit Fund II, LP \u2014 $3,500,000 Bridge Loan and Security Agreement (Prescott Sinclair LLP draft, "dated as of July 15, 2025"): review against Company agreements, cap table and financial projections; prioritized issues and recommended revisions'),
]
for k, v in meta:
    r = tb.add_row()
    r.cells[0].width = Inches(0.8); r.cells[1].width = Inches(6.3)
    cell_text(r.cells[0], k, size=9.5, bold=True)
    cell_text(r.cells[1], v, size=9.5)
tb.autofit = False
tb.columns[0].width = Inches(0.8); tb.columns[1].width = Inches(6.3)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
pPr = p._p.get_or_add_pPr(); bdr = OxmlElement('w:pBdr'); bot = OxmlElement('w:bottom')
bot.set(qn('w:val'), 'single'); bot.set(qn('w:sz'), '8'); bot.set(qn('w:space'), '1'); bot.set(qn('w:color'), '1F3A5F')
bdr.append(bot); pPr.append(bdr)

# ---------------- 1. Bottom line ----------------
doc.add_heading('1. Bottom line', level=1)
P('**Do not sign the draft in its current form.** Tested against Greenfield\'s own Heartland equipment financing, the CEO employment agreement, the CFO\'s cap table and the CFO\'s projections, the draft would put the Company in default at or shortly after funding \u2014 on the draft\'s terms and on the CFO\'s own forecast. The principal findings:')
B('**Day-one default.** The Heartland equipment loan (about $102,000 outstanding, secured by three robot prototypes and lab equipment) breaches the draft\'s $25,000 debt cap and its no-other-liens covenant at closing. Negative-covenant breaches have no cure period (\u00a78.1(c)). The "no default" and officer\'s-certificate conditions (\u00a79.1(i), (k)) therefore cannot be satisfied as drafted.')
B('**Covenants the CFO\'s forecast says will fail.** The $300,000 monthly burn cap is exceeded in every forecast month, even after correcting a double-count in the CFO workbook. The $75,000 MRR milestone (December 31, 2025) is forecast at $40,000. The October 31, 2025 Series B deadline falls before the forecast Series B close (Q1 2026). Each is an Event of Default: the MRR and Series B triggers have no cure period, and the burn covenant has only a five-day period after Lender notice.')
B('**Default Conversion is the real economic exposure.** Any uncured Event of Default lets Ridgeline convert all Obligations (including the exit fee, default interest and costs) into Series A at $1.23455 per share \u2014 about 2.93 million shares: roughly 27% of the post-closing fully diluted capitalization on its own (about 30.5% with the warrant) and about 55% of the Series A class. The draft\'s own percentages are misstated. This provision should be deleted.')
B('**The CEO guaranty conflicts with the CEO\'s employment agreement.** Section 5 of that agreement expressly bars personal guaranties of bridge loans, makes any demand for one a material breach by the Company, and gives the CEO a Good Reason resignation right. Requiring the $875,000 guaranty (\u00a79.1(d)) is a closing problem and a key-person problem (\u00a78.1(f)).')
B('**Lender discretion is unbounded.** The Lender may amend the agreement without the Company\'s signature (\u00a712.3), declare a Material Adverse Change in its "sole discretion" (\u00a78.1(e)), and decline to fund unless diligence is satisfactory in its "sole and absolute discretion" (\u00a79.1(l)).')
B('**Cost is high.** Excluding the warrant, the Lender\'s all-in annualized return is roughly 23%; including the warrant\'s intrinsic value at an illustrative Series B price, roughly 53\u201356%. The exit fee also reaches conversion and acceleration, which the June 18, 2025 term sheet did not provide.')
B('**Document integrity problem.** Seven of the 13 files in the package belong to a different company, Tesseract Robotics, Inc. (San Francisco). We excluded them from the analysis (Section 2). They must be quarantined and the source of the mix-up identified before any comment goes to Prescott Sinclair.')
P('**Recommended position.** Make the Tier 1 items (Section 4) conditions to signing: delete Default Conversion; reset or remove the financial covenants and the Series B deadline to match the plan; mandatory conversion at a Qualified Financing; resolve Heartland by payoff or carve-out; delete the CEO guaranty; no unilateral amendment; no sole-discretion MAC or diligence walk right. Tier 2 economics and mechanics can then be traded against the items the term sheet already disclosed (rate, default rate, 25% warrant coverage, 30% conversion discount, 4% premium and make-whole).')
P('**Immediate actions (next five business days):** (1) Confirm the Company\'s document set and quarantine the Tesseract files. (2) CFO to rebuild the cash model with the draft\'s actual cash-interest, Heartland and covenant terms (Section 5). (3) Decide Heartland: payoff (notice must be delivered by about July 5 for a July 15 payoff under HEF \u00a72.6) or consent-based carve-out. (4) Confirm the Series A consent threshold and pro rata/ROFR rights from the Investors\' Rights Agreement, which is not in the file. (5) Board to take a position on the guaranty and covenants before the next call with Ridgeline; the CEO should not negotiate her own guaranty.', space_after=4)

# ---------------- 2. Scope ----------------
doc.add_heading('2. Scope, sources and document integrity', level=1)
P('We reviewed all 13 files supplied. Six are Greenfield documents and were relied on. Seven are Tesseract Robotics documents (different company, founders, investors, auditors and counsel) and were not relied on. The Greenfield-specific documents that the draft should be tested against are not all in the package: the Restated Certificate of Incorporation, the Investors\' Rights Agreement (IRA), the Voting and ROFR/Co-Sale agreements, the equity plan, the 409A report, the 2024 financial statements, the lease and the IP filings were not provided, and our conclusions about them rely on the CFO\'s summaries.')
make_table(doc, ['File', 'What it is', 'Use in this memo'], [
    ['bridge-loan-agreement-draft.docx', 'Ridgeline Growth Credit Fund II, LP / Greenfield Robotics, Inc. Bridge Loan and Security Agreement (Prescott Sinclair draft)', 'Document under review'],
    ['ridgeline-term-summary-email.eml', 'J. Hale (Ridgeline) to Dr. Anand, June 18, 2025: principal term summary and conditions precedent (non-binding by its terms)', 'Relied on (term sheet baseline)'],
    ['heartland-equipment-financing.docx', 'Heartland Equipment Finance, LLC, Agreement No. HEF-2024-03187 (Greenfield), $175,000, March 8, 2024', 'Relied on'],
    ['ceo-employment-agreement.docx', 'Greenfield Robotics / Dr. Priya Anand, amended and restated employment agreement, January 15, 2023', 'Relied on'],
    ['company-cap-table-summary.xlsx', 'Greenfield cap table (CFO, as of June 30, 2025), incl. option ledger, fully diluted summary, pro forma', 'Relied on'],
    ['company-financial-projections.xlsx', 'Greenfield P&L and cash flow projections (CFO, June 25, 2025)', 'Relied on (Section 5 corrections)'],
    ['bridge-loan-agreement.docx; convertible-note-form.docx', 'Tesseract Robotics convertible promissory note / Bridge Loan and Note Purchase Agreement form ($38M cap, 8%, 18 months)', 'Excluded \u2014 Tesseract'],
    ['series-a-spa-excerpt.docx', 'Tesseract Series A SPA (June 15, 2023; $1.20/share; Ridgeline Ventures Fund III, Canopy, Northpoint)', 'Excluded \u2014 Tesseract'],
    ['bank-credit-agreement-excerpt.docx', 'Tesseract / Pacific Horizon Bank revolving credit agreement (January 18, 2024)', 'Excluded \u2014 Tesseract'],
    ['warrant-agreement.docx', 'Tesseract bridge warrant form ($1.20 common warrant; full ratchet)', 'Excluded \u2014 Tesseract'],
    ['investor-email.eml', 'C. Albrecht (Ridgeline Ventures) to P. Narasimhan (Tesseract): $3.75M syndicate, ROFO request', 'Excluded \u2014 Tesseract'],
    ['capitalization-table.xlsx', 'Tesseract cap table (founders Narasimhan and Huang; 7,916,667 Series A)', 'Excluded \u2014 Tesseract'],
], widths=[2.1, 3.6, 1.4], size=8)
P('**Why this matters.** The Tesseract files are confidential to another company. Several share features that could be confused with Greenfield\'s (a "Bridge Loan" agreement title; the Ridgeline brand; a parallel $3.5\u20133.75M bridge). Any Greenfield rep or schedule that was checked against them would be wrong. Two recommendations follow: (a) quarantine the Tesseract files and find out how they came into this file, because Tesseract\'s confidentiality obligations may be engaged; and (b) confirm with Ridgeline that the Lender\'s entity and sponsor relationships are as stated in the draft (Ridgeline Growth Credit Fund II, LP, managed by Ridgeline Capital Management LLC), since a different Ridgeline entity is an investor in Tesseract. We have not assumed any affiliation between them.')
P('**Drafting provenance.** Several provisions appear to be carried over from a convertible-note structure: the subordination condition refers to SAFEs and convertible notes that Greenfield does not have (Section 4, H-4). Prescott Sinclair should be asked to confirm the source of the form.')
P('**Limitations.** This memo identifies issues and recommended positions. It is not a legal opinion. Points marked for counsel (usury, enforceability of default remedies, securities exemptions, 409A, tax) require confirmation by Ashworth & Bellamy and, where needed, specialist advisers.', italic=False)

# ---------------- 3. Key terms ----------------
doc.add_heading('3. Key terms: draft vs. term sheet vs. Company records', level=1)
make_table(doc, ['Term', 'Draft (Prescott Sinclair)', 'June 18 term sheet', 'Company record / comment'], [
    ['Principal / net proceeds', '$3,500,000; net $3,412,500 after 2.5% fee (\u00a73.1, 3.4)', 'Same', 'Cash at June 30: $620,000; July gross burn ~$343,500 (CFO). Runway without loan ~1.8 months.'],
    ['Interest', '14% compounding monthly; cash-pay monthly from Aug 15, 2025 (\u00a73.2)', '14%; conversion of "accrued but unpaid interest"', 'CFO model assumes PIK. Cash-pay adds ~$40,833/month not in the model.'],
    ['Default rate', '19% compounding, automatic on any EoD (\u00a73.3)', '19%', 'Effective ~20.75%/yr; applies to all amounts from the EoD date.'],
    ['Maturity', 'April 15, 2026 (\u00a73.6)', '9 months', 'Payoff ~$3.99M (CFO model, with PIK). No funded source absent Series B.'],
    ['Origination / Exit fee', '2.5% ($87,500); 3.0% ($105,000) at maturity, prepayment, conversion or acceleration (\u00a73.5)', 'Exit fee at maturity or prepayment only', 'Draft extends exit fee to conversion and acceleration.'],
    ['Prepayment', 'Lockout to Jan 15, 2026; 4% premium + exit fee + make-whole to maturity; 30-day irrevocable notice (\u00a73.7)', 'After 6 months: 4% premium + exit fee + make-whole', 'Disclosed. At Jan 15, 2026 prepayment costs $367,500 (10.5% of principal) before accrued interest.'],
    ['Warrant', '354,389 Series A at $2.4691; 10-year; coverage 25% of principal (\u00a74.1)', '25% coverage, Series A, 10 years', 'Correct share count is **354,380** (875,000 \u00f7 2.4691). Series A authorized unissued: 570,000.'],
    ['Conversion (QF)', 'Lender option only; 70% of Series B price; $8M minimum; 20 BD notice + 15 BD election (\u00a74.2)', 'Lender election; 30% discount; $8M', 'Lender may decline and keep loan outstanding; prepayment locked out until Jan 15, 2026.'],
    ['Default Conversion', '$1.23455/share (50% of Series A price) on any uncured EoD, incl. exit fee and default interest (\u00a74.3, 8.2(d))', 'Not mentioned', 'Not in term sheet. Deletion recommended (C-1).'],
    ['Series B deadline', 'Oct 31, 2025; EoD with no cure (\u00a78.1(g))', 'Oct 31, 2025 ("alignment mechanism")', 'CFO plan: term sheet Dec 2025; close Q1 2026.'],
    ['Burn / Cash / MRR', 'Burn \u2264 $300K/mo; cash \u2265 $400K (monthly test, preamble says "at all times"); MRR \u2265 $75K by 12/31/2025 (\u00a77.2)', 'Same, with cash "at all times"', 'CFO: burn FAIL every month; MRR Dec-25 $40K; cash passes.'],
    ['Personal guaranty', 'Dr. Anand, 25% ($875,000), absolute guaranty of payment (\u00a79.1(d), Exh. D)', 'Disclosed (item 5)', 'Prohibited by CEO agreement \u00a75.1\u20135.2; breach = Good Reason (\u00a77.3(e)).'],
    ['Consents', '100% of Series A consent (\u00a79.1(c)); subordination of Tallgrass and Silo (\u00a79.1(b))', '100% Series A; subordination of SAFEs/notes', 'CFO notes: IRA \u00a73.2 requires majority of Preferred for debt >$250K (IRA not in file). No SAFEs or notes exist.'],
    ['Board', 'Observer (\u00a77.1(b)); automatic Lender board seat on any EoD (\u00a78.2(c))', 'Observer not mentioned in summary', 'Board seat not in term sheet.'],
    ['Liens', 'First-priority lien on all assets incl. IP (\u00a75.1; "Collateral" \u00a71.1)', 'First-priority lien on all assets', 'Heartland holds first-priority lien on specified equipment (Heartland Sched. A).'],
], widths=[1.15, 2.35, 1.6, 2.2], size=7.8)

# ---------------- 4. Issue register ----------------
doc.add_heading('4. Prioritized issue register', level=1)
P('Tiers: **Tier 1** items should be resolved before signing; several are closing blockers. **Tier 2** items are high-value and should be fixed before signing. **Tier 3** items are negotiable and tradeable. **Tier 4** items are clean-up. "Fallback" states the minimum we would accept if the primary position is refused; it is not a recommended opening position.', size=9)

doc.add_heading('Tier 1 \u2014 Critical (closing blockers and structural risks)', level=2)
tier_table(doc, 'T1', [
    ['C-1', '\u00a74.3; \u00a78.2(d); \u00a71.1 "Conversion Price" (b); \u00a73.5(d)',
     ['**Default Conversion.** On any EoD not cured (or immediately, where no cure period exists) the Lender may convert all Obligations \u2014 principal, default interest, exit fee "and all other amounts" \u2014 into Series A at $1.23455 (50% of $2.4691). Several EoDs are ones the Company\'s own forecast breaches (C-2).',
      '- Illustration: $3,622,500 \u00f7 $1.23455 = **2,934,268** shares (draft says 2,935,085). Including the $105,000 exit fee, which \u00a74.3 says is included, gives ~3.02M shares.',
      '- Effect: ~27.2% of fully diluted alone; **30.5%** with the 354,380 warrant shares (the draft says 27.2% "together with" the warrant, which is wrong). Lender would hold ~**55%** of the Series A class (57.5% with warrant), i.e., control of Series A class votes.',
      '- Series A liquidation preference on the converted shares \u2248 **$7.25M** against a ~$3.6M claim.',
      '- Series A authorized unissued shares: 570,000 today; 215,620 after the warrant. Default Conversion would need a charter amendment. Anti-dilution triggers for the warrant (\u00a74.1) and, likely, the Series A (charter not reviewed).'],
     ['Delete \u00a74.3 and \u00a78.2(d), and the Default Conversion limb of "Conversion Price". Remedies on default should be acceleration plus UCC rights, which the lien already supports.'],
     ['Only if the Lender insists: (i) trigger limited to uncured payment default, 60 days after written notice; (ii) converted amount = principal + accrued interest only (no exit fee, default interest or costs); (iii) price not below Series A OIP ($2.4691); (iv) liquidation preference per share equal to conversion price; (v) 19.9% fully diluted ownership cap; (vi) no class-vote or board rights attached to converted shares.']],
    ['C-2', '\u00a77.2(a)\u2013(c); \u00a78.1(d), (g), (m); \u00a79.1(i), (k); "Maximum Burn Rate"; "Revenue Milestone"',
     ['**Financial covenants and deadlines are not achievable on the Company\'s own forecast.**',
      '- **Burn.** The CFO workbook marks the $300K covenant FAIL in every month, Jul-25 to Apr-26. After correcting the S&M double-count (Section 5), net burn is still $302K\u2013$313K each month Aug-25 to Mar-26. With the draft\'s cash interest and actual Heartland payments it is $344K\u2013$356K. Remedy under \u00a78.1(d) is 5 days after Lender notice; there is no equity cure.',
      '- **MRR.** Forecast Dec-25 MRR is $40K against $75K; $75K is reached only in Mar-26. \u00a78.1(m) has no cure.',
      '- **Series B.** \u00a78.1(g) deadline Oct 31, 2025. CFO forecast: term sheet Dec 2025, close Q1 2026. The CFO workbook itself says covenant modifications should be negotiated before closing.',
      '- **Certificates.** The closing officer\'s certificate (\u00a79.1(k)) would state no default or potential default. On the Company\'s own numbers that statement would be inaccurate when given.'],
     ['- **Burn:** delete. Use monthly reporting plus a minimum cash covenant ($400K, tested monthly; the forecast passes). If a burn test stays: set at plan plus \u226515% headroom, quarterly on a trailing-three-month basis, with an equity cure; define "net cash used" to exclude financing flows and any PIK interest.',
      '- **MRR:** delete \u00a77.2(c) and \u00a78.1(m). If kept: first test no earlier than June 30, 2026 (forecast May-26 MRR is $95K), with a 30-day cure.',
      '- **Series B:** replace the EoD with a covenant to use commercially reasonable efforts to close a Qualified Financing by March 31, 2026, extendable by 60 days if a term sheet is signed. Missing it is not an EoD by itself.'],
     ['Accept a Series B deadline of February 28, 2026, extendable to maturity, plus the minimum cash covenant only.']],
    ['C-3', '\u00a71.1 (Permitted Indebtedness, Permitted Liens, Collateral); \u00a75.1, 5.3; \u00a76.2; \u00a76.9; \u00a77.3(a), (b); \u00a78.1(c), (j); \u00a79.1(f); Sch. 1, 3',
     ['**Heartland equipment financing is in breach at closing.** Heartland Agreement HEF-2024-03187: $175,000, 7.25%, 36 months, $5,415.28/month, maturity March 8, 2027. Heartland holds a first-priority lien on seven Schedule A items: three AWR robot prototypes (GR-AWR3-0017, -0022; GR-AWR4-0003), Keyence CV-X, Mitutoyo CMM, UR5e and lab equipment. UCC-1 Iowa No. 20240311-0042871.',
      '- Heartland \u00a75.5 and \u00a77.2 prohibit any other lien on that Collateral; breach is an EoD after 30 days\' notice (\u00a78.2).',
      '- Balance: about **$102,000** after 16 payments (amortization estimate; draft Sch. 1 says ~$140,000).',
      '- Draft: (i) Heartland debt exceeds the $25K cap in \u00a77.3(a) and is not Permitted Indebtedness; (ii) its lien is not a Permitted Lien (\u00a77.3(b)); (iii) \u00a75.1 grants a lien on "all equipment"; (iv) the "first-priority" rep in \u00a75.3 is untrue; (v) the UCC search condition (\u00a79.1(f)) fails; (vi) \u00a76.9 says "two" prototypes; Schedule A lists three. Breach of \u00a77.3 is an EoD with no cure (\u00a78.1(c)).',
      '- Heartland \u00a74.5/\u00a77.4 (location) conflicts with the landlord-waiver access and removal rights in \u00a79.1(e).'],
     ['**Preferred: pay off Heartland at closing** from proceeds. HEF \u00a72.6 permits prepayment without premium on 10 days\' written notice (notice by about July 5 for July 15). Obtain a payoff letter and UCC-3 termination; the cost (~$102K) is less than the cost of a negotiated consent.',
      '**Alternative: carve-out.** Add Heartland debt (original principal $175,000, as reduced) to Permitted Indebtedness and its lien to Permitted Liens; exclude Heartland Collateral from the Lender\'s Collateral or make the Lender\'s lien junior to it; obtain Heartland\'s written consent and acknowledgment as a closing deliverable. Correct \u00a76.9 and Schedule 1.'],
     ['If neither can be done by closing, do not close on a representation that the lien is "first-priority". Obtain the Heartland consent letter as a condition.']],
    ['C-4', '\u00a71.1 "Personal Guaranty"; \u00a79.1(d); Exh. D; \u00a78.1(f)',
     ['**Personal guaranty from Dr. Anand conflicts with her employment agreement.** $875,000 (25% of principal), absolute and unconditional guaranty of payment, with waiver of suretyship defenses.',
      '- CEO Agreement \u00a75.1: the Executive shall not be personally liable for "bridge loans, convertible debt instruments"; the Company "shall not require Executive to ... provide personal guarantees".',
      '- \u00a75.2: any requirement is a material Company breach and entitles the Executive to Good Reason (\u00a77.3(e)). Good Reason severance is six months\' base ($105,000), six months\' COBRA and vesting acceleration (\u00a77.2); full acceleration applies within 12 months after a Change of Control (\u00a78).',
      '- A Good Reason resignation would trigger \u00a78.1(f) (Key Person EoD), then Default Conversion (C-1).',
      '- Term sheet item 5 disclosed the guaranty. That does not cure the conflict: \u00a75.2 requires an independent, voluntary written consent of the CEO, and a Board decision on which the CEO is interested.'],
     ['Delete the Personal Guaranty definition, \u00a79.1(d), Exhibit D and references in \u00a7\u00a78.1, 9.1(a), 9.1(k) and "Obligations". Company response: the Company cannot accept a personal guaranty of its CEO under her employment agreement.'],
     ['Not recommended. If Ridgeline needs comfort: a capped "bad-boy" carve-out (fraud, willful misapplication of Collateral or proceeds) only, never a payment guaranty; entered only after the CEO has separate counsel, a disinterested Board approves, and the Company\'s reimbursement or indemnity to her is approved under the \u00a77.3(i) carve-out. Not a closing condition.']],
    ['C-5', '\u00a712.3; \u00a71.1 "Material Adverse Change"; \u00a78.1(e); \u00a77.1(c); \u00a79.1(l)',
     ['**Lender discretion.**',
      '- \u00a712.3: amendments and waivers need only the Lender\'s signature, and the Borrower\'s consent is required only for principal increases. Rate, maturity, EoD triggers and Default Conversion could be changed without the Company.',
      '- MAC: "sole discretion"; includes "prospects" and "value of the Collateral"; an EoD (\u00a78.1(e)) with acceleration and default conversion. \u00a77.1(c) requires notice of any event that "could reasonably be expected to constitute" a MAC within two Business Days.',
      '- \u00a79.1(l): diligence "satisfactory ... in its sole and absolute discretion". This is a funding walk right, and the Company has roughly six weeks of cash. The term sheet said only "satisfactory completion of ... due diligence".'],
     ['- Amendments and waivers effective only if signed by both parties.',
      '- Delete the MAC EoD. If retained: an objective test ("material adverse effect on the Borrower\'s ability to pay the Obligations when due"), excluding prospects and projections; determined by the arbitrator, not the Lender; acceleration only, no Default Conversion.',
      '- Delete \u00a77.1(c) or limit it to listed events (litigation, IP claims, loss of key customers or Heartland collateral).',
      '- Complete diligence before signing. Delete \u00a79.1(l) or limit it to pre-signing deliverables.'],
     ['If the MAC EoD must remain: 30-day cure through financing, and no default conversion or board-seat consequence.']],
    ['C-6', '\u00a74.2; \u00a73.5(c); \u00a77.3(f); \u00a73.7(a); "Qualified Financing"; "Series B Financing Deadline"',
     ['**The Series B mechanics work against the Series B.**',
      '- Conversion is at the Lender\'s election only (\u00a74.2). If the Lender declines, the loan stays outstanding to April 15, 2026, and prepayment is barred until January 15, 2026 (\u00a73.7(a); void if attempted). A Q4 2025 Series B therefore cannot retire the loan.',
      '- Timing: 20 Business Days\' pre-closing notice plus 15 Business Days for the Lender to elect, i.e., about six weeks.',
      '- \u00a77.3(f) bars any equity issuance without Lender consent, including the Series B itself and any option-pool increase. The pool has only 450,000 shares available (430,000 per the option ledger; Section 6).',
      '- Exit fee of $105,000 is payable in cash on conversion (\u00a73.5(c)).'],
     ['- **Mandatory conversion** of all principal and accrued interest at the closing of a Qualified Financing (\u2265$8M) at 70% of the Series B price, into the Series B class or a shadow series whose liquidation preference per share equals the conversion price (so the aggregate preference equals the amount converted).',
      '- Exit fee not payable on conversion. Prepayment permitted at any time after a Qualified Financing closes, with no premium or make-whole.',
      '- Shorten notice to 5 Business Days. Carve out Qualified Financing securities, a Board-approved option-pool increase and option grants from \u00a77.3(f).'],
     ['Lender election retained but exercisable within 5 Business Days; no exit fee; if the Lender declines, the Company may prepay within 30 days after the financing without premium or make-whole, notwithstanding the lockout.']],
    ['C-7', '\u00a73.5; \u00a73.7(b), (d); \u00a73.3; \u00a74.1; "Warrant Shares"',
     ['**Economics beyond the term sheet.** Some items (rate, default rate, premium, make-whole, 25% warrant) were disclosed, so they are negotiable asks rather than reopenings. Others were not.',
      '- Exit fee at conversion and acceleration (\u00a73.5(c), (d)): not in the term sheet.',
      '- Prepayment stack (\u00a73.7(d)): 4% premium ($140,000) + exit fee ($105,000) + make-whole ($122,500 at Jan 15, 2026) = **$367,500 (10.5%)** before accrued interest. If prepaid at month six, the all-in return to the Lender is roughly 46% a year (PIK basis).',
      '- Default rate of 19%, compounding monthly, automatic on any EoD (\u00a73.3): effective ~20.75%.',
      '- Warrant: 354,380 Series A shares at $2.4691. Intrinsic value at an illustrative Series B price of $4.46\u2013$4.67 is about **$0.70\u2013$0.78M**, which is 20\u201322% of the principal.'],
     ['- Exit fee payable only at maturity or in cash on payoff (not on conversion or acceleration).',
      '- Prepayment premium stepped down (e.g., 2% if prepaid between months 6 and 9; zero after a Qualified Financing) and make-whole deleted (or limited to two months\' interest).',
      '- Default rate: +2 points over the Interest Rate, not compounding, applicable only to overdue amounts after written notice.',
      '- Warrant coverage stepped down to 10\u201315%, or falls away if the loan is repaid or converted within six months of closing.'],
     ['Accept the term-sheet exit fee (maturity/prepayment), 4% premium and the 25% coverage if the Tier 1 items are fixed. These are the items with the least leverage; spend it on Tier 1 and Tier 2.']],
], widths=(0.45, 0.95, 2.45, 2.0, 1.25))

doc.add_heading('Tier 2 \u2014 High (fix before signing)', level=2)
tier_table(doc, 'T2', [
    ['H-1', '\u00a73.2; \u00a71.1 "Interest Rate"; \u00a73.3',
     ['**Cash-pay vs accrual.** \u00a73.2 requires monthly cash interest (~$40,833/month) from August 15, 2025. The term sheet converts "accrued but unpaid interest"; the CFO model assumes PIK ($385K accrued by maturity). Cash-pay is not in the CFO cash model and would add ~$367K of outflows through April 2026 (simple basis). Interest "compounding monthly" is inconsistent with monthly cash payment.'],
     ['Interest accrues (PIK), compounds monthly and is payable on maturity, prepayment or conversion. This matches the term sheet\'s language and the CFO model.'],
     ['If cash-pay is required: interest-only from the Qualified Financing closing, or cash-pay from month four with an express exclusion from the burn covenant.']],
    ['H-2', '\u00a74.1; \u00a71.1 "Warrant Shares"; Exh. A, B',
     ['**Warrant arithmetic and forms.** $875,000 \u00f7 $2.4691 = 354,380.1, i.e., **354,380** shares, not 354,389. The error recurs in \u00a7\u00a71.1, 4.1, Exhibit A and B and in the CFO workbook (post-warrant fully diluted should be 7,854,380). Exhibit B (form of warrant) and Exhibit C (IP security agreement) are placeholders.'],
     ['Correct throughout. Attach the warrant form before signing (not at closing). Confirm the net-exercise formula, the anti-dilution mechanics (\u00a74.1 is broad-based weighted average; Exh. B says the same) and the identity of any designee.'],
     ['\u2014']],
    ['H-3', '\u00a76.2(c); \u00a76.3; \u00a79.1(c); Exh. A',
     ['**Series A consents and pre-emptive rights.** \u00a79.1(c) requires 100% of Series A. CFO notes say IRA \u00a73.2 requires a majority of Preferred for debt over $250K. Tallgrass alone holds 69% of Series A (1,680,000 of 2,430,000), and Silo alone 31%. IRA \u00a74.1 gives pro rata rights and the ROFR is listed in the diligence list. The Lender\'s warrant and any conversion shares may be "New Securities". The draft says no consents are needed other than UCC filings (\u00a76.2(c)) and that no pre-emptive rights exist other than as on Exhibit A (\u00a76.3). Both are inaccurate if these rights apply.'],
     ['- CP: consent of the Requisite Holders under IRA \u00a73.2, plus written waivers from Tallgrass and Silo of pro rata, ROFR and notice rights for the warrant, the warrant shares and conversion shares.',
      '- Correct \u00a76.2(c) and \u00a76.3 and list the investor rights on a disclosure schedule.'],
     ['If 100% consent is retained, obtain a separate written consent from Silo at signing. Confirm the IRA and charter thresholds before accepting either figure.']],
    ['H-4', '\u00a71.1 "Subordination Agreements"; \u00a79.1(b); \u00a76.9',
     ['**Subordination condition does not fit Greenfield.** It requires Tallgrass and Silo to subordinate "SAFE agreements, convertible note obligations, or other rights to receive payment". Greenfield has no SAFEs or convertibles (\u00a76.9, Schedule 1, cap table). Series A holders are equity holders with no claim to payment that could be subordinated.'],
     ['Delete. Replace with the consents and waivers in H-3. The Company\'s no-senior-debt covenant (\u00a77.3(a)) already covers the Lender\'s concern.'],
     ['\u2014']],
    ['H-5', '\u00a77.1(a)\u2013(c); \u00a78.1(b), (f), (h), (i), (j), (k); \u00a78.2(c); \u00a77.1(b)',
     ['**EoD and information mechanics.**',
      '- Affirmative covenant breaches: EoD five days after the Company becomes aware, with no notice required (\u00a78.1(b)).',
      '- Monthly statements in 15 days (\u00a77.1(a)(i)); audit in 90 days (\u00a77.1(a)(ii)). Heartland allows 120 days.',
      '- Key Person (\u00a78.1(f)): any cessation as CEO, including Board-initiated removal, death or disability, is an immediate EoD with no cure.',
      '- Reps "false ... in any material respect" in any document furnished: no cure (\u00a78.1(h)).',
      '- Threatened written litigation above $100K, regardless of merit (\u00a78.1(i)); judgments above $50K (\u00a78.1(k)).',
      '- Cross-default to any agreement "involving financial obligations", including leases (\u00a78.1(j)).',
      '- Automatic board seat with full voting rights on any EoD (\u00a78.2(c)); observer receives all Board materials including privileged and conflicted matters (\u00a77.1(b)).'],
     ['- Covenant breaches: 30 days after written notice. Reps: materiality plus 30-day cure.',
      '- Monthly statements in 30 days; audit in 120 days (align with Heartland and the IRA).',
      '- Key Person: 90 days to appoint a successor reasonably acceptable to the Lender (not unreasonably withheld); carve out death and disability (120 days).',
      '- Litigation: $250K and actually filed or served. Judgments: $250K unbonded for 60 days.',
      '- Cross-acceleration of indebtedness over $100K only; exclude leases and ordinary-course contracts.',
      '- Delete the board seat. Observer excluded from privileged, conflicted and bridge-related sessions; subject to exclusion rights; any Board change to be made in accordance with the IRA.'],
     ['If a board seat must stay: triggered only by an uncured payment default continuing 60 days after notice; designee subject to the same confidentiality and conflict-recusal rules as directors.']],
    ['H-6', '\u00a77.3(a), (c), (g), (h), (i), (j), (f)',
     ['**Negative covenants are over-broad.**',
      '- Hiring (\u00a77.3(g)): any hire or contractor above $150K needs Lender consent in its sole discretion. The CEO\'s base is $210K, and the Series B hiring plan needs consent. The list of current staff over $150K has not been provided.',
      '- Affiliate covenant (\u00a77.3(i)) covers "any stockholder" (Tallgrass and Silo), blocking ordinary dealings and the consents in H-3.',
      '- Equity (\u00a77.3(f)) and dividends/repurchases (\u00a77.3(c)): repurchases of unvested stock at cost from departing staff are restricted.',
      '- Capex cap of $75K per quarter (\u00a77.3(j)); "change in business" (\u00a77.3(h)) could catch field trials and pilots.'],
     ['- Existing employees and Board-approved budget hires carved out of \u00a77.3(g).',
      '- Affiliate covenant limited to Affiliates other than stockholders; arm\'s-length exception; Series A participation in any bridge expressly permitted.',
      '- Repurchases of unvested stock carved out; field trials, pilots and new customer contracts permitted.',
      '- Capex threshold raised or set by the annual budget. CFO to confirm no material capex is planned.'],
     ['\u2014']],
    ['H-7', '\u00a710.1; \u00a710.2; \u00a712.8; \u00a712.9; \u00a79.1(m)',
     ['**Indemnity and expense scope.** The Company indemnifies the Lender for "any Event of Default", for the Lender\'s own enforcement, and for "any third-party claims arising out of ... the Borrower\'s business", surviving three years. The only carve-out is the Lender\'s gross negligence or willful misconduct \u2014 not its breach or bad faith. Lender costs are payable "whether or not the Loan closes" (\u00a79.1(m), \u00a712.8). The consequential-damages waiver protects only the Lender.'],
     ['Indemnity limited to third-party claims arising from the Loan Documents; exclude the Lender\'s breach, negligence, bad faith and gross negligence or willful misconduct; delete the EoD and enforcement prongs. Lender counsel fees capped pre-closing at $[\u25cf] and otherwise reasonable and documented; payable only if the Loan closes. Make the consequential-damages waiver mutual.'],
     ['\u2014']],
    ['H-8', '\u00a79.1(j); \u00a76.4; \u00a76.5; \u00a76.6; \u00a76.11; Sch. 2',
     ['**Reps and legal opinion.**',
      '- \u00a79.1(j): a no-conflicts opinion from Ashworth & Bellamy cannot be given while the Heartland and Series A consent issues stand.',
      '- \u00a76.4: FY2024 statements are unaudited. Ridgeline\'s request list asks for audited or reviewed FY2023 and FY2024 statements (Crossfield). \u00a77.1(a)(ii) requires an audit within 90 days. Confirm the audit timetable.',
      '- \u00a76.11: the 409A valuation (October 15, 2024; $1.85) predates the bridge. The bridge (a $2.4691 warrant and a $1.23455 default price), the Series B pricing (~$4.5) and grants at $1.85 since October 2024 are material events that can make the valuation unreliable. Obtain a bring-down before closing.',
      '- \u00a76.6 and Sch. 2: the CEO\'s invention assignment (CEO Agmt \u00a74.2) covers her inventions only. CTO Dr. Ravi Venkatesh and other inventors need confirmatory assignments. Patent numbers and dates are blank.'],
     ['- Opinion limited to Delaware corporate existence, authority and enforceability, with customary exceptions.',
      '- Knowledge and materiality qualifiers; disclosure schedules for litigation, consents, investor rights and Heartland.',
      '- Confirmatory IP assignments recorded with the USPTO before the IP Security Agreement. Complete Schedule 2.',
      '- 409A bring-down obtained before closing; rep qualified accordingly.'],
     ['\u2014']],
    ['H-9', 'Missing; \u00a712.5; \u00a712.11',
     ['**Securities provisions.** The draft has no Lender representations on accredited status, investment intent or restricted securities for the warrant and conversion shares, and no legends. \u00a712.5 permits free assignment. Issuing Series A to the Lender requires an exemption (e.g., Section 4(a)(2) or Rule 506(b)) and state filings. \u00a712.11 allows disclosure to prospective investors only, not to Heartland, the landlord, existing stockholders (needed for consents) or auditors.'],
     ['Add Lender representations (accredited investor; investment intent; restricted securities); legends; transfer restrictions on the warrant and shares; Company to make Form D and state filings. Add confidentiality carve-outs for consents, Heartland, the landlord and auditors.'],
     ['\u2014']],
    ['H-10', '\u00a71.1 "Collateral"; \u00a75.1\u20135.2; \u00a79.1(e), (f), (g)',
     ['**Collateral scope and perfection.**',
      '- Two inconsistent "Collateral" definitions: \u00a71.1 (all assets, including commercial tort claims) and \u00a75.1 (a list). Both sweep in Heartland\'s equipment (C-3).',
      '- Landlord waiver (\u00a79.1(e)) depends on a third party; the lease is not in the file; the waiver\'s removal rights conflict with the Heartland location covenant.',
      '- Delaware filing perfects (a registered organization is located in its state of organization). The Iowa filing is unnecessary but harmless.',
      '- IP Security Agreement recording at the USPTO and Copyright Office is a closing deliverable (\u00a79.1(g)); the form is not attached. Commercial tort claims require specific description to be effective.'],
     ['One Collateral definition. Exclude Heartland Collateral and assets subject to Permitted Liens. Landlord waiver as a 60-day post-closing covenant; Lender access on reasonable notice and subject to Heartland. No deposit account control agreement. IP security agreement recorded post-closing, with the form attached.'],
     ['\u2014']],
], widths=(0.45, 0.95, 2.45, 2.0, 1.25))

doc.add_heading('Tier 3 \u2014 Medium (negotiate)', level=2)
tier_table(doc, 'T3', [
    ['M-1', '\u00a712.1; \u00a712.2',
     ['NY governing law; JAMS arbitration in San Francisco; prevailing-party fees; no injunctive carve-out for the Borrower and no express carve-out for the Lender\'s enforcement. Company is a Delaware corporation headquartered in Iowa; the Heartland and CEO agreements are governed by Iowa law. Usury: the all-in cost (~23% before warrant; ~20.75% default rate) should be reviewed under the governing law (counsel to confirm).'],
     ['Neutral or Delaware seat; equitable-relief carve-out for both parties; counsel to confirm usury analysis before signing.'],
     ['\u2014']],
    ['M-2', '\u00a712.5',
     ['Lender may assign or participate freely, with notice within 10 Business Days.'],
     ['Consent (not unreasonably withheld) except to Affiliates and funds; no assignment to competitors; compliance with securities laws; notice within five Business Days.'],
     ['\u2014']],
    ['M-3', '\u00a73.7(a), (b)',
     ['30 days\' irrevocable prepayment notice; prepayment in whole only; lockout ends "through and including January 15, 2026" (ambiguous on January 15).'],
     ['Conditional notice (5 Business Days) that may be tied to a Qualified Financing closing; partial prepayment on conversion or a Series B; clear lockout end date.'],
     ['\u2014']],
    ['M-4', '\u00a71.1 "MRR"; \u00a77.2(c)',
     ['Unclear whether the milestone is met in any month or in the month ending December 31. MRR excludes non-recurring revenue. The CFO\'s MRR equals total revenue, and hardware cost is 30% of revenue \u2014 suggesting hardware sales, which may not qualify as "recurring" under the draft.'],
     ['Define: MRR in any calendar month ending on or before December 31, 2025. CFO to produce contract-level MRR support before any milestone is accepted.'],
     ['\u2014']],
    ['M-5', '\u00a77.2 preamble; \u00a77.2(a)',
     ['Preamble requires compliance "at all times"; (a) tests monthly; the term sheet said "at all times".'],
     ['Monthly test only; define "unrestricted cash" to exclude amounts held for payroll taxes and in-transit items.'],
     ['\u2014']],
    ['M-6', '\u00a77.1(a)(iv)',
     ['Lender may request "such other financial or operational information" at any time, including pipeline and headcount data.'],
     ['Reasonable requests, no more than monthly, with confidentiality for competitively sensitive data.'],
     ['\u2014']],
    ['M-7', '\u00a77.1(d); \u00a76.10',
     ['Insurance "in amounts satisfactory to the Lender".'],
     ['Specify D&O at $5M (as in the CEO agreement \u00a73.4, 6.3) and the Company\'s existing general liability, property and workers\' comp limits.'],
     ['\u2014']],
    ['M-8', '\u00a73.4; \u00a73.5',
     ['Origination and exit fees "fully earned on the Closing Date" and non-refundable "under any circumstances", even if funding never occurs.'],
     ['Fees earned only on funding; origination fee netted from proceeds; exit fee payable only at its trigger.'],
     ['\u2014']],
], widths=(0.45, 0.95, 2.45, 2.0, 1.25))

doc.add_heading('Tier 4 \u2014 Clean-up (factual and drafting corrections)', level=2)
make_table(doc, ['Draft \u00a7', 'Current text', 'Correct / action'], [
    ['\u00a71.1 "Warrant Shares"; \u00a74.1; Exh. A, B', '354,389 shares; post-warrant 7,854,389', '354,380; post-warrant 7,854,380'],
    ['\u00a74.3 illustration', '2,935,085 shares; "27.2%" together with warrant', '2,934,268 shares; 27.2% is the default shares alone; 30.5% with warrant'],
    ['\u00a76.3(c) option pool', '870,000 granted; 450,000 available', 'Option ledger: 26 grants totaling **890,000** (500,000 at $0.85; 305,000 at $1.10; 85,000 at $1.85); available **430,000**. CFO summary shows 465,418 vested and 404,582 unvested; ledger shows 445,418 and 444,582. Fully diluted total (7,500,000) is unchanged.'],
    ['\u00a76.9; Sch. 1', 'Heartland balance "approximately $140,000"', 'About $102,000 on the 36-month schedule (confirm by payoff letter).'],
    ['\u00a76.9; Sch. 1; Exh. A', 'Heartland: "two (2) robot prototypes"', 'Three robot prototypes (AWR-3 x2, AWR-4 x1) plus Keyence, Mitutoyo, UR5e and lab equipment (Heartland Sched. A, total $175,000).'],
    ['\u00a76.3; CEO Agmt \u00a73.3; cap table', 'CEO agreement: Executive "holds stock options"; plan is the "2021 Equity Incentive Plan"', 'Cap table shows no options for Dr. Anand; plan is described as the "2023" plan (adopted Jan 15, 2023). Confirm plan name, adoption date and the CEO\'s holdings.'],
    ['\u00a76.3 Exh. A', 'Holders listed; no investor rights', 'List Series A pro rata/ROFR/co-sale and board-designation rights from the IRA and related agreements.'],
    ['Sch. 2', 'Patent and application numbers "[to be inserted]"; trademark number blank', 'Complete from USPTO records before signing; include chain-of-title.'],
    ['Exh. B, C, D', '"[Full form ... to be attached]"', 'Attach before signing; review the IP security agreement and any guaranty against this memo.'],
    ['Cover; TOC', '"Right-click to update Table of Contents"', 'Update or remove.'],
    ['\u00a71.2(i)', '"calculation of all time periods ... governed by applicable law"', 'Specify business-day conventions; delete if redundant.'],
], widths=[1.6, 2.4, 3.1], size=8)

# ---------------- 5. Financial projections ----------------
doc.add_heading('5. Financial projections: findings and corrections', level=1)
P('The CFO\'s workbook is the basis for the Company\'s covenant assessment and for the closing certificate. We rebuilt the monthly cash flow from the workbook\'s own line items. The corrections below change the burn numbers but do not remove the breaches.')
make_table(doc, ['#', 'Item', 'Workbook shows', 'Source / correct treatment', 'Effect'], [
    ['1', 'Bridge interest', 'PIK accrual; no cash interest', 'Draft \u00a73.2 requires cash interest from Aug 15, 2025 (~$40,833/mo)', 'Cash outflow understated by ~$367K through April 2026 (if cash-pay)'],
    ['2', 'Heartland loan', '$180K; 8%; 60 months; $3,500/mo; interest $1,200/mo', 'Agreement: $175K; 7.25%; 36 months; $5,415.28/mo; maturity Mar 8, 2027; balance ~$102K', 'Debt service understated by ~$1,900/mo; wrong term and balance'],
    ['3', 'S&M double-count', 'S&M line $40K includes $32K\u2013$38K salaries; payroll line ($245K) already includes those salaries', 'Remove S&M salaries from the S&M line each month', 'Burn overstated by $32K\u2013$38K/mo (still over $300K)'],
    ['4', 'Cash roll-forward', 'Beginning balances hard-coded', 'Aug beginning $3,601,500 vs Jul ending $3,689,000 (difference = $87,500 origination fee deducted twice); other months differ by $27.5K\u2013$83.3K', 'Ending cash unreliable; rebuild with formulas'],
    ['5', 'Burn covenant', 'FAIL every month', 'Corrected net burn still $302K\u2013$313K (Jul\u2013Mar). Draft terms: $344K\u2013$356K', 'Breach confirmed, not a model artefact'],
    ['6', 'MRR basis', 'Total revenue used as MRR; hardware cost 30% of revenue', 'Draft MRR excludes non-recurring revenue', 'MRR covenant may be measured below $40K forecast'],
    ['7', 'Series B pricing', '$2.50/share and ~4.8M shares (one note); $4.6667 (another)', '$35M \u00f7 7.5M FD = $4.67; \u00f7 7.85M incl. warrant = $4.46; $12M buys ~2.69M shares at $4.46', 'Share count and dilution understated'],
    ['8', 'QF conversion scenario', '30% discount applied to Series A price ($1.73); 360,372 shares', 'Discount applies to Series B price (~$3.12 at $4.46); 360,372 cannot be reproduced', 'Scenario invalid'],
    ['9', 'Default scenario', '2,935,085 shares', '2,934,268 on the draft\'s own inputs; 3,019,319 incl. exit fee', 'Minor; draft text also wrong'],
    ['10', 'Series B proceeds', '$12M labeled "net"', 'Gross; no transaction costs deducted', 'Overstates net proceeds'],
    ['11', 'Downside case', 'Series B cash in March 2026; repayment $3,990,118 in April', 'No case for Series B slippage. Without a Series B, cash at Mar-26 is ~$0.9M against ~$4.0M due at maturity', 'Maturity default if Series B slips'],
], widths=[0.3, 1.1, 1.85, 2.35, 1.5], size=7.8)

P('**Monthly burn, workbook vs corrected vs draft terms ($000s).** "Corrected" removes the S&M double-count and nets receipts; "draft terms" also adds cash interest from August and actual Heartland payments. Ending cash is before any Series B and after the $3.5M advance less the origination fee.', size=9)
make_table(doc, ['Month', 'Workbook burn (gross, as shown)', 'Corrected net burn', 'Draft-terms net burn', 'Ending cash, draft terms (pre-Series B)'], [
    ['Jul-25', '343.5', '311.5', '313.4', '3,719'],
    ['Aug-25', '347.7', '301.7', '344.4', '3,375'],
    ['Sep-25', '358.1', '309.1', '351.8', '3,023'],
    ['Oct-25', '365.3', '309.3', '352.0', '2,671'],
    ['Nov-25', '367.3', '306.3', '349.0', '2,322'],
    ['Dec-25', '380.1', '313.1', '355.8', '1,966'],
    ['Jan-26', '390.0', '312.0', '354.7', '1,611'],
    ['Feb-26', '395.0', '307.0', '349.7', '1,261'],
    ['Mar-26', '412.1', '312.1', '354.8', '907'],
], widths=[0.9, 1.6, 1.4, 1.5, 1.7], size=8)
P('**What this means.** (i) The burn covenant is breached every month on any corrected basis; it must be reset or removed. (ii) Minimum cash ($400K) is not the binding constraint on the forecast. (iii) Without a Series B, cash at March 2026 (~$0.9M on draft terms) is far short of the ~$3.6M of principal and exit fee due on April 15, 2026, plus any cash interest. (iv) The CFO\'s "1.8 months" runway without the loan (\u2248$620K \u00f7 $343.5K) means the Company needs funds by mid-to-late August 2025, which limits its negotiating leverage.')

# ---------------- 6. Cap table ----------------
doc.add_heading('6. Capitalization reconciliation (Greenfield)', level=1)
make_table(doc, ['Item', 'Draft (\u00a76.3 / Exh. A)', 'Source record', 'Assessment'], [
    ['Common outstanding', '3,750,000', '3,750,000 (Anand 1,875,000; Venkatesh 1,312,500; Chen 375,000; others 187,500)', 'Agrees'],
    ['Series A outstanding / price', '2,430,000 at $2.4691 (Tallgrass 1,680,000; Silo 750,000)', 'Same; $5,999,913 aggregate', 'Agrees'],
    ['Series A authorized', '3,000,000', 'Same', 'Unissued 570,000; 215,620 after warrant; insufficient for Default Conversion'],
    ['Common authorized', '15,000,000', 'Same', 'Adequate for warrant and default case (~10.8M reserved/issued); Series B needs a charter amendment for a new series'],
    ['Option pool reserved / granted / available', '1,320,000 / 870,000 / 450,000', 'Ledger: 26 grants = 890,000; available 430,000', '**Mismatch of 20,000 options**; correct before signing'],
    ['Fully diluted (pre-warrant)', '7,500,000', '7,500,000', 'Agrees (pool total unchanged)'],
    ['Warrant shares', '354,389', '354,380 (875,000 \u00f7 2.4691)', '**Error of 9 shares**; repeated throughout'],
    ['Fully diluted post-warrant', '7,854,389', '7,854,380', 'Correct after warrant fix'],
    ['Default conversion shares (\u00a74.3)', '2,935,085', '2,934,268 ($3,622,500 \u00f7 $1.23455)', 'Minor arithmetic error'],
    ['Lender % with default shares + warrant', '"27.2%" (text)', 'Default shares alone 27.2%; with warrant 30.5%', 'Text misstates'],
    ['Lender share of Series A class after default', 'Not stated', '54.7% (57.5% with warrant)', 'Control of Series A votes; not disclosed'],
    ['Series A liquidation preference on default shares', 'Not stated', '~$7.25M ($2.4691 \u00d7 2,934,268) vs ~$3.6M claim', 'Preference windfall'],
    ['Consent threshold', '100% of Series A (\u00a79.1(c))', 'CFO notes: majority of Preferred under IRA \u00a73.2 (IRA not in file)', 'Confirm; Tallgrass alone is 69% of Series A'],
    ['Pre-emptive / ROFR rights', 'None except Exhibit A (\u00a76.3)', 'CFO notes: pro rata rights under IRA \u00a74.1; ROFR and co-sale agreements in diligence list', 'Rep inaccurate unless waivers obtained'],
    ['CEO equity', 'Not stated', 'CEO agmt \u00a73.3: holds options and shares; cap table: common only', 'Reconcile'],
    ['Equity plan', 'Not named', 'CEO agmt: "2021" plan; cap table/ledger: "2023" plan', 'Reconcile'],
    ['Series B price (CFO $35M pre)', 'n/a', '$4.67 (7.5M FD); $4.46 (incl. warrant)', 'CFO workbook inconsistent ($2.50 note)'],
], widths=[1.7, 1.7, 2.35, 1.35], size=7.8)

# ---------------- 7. Economics ----------------
doc.add_heading('7. What the draft costs the Company', level=1)
make_table(doc, ['Component', 'Amount / measure', 'Basis'], [
    ['Origination fee (2.5%)', '$87,500 (net proceeds $3,412,500)', '\u00a73.4 (term sheet)'],
    ['Exit fee (3.0%)', '$105,000 at maturity, prepayment, conversion or acceleration', '\u00a73.5 (conversion/acceleration not in term sheet)'],
    ['Interest (14%, monthly compounding)', '$40,833/mo cash (draft) or ~$385K PIK over nine months (CFO model)', '\u00a73.2; CFO model'],
    ['All-in annualized cost, before warrant', '~23%/yr (PIK basis, fees included, nine-month term)', 'IRR on $3,412,500 out and $3,990,125 back at month nine'],
    ['Warrant value to Lender at illustrative Series B', '~$0.70M at $4.46; ~$0.78M at $4.67 (354,380 shares \u00d7 excess over $2.4691)', 'Assumes Series B at month nine'],
    ['All-in annualized cost, with warrant', '~53\u201356%/yr (illustrative)', 'Same, including warrant value at month nine'],
    ['Prepayment at Jan 15, 2026', '$367,500 premium/exit/make-whole (10.5%) + accrued interest; all-in ~46%/yr if prepaid at month six', '\u00a73.7(b), (d)'],
    ['Default Conversion (\u00a74.3)', '2,934,268 shares for $3.62M claim; worth ~$13.1M\u2013$13.7M at $4.46\u2013$4.67 Series B price', 'Illustrative; depends on Series B price'],
    ['Default interest', '19% compounding, ~20.75% effective', '\u00a73.3'],
    ['Lender expenses', 'Uncapped; payable whether or not the loan closes', '\u00a79.1(m), \u00a712.8'],
], widths=[2.0, 3.3, 1.8], size=8)
P('Assumptions: $3,500,000 principal; closing July 15, 2025; PIK interest at 14% compounded monthly; 354,380 warrant shares; Series B at $35M pre-money on the stated bases. IRR figures are indicative and should be confirmed by the CFO\'s model once corrected.', size=8.5, italic=True)

# ---------------- 8. Negotiation plan ----------------
doc.add_heading('8. Negotiation approach and sequencing', level=1)
N('**Fix our side first (this week).** Quarantine the Tesseract files; CFO rebuilds the cash model (Section 5); Board takes a position on the guaranty (the CEO should abstain from that decision) and on the covenant package; obtain the IRA, charter and the Heartland payoff letter.')
N('**Lead with the Tier 1 list in a single issues letter to Prescott Sinclair (Michael Trask).** Frame each item as a compliance point: the Company cannot give the certificate in \u00a79.1(k) on the draft\'s covenants and the Company\'s own forecast. That is more persuasive than a commercial objection.')
N('**Trade what the term sheet disclosed for what it did not.** The rate, default rate, 25% warrant coverage, 30% discount, 4% premium and make-whole were disclosed; accepting them in part (for example, the 4% premium on a step-down, and 25% coverage only if it falls away on early repayment) is the price of deleting Default Conversion, resetting the covenants, and obtaining mandatory conversion and the guaranty deletion.')
N('**Create leverage.** (a) Tallgrass and Silo have pro rata rights under the IRA (confirm); offering them participation in the bridge may satisfy those rights and reduce Ridgeline\'s concentration. (b) Heartland payoff removes a collateral conflict and reduces the Lender\'s diligence burden. (c) Approach a second bridge lender in parallel; even an informal alternative improves the Company\'s position. (d) Ridgeline\'s thesis is a bridge into a Series B; a remedy that transfers control of the Series A class is inconsistent with that thesis and is a point to make directly.')
N('**Timetable.** Heartland payoff notice by about July 5 for a July 15 payoff. Agree Tier 1 items by about July 8. If Tier 1 items are not agreed, the Company should ask for a short extension of the closing date or a commitment letter with a binding funding date before any signature. Do not sign with diligence, MAC or consent conditions still open.')
N('**Avoid these concessions.** Personal guaranty; any board seat on an EoD; any consent to a Default Conversion; a Lender-only amendment right; any Series B veto.')

# ---------------- 9. Information needed ----------------
doc.add_heading('9. Information needed before the next turn', level=1)
for x in [
    'Greenfield Restated Certificate of Incorporation, bylaws, and the Investors\' Rights Agreement (including \u00a7\u00a73.2 and 4.1), Voting Agreement and ROFR/Co-Sale Agreement, with any amendments. Confirm the Series A consent and pre-emptive rights.',
    'Equity plan (name and adoption date), option agreements, board approvals for grants, and the 409A report of October 15, 2024 with a bring-down.',
    'Audited or reviewed FY2023 and FY2024 financial statements (Crossfield) and the June 2025 monthly close.',
    'Heartland payoff letter, the Sub-Schedule A-1 lab equipment list, insurance certificate naming Heartland as loss payee, and confirmation of no default notices.',
    'Lease for 2240 Lincoln Way (through March 31, 2027 per draft) and landlord contact; D&O policy from Great Plains Insurance Brokerage.',
    'Patent and application records (numbers, dates, assignments from each named inventor), trademark status, and any litigation or threatened claims.',
    'MRR support by customer contract (recurring vs hardware), and the forecast for December 2025.',
    'List of employees and contractors with annual compensation above $150,000 (including equity valuation).',
    'Lender KYC: confirm Ridgeline Growth Credit Fund II, LP and its general partner; accreditation; and any relationship with Tallgrass, Silo or other holders.',
    'Forms of warrant, IP security agreement and (if any) guaranty; board and stockholder consent drafts.',
]:
    B(x, size=9.5)

# ---------------- Appendix A ----------------
doc.add_heading('Appendix A \u2014 Proposed replacement language (for counsel to conform)', level=1)
P('The clauses below are starting points for the issues letter. They should be conformed to the final structure and reviewed by counsel.', size=9, italic=True)
clauses = [
    ('A-1 Default Conversion (C-1)', '"[Intentionally omitted.]" Delete Section 4.3 and Section 8.2(d) and the Default Conversion limb of "Conversion Price". Conform cross-references in Sections 3.5, 8.2(e) and the definition of "Obligations".'),
    ('A-2 Mandatory conversion at a Qualified Financing (C-6)', '"Upon the closing of a Qualified Financing, all outstanding principal and accrued and unpaid interest under this Agreement (but excluding the Exit Fee) shall automatically convert into shares of the same series of preferred stock issued in such Qualified Financing (or, at the Borrower\'s election, a shadow series) at a price per share equal to seventy percent (70%) of the price per share paid by the investors in such Qualified Financing; provided that the liquidation preference per share of such shares shall equal such conversion price, such that the aggregate liquidation preference equals the amount converted."'),
    ('A-3 Amendments (C-5)', '"No provision of this Agreement or any other Loan Document may be amended, modified, supplemented or waived except by an instrument in writing signed by the Borrower and the Lender (and, where required, by the Borrower\'s stockholders)." Delete the second sentence of Section 12.3.'),
    ('A-4 Series B covenant (C-2)', '"The Borrower shall use commercially reasonable efforts to consummate a Qualified Financing on or before March 31, 2026, which date shall be extended by sixty (60) days if the Borrower has executed a non-binding term sheet with a bona fide prospective investor for a Qualified Financing on or before such date." Delete Section 8.1(g).'),
    ('A-5 Heartland (C-3) \u2014 carve-out alternative', 'Permitted Indebtedness (e): "Indebtedness owing to Heartland Equipment Finance, LLC under Equipment Financing Agreement No. HEF-2024-03187 in an original principal amount of $175,000, as reduced by payments." Permitted Liens (iv): "the security interest of Heartland Equipment Finance, LLC in the items of equipment described in Schedule A to such agreement (the \'Heartland Collateral\'), and the proceeds thereof." Exclude the Heartland Collateral from "Collateral". (Alternatively, Section 9.1 condition: payoff letter and UCC-3 termination delivered at closing.)'),
    ('A-6 Material Adverse Change (C-5)', '"Material Adverse Effect" means a material adverse effect on the Borrower\'s ability to pay the Obligations when due, determined objectively and without regard to projections or prospects, and excluding changes in general economic or industry conditions. Any dispute as to whether such an effect has occurred shall be determined under Section 12.2. Delete the "sole discretion" standard and the MAC Event of Default in Section 8.1(e) (or convert it to an acceleration right only).'),
    ('A-7 Key Person (H-5)', '"Dr. Priya Anand ceases to serve as Chief Executive Officer of the Borrower (other than by reason of death or Disability, in which case the period in this clause shall be one hundred twenty (120) days), and the Board of Directors has not, within ninety (90) days thereafter, appointed a successor Chief Executive Officer reasonably acceptable to the Lender (such acceptance not to be unreasonably withheld, conditioned or delayed)."'),
    ('A-8 Personal Guaranty (C-4)', 'Delete the definition of "Personal Guaranty", Section 9.1(d), Exhibit D, and all references. Add a Company acknowledgment that no officer or director is required to provide personal credit support.'),
]
for title, text in clauses:
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(1)
    add_runs(p, title, size=9, bold_all=True, color=NAVY)
    p2 = doc.add_paragraph(); p2.paragraph_format.left_indent = Inches(0.2); p2.paragraph_format.space_after = Pt(5)
    add_runs(p2, text, size=8.8)

# ---------------- Appendix B ----------------
doc.add_heading('Appendix B \u2014 Calculation notes', level=1)
for x in [
    '**Warrant:** $875,000 \u00f7 $2.4691 = 354,380.1 \u2192 354,380 shares (draft: 354,389). Series A unissued after warrant: 3,000,000 \u2212 2,430,000 \u2212 354,380 = 215,620.',
    '**Default Conversion:** $3,622,500 (principal $3.5M + 3 months at 14% simple $122,500) \u00f7 $1.23455 = 2,934,268 shares. Including exit fee ($3,727,500): 3,019,319. Series A class share: 2,934,268 \u00f7 (2,430,000 + 2,934,268) = 54.7%; with warrant 57.5%. Fully diluted: 2,934,268 \u00f7 10,788,648 = 27.2%; with warrant 30.5%. Liquidation preference: 2,934,268 \u00d7 $2.4691 = $7.25M.',
    '**Series B price:** $35,000,000 \u00f7 7,500,000 = $4.667; \u00f7 7,854,380 = $4.456. Conversion at 70%: $3.267 / $3.119. Principal + PIK at nine months ($3,885,125) \u00f7 $3.119 = ~1.25M shares. New money $12M \u00f7 $4.456 = ~2.69M shares.',
    '**PIK interest:** $3,500,000 \u00d7 [(1 + 0.14/12)^9 \u2212 1] = $385,125; payoff at maturity $3,885,125 + $105,000 exit fee = $3,990,125. Effective annual rate on 14% monthly-compounded: 14.93%; 19%: 20.75%.',
    '**All-in return (lender perspective):** outflow $3,412,500 at closing; inflow $3,990,125 at month nine. Monthly IRR 1.75%; annualized 23.2%. Adding warrant intrinsic value at month nine ($778,805 at $4.667; $704,100 at $4.456) gives ~56% and ~53%. Prepayment at month six: payoff $4.12M (PIK principal + 4% + exit fee + 3 months\' make-whole); annualized ~46%.',
    '**Heartland balance:** $175,000 at 7.25% with the stated $5,415.28 payment after 16 payments (April 2024 through July 2025) \u2248 $102,000, on a monthly-rate approximation (the agreement uses actual/360 interest); confirm by payoff letter. Prepayment notice: HEF \u00a72.6, 10 days.',
    '**Options:** 26 grants per the option ledger; sum 890,000 (vested 445,418; unvested 444,582). CFO summary states 870,000 (vested 465,418; unvested 404,582).',
    '**Burn correction:** S&M salaries of $32K\u2013$38K per month removed from the S&M line where the payroll line already includes them; receipts netted from the month after MRR (30-day lag, per workbook). Draft-terms adds monthly cash interest of $40,833 from August and replaces the $3,500 Heartland payment with $5,415.28.',
    '**Runway:** $620,000 cash at June 30, 2025 \u00f7 $343,500 July gross burn = 1.8 months (CFO workbook note 1).',
]:
    B(x, size=8.8)

doc.save(OUT)
print('saved', OUT)
