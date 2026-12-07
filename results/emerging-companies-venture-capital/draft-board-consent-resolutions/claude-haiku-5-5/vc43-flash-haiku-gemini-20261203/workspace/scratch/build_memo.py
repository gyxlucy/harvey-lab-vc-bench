import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

OUT = '/workspace/output/drafting-cover-memo.docx'
d = docx.Document()
sec = d.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
sec.left_margin = sec.right_margin = Inches(1); sec.top_margin = sec.bottom_margin = Inches(0.9)

st = d.styles['Normal']
st.font.name = 'Times New Roman'; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.1

# header / footer
hp = sec.header.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = hp.add_run('PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — INTERNAL'); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x80,0x80,0x80)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run('Meridian Bioworks — Series B Consent Drafting Memo'); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x80,0x80,0x80)

def rich(p, text, size=None, bold_all=False):
    for part in re.split(r'(\*\*.+?\*\*)', text):
        if not part: continue
        b = part.startswith('**') and part.endswith('**')
        run = p.add_run(part[2:-2] if b else part)
        run.bold = b or bold_all
        if size: run.font.size = Pt(size)
    return p

def P(text, after=6, indent=None, align=None, size=None, bold=False):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if indent: p.paragraph_format.left_indent = Inches(indent)
    if align is not None: p.alignment = align
    return rich(p, text, size=size, bold_all=bold)

def H(text):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(11.5)
    return p

def B(text, level=0):
    p = d.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.3 + 0.25*level)
    return rich(p, text)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

# ---------- Title block ----------
p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(2)
r = p.add_run('MEMORANDUM'); r.bold = True; r.font.size = Pt(13)
p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(10)
r = p.add_run('Drafting Cover Memo — Series B Board Consent'); r.italic = True

hdr = [
 ('TO:', 'Rebecca Liang; Jonathan Ashford'),
 ('FROM:', '[Drafting Attorney]'),
 ('DATE:', 'July [●], 2025'),
 ('CLIENT / MATTER:', 'Meridian Bioworks, Inc. — Series B Preferred Stock Financing'),
 ('RE:', 'First draft of Series B Written Consent of the Board; cross-document discrepancies requiring resolution before circulation'),
]
t = d.add_table(rows=len(hdr), cols=2)
for i,(a,b) in enumerate(hdr):
    t.cell(i,0).width = Inches(1.5); t.cell(i,1).width = Inches(5.0)
    t.cell(i,0).paragraphs[0].add_run(a).bold = True
    t.cell(i,1).paragraphs[0].add_run(b)
    for c in (t.cell(i,0), t.cell(i,1)):
        c.paragraphs[0].paragraph_format.space_after = Pt(2)
p = d.add_paragraph(); p.paragraph_format.space_after = Pt(2)
pPr = p._p.get_or_add_pPr(); bdr = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
bt.set(qn('w:val'),'single'); bt.set(qn('w:sz'),'8'); bt.set(qn('w:space'),'1'); bt.set(qn('w:color'),'000000'); bdr.append(bt); pPr.append(bdr)

# ---------- 1. Bottom line ----------
H('1. Bottom Line')
P('Attached is a first draft of the Written Consent of the Board of Directors authorizing the Series B financing (**series-b-board-consent.docx**). It follows the structure, defined-term style, and formatting of the March 28, 2022 Series A consent (WHEREAS / RESOLVED architecture, signature page, Section 141(f) recitals, same font, margins, and header/footer). It is **not ready to circulate to the board** until the four Critical items in Section 3 are resolved with Dr. Patel and Finance. Those items change the numbers the board would be approving.')
P('Reviewing the four source documents (the June 2 Term Sheet, the draft Second A&R Certificate v2.3, the July 1 cap table, and the 2022 Series A consent, plus Dr. Patel\'s July 3 instructions) turned up **26 discrepancies** or gaps. The most important are:')
B('**Valuation does not reconcile.** $8.00 per share on 20.4 million pre-money fully diluted shares is a $163.2 million pre-money, not $160 million. A $160 million pre-money implies about $7.84 per share.')
B('**The option pool is overstated.** About 450,000 shares remain available under the Plan, not the 800,000 in the cap table and Dr. Patel\'s email. Post-closing availability is about 1.95 million, not 2.3 million.')
B('**Helix\'s $8 million "full pro rata" figure cannot be reproduced.** On our math Helix\'s pro rata is roughly $5.9–6.3 million. Diane Chowdhury, a director, is Managing Partner of Helix, so this is also a DGCL §144 interested-director issue.')
B('**The draft charter conflicts with the Term Sheet on most economic terms:** Series B dividend (8% vs. 6%), liquidation ranking (senior vs. pari passu), Qualified IPO threshold ($16/$50M vs. $24/$75M), who votes on automatic conversion and deemed liquidation, and the Series B protective provisions.')
B('**The requested "effective as of July 10" date cannot be backdated.** Under DGCL §141(f) the consent takes effect when the last director signs (or at a stated future time). The draft is written accordingly.')

