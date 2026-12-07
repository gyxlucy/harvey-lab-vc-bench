import re
import json
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

meta = json.load(open('comments_meta.json'))
NUM = {m['key']: m['num'] for m in meta}
def n(*keys):
    return ', '.join(str(NUM[k]) for k in keys)

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Times New Roman'; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.space_after = Pt(4)
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(0.9)
sec.top_margin = sec.bottom_margin = Inches(0.8)

def para(text='', bold=False, italic=False, size=None, align=None, after=None, before=None, keep=False):
    p = doc.add_paragraph()
    _runs(p, text, bold, italic, size)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    if before is not None: p.paragraph_format.space_before = Pt(before)
    if keep: p.paragraph_format.keep_with_next = True
    return p

def _runs(p, text, bold=False, italic=False, size=None):
    # **bold** segments
    parts = text.split('**')
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part)
        r.bold = bold or (i % 2 == 1)
        r.italic = italic
        if size: r.font.size = Pt(size)

_num = [0]
def heading(text):
    _num[0] = 0
    p = para(text, bold=True, size=11, before=8, after=3, keep=True)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    _runs(p, text)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(0.25 + 0.25 * level)
    return p

def numbered(text):
    _num[0] += 1
    p = doc.add_paragraph()
    _runs(p, '%d.\t' % _num[0] + text)
    pf = p.paragraph_format
    pf.left_indent = Inches(0.3); pf.first_line_indent = Inches(-0.3)
    pf.tab_stops.add_tab_stop(Inches(0.3))
    pf.space_after = Pt(3)
    return p

def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hex_)
    tcPr.append(shd)

def table(headers, rows, widths, size=8.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, w in enumerate(widths):
        t.columns[i].width = w
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.width = widths[i]
        c.text = ''
        p = c.paragraphs[0]; r = p.add_run(h); r.bold = True; r.font.size = Pt(size)
        shade(c, 'D9E2F3')
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].width = widths[i]
            cells[i].text = ''
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            val = re.sub(r'\(([\d, ]+)\)\s*$', r'Cmt \1', str(val))
            _runs(p, val, size=size)
    return t