# ---------- 2. Approach ----------
H('2. How the Draft Handles the Source Conflicts')
B('**Term Sheet governs.** Per Dr. Patel\'s instruction ("if there are any inconsistencies between the term sheet and the draft charter, go with the term sheet"), Exhibit B states the Series B terms as the June 2 Term Sheet sets them. The consent does **not** adopt the COI v2.3 Series B language. It directs that the Restated Certificate be conformed to Exhibit B before stockholder submission and filing, and bars filing any version that departs from Exhibit B on economic, ranking, conversion, voting, protective-provision, or board-designation terms without further board approval.')
B('**Brackets mark open facts.** Bracketed text is a fact we could not confirm from the file or a decision for the client (e.g., [March 8], 2022 Existing IRA date; [450,000] pool figure; [Chief Technology Officer]; [July 10], 2025). Each bracket is flagged in Section 3 below.')
B('**Items added beyond Dr. Patel\'s list.** The Term Sheet requires several items her email omits: stockholder approvals and class votes, Management Rights Letter, D&O increase to $10 million, $5 million key-person policies, Lead Investor counsel fee cap ($50,000), PIIA certificate, Secretary\'s certificate, good standing, subsequent closings within 60 days, Form D and blue-sky filings, the Section 152 consideration determination, and the Section 144 interested-director approval. Each is in the consent and listed in Item 21 below.')
B('**Board composition.** The consent uses the five current directors (Patel, Okonkwo, Chowdhury, Hartwell, Fielding). The 2022 consent named three directors, including Robert Tran (resigned June 2022); that reference was not carried forward.')
B('**Not included, for decision.** The Term Sheet\'s founder employment and single-trigger acceleration terms (TS §5.1) are not in the consent (Item 22).')

# ---------- 3. Discrepancy table ----------
H('3. Discrepancy Log')
P('Priority: **Critical** = must be resolved before the draft goes to the board; **High** = changes a term or a required approval; **Medium** = needs conforming or confirmation before signing; **Low** = housekeeping. "TS" = Term Sheet (June 2, 2025); "COI" = draft Second A&R Certificate v2.3 (June 28, 2025); "Cap" = cap table (July 1, 2025).', size=9.5)