# ---------------- Header ----------------
para('FERNWOOD & HALE LLP', bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
para('MEMORANDUM', bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
para('PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — INTERNAL', italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, after=8)

hdr = [('TO:', 'Sarah Goldstein, Partner'),
       ('FROM:', 'Marcus Chen, Associate (first-pass review; draft for partner review)'),
       ('DATE:', 'March 3, 2025'),
       ('RE:', 'Meridian Biosciences, Inc. — Bridge Financing (2025): Markup of Cascadia Draft Bridge Loan Agreement against Term Sheet, Playbook, and IRA — Summary of Changes')]
t = doc.add_table(rows=0, cols=2)
t.autofit = False
for k, v in hdr:
    cells = t.add_row().cells
    cells[0].width = Inches(0.8); cells[1].width = Inches(5.9)
    cells[0].text = ''; cells[1].text = ''
    r = cells[0].paragraphs[0].add_run(k); r.bold = True
    cells[1].paragraphs[0].add_run(v)
    for c in cells: c.paragraphs[0].paragraph_format.space_after = Pt(1)
t.columns[0].width = Inches(0.8); t.columns[1].width = Inches(5.9)
para('Deliverables: redlined-bridge-loan-agreement.docx (tracked changes plus 42 numbered comments; comment numbers below refer to that file). Appendix A catalogs every change; Appendix B runs the Playbook §11 checklist.', italic=True, size=9, before=4, after=6)

# ---------------- 1. Bottom line ----------------
heading('1. Bottom line')
para('The Ridgecrest draft does not track the executed February 10 Term Sheet ("TS"). The economic terms that moved, moved in Cascadia\'s favor. Several security and governance terms the TS expressly excludes were added, and the TS prepayment and MFN clauses and closing conditions were omitted. Our redline restores the TS on every economic and governance point, deletes the unbargained-for overreach, and adds the missing clauses:')
bullet('**Economics restored:** 6% simple interest on a 365-day basis (the draft\'s 8% compounded structure accrues about $133,400 more over the term); $10M Qualified Financing threshold (not $15M); Majority Lenders above 50% (not 66.67%); 15-day maturity election; $25,000 expense cap (not $50,000, in a provision the TS makes binding); Series A warrants at 15% coverage, $3.37, 155,786 shares (re-checked).')
bullet('**Double-dip removed** (the 20% discount was applied to the cap price, cutting the conversion price from $6.80 to $5.44 at a $10 round). **Blanket lien on all assets, including all Company IP, deleted.**')
bullet('**Overreach deleted:** $750,000 minimum-cash covenant and its EoD; board observer; 40% and IP-licensing prongs of Change of Control; 12% default rate; MAE and cross-default EoDs; lender indemnity; affiliate, acquisition and inspection covenants.')
bullet('**Omitted TS terms added:** prepayment (TS 2.4), MFN (TS 3.5), broad-based anti-dilution (TS 4), closing conditions (TS 8.1), NQF election mechanics (TS 3.2). **Company carve-outs** added for trade payables, cards, equipment financing, intercompany debt, licensing and liens.')
para('The deviations are one-directional and several touch TS-binding terms, which is more than form carry-over. TS 8.2 says the TS controls any conflict until resolved. That is the frame for the first call with Thomas Kwon.', before=2)

# ---------------- 2. Urgent items ----------------
heading('2. Items to escalate before the markup goes out')
numbered('**IRA ROFO and Series A consent (timing).** The Notes and Warrants are "New Securities" under IRA 4.1, which covers convertible securities and warrants. IRA 4.2 requires a 15-day Issuance Notice; for a March 15 closing that date was about February 28 and has passed. Polaris (712,000 Series A shares, a Major Investor) must waive, and IRA 2.3(c) and (h) need Series A majority consent, which Cascadia (about 80%) can give. Section 9.1(c) and Schedule 9.1(c) carve these out. **Action:** get the Polaris waiver and Cascadia consent into the signing package now, or plan a short slip. Exclusivity under TS 8.5 is binding to March 31, 2025, which limits fallback financing if the closing slips.')
numbered('**Posture.** The IP lien (which Lena called a hard no) is the most serious point, and several changes touch a binding provision (expenses). We recommend a call with Kwon before the redline goes out, to frame the TS as controlling. Your call on tone.')
numbered('**Polaris and Majority Lenders.** At the TS threshold, Cascadia alone can waive, amend (10.4), accelerate and elect conversion if it holds more than half the Notes, which it will if Polaris does not join. We left the TS threshold in place. Decide whether to ask for an affected-lender consent for economic changes (not in the TS; not marked).')
numbered('**Cap-price denominator.** The TS 9 reference count (9,559,000) excludes the bridge Warrants. As drafted, the 155,786 Warrant Shares would enter the denominator, moving the cap price from $6.80 to about $6.69 (about 1.6% more shares to the Lenders). Excluded (comment ' + n('fdc') + '). Trade item.')
numbered('**Company confirmations.** Not verifiable from the materials: file numbers and EIN (9.1(a), (g)); the "None" litigation schedule; existing debt for Schedule 7.1(a); the full IRA and Voting Agreement against Schedule 9.1(e) (we have excerpts only); and Dr. Vasquez\'s notice email, which differs from the IRA (comment ' + n('email') + ').')
numbered('**Share reservation.** Authorized Series A is 5,000,000; 1,441,000 are unissued. The Warrants (155,786) and maturity conversion at the cap price (about 561,000 shares) need about 717,000. Capacity is sufficient; the Board resolutions should reserve the shares.')

# ---------------- 3. Decisions ----------------
heading('3. Decisions needed from you')
bullet('**Legal opinion (Section 2.7(d)).** TS 8.1(d) calls for a Fernwood & Hale opinion. It is bracketed. Recommend a narrow corporate opinion or dropping it.')
bullet('**Venture-debt liens on IP (Section 7.1(b)(i)).** This carve-out bars IP liens for Senior Indebtedness, which goes beyond the TS. Venture lenders usually want IP liens, so this may block the $2M venture debt the TS allows. Recommend holding it (Lena\'s concern), with equipment-only liens as the fallback.')
bullet('**Affected-lender consent (Polaris).** See item 3 in Part 2. Not marked.')
bullet('**Comment stripping.** The comments cite Playbook sections and internal labels. Remove or rewrite them before the file leaves the firm.')

# ---------------- 4. Negotiation plan ----------------
heading('4. Negotiation plan')
para('**Priority 1 (TS text; do not concede):** interest; QF and NQF thresholds; Majority Lenders; election mechanics; double-dip; no security; Change of Control; minimum cash; observer; Series A warrants and anti-dilution; prepayment; MFN; expenses; pro rata basis; subordination scope; cure mechanics; closed EoD list.', after=3)
para('**Priority 2 (trade only for Priority 1 concessions):** indebtedness and lien carve-outs; disposition carve-outs; default rate; cross-default and MAE; indemnity; affiliate and acquisition covenants; Schedule 9.1(e) exceptions; IRA consents.', after=3)
para('**Priority 3 (tradeable):** use-of-proceeds wording; notice covenant; trailing burn average; pro rata timing; inspection right (IRA 3.2 covers Cascadia); FDC exclusion; warrant anti-dilution exclusions; notice email. Appendix A lists the fallback for each item.', after=3)

# ---------------- 5. Not marked ----------------
heading('5. Reviewed and deliberately not marked')
para('Left alone as standard or TS-consistent: governing law and jurisdiction (10.1–10.2; Delaware, TS 8.3 binding); Company and Lender reps (other than the 9.1(c) and 9.1(e) qualifiers); information rights (8.1–8.3, matching TS 6.1 and IRA 3.1); the Series A board seat (IRA 2.1(a)); counterparts; and confidentiality (10.11), whose clause (e) lets Meridian disclose to Series B investors. Also accepted: the judgment default (6.1(e), $250,000 with a 30-day discharge), automatic bankruptcy acceleration (6.2), and the charter covenant (7.1(f)).')
para('**Favorable deviations we did not raise:** the involuntary-bankruptcy EoD allows 60 days for dismissal (6.1(d)), which is better than TS 7(c), and the draft omits TS 7(c)\'s receiver/custodian trigger. Conforming either would invite Ridgecrest to revisit the same points.')

# ---------------- 6. Next steps ----------------
heading('6. Next steps')
numbered('Your review of Parts 2 and 3 (Wed. March 5). We then strip the internal comments and send the external markup to Kwon (Thu. March 6 target).')
numbered('Polaris ROFO waiver and Cascadia Series A consent; Schedule 7.1(a) debt; 9.1(e) exceptions against the full IRA; Polaris participation and joinder; wire instructions verified by phone with Pacific Commerce Bank before Closing.')

# ---------------- Appendix A (landscape) ----------------
new = doc.add_section()
new.orientation = WD_ORIENT.LANDSCAPE
new.page_width, new.page_height = sec.page_height, sec.page_width
new.left_margin = new.right_margin = Inches(0.6)
new.top_margin = new.bottom_margin = Inches(0.6)
para('APPENDIX A — CHANGE CATALOG (in order of materiality)', bold=True, size=11, after=2)
para('Category: TS = Term Sheet Conforming; CP = Company Protective. Pushback: H / M / L = expected resistance from Ridgecrest. Priority per Part 4. Comment numbers refer to the redline.', italic=True, size=8.5, after=4)
W = [Inches(0.35), Inches(1.45), Inches(2.45), Inches(1.9), Inches(0.9), Inches(0.6), Inches(2.15)]
rowsA = [
 ('1', '§5.2; Art. 1; §§2.2, 6.2, 7.1(b); Ex. A ¶5', 'Delete blanket first-priority lien on all assets incl. Company IP, UCC-1 authority, POA, foreclosure. Replace Ex. A ¶5 with "Unsecured."', 'TS 2.6 ("Security Interest: None"); PB 3.1', 'TS / P1', 'H', 'None. PB 3.1 bars partial liens absent partner instruction. Escalate to Lena if Cascadia holds firm. (' + n('security') + ')'),
 ('2', '§3.1(b); §3.1 closing sentence', 'Cap-price clause: remove 0.80 multiplier; add express "discount does not modify the cap" sentence. Double-dip removed.', 'TS 3.1 (express); PB 2.2', 'TS / P1', 'M', 'None. TS language is express. Worked example: $5.44 vs $6.80; ~128,700 extra shares on $3.5M. (' + n('doubledip') + ')'),
 ('3', 'Art. 1 "Change of Control"; §6.1(f)', '40% voting test to more than 50% acquisition test (TS 5.3 wording); "material portion" to "all or substantially all"; delete IP-license prong (c); add IP carve-out sentence.', 'TS 5.3; PB 5.1', 'TS / P1', 'M', 'None on 50% or the IP prong. Possible resistance on "exclusive license" of substantially all assets (TS wording). (' + n('coc') + ')'),
 ('4', '§§2.3, Ex. A ¶1', 'Interest: 8% compounded quarterly (360-day) to 6% simple (365-day); no capitalization except on conversion. Accrual difference about $133,400 over term.', 'TS 2.2', 'TS / P1', 'H', 'None. TS 8.2: TS controls conflicts. (' + n('interest') + ')'),
 ('5', '§7.3; §6.1(i); §8.3 (part)', 'Delete $750,000 minimum-cash covenant, 10-BD cure, monthly CFO cash certificate and EoD. Reserve §7.3 and 6.1(i).', 'TS 5.1 ("None")', 'TS / P1', 'H', 'Monthly cash balance is already reported under 8.3(b); offer that as the only substitute. (' + n('fincov') + ')'),
 ('6', '§8.4; Board observer', 'Delete board observer right and board-materials delivery. Reserve §8.4.', 'TS 6.2 ("None"); IRA 2.1(a)', 'TS / P1', 'H', 'None. Do not trade. (' + n('observer') + ')'),
 ('7', '§§10.8; Recitals (TS)', 'Expenses: cap $50,000 to $25,000; scope to "negotiation, documentation, and closing"; payment at Closing against invoices two BD before Closing.', 'TS 8.4 (BINDING per TS 10)', 'TS / P1', 'M', 'None; binding TS term. (' + n('expenses') + ')'),
 ('8', 'Art. 1 "Majority Lenders"; §§2.4, 3.2, 3.3, 6.2, 10.4', 'Majority Lenders: 66.67% to more than 50%.', 'TS 3.4', 'TS / P1', 'M', 'Polaris-related concern; see Part 3 item on affected-lender consent. (' + n('majority') + ')'),
 ('9', 'Art. 1 "Qualified Financing"; "Non-Qualified Financing"; "Conversion Shares"; §§3.1, 3.2', 'QF threshold $15M to $10M; "Preferred Stock" to "equity securities"; exclusion limited to convertibles outstanding at Closing; undefined "Qualified Financing Threshold" fixed to $10M.', 'TS 3.1, 3.2', 'TS / P1', 'M', 'Little room; a $10M raise is the TS deal. (' + n('qf', 'nqf') + ')'),
 ('10', '§§2.4, 3.3', 'Maturity election notice: 30 days to 15 days (both sections).', 'TS 2.3, 3.3', 'TS / P1', 'L', 'Could accept 20 days; hold 15 if possible. (' + n('maturity', 'mat_conv') + ')'),
 ('11', '§3.2', 'NQF election: Company notice of proposed NQF; Majority Lenders elect within 15 days after notice (replaces 5 BD pre-closing).', 'TS 3.2', 'TS / P1', 'L', 'Accept 10 BD if needed. (' + n('nqf_mech') + ')'),
 ('12', 'New §2.6; Ex. A ¶3A', 'Insert prepayment: whole or part, no premium, 15 days notice; partial prepayment applied to interest first.', 'TS 2.4; PB 2.4', 'TS / P1', 'L', 'Ridgecrest may ask for a prepayment premium; not in TS. (' + n('prepay') + ')'),
 ('13', 'New §3.6 (defined term "Subsequent Convertible Securities")', 'Insert MFN: automatic amendment to more favorable terms; 10-BD notice; exclusions for plan awards, existing convertibles, and QF shares.', 'TS 3.5; PB 6.2', 'TS / P1', 'M', 'Accept 15-BD notice; keep the three exclusions. (' + n('mfn') + ')'),
 ('14', 'New §§2.7(a)–(e) (closing conditions)', 'Insert TS 8.1 conditions; item (d) legal opinion bracketed.', 'TS 8.1', 'TS / P1', 'M', 'Opinion: see Part 3. Items (a)–(c), (e) low resistance. (' + n('conditions') + ')'),
 ('15', '§4.1; Ex. B (throughout)', 'Warrants: Common Stock to Series A Preferred Stock (heading, preamble, formula, adjustments, subscription form). Share count 155,786 re-checked.', 'TS 4', 'TS / P1', 'L', 'None. (' + n('warrantclass', 'exB') + ')'),
 ('16', '§4.2; new Ex. B §4(d)', 'Broad-based weighted-average anti-dilution with customary exclusions.', 'TS 4 ("Other Terms")', 'TS / P1', 'L', 'Accept exclusions for equity plan grants and conversion shares. (' + n('wa') + ')'),
 ('17', '§5.1', 'Subordination: "equipment financing and/or venture debt" (drop "similar credit facility"); add TS restriction on other senior debt without Majority Lenders\' consent.', 'TS 2.5', 'TS / P1', 'L', 'None. Consistent with IRA 5.1(d). (' + n('sub') + ')'),
 ('18', '§7.1(a) (indebtedness)', 'Replace absolute prohibition with $2M cap and TS carve-outs (i)–(iv); add intercompany (v) and capital leases/equipment financing up to $250K (vi). Schedule 7.1(a) placeholder.', 'TS 5.2(a); PB 4.1', 'TS (i–iv) / CP (v–vi) / P1–P2', 'M', 'Fallback: capital-lease basket at $100K (PB 4.1(f) minimum). (' + n('indebt') + ')'),
 ('19', '§7.1(b) (liens)', 'Lien covenant carve-outs: Senior liens (excluding Company IP), equipment-specific liens, statutory liens.', 'PB 3.2, 4.1', 'CP / P2', 'M', 'Partner decision on IP exclusion (Part 3). (' + n('liens') + ')'),
 ('20', '§7.1(d)', 'Repurchase exception adds "contractual rights of repurchase upon termination of service."', 'TS 5.2(c)', 'TS / P3', 'L', 'None. (' + n('repurch') + ')'),
 ('21', '§7.1(e), (h)', 'Delete affiliate-transactions covenant and acquisitions/JV covenant.', 'Not in TS; IRA 2.3(j)', 'CP / P2', 'M', '(h): accept at $1M with ordinary-course collaboration carve-out. (' + n('affil') + ')'),
 ('22', '§7.1(g)', 'Dispositions: "all or any material portion" to "all or substantially all," with carve-outs for non-exclusive and ordinary-course field-of-use licenses and equipment disposals.', 'Not in TS; PB 5.1', 'CP / P2', 'M', 'Fallback: delete (g); CoC covers substantially-all sales. (' + n('dispos') + ')'),
 ('23', '§§6.1(g)–(i) (EoDs)', 'Delete MAE EoD (g), cross-default at $100K (h); (i) per row 5.', 'TS 7 (closed list); PB', 'CP / P2 (TS for (i))', 'H', 'Cross-default fallback: cross-acceleration only, at not less than $500K. (' + n('eod_del') + ')'),
 ('24', '§6.1(a)–(c) (cure mechanics)', 'Payment grace applies to non-willful failures of principal and other amounts; rep and covenant cures run from Majority Lenders\' written notice; covenant breach must be material.', 'TS 7(a), 7(b)', 'TS / P1', 'L–M', 'None on TS wording. (' + n('eod_pay', 'eod_cure', 'eod_cov') + ')'),
 ('25', '§6.2 (default rate)', 'Delete 12% default interest on all amounts (and Ex. A ¶7).', 'Not in TS; ~$210K/yr extra', 'CP / P2', 'H', 'Fallback: 2% over Note rate on overdue payments only, after 6.1(a) grace. (' + n('defint') + ')'),
 ('26', '§7.2(f), (g)', 'Delete duplicative inspection right (IRA 3.2 covers); narrow notice covenant to EoDs.', 'IRA 3.2; not in TS', 'CP / P3', 'L–M', 'Accept inspection right limited to EoDs and on 5 BD notice if Kwon insists. (' + n('inspect', 'notice') + ')'),
 ('27', '§8.3', 'Delete runway projection and trailing three-month burn average from monthly report.', 'TS 6.1(c); IRA 3.1(d)', 'CP / P3', 'L', 'Accept trailing average. (' + n('mgmt') + ')'),
 ('28', '§8.5', 'Pro rata basis: as-converted ownership (not Note principal); response window aligned to IRA 4.2.', 'TS 6.3; IRA 4.2', 'TS (basis) / CP (timing) / P1', 'L', 'None on basis. (' + n('prorata') + ')'),
 ('29', '§9.1(c); new Schedule 9.1(c)', 'Rep carve-out for Series A consent and ROFO waiver to be obtained at or before Closing.', 'IRA 4.1, 2.3(c), 2.3(h)', 'CP / P1 (timing)', 'L', 'Protects the Company; Lender benefits too. (' + n('consents') + ')'),
 ('30', '§9.1(e) (Schedule text)', 'Schedule IRA ROFO, board-designation, consent rights and Voting Agreement as exceptions to "no preemptive rights."', 'IRA Art. II, IV, 2.3; TS 6.2', 'CP / P2', 'L', 'Company to confirm full list against complete IRA. (' + n('capsched') + ')'),
 ('31', '§10.10 (indemnity)', 'Delete lender indemnity for any covenant breach and any use-of-proceeds claim (18-month survival).', 'Not in TS', 'CP / P2', 'H', 'Narrow to third-party claims from Company fraud or willful misconduct, capped at Loan Amount, 12-month survival. (' + n('indemn') + ')'),
 ('32', 'Art. 1 "Fully Diluted Capitalization"', 'Exclude bridge Warrants from the FDC used for the cap price.', 'TS 9 reference count', 'CP / P3', 'M', 'Trade item. (' + n('fdc') + ')'),
 ('33', '§2.5', 'Use of proceeds: general corporate purposes incl. R&D and capex; delete budget tie-in.', 'Not in TS; PB 2.4', 'CP / P3', 'L', 'Accept "ordinary course" qualifier. (' + n('uop') + ')'),
 ('34', '§10.3; §9.1(h), §9.1(a), (g)', 'Confirm: Company notice email; litigation schedule; file numbers; EIN. No change pending confirmation.', 'IRA 7.3 (email)', 'CONFIRM', '-', '(' + n('email') + ')'),
 ('35', 'Recitals', 'Term Sheet binding provisions described correctly (TS 8.3–8.6).', 'TS 10', 'TS / P3', 'L', 'None. (' + n('recital') + ')'),
 ('36', 'Ex. A ¶¶1, 3A, 5, 7; Ex. B §4(d); Ex. B throughout', 'Conforming changes to the Note and Warrant forms.', 'Mirrors body', 'TS / P1', 'L', 'See item-level comments. (' + n('exA7', 'exB') + ')'),
]
table(['#', 'Draft §', 'Change (redline)', 'Basis', 'Cat. / Priority', 'Push-back', 'Fallback and comment'], rowsA, W, size=7.5)

# ---------------- Appendix B (portrait) ----------------
sec3 = doc.add_section()
sec3.orientation = WD_ORIENT.PORTRAIT
sec3.page_width, sec3.page_height = sec.page_width, sec.page_height
sec3.left_margin = sec3.right_margin = Inches(0.9)
sec3.top_margin = sec3.bottom_margin = Inches(0.8)
para('APPENDIX B — PLAYBOOK §11 CHECKLIST (status after redline)', bold=True, size=11, after=4)
rowsB = [
 ('Interest rate matches TS', 'Fixed: 6% (was 8%)'),
 ('Simple vs. compound; day count', 'Fixed: simple, 365-day (was compounded, 360-day)'),
 ('Conversion discount matches TS', 'Matches: 20%'),
 ('Valuation cap matches TS', 'Matches: $65M pre-money'),
 ('No double-dip', 'Fixed: discount removed from cap prong'),
 ('Qualified Financing threshold', 'Fixed: $10M (was $15M)'),
 ('NQF provisions', 'Fixed: range $5M to $9,999,999; election window; Company notice'),
 ('Maturity date', 'Matches: Sept. 15, 2026; election notice fixed to 15 days'),
 ('Majority Lenders threshold', 'Fixed: more than 50%'),
 ('Security interest', 'Fixed: deleted (TS 2.6: None)'),
 ('Financial covenants', 'Fixed: min-cash covenant deleted (TS 5.1: None)'),
 ('Negative covenant carve-outs', 'Added: TS (i)–(iv); PB (v)–(vi); liens and dispositions carved out'),
 ('Change of Control', 'Fixed: 50% test; all or substantially all; IP prong deleted'),
 ('MFN', 'Inserted (omitted in draft), with exclusions'),
 ('Prepayment', 'Inserted (omitted in draft), 15 days notice'),
 ('Warrant class', 'Fixed: Series A Preferred (was Common)'),
 ('Warrant coverage, price, count, expiry', 'Matches: 15%; $3.37; 155,786 shares (re-computed); 10 years'),
 ('Warrant anti-dilution', 'Fixed: broad-based weighted average added'),
 ('Board observer / governance', 'Fixed: observer deleted; IRA seat unaffected; inspection and reporting narrowed'),
 ('Information rights vs. IRA', 'Matches TS 6.1 and IRA 3.1; runway and inspection extras removed'),
 ('Legal fee cap and scope', 'Fixed: $25,000; TS scope; payable at Closing'),
 ('Subordination', 'Fixed: TS scope; no other senior debt without consent'),
 ('Reps and warranties', 'Standard; qualifiers added to 9.1(c) and 9.1(e) for IRA consents and rights'),
 ('Events of default', 'Conformed to TS 7; cure periods run from lender notice; extras deleted'),
 ('Governing law; disputes', 'Delaware; exclusive jurisdiction and jury waiver; unchanged'),
 ('Defined terms vs. TS', 'Checked; "Qualified Financing Threshold" fixed; Security definitions removed'),
 ('Exhibits and schedules', 'Ex. A and B conformed; Schedules 7.1(a) and 9.1(c) added; 9.1(e) exceptions added; wire instructions to be verified by phone'),
]
table(['Checklist item', 'Status after redline'], rowsB, [Inches(2.4), Inches(4.4)], size=8.5)
para('', after=2)
para('Prepared by: Marcus Chen (draft). Not reviewed by a partner. For internal use only. Not for circulation to Ridgecrest, Cascadia or Polaris in this form.', italic=True, size=8.5, before=6)

doc.save('markup-summary-memo.docx')
print('memo saved')