rows = [
 ('1','Critical',
  '**Valuation does not reconcile.** TS §1.4 sets $8.00/share on a $160M pre-money. TS Ex. A counts 20,400,000 pre-money FD shares but divides $160M by "20,000,000" to reach $8.00. At 20.4M FD shares, $8.00 implies a $163.2M pre-money and a $203.2M post-money (25.4M × $8.00), not $160M/$200M. $160M ÷ 20.4M = **$7.84**. Ex. A\'s own formula (Common + Series A + total 4.5M pool) gives 20.75M and double-counts 350,000 exercised shares.',
  'Consent uses $8.00, 5,000,000 shares, and $40M (internally consistent, and matches Dr. Patel\'s email).',
  'Dr. Patel and Catalyze to confirm which term governs. If $7.84 governs, the share count rises to about 5.10M and Exhibit A, the authorized Series B count, and all cap math change.'),
 ('2','Critical',
  '**Plan pool overstated.** TS Ex. A: 450,000 available. Cap (Pre-Series B and Option Pool tabs) and Dr. Patel\'s email: ~800,000. Arithmetic: 3,000,000 reserve − 2,200,000 outstanding − 350,000 exercised = **450,000**. The Option Pool tab\'s own check flags that the reserve does not tie (3,350,000 ≠ 3,000,000). Post-closing availability is 4,500,000 − 2,550,000 = **1,950,000**, not the 2,300,000 in Cap.',
  'Recital and resolution use [450,000] (bracketed). Consent does not assume 800,000.',
  'Finance to correct Cap. Confirm no forfeitures or cancellations (Cap says none). Dr. Patel to revisit the rationale for the 1.5M increase: 1.95M post-increase is still available, but her "need" premise assumed 800,000.'),
 ('3','Critical',
  '**Helix pro rata does not reconcile.** TS §1.6 says Helix\'s $8M "represents its full pro rata entitlement." On Helix\'s holdings: 3,000,000 ÷ 18,900,000 (corrected pre-B FD) = 15.87% × 5,000,000 = 793,651 shares ($6.35M); on Cap\'s 19.25M = $6.23M; on 20.4M pre-money FD = $5.88M. $8M equals 20% of the round, which matches none of these bases. The governing pro rata definition is in the Existing IRA, which is not in the file.',
  'Consent recites $8M as stated in the TS, with the Existing IRA citation bracketed.',
  'Obtain the Existing IRA and Helix\'s pro rata notice. If entitlement is about $6M, the $1.7M–$2.1M excess is an allocation outside pro rata that other Major Investors may need to waive. Affects Northvale/Trestle allocations.'),
 ('4','High',
  '**Interested director.** Diane Chowdhury (Series A Director) is Managing Partner of Helix, which buys $8M. Dr. Patel\'s email says this is "not an issue since the terms are the same for all investors." Same terms do not remove the interest. DGCL §144 (as amended in 2025) requires disclosure and approval by disinterested directors (or stockholders) to obtain its safe harbor.',
  'Recital discloses the interest. Resolution approves the Helix purchase by disinterested directors (Patel, Okonkwo, Hartwell, Fielding).',
  'Confirm Ms. Chowdhury\'s disclosure and current §144 requirements. Item 3 makes this more sensitive. Confirm whether Helix (about 15% FD) could be a "controlling stockholder" (we think not).'),
 ('5','High',
  '**Series B dividend.** TS §2.1: non-cumulative 6% ($0.48/share). COI §4.2.1(h) and §4.2.2(b): 8% ($0.64/share).',
  'Exhibit B: 6%, per TS.',
  'Conform COI (Ridgeline markup pending). Dr. Patel to confirm 6%.'),
 ('6','High',
  '**Liquidation ranking.** TS §2.2: Series B pari passu with Series A, ratable. COI §4.2.3(a)(i)–(ii): Series B paid in full before Series A.',
  'Exhibit B: pari passu, per TS.',
  'Conform COI. Draft COI §4.2.5(a)(iii) would also require Preferred consent for a senior series. Verify against the filed First Restated Certificate.'),
 ('7','High',
  '**Qualified IPO threshold.** TS §2.4(a): $24.00/share (3x OIP) and $75M gross proceeds. COI §4.2.6(b)(i): $16.00 (2x) and $50M.',
  'Exhibit B: TS terms.',
  'Conform COI.'),
 ('8','High',
  '**Who votes on conversion and deemed-liquidation elections.** TS §2.4(b) and §2.2: a majority of Series B alone. COI §4.2.6(b)(ii) and §4.2.3(b): a majority of all Preferred voting together, with 5 days\' notice for DLE elections. Under the COI, Catalyze (3.125M of 8.75M Preferred votes, about 36%) cannot act alone.',
  'Exhibit B: Series B-only majority, per TS.',
  'Conform COI. Expect Series A (Helix) resistance; this is a commercial point for Dr. Patel and Catalyze.'),
 ('9','High',
  '**Series B protective provisions.** TS §2.7: separate Series B majority approval for ten categories (a)–(j), with no share threshold. COI §4.2.5(c): Series B separate vote for three items only, subject to a 1,250,000-share threshold that is not in the TS. Other items require a single-class Preferred vote (COI §4.2.5(a)).',
  'Exhibit B: TS list.',
  'Ridgeline to confirm whether the 1,250,000-share threshold was intended. Conform COI.'),
 ('10','Medium',
  '**Anti-dilution exclusions.** TS §2.5 lists six exclusions, including sponsored research, collaboration, and licensing (v), and requires Preferred Director approval for Plan and strategic exclusions. COI §4.2.6(c)(ii) lacks the separate (v) exclusion and requires approval by a majority of Preferred-elected directors.',
  'Exhibit B: TS exclusions.',
  'Conform COI.'),
 ('11','Medium',
  '**Drafting defects in COI v2.3.** (a) §4.2.6(c)(i): "(A)" is used for two different quantities, and the denominator is mislabeled. (b) Stray "#####" markdown in headings of §§4.2.3(a), 4.2.4, 4.2.5, and 4.2.6(c). (c) "Right-click to update Table of Contents" placeholder. (d) Signature date blank. (e) Art. VIII names Catalyze and Helix as "Exempted Persons"; confirm intended. (f) Recital 3 says stockholders have approved; that must be true at filing.',
  'N/A (the consent does not adopt these provisions).',
  'Raise with Ridgeline with the TS conformance list. Clean up before any filing version is produced.'),
 ('12','Medium',
  '**Series A terms cannot be verified.** COI §§4.2.1(h), 4.2.2(a), 4.2.3(a)(ii), and 4.2.5(b) restate Series A terms (6% dividend, $4.00 OIP, 1,000,000-share protective threshold, 5,000,000 authorized). The First Restated Certificate filed March 28, 2022 is not in the file.',
  'Consent refers to the First Restated Certificate without restating Series A terms.',
  'Pull the filed certificate from the Delaware Secretary of State and reconcile before the Series A restatement is finalized.'),
 ('13','Medium',
  '**Board size and Series B Director mechanics.** TS §2.8 and §4.1(e): expansion to six, and Yoon appointed "effective as of or immediately prior to the Closing." Dr. Patel\'s email: Yoon added "after closing." COI §4.2.4(b)(ii) has the Series B Director elected by Series B holders, so the Board cannot fill that seat before any Series B exists. Changing board size requires a Preferred majority under COI §4.2.5(a)(vii) and a Bylaws amendment. The Bylaws are not in the file.',
  'Board expansion at or before Closing. Yoon recommended for election by Series B holders at Closing; Board appointment only to the extent permitted [NTD].',
  'Confirm timing with Dr. Patel. Obtain the Bylaws. Add the Preferred approval to the stockholder consent. Catalyze to sign the Series B consent electing Yoon at Closing.'),
 ('14','Medium',
  '**Okonkwo\'s title.** TS §2.8(a) and §5.1: "Chief Scientific Officer." 2022 Series A consent and Cap: "Chief Technology Officer."',
  'Bracketed "[Chief Technology Officer]" in signature block and Authorized Officer definition.',
  'Confirm with Dr. Okonkwo and the Company\'s officer records; conform TS-based documents.'),
 ('15','Medium',
  '**Existing IRA date.** TS §1.6: "Amended and Restated Investors\' Rights Agreement dated as of March 8, 2022." The Series A closed March 28, 2022 (2022 consent; Cap). The 2022 consent contemplated a new IRA, not an amended and restated one. The March 8 date predates the closing.',
  'Bracketed [March 8], 2022.',
  'Obtain the Existing IRA to confirm date, title, and preemptive-rights waiver thresholds.'),
 ('16','Medium',
  '**Term Sheet copy is unsigned.** The file copy of the June 2 TS has blank signature lines for both parties and the binding-provision acknowledgments. Dr. Patel says it was executed June 2. The TS is non-binding except §§5.4 and 6.1–6.4.',
  'Consent refers to the TS "dated June 2, 2025" and ratifies its execution.',
  'Obtain the fully executed copy before the board package goes out.'),
 ('17','Medium',
  '**Effective date.** Dr. Patel asks that the consent be "effective as of July 10." Under DGCL §141(f), a consent takes effect when the last required director signs, or at a future time stated in the consent (within 60 days). Backdating to July 10 is not supportable if any signature comes later.',
  'Effectiveness clause: effective as of [July 10] only if all directors sign on or before that date; otherwise effective on the last signature.',
  'Confirm with Dr. Patel. Circulate for signature with a firm July 10 deadline.'),
 ('18','High',
  '**Stockholder approvals not in Dr. Patel\'s list.** The Restated Certificate needs stockholder approval (DGCL §242; written consent under §228; prompt notice to non-consenting holders under §228(e)). Increasing Common from 30M to 45M needs a Common class vote under §242(b)(2) unless the charter opts out. Series A and Preferred protective votes apply (see Items 5–9). Plan increase needs stockholder approval (Code §422; TS §4.1(b)).',
  'Consent recommends and directs submission and authorizes the "Required Stockholder Approvals."',
  'Prepare the stockholder consent now. Build the §228(e) notice list (includes former option exercisers). Restated Certificate must be filed before or at Closing.'),
 ('19','Medium',
  '**Preemptive and ROFR waivers.** Existing IRA rights of Major Investors and of Series A holders other than Helix (750,000 shares) to participate in new issuances. Not addressed in the email.',
  'Consent authorizes waivers under the Existing IRA and the existing ROFR and Voting Agreements.',
  'Identify each holder with preemptive rights and obtain waivers; confirm Existing IRA thresholds (Item 15).'),
 ('20','Medium',
  '**Transfer agent and cap table reconciliation.** TS §4.1(f) requires Stonebridge\'s records to match capitalization as of no more than five business days before Closing. Items 2, 3, and the post-closing totals (below) would carry into the new ledger. Cap post-closing FD = 25,750,000; corrected = 25,400,000 (21,250,000 + 2,200,000 + 1,950,000).',
  'Consent authorizes Stonebridge engagement and reconciliation before delivery of evidence to the Lead Investor.',
  'Finance to deliver a reconciled cap table before Stonebridge onboarding (target July 8).'),
 ('21','Medium',
  '**Items in the TS but not in Dr. Patel\'s list.** Management Rights Letter (TS §§3.4, 4.1(c)(vi)); D&O increase from $5M to $10M (TS §4.1(g)); key-person policies of $5M each on Patel and Okonkwo (TS §5.3); Lead Investor counsel fee cap of $50,000 (TS §6.1); PIIA certificate (TS §3.7); Secretary\'s certificate (TS §4.1(i)); legal opinion (TS §4.1(h)); good standing (TS §4.1(j)); subsequent closings within 60 days (TS §1.7).',
  'All included in the consent.',
  'Confirm with Dr. Patel. The current $5M D&O limit is not verifiable (no policy in file).'),
 ('22','Medium',
  '**Founder employment terms.** TS §5.1: at-will employment agreements, four-year vesting with one-year cliff, and single-trigger acceleration (100% within 12 months after a Change of Control). Not in the email. Founders are directors, so any board approval would be an interested-director action.',
  'Not included in the consent.',
  'Decide with Dr. Patel and Catalyze counsel whether board approval belongs in this consent or in a separate action.'),
 ('23','Low',
  '**Secretary.** TS §4.1(i) requires a certificate from the Secretary or an Assistant Secretary. The file does not identify who holds that office.',
  'Bracketed "[Secretary or Assistant Secretary]."',
  'Confirm.'),
 ('24','Low',
  '**Source documents missing.** Not in the file: Purchase Agreement, IRA, ROFR Agreement, Voting Agreement, Management Rights Letter, indemnification agreement form, Bylaws, Plan document, First Restated Certificate, Existing IRA/ROFR/Voting Agreement, D&O policy, Helix pro rata notice, and investor accreditation materials. The consent approves "forms presented to the Board," which we do not have.',
  'Forms to be attached to the minutes.',
  'Request from Dr. Patel and Ridgeline.'),
 ('25','Low',
  '**Non-Helix allocations.** TS §1.6: Northvale and Trestle allocations were "determined … by mutual agreement." Trestle (375,000 shares) falls below the 500,000-share Major Investor threshold in TS §3.2; Northvale (500,000) meets it exactly.',
  'Exhibit A reflects TS allocations; no change.',
  'Confirm investor status and any side arrangements; confirm accreditation.'),
 ('26','Low',
  '**Exclusivity and binding provisions.** TS binding provisions (§§5.4, 6.1–6.4) expire August 15, 2025 unless Closing occurs or the parties extend in writing.',
  'Consent does not change these dates.',
  'No action needed if Closing is July 15. Calendar the August 15 date as a backstop.'),
]

tbl = d.add_table(rows=1, cols=5)
tbl.style = d.styles['Table Grid']
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
widths = [0.35, 0.72, 2.55, 1.6, 1.78]
tbl.autofit = False
for j,w in enumerate(widths):
    tbl.columns[j].width = Inches(w)
_lay = OxmlElement('w:tblLayout'); _lay.set(qn('w:type'),'fixed'); tbl._tbl.tblPr.append(_lay)
hdrs = ['#','Priority','Issue and what the documents say','Treatment in draft consent','Action / owner']
for j,h in enumerate(hdrs):
    c = tbl.rows[0].cells[j]; c.width = Inches(widths[j]); shade(c, 'D9D9D9')
    c.paragraphs[0].paragraph_format.space_after = Pt(0)
    rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(8.5)
# repeat header
trPr = tbl.rows[0]._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); th.set(qn('w:val'),'true'); trPr.append(th)
for row in rows:
    cells = tbl.add_row().cells
    for j,val in enumerate(row):
        c = cells[j]; c.width = Inches(widths[j])
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
        rich(p, val, size=8.5)
        if j == 1:
            if val == 'Critical': shade(c, 'F4CCCC')
            elif val == 'High': shade(c, 'FCE5CD')
# no row splitting across pages
for row in tbl.rows:
    trPr = row._tr.get_or_add_trPr(); cs = OxmlElement('w:cantSplit'); cs.set(qn('w:val'),'true'); trPr.append(cs)

P('', after=2)

# ---------- 4. Checked and consistent ----------
H('4. Checked and Consistent Across Documents')
P('The following were checked and do not conflict: incorporation date (November 12, 2020) and Delaware file number (7891234) in all four documents; Common authorized 30M → 45M (TS, COI, Cap); Series A authorized 5,000,000 and outstanding 3,750,000 at $4.00 ($15M); Series B 5,000,000 shares at $8.00 = $40M; investor allocations total 5,000,000 shares, $40M, and 100%; total authorized 55M (COI, Cap); Plan reserve 3.0M → 4.5M (TS, COI, email, Cap); five current directors and six post-closing; board titles for Chowdhury, Hartwell, and Fielding; Ridgeline and Ashford names and Ridgeline address; $0.0001 par value throughout; Series A 6% dividend ($0.24) consistent within the COI. The Series B 8% dividend is internally consistent but conflicts with the TS (Item 5).', size=10)

# ---------- 5. Stockholder package ----------
H('5. Approvals and Filings Needed (Beyond Board Action)')
B('Stockholder written consent under DGCL §228 approving the Restated Certificate, the Plan Increase, and the required class and series votes (Item 18). §228(e) notice to non-consenting holders.')
B('Series A and Preferred protective-provision consents (COI §4.2.5; First Restated Certificate, to be verified).')
B('Form D within 15 days after the first sale (Rule 503); Massachusetts and other state blue-sky notices.')
B('Filing of the Restated Certificate with the Delaware Secretary of State before or at Closing, after stockholder approval.')
B('Form S-8 for the Plan Increase, if the Company will register Plan shares (to be confirmed).')

# ---------- 6. Next steps ----------
H('6. Recommended Next Steps and Timing')
B('**Before Monday, July 7 (first draft to Dr. Patel):** Dr. Patel decides Items 1, 3, 13, 14, 17, 21, and 22. Finance corrects the cap table (Items 2, 20). Request the executed TS, Existing IRA, First Restated Certificate, Bylaws, and draft SPA/IRA/ROFR/Voting forms (Items 15, 16, 24).')
B('**Ridgeline markup:** send the TS conformance list (Items 5–10) to Thomas Nakamura with our comments on the COI. The consent\'s conformance mechanic covers the gap if the markup is not final by July 7.')
B('**Tuesday, July 8:** Jonathan reviews the consent and this memo. Dr. Patel reviews on Tuesday per her email.')
B('**Wednesday–Thursday, July 9–10:** circulate to the five directors, and send the stockholder consent package to the Common and Preferred holders. Target all director signatures by July 10 (Item 17).')
B('**July 10–15:** stockholder consents effective, Restated Certificate filed, Stonebridge onboarded, D&O and key-person policies bound, closing deliverables circulated, and Closing on or before July 15.')
P('**Timing risk.** The July 15 Closing is achievable only if the stockholder approvals are in hand before the Restated Certificate is filed. If the Items 1–3 numbers change, the consent, Exhibit A, the stockholder consent, and the cap table all need to be re-run together.', after=6)

# ---------- 7. Scope ----------
H('7. Scope and Limits')
P('This memo and the draft consent are based only on the four documents listed in Dr. Patel\'s email and the 2022 Series A consent. We have not reviewed the Existing IRA, First Restated Certificate, Bylaws, Plan, or the draft transaction agreements, and we have not verified the Delaware filing history or D&O coverage. The DGCL references (§§141(f), 144, 152–153, 228, 242, and 422 of the Code) should be confirmed against current text before the consent is finalized, particularly §144, which was amended in 2025. The consent is a draft for attorney review and is not for circulation to the Investors or their counsel until approved by Jonathan Ashford.', size=10)

d.core_properties.title = 'Drafting Cover Memo — Series B Board Consent'
d.core_properties.author = 'Ashford, Kessler & Vance LLP (draft)'
d.save(OUT)
print('saved', OUT, len(rows), 'rows')
