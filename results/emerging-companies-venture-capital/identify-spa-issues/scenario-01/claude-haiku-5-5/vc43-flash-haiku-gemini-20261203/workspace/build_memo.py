from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(1)
sec.top_margin = sec.bottom_margin = Inches(0.9)

st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.08
for name, size in [('Heading 1', 13), ('Heading 2', 11), ('Heading 3', 10)]:
    h = doc.styles[name]
    h.font.name = 'Calibri'; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    h.paragraph_format.space_before = Pt(10 if name == 'Heading 1' else 7)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def add_runs(p, text):
    # simple **bold** markup
    parts = text.split('**')
    for i, part in enumerate(parts):
        if part == '':
            continue
        r = p.add_run(part)
        r.bold = (i % 2 == 1)
    return p

def para(text, bold=False, italic=False, size=None, align=None, after=None):
    p = doc.add_paragraph()
    if bold or italic or size:
        r = p.add_run(text); r.bold = bold; r.italic = italic
        if size: r.font.size = Pt(size)
    else:
        add_runs(p, text)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.25 + 0.25*level)
    p.paragraph_format.space_after = Pt(3)
    add_runs(p, text)
    return p

def numbered(text):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.space_after = Pt(3)
    add_runs(p, text)
    return p

def labeled(label, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(label + ' '); r.bold = True
    add_runs(p, text)
    return p

def table(headers, rows, widths, font=8.5, header_fill='D9E2F3'):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ''
        p = hdr[i].paragraphs[0]
        r = p.add_run(h); r.bold = True; r.font.size = Pt(font)
        p.paragraph_format.space_after = Pt(0)
        shade(hdr[i], header_fill)
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            lines = str(val).split('\n')
            for j, line in enumerate(lines):
                p = cells[i].paragraphs[0] if j == 0 else cells[i].add_paragraph()
                p.paragraph_format.space_after = Pt(0)
                parts = line.split('**')
                for k, part in enumerate(parts):
                    if part == '': continue
                    r = p.add_run(part); r.font.size = Pt(font); r.bold = (k % 2 == 1)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def issue(num, title, draft, ts, why, ask, fallback=None):
    doc.add_heading(f'{num}. {title}', level=3)
    labeled('Draft:', draft)
    labeled('Executed term sheet:', ts)
    labeled('Why it matters to the Company:', why)
    labeled('Recommended position:', ask)
    if fallback:
        labeled('Fallback (only with client sign-off):', fallback)

# ---------- header / footer ----------
hp = sec.header.paragraphs[0]
hp.text = 'PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION — ATTORNEY WORK PRODUCT'
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in hp.runs: r.font.size = Pt(7.5); r.bold = True
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run('Helios Series B — Issue Memo — Page '); r.font.size = Pt(8)
for code in ['PAGE']:
    run = fp.add_run(); run.font.size = Pt(8)
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = code
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
    run._r.append(f1); run._r.append(it); run._r.append(f2)

# ---------- title block ----------
para('MEMORANDUM', bold=True, size=15, align=WD_ALIGN_PARAGRAPH.LEFT, after=6)
hdr_rows = [
    ('TO:', 'Jonathan Whitmore, Lead Partner'),
    ('FROM:', '[Reviewing attorney]'),
    ('DATE:', '[●], 2024 (prepared against the November 4, 2024 comment deadline)'),
    ('CLIENT / MATTER:', 'Helios Therapeutics, Inc. (the “Company”) — Series B Preferred Stock Financing'),
    ('RE:', 'Issues adverse to the Company in the draft Series B documents, measured against the executed Term Sheet dated October 10, 2024 — prioritized'),
]
t = doc.add_table(rows=0, cols=2)
t.autofit = False
t.columns[0].width = Inches(1.45); t.columns[1].width = Inches(5.05)
for k, v in hdr_rows:
    c = t.add_row().cells
    c[0].width = Inches(1.45); c[1].width = Inches(5.05)
    c[0].text = ''; c[1].text = ''
    rr = c[0].paragraphs[0].add_run(k); rr.bold = True
    c[1].paragraphs[0].add_run(v)
    for cc in c: cc.paragraphs[0].paragraph_format.space_after = Pt(2)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
pPr = p._p.get_or_add_pPr(); pb = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '8'); bt.set(qn('w:space'), '1'); bt.set(qn('w:color'), '1F3A5F')
pb.append(bt); pPr.append(pb)

# ---------- I. Bottom line ----------
doc.add_heading('I. Bottom Line', level=1)
bullet('**The drafts do not track the term sheet.** Graystone Mitchell’s October 25 transmittal says the SPA, Charter and IRA “reflect the economic and governance terms … memorialized in the executed term sheet.” They do not. We count more than a dozen departures, several of which shift value away from the Company and its common and Series A holders by amounts in the tens of millions of dollars (Appendix A). The cover response should say so expressly, section by section.')
bullet('**Five items are critical and should be treated as deal-level issues:** (1) full-ratchet anti-dilution in place of the agreed broad-based weighted average; (2) a 1.5x preference plus 8% cumulative, compounding dividends in place of a 1x non-cumulative preference (the preference rises from $26.0M at closing to $39.0M, and to about $48.4M after four years); (3) a drag-along that a Series B majority can trigger alone at a $39M floor, at which price common and Series A receive nothing; (4) founder non-competes, employee non-solicits and an “all inventions” assignment that are void or unenforceable under California law, where the Company and both Founders work, and that expose the Company itself to statutory liability; and (5) a Board-level veto held individually by each Series B Director over any IP license, encumbrance or transfer, which the term sheet does not contemplate and which would block the sponsored research agreement that is itself a closing condition.')
bullet('**Pricing and capitalization do not reconcile.** The term sheet puts the 2,000,000-share pool increase in the pre-money “for all purposes.” On that basis the price is $3.00 (8,666,667 shares), not $3.27 (7,951,070 shares). The SPA also says post-closing fully diluted shares are 29,951,070, which omits the new pool, while §2.4 promises that the pool will not reduce Series B’s percentage. Those statements cannot all be true, and our own cap-table workbook gives two different post-closing totals.')
bullet('**Closing certainty is poor and partly outside the Company’s control.** On the September 30 cash figure (~$4.1M) and the stated burn (~$680K/month), cash falls below the $3.0M minimum-cash condition around mid-November and to roughly $2.4M by the December 15 outside date. The SPA also adds conditions tied to a third-party sponsored research agreement and an FDA “positive feedback” outcome that is not defined and that the Company cannot deliver on the timetable.')
bullet('**The Company cannot give the representations as drafted.** The §3.18 “no facts that might give rise to a claim” catch-all, the §3.19 full-disclosure representation and the §3.6 projections guarantee are unqualified, and the §8.1 indemnity is uncapped and joint and several with both Founders. Our own draft Disclosure Schedule says the Company cannot truthfully give §3.9 as drafted. That draft also carries internal bracketed notes and a privilege legend, and its schedule numbers do not track SPA Article 3. It cannot be delivered in its current form.')
bullet('**Recommendation.** Obtain the client decisions in Part VIII (pricing, cash plan, Founders’ separate counsel) before the markup goes out. Send comments by November 4 as a term-sheet conformity markup with a written issues list. Do not commit to the November 15 signing date until Priority 1 items are resolved with Graystone. Before any contact with Ridgeline, Pacific Ridge Bank or the sponsored research counterparty, obtain Pinnacle’s written consent under Term Sheet §22, which is binding.')

# ---------- II. Scope ----------
doc.add_heading('II. Scope, Assumptions and Limits', level=1)
labeled('Client and role.', 'We act for the Company. Dr. Narayanan and Dr. Heller are individual parties to the SPA with personal obligations (uncapped joint-and-several indemnity, restrictive covenants, re-vesting). Their interests diverge from the Company’s on several items below. We should not advise either Founder individually, and each should be told in writing to retain separate counsel now (see Part VIII).')
labeled('Documents reviewed.', '(1) Executed Summary of Terms dated October 10, 2024 (the “TS”), including Appendix A; (2) draft Series B Preferred Stock Purchase Agreement (the “SPA”); (3) draft Amended and Restated Certificate of Incorporation (the “Charter”); (4) draft Amended and Restated Investors’ Rights Agreement (the “IRA”); (5) our draft Disclosure Schedules (the “DS”); (6) our Capitalization workbook dated October 28, 2024 (four tabs); (7) Graystone Mitchell transmittal email of October 25, 2024 (the “Transmittal”).')
labeled('Documents not in the file (needed; see Part IX).', 'Voting Agreement; ROFR and Co-Sale Agreement; current charter and bylaws; the October 22, 2021 Series A documents; the 2019 Equity Incentive Plan and option ledger; Founders’ employment agreements and stock restriction agreements; the PIIA form; the BioVector engagement; the Pacific Ridge banking agreement; the Clearfield MSA; the Vertex letter; the interference or derivation file; the October 3 projections; and any sponsored research or FDA correspondence. Several conclusions below may change once these are reviewed.')
labeled('Binding status of the TS.', 'The TS is non-binding except §17 (exclusivity), §18 (expenses) and §22 (confidentiality). Under TS Appendix A, the body controls over the summary. The non-binding status does not help the Company’s negotiating position much, because Pinnacle signed the TS and the Transmittal represents the drafts as conforming. Each comment should cite the TS section being departed from.')
labeled('Assumptions behind the figures.', 'Cash of $4.1M at September 30, 2024 and a burn of $680K per month come from SPA §3.5 and DS 3.7 and are assumed constant, with no receipts or new financing. The waterfall in Appendix A assumes 14.8M common, with preferred converting where it is better off. It excludes the 3.0M-share pool and option exercise proceeds because strike prices are not in the file. Figures are illustrative.')
labeled('Authorities.', 'Statutory and case references are from our working knowledge and must be cite-checked before any external use. They are flagged where the analysis depends on them.')

# ---------- III. Priority table ----------
doc.add_heading('III. Priority Ranking at a Glance', level=1)
para('Priority key: **P1** = critical; resolve before signing and treat as a deal-level point. **P2** = high; resolve in this turn of comments. **P3** = medium; negotiate, or fix in cleanup.', after=4)
rows = [
 ['1', 'P1', 'Full-ratchet anti-dilution replaces broad-based weighted average', 'Charter §4.4.5(c); SPA §10.4', 'TS §7: broad-based WA with carve-outs (a)–(d)'],
 ['2', 'P1', '1.5x preference plus accruing, compounding 8% dividends, payable in cash on conversion', 'Charter §§4.4.2, 4.4.3(b), 4.4.5(d); SPA §§10.1–10.2', 'TS §§4, 5: 1x; non-cumulative; declared dividends only'],
 ['3', 'P1', 'Drag-along triggered by Series B majority alone; $39M floor; conflicting drafts; uncapped pro rata indemnity', 'Charter §§6.1–6.2; SPA §6.7; IRA §§7.1–7.3', 'TS §13: Series B majority “acting together with the Board”; threshold to be agreed'],
 ['4', 'P1', 'Founder non-compete, employee non-solicit and “all inventions” assignment void under California law; Company exposure', 'SPA §§6.4, 7.2(j); IRA §10.2', 'TS §14: “customary” covenants reasonably acceptable to Lead'],
 ['5', 'P1', 'Board-level IP veto held individually by each Series B Director; DLE expansion', 'Charter §§5.3–5.4; SPA §§1 (DLE), 6.1(b)', 'Not in TS; TS §8 protective provisions contain no IP veto'],
 ['6', 'P1', 'Price and capitalization: $3.27 vs. $3.00; pool omitted from post-closing FD; §2.4 covenant', 'SPA §§2.1, 2.4, 3.3; cap-table workbook', 'TS §§3, 10: pool increase “included in the pre-money … for all purposes”'],
 ['7', 'P1', 'Closing conditions outside Company control; $3M cash condition likely unachievable; MAC includes “prospects”', 'SPA §§7.2(a)–(e), (c), (f), (b)', 'TS §16: diligence “reasonable discretion”; $3M cash; no SRA or FDA condition'],
 ['8', 'P1', 'Reps and indemnity: §3.18 catch-all, §3.19 full disclosure, §3.6 projections guarantee, uncapped joint-and-several §8.1, pro-sandbagging', 'SPA §§3.6, 3.8, 3.18, 3.19, 8.1–8.4', 'TS silent; TS §16 contemplates only customary terms'],
 ['9', 'P2', 'Disclosure Schedule not deliverable: privileged internal notes, misnumbered schedules, factual gaps', 'DS (all); SPA Art. 3, Exh. D', 'n/a (process)'],
 ['10', 'P2', 'IP disclosure accuracy: Paragraph IV description, interference procedure, application identifiers, recorded assignments', 'DS Sch. 3.4/3.5; SPA §3.8', 'n/a (diligence)'],
 ['11', 'P2', 'Protective provisions and operating covenants beyond TS (debt $250K vs. $500K; $120K hiring and pay; capex; budget; affiliate deals)', 'Charter §4.4.7; SPA §6.2; IRA §2.1(d)', 'TS §8: four items (a)–(d); $500K debt'],
 ['12', 'P2', 'Ridgeline (66.7% of Series A) consent and waivers; TS §22 confidentiality limits outreach', 'Charter Art. IV; IRA recitals and signature page', 'TS §22 (binding)'],
 ['13', 'P2', 'Exclusivity runs 90 days and survives termination; BioVector fees uncapped', 'SPA §§6.9, 6.10, 9.9(i)', 'TS §17: 60 days (to Dec. 9); TS §18: BioVector cap to be agreed'],
 ['14', 'P2', 'New pre-emptive ROFR; overlapping pay-to-play; Common ROFR without permitted-transfer carve-out; conflicting SPA ROFR', 'IRA §§4, 5; SPA §§6.6, 6.8', 'TS §12: ROFR “subject to customary permitted transfers”; no pre-emptive right'],
 ['15', 'P2', 'Founder re-vesting and lock-up: three inconsistent forfeiture regimes; §83(b); conflicts with employment agreements', 'SPA §6.3; IRA §§8–9', 'TS §14: “to be discussed”'],
 ['16', 'P2', 'Redemption accretes dividends; Pinnacle alone (69.2% of Series B) controls every Series B majority', 'Charter §4.4.8; SPA §10.5', 'TS §19 (60% election) consistent, but dividend inclusion is not'],
 ['17', 'P2', 'Information-rights and governance add-ons: monthly reporting, budget veto, observer, D&O $5M, consultant PIIAs', 'IRA §§2, 10.1–10.3', 'TS §11: quarterly, annual, budget, inspection only'],
 ['18', 'P2', 'Corporate-opportunity renunciation for investors and affiliates', 'Charter Art. XIII', 'Not in TS'],
 ['19', 'P2', 'Conflicting forum and fee provisions (AAA arbitration vs. Chancery; prevailing-party fees)', 'SPA §§9.1–9.2; IRA §§11.3, 11.9; Charter Art. XII', 'TS §21: Delaware law'],
 ['20–35', 'P3', 'Authorized-share mismatch; pool stockholder approval; pay-to-play mechanics; Major Investor definitions; Knowledge definition; sunset mismatch; independent-director deadlock; NOL/§382; cleanup items (Part VI)', 'Various', 'Various'],
]
table(['#', 'Pri.', 'Issue', 'Where in drafts', 'Term sheet baseline'], rows, [0.4, 0.45, 2.55, 1.7, 1.6], font=8)

# ---------- IV. Priority 1 ----------
doc.add_heading('IV. Priority 1 — Critical Issues', level=1)

issue(1, 'Full-ratchet anti-dilution (replaces broad-based weighted average)',
 'Charter §4.4.5(c)(i)–(ii): on any issuance (or deemed issuance) of Additional Shares below the Conversion Price, the Conversion Price resets to the lowest issue price, “regardless of the number of Additional Shares.” §4.4.5(c)(v) expressly disclaims any weighted-average formula. SPA §10.4 repeats the full ratchet. The carve-outs are narrower than the TS: plan and strategic carve-outs each require the affirmative vote of a Series B Director; there is no equipment-leasing carve-out; there is no carve-out for newly issued venture-debt warrants (only warrants outstanding at filing are excluded, §4.4.5(c)(iv)(D)); and the stock-split and dividend carve-out is not expressly stated.',
 'TS §7: “broad-based weighted average” adjustment, subject to carve-outs (a) Board-approved plan grants, (b) conversions, (c) bona fide strategic, licensing or equipment-leasing transactions approved by the Board, and (d) splits, dividends and recapitalizations.',
 'Under a full ratchet, one issuance at any price below $3.27 resets the Series B conversion price to that price, however small the issuance. Illustration: 1,000,000 shares issued at $2.00 would lift Series B’s as-converted shares from 7.95M to about 13.0M (+5.05M shares), at the expense of common and Series A. Under broad-based weighted average the same issuance produces a Conversion Price of about $3.23 and about 95,000 additional shares. Foreseeable triggers include venture-debt warrants (the Pacific Ridge line is a live example), CRO or advisor equity, a down-round bridge, and any IPO priced below $3.27 that does not qualify. The draft also makes the Company responsible for policing deemed issuances under option and warrant grants.',
 'Conform Charter §4.4.5(c) and SPA §10.4 to TS §7: broad-based weighted average, with carve-outs (a)–(d) and an express carve-out for Board-approved equipment leasing and venture-debt warrants (with a cap in shares). Remove the Series B Director approval condition from the plan and strategic carve-outs, or make it a Board-level requirement only. Delete §4.4.5(c)(v)’s disclaimer, which exists only to exclude the TS formula.',
 'None. The TS is explicit. If Pinnacle presses for more down-round protection, the response is a narrow pay-to-play or a pre-agreed bridge mechanism, not a full ratchet.')

issue(2, 'One-and-a-half times preference, accruing compounding dividends, and cash dividends on conversion',
 'Preference: Charter §4.4.3(b) and SPA §10.1 give 1.5x the Original Issue Price ($4.905 per share) plus “all accrued and unpaid dividends (whether or not declared).” Dividends: Charter §4.4.2(a)–(b) and SPA §10.2 make dividends 8% per year, cumulative, accruing daily whether or not declared, and compounding annually. Payment: Charter §4.4.2(c) and §4.4.5(d) require accrued dividends to be paid in cash on liquidation, redemption and conversion, including automatic conversion on a Qualified IPO. Junior block: Charter §4.4.2(d) bars any dividend on common or Series A until Series B is paid in full.',
 'TS §5: 1x Original Issue Price plus declared but unpaid dividends, non-participating. TS §4: 8% non-cumulative dividends, “shall not accrue,” payable only when and if declared.',
 'This is the largest value transfer in the package. At closing the Series B preference is $26.0M under the TS and $39.0M under the drafts (+$13.0M). Under the drafts, accrued dividends add $2.1M in year 1, $4.3M in year 2, $6.8M in year 3, $9.4M in year 4 and $12.2M in year 5, so the preference reaches about $48.4M at year 4 and $51.2M at year 5 (Appendix A, Table 1). At a $75M exit, common receives $20.3M under the drafts against about $38.2M under the TS, and at $100M, $40.2M against $54.9M (Table 2). On a Qualified IPO, the Company would owe roughly $9.4M of accrued dividends in cash at year 4, a material share of the $75M IPO threshold. The junior block also restricts any future common dividend or repurchase, which the Company would not otherwise accept.',
 'Conform to TS §§4–5: 1x preference; declared but unpaid dividends only; non-cumulative and non-accruing 8% dividend (when and if declared). Delete the compounding language, the whether-or-not-declared language, the cash-on-conversion requirement and the cumulative junior block. Make Article 10 of the SPA match the Charter, and state that the Charter controls, as SPA Art. 10 already does.',
 'None. TS Appendix A describes the preference as “1x non-participating” and dividends as “non-cumulative.”')

issue(3, 'Drag-along: Series B majority alone, $39M floor, and inconsistent drafts',
 'Charter §6.1 binds all stockholders when a majority of Series B approves a Drag-Along Sale. No Board approval is required. The threshold (§6.1(b)–(c)) is 1.5x the aggregate Series B Original Issue Price, which is $39.0M. The waterfall then applies (§6.2(c)). IRA §7.1 requires both a Series B majority and Board approval including one Series B Director, so the two drafts conflict. SPA §6.7 uses the same $39M threshold with no Board condition and requires each stockholder to bear a pro rata share of escrow, holdback and indemnity without a stated cap. IRA §7.3 caps several liability at net proceeds. SPA §8.1 makes the Founders jointly and severally liable without a cap.',
 'TS §13: drag-along by holders of a majority of Series B “acting together with the Board”; the minimum threshold is “to be agreed upon in the definitive agreements”; mechanics go in the Voting Agreement.',
 'Pinnacle holds 5,504,587 of 7,951,070 Series B shares (69.2%). Under the Charter, Pinnacle alone can approve a sale of the Company. The $39M floor equals the Series B preference alone (and about 40% of the $98M post-money). At $39M, common and Series A receive zero under the drafts and $6.7M and $6.3M respectively under the TS (Table 2). The IRA Board condition is the only check, and the Charter does not contain it. The Founders would bear uncapped joint-and-several exposure on a sale they cannot block.',
 'Delete the Charter’s Board-free trigger. Require Board approval, including at least one non-Series B director, and approval of the Common majority (or at least the Founders). Set the threshold as a negotiated figure, not 1.5x the Series B price; propose a level that returns the full preference stack and gives common a meaningful return (for example, not less than 3x the aggregate Series B Original Issue Price, or about $78M, subject to the client’s view). Limit each holder’s indemnity to its pro rata share of proceeds, several, and capped at proceeds actually received. Carve Founders out of any drag indemnity beyond their own representations about title and authority.',
 'If the client prefers a lower floor for deal certainty, accept a Board-approved threshold with a supermajority Common vote (not Series B alone).')

issue(4, 'Founder covenants: void under California law; Company exposure',
 'SPA §6.4(a): 36-month post-termination worldwide non-compete covering any product “targeting kinase pathways.” §6.4(b): 36-month non-solicit of employees, consultants, collaborators and academic researchers. §6.4(c): assignment of all inventions made during employment and for 24 months after, “regardless of whether such inventions relate to the Company’s business.” §7.2(j) makes execution of these covenants a closing condition. IRA §10.2 requires PIIAs from all employees and consultants in a form “reasonably satisfactory to the Lead Investor.” SPA §9.1 chooses Delaware law. The Transmittal says these terms are “consistent with Delaware law.”',
 'TS §14: “customary” non-competition and non-solicitation agreements in form “reasonably acceptable to the Lead Investor.” PIIAs for officers and employees in a form “reasonably acceptable to the Investors” (TS §16(c)).',
 'All employees, including both Founders, work in South San Francisco (DS 3.10; SPA §3.1). California law therefore governs in substance. Under Bus. & Prof. Code §16600, a restraint that prevents a person from engaging in a lawful profession is void, and §16600.5 (effective January 1, 2024) makes such a restraint unenforceable regardless of where or when it was signed. It is also unlawful for an employer to enter into or attempt to enforce one, and the statute creates a private right of action with fees. Section 16600.1 required notice by February 14, 2024 to current employees, and to former employees employed after January 1, 2022, whose agreements contained a non-compete. The sale-of-business exception in §16601 does not reach a minority founder’s investment in a financing. California courts also void employee non-solicits (AMN Healthcare, Inc. v. Aya Healthcare Services, Inc., 28 Cal. App. 5th 923 (2018)) and reject narrowed restraints (Edwards v. Arthur Andersen LLP, 44 Cal. 4th 937 (2008)). Labor Code §925 generally bars requiring a California-based employee, as a condition of employment, to accept a non-California choice of law or forum (unless the employee was individually represented by counsel in negotiating the term). Delaware choice of law does not cure the problem, and Delaware courts have recently declined to enforce overbroad covenants and to blue-pencil them (Kodiak Building Partners, LLC v. Adams (Del. Ch. 2022); Sunder Energy, LLC v. Jackson (Del. Ch. 2023)). On inventions, Labor Code §2870 excludes inventions developed on the employee’s own time without company resources and unrelated to the business, and §2872 requires written notice. The “regardless of relation” language is therefore unenforceable in part, and under §432.5 the Company may not require an employee to sign a term it knows is unlawful. The Company, as employer and party, carries the statutory risk. The Founders carry the personal risk, which is a further reason for separate counsel.',
 'Remove the non-compete (§6.4(a)) and the employee, consultant and collaborator non-solicit (§6.4(b)). Replace them with California-compliant protections: confidentiality and trade-secret non-use covenants; a present assignment of inventions related to the Company’s business, with the §2870 notice; and an invention-holdover tail limited to business-related inventions for a short, defined period, drafted with California counsel. Delete §7.2(j) as a closing condition or replace it with the compliant package. Confirm whether the §16600.1 notice was given, and review the Founders’ 2019 employment agreements “as amended” for existing non-competes, which may need notice now. Correct the Transmittal’s statement in writing.',
 'If Pinnacle insists on a retention lever, use the re-vesting in SPA §6.3 (Issue 15), which is lawful, rather than a restraint on competition.')

issue(5, 'Board-level IP veto held by each Series B Director; overbroad DLE',
 'Charter §5.3: no sale, assignment, transfer, license (exclusive or non-exclusive), sublicense, encumbrance or pledge of any “Intellectual Property” without the prior written consent of each Series B Director, regardless of value. “Intellectual Property” includes “regulatory filings and associated data” and “clinical data.” The veto cannot be overridden by the full Board, applies notwithstanding Charter or bylaws, and can be amended only with each Series B Director’s consent. Charter §5.4 requires a Series B Director on any IP committee. SPA §6.1(b) reads “either” Series B Director may veto, but then requires that “both” vote in favor, applies only to “material” IP, and cannot be amended without each Series B Director’s consent. SPA definition of Deemed Liquidation Event adds “any Change of Control” and “any exclusive license of all or substantially all of the Company Intellectual Property.” Charter §4.4.4(a) is narrower.',
 'Not in the TS. TS §8 protective provisions (a)–(d) contain no IP consent right. TS §5(c) leaves other DLEs to the definitive agreements.',
 'The Company’s near-term plan depends on IP-touching transactions: the sponsored research agreement that is a closing condition (SPA §7.2(d)), any settlement or licence in the Vertex or Meridian matters, CRO and data-sharing agreements (clinical data is defined as IP), and the Pacific Ridge facility, which will ordinarily take a security interest that is an “encumbrance.” Under the drafts, Pinnacle’s two designees would each hold a veto, and the Company could not sign a routine CRO or SRA deal without them. The SPA and Charter also disagree about whether the veto is “either” or “both.” Whether a certificate can confer an individual director veto of this kind raises questions under DGCL §§141(a) and 102(b)(1) that we have not analyzed. The DLE expansion means a licence of core IP could also trigger the liquidation waterfall and a Series B class vote.',
 'Delete Charter §5.3 and §5.4 and SPA §6.1(b). If the investors need a protection, offer a stockholder-level consent (majority of Series B, consistent with Charter §4.4.7) limited to a sale or exclusive worldwide licence of all or substantially all of the core kinase-inhibitor IP (the HT-201 family), above a stated value. Carve out non-exclusive licences, research and clinical agreements, CRO and data agreements, settlements in the ordinary course, and liens in favor of the Company’s lenders. Conform the DLE definition in the SPA to the Charter, and delete the exclusive-licence and Change-of-Control prongs.',
 'Board approval by majority vote, with a Series B Director’s consent required only for a transaction within the protected category above.')

issue(6, 'Pricing and capitalization: $3.27 versus $3.00; pool omitted from post-closing count',
 'SPA §2.1 sets $3.27 as $72M divided by 22,000,000. SPA §3.3 states that the 22,000,000 “does not include the 2,000,000-share increase to the option pool” and that post-closing fully diluted shares will be 29,951,070. Post-closing FD should include the increased pool, giving 31,951,070 shares. At that count Series B holds 24.89%, not the 26.5% implied by the TS’s $72M pre-money and $98M post-money (26/98). SPA §2.4 states that pool dilution will be borne by common and Series A and “shall not reduce the percentage ownership of the Series B … on a post-Closing, fully-diluted basis.” That covenant is achievable only at $3.00. Our own workbook gives 29,951,070 on the Summary tab and 31,951,070 on the Detailed tab.',
 'TS §3: pre-money $72M on 22,000,000 fully diluted shares, comprising 3,000,000 pool shares. TS §3 and §10: the 2,000,000-share increase “shall be included in the pre-money fully-diluted capitalization for all purposes.” On that basis, the pre-money count is 24,000,000 shares and the price is $72M / 24M = $3.00. The TS price of $3.27 is computed as if the increase were not in the pre-money.',
 'The discrepancy runs in the Company’s favor at $3.27 (fewer shares issued) and against the Company at $3.00. The investors will say the TS’s own words require $3.00. At $3.00 Series B receives 8,666,667 shares (715,597 more; about $2.15M of value at $3.00), and the post-money fully diluted percentage for Series B is 26.5%, as the TS implies. The Company, Narayanan and Heller would each lose about 0.4 points (Narayanan from 19.40% to 18.98% of FD). The Company also warrants the capitalization in SPA §3.3 and the §2.4 covenant. As drafted, both would be inaccurate at signing, and §8.1 indemnity is uncapped. This is a price decision for the Board and stockholders, not a drafting point.',
 'Before the markup goes out, the client should decide between: (A) holding $3.27, deleting the “shall not reduce” sentence in §2.4, restating the post-closing FD count at 31,951,070 with Series B at 24.89%, and accepting Pinnacle’s likely response that the TS is contrary to its own words; or (B) moving to $3.00 (8,666,667 shares), which resolves the covenant and the TS language but costs existing holders about 715,597 shares. Either way, correct the cap table so both tabs agree, and conform the Charter’s 7,951,070 designation, SPA §2.3 and Exhibit A. Our recommendation is to ask Graystone in writing which share count Pinnacle is underwriting before November 4.',
 'None on the count. Price is a Board decision that may also need stockholder approval.')

issue(7, 'Closing conditions outside the Company’s control; cash condition; MAC definition',
 'SPA §7.2(a): diligence satisfactory to Lead “in its sole and absolute discretion.” §7.2(b): reps true “in all respects” (materiality qualifiers apply only in part). §7.2(c): no Material Adverse Change, which includes “prospects.” §7.2(d): a sponsored research agreement with a “Tier 1” academic medical center on terms reasonably satisfactory to Lead, with Lead deciding “Tier 1.” §7.2(e): a completed pre-IND (Type B) meeting with “positive feedback.” §7.2(f): cash of at least $3,000,000 “as of the Closing Date.” §7.2(g): PIIAs from all current employees, in a form approved by Lead. §7.2(i)–(k): founder agreements and transaction documents “in form and substance satisfactory to the Lead Investor.” §7.2(l): our opinion on customary matters. The lead-in lets Lead waive any condition for all Purchasers. §9.9: only Lead may terminate for failure of conditions, and nothing gives the Company a remedy against a non-funding Purchaser beyond termination.',
 'TS §16 lists: (a) diligence satisfactory to the Lead Investor in its “reasonable discretion”; (b) definitive agreements “in form and substance satisfactory to the parties and their respective counsel”; (c) PIIAs from officers and employees; (d) minimum cash of $3,000,000 as of Closing; and (e) “such other conditions as are customary.” There is no MAC condition, no sponsored research condition and no FDA condition.',
 'Cash. The SPA’s $4.1M cash at September 30 and the $680K monthly burn put cash below $3.0M around November 18, and at about $2.4M on December 15 with no financing. As the SPA stands, the financing will fail its own condition unless it closes by mid-November or the Company raises a bridge. This gives Pinnacle a free option to re-price or walk. FDA. FDA does not grade a meeting as “positive,” and Type B meeting outcomes come as written responses and minutes, so the condition is undefined and invites dispute. A Type B meeting also depends on FDA scheduling after a formal request. We need to confirm whether a request has been filed; if not, December 15 is unlikely. The SRA is with a third party, and Lead can refuse “Tier 1” status. MAC. Including “prospects” lets Pinnacle claim a MAC from the Vertex letter, the interference or the FDA timeline. Those are matters disclosed or known to Pinnacle. Diligence. Sole discretion means Pinnacle can refuse to close for any reason.',
 'Delete §7.2(d) and (e) as conditions. Recast them as covenants of the Company to use commercially reasonable efforts, and make Outside Date extendable by 30 to 60 days on FDA or SRA delay. Measure cash “immediately prior to funding, excluding the Series B proceeds,” which is how TS §16(d) should be read, and consider a bridge if cash is short. Restore “reasonable discretion” in §7.2(a). Delete “prospects” from the MAC definition and carve out matters disclosed in the DS. Use a materiality (MAE) bring-down, except fundamental representations. Change “satisfactory to Lead” to “reasonably satisfactory to the Lead and the Company” in §7.2(g)–(k). Require each Purchaser to satisfy its own funding and waive conditions only for itself. Add specific performance for the Company against any Purchaser that fails to fund. Narrow the §7.2(l) opinion so it does not cover non-compete enforceability or any matter outside our opinion practice.',
 'If Pinnacle insists on the SRA and FDA conditions, convert them into a Company covenant with a long-stop date and a corresponding Lead covenant to fund a bridge if the milestone is missed.')

issue(8, 'Representations and indemnity: unqualified catch-alls, projections guarantee, uncapped joint-and-several indemnity',
 '§3.18: the Company has “no knowledge of any facts or circumstances that might give rise to any claim,” and “Knowledge” includes all officers and directors after reasonable inquiry. §3.19: no omission of any material fact relating to “prospects,” a 10b-5-style statement. §3.6: projections are “accurate in all material respects and are achievable.” §3.8: owns or validly licenses all IP “as proposed to be conducted,” with a knowledge qualifier on infringement only. §8.1: the Company and each Founder, jointly and severally, indemnify every Purchaser and its affiliates for any inaccuracy in any representation (no materiality scrape, no basket, no cap), any breach of any covenant in any Transaction Agreement, and fraud. §8.3: pro-sandbagging. §8.4: six-year survival for all representations (enforceable under 10 Del. C. §8106(c) when stated in writing for a contract of $100,000 or more). There is no exclusive-remedy clause.',
 'TS silent on Company indemnity. TS §16 contemplates only customary closing conditions and definitive agreements.',
 'The Company cannot make §3.18 or §3.19 accurately, as our DS notes concede. A representation that cannot be made is a closing-date breach and an uncapped claim. Because the Founders are jointly and severally liable, a claim against the Company is a claim against each Founder for the full amount. §3.6 turns a forecast into a warranty of accuracy. The Knowledge definition makes the Series B designees’ knowledge the Company’s knowledge after closing. Survival and pro-sandbagging together mean the Company bears the investors’ diligence risk for six years. An indemnity of this kind is, in our view, well outside what a preferred round of this type typically contains.',
 'Delete §3.19 and the §3.18 catch-all. Replace §3.18 with a knowledge-qualified, materiality-qualified representation limited to pending or threatened claims against the Company and identified in the DS. Replace §3.6 with a good-faith representation (projections prepared in good faith on assumptions believed reasonable when made). Qualify §3.8 by knowledge and by the DS. Knowledge: actual knowledge of named individuals after due inquiry, excluding Purchaser designees. §8.1: delete the Company indemnity, or cap it at the Purchase Price, add a basket and materiality scrape, limit survival to 12 to 18 months, make Founder liability several and capped at proceeds received, and make the SPA’s remedies exclusive except for fraud. Delete §8.3 or limit it to the Purchasers’ actual knowledge through a named individual.',
 'Basket of about 1% of purchase price and cap at the purchase price; 18-month survival; Founders liable only for their own representations.')

# ---------- V. Priority 2 ----------
doc.add_heading('V. Priority 2 — High Issues', level=1)

issue(9, 'Disclosure Schedule cannot be delivered in current form',
 'Our DS contains bracketed internal notes (“for internal Company counsel use”), a legend “PRIVILEGED AND CONFIDENTIAL — ATTORNEY WORK PRODUCT,” and statements that the Company “cannot truthfully make” the §3.9 representation and “takes exception” to §3.7(c) (which does not exist). Its schedule numbers do not track SPA Article 3, so disclosures do not qualify the representations they are meant to qualify (table below). The DS introduction treats items as disclosed across all schedules. The SPA lead-in limits cross-disclosure to the “correspondingly numbered” representation. DS 3.7 says the Company has delivered six-month interim financials; SPA §3.5 says nine-month. DS 3.6 says no contracts exist with any Purchaser, but TS §18 and SPA §6.10 are contracts with the Lead. The patent application numbers (HT-2019-001 and so on) are internal docket identifiers, not USPTO serial numbers. Option grant details and exercise prices are placeholders.',
 'Exhibit D of the SPA lists required schedules 3.3, 3.5, 3.8, 3.9, 3.12, 3.13 and 3.18. None of those numbers matches the DS.',
 'Delivering the DS as drafted would waive privilege over internal analysis, put in writing an admission that the representations cannot be made (which supports a fraud carve-out claim under §8.1(d)), and leave the IP and litigation disclosures attached to the wrong representations. Under the lead-in, the PTAB proceeding and the Vertex letter would qualify SPA §3.5 (financial statements) and §3.4 (subsidiaries), not §3.8 (IP) or §3.9 (litigation).',
 'Rebuild the DS from a clean template keyed to SPA Article 3. Move the internal analysis to a separate privileged issues list that is never delivered. Remove the legend and every bracketed note. Conform the cross-disclosure language to the SPA lead-in, or get the SPA to adopt the broader standard. Fix factual items (financial statement period; Purchaser contracts; USPTO serial numbers; option ledger; capitalization placeholders).',
 None)

doc.add_paragraph().add_run('DS-to-SPA numbering mismatch').bold = True
table(['DS schedule (as drafted)', 'Subject in DS', 'SPA section it actually corresponds to', 'Correct DS number'], [
 ['3.2', 'Capitalization', 'SPA 3.2 Authorization', '3.3'],
 ['3.4', 'Intellectual property', 'SPA 3.4 Subsidiaries', '3.8'],
 ['3.5', 'Litigation (PTAB; Vertex letter)', 'SPA 3.5 Financial Statements', '3.9'],
 ['3.6', 'Material contracts', 'SPA 3.6 Projections', '3.12'],
 ['3.7', 'Financials and projections', 'SPA 3.7 Absence of changes', '3.5 / 3.6'],
 ['3.8', 'Tax', 'SPA 3.8 Intellectual property', '3.11'],
 ['3.9', 'Absence of changes; undisclosed liabilities', 'SPA 3.9 Litigation', '3.7 / 3.16 / 3.18'],
 ['3.10', 'Employees', 'SPA 3.10 Compliance with laws', '3.13'],
 ['3.11', 'Compliance with laws', 'SPA 3.11 Tax', '3.10'],
], [1.3, 2.0, 2.1, 1.1], font=8)

issue(10, 'IP disclosure: legal characterization and factual gaps',
 'DS 3.4 and 3.5 describe (a) a “paragraph IV certification” under 21 U.S.C. §355(b)(2)(A) from Vertex Kinase Sciences relating to pending application HT-2020-002, with a 45-day suit window to trigger a 30-month stay; and (b) “Interference No. 106,987” declared May 3, 2024 on application HT-2022-005 (filed February 28, 2022), described as turning on “senior filing date.” SPA §3.8 states Dr. Heller is named on all seven applications and Dr. Narayanan on three.',
 'TS silent. TS §22 applies to all communications about these matters.',
 'Paragraph IV certifications are filed by ANDA or 505(b)(2) applicants against patents listed in the Orange Book for an approved NDA (21 U.S.C. §355(b)(2)(A), §355(j)(2)(A)(vii)). The Company has no approved NDA and no listed patent, and a pending application cannot be the subject of such a certification. Either the letter is something else (an invalidity or infringement assertion, or a notice under another regime), or the DS description is wrong and the 45-day clock does not run. The interference is also anomalous. Since the America Invents Act took effect on March 16, 2013, interference proceedings are generally unavailable for applications with effective filing dates on or after that date, and disputes proceed as derivation proceedings (AIA §3(n)(1)). “Senior filing date” is pre-AIA language. Until we see the papers, we do not know whether the proceeding is a derivation proceeding, what the deadlines are, or whether it is live. Also: inventorship on all seven applications names Dr. Heller, and ownership depends on recorded assignments from both Founders and any other contributor. If the founders’ PIIAs lacked a present assignment, ownership of pending applications is at risk.',
 'Obtain the Vertex letter and the proceeding papers now. Have patent counsel confirm the nature, forum, status and deadlines of each matter. Correct DS 3.4 and 3.5 to the accurate characterization, and say “no proceeding has been filed” only if that is true. Provide USPTO serial numbers and confirm recorded assignments from each named inventor. Confirm whether the IP is insured and whether a litigation reserve is needed for the financial statements.',
 None)

issue(11, 'Protective provisions and operating covenants go well beyond the TS',
 'Charter §4.4.7 lists twelve consent items (a)–(l). Beyond TS §8(a)–(d), they add: (e) single capex over $100K or annual capex over $500K; (f) hiring, terminating or changing compensation of anyone earning over $120K; (h) any repurchase of stock, with no carve-out for net exercise or tax withholding; (i) any change in authorized shares of any class; (j) approval of the annual budget and any quarterly variance over 10%; (k) any transaction with a founder, officer, director or 5% holder; and (l) any change in line of business. Debt threshold is $250K (Charter §4.4.7(d); SPA §6.2(d)) against $500K in TS §8(d). SPA §6.2 adds consent to any increase in authorized Preferred and to any “voting rights” issue, and has no sunset, while the Charter sunsets at 1,000,000 Series B shares.',
 'TS §8: four protective provisions (a)–(d) on the Series B majority’s consent: charter amendment adverse to Series B; senior or pari passu securities; Liquidation Event; and debt over $500,000.',
 'DS 3.10 says 18 of 28 employees earn over $120K. Under the drafts, a Series B majority (Pinnacle alone) must approve any hire, termination or pay change for most of the workforce. Pacific Ridge’s $500K revolver (DS 3.6, item 8) would be restricted at $250K, and the Company’s ordinary obligations (CRO minimums, lease renewal due May 31, 2025) may count as “financial obligations” under SPA §6.2(d). Budget approval by the Series B majority is in addition to the Board vote in IRA §2.1(d). Affiliated-party consent under §4.4.7(k) would capture the Founders’ own compensation, and the Clearfield and Vasquez arrangements if they are affiliate-related.',
 'Conform Charter §4.4.7 and SPA §6.2 to TS §8(a)–(d), with the $500,000 threshold and an express exclusion for trade payables, CRO and lease obligations in the ordinary course, and the Pacific Ridge facility up to $500K. Delete (e), (f), (h) (other than a net-exercise and withholding carve-out), (i), (j) and (l) or move them to Board approval. Keep (k) only for transactions with the Founders outside ordinary-course compensation already approved by the Board. Use the Charter’s 1,000,000-share sunset in the SPA. Delete the budget approval in IRA §2.1(d) to the extent it duplicates the Board process.',
 'Accept (f) only for Key Employees (officers), with an ordinary-course exception for hires and pay changes within the approved budget.')

issue(12, 'Ridgeline consent, Series A class votes, and TS confidentiality',
 'Ridgeline holds 2,800,000 of 4,200,000 Series A shares (66.7%), so it alone supplies a Series A majority. The new Charter subordinates Series A to a senior Series B, adds Series B consent rights, and amends Series A’s protective provisions (Charter §4.3.4). Ridgeline is not a party to the SPA and is not among the TS §2 investors. Its only signature is an “acknowledgment” of the IRA restatement. The IRA recitals say Cascadia and Ridgeline “consent” by execution “or of a joinder”; Ridgeline has not joined. The Transmittal asks the Company to coordinate with Pacific Ridge Bank on consents.',
 'TS §22 (binding): confidentiality of the TS and of the negotiations. Disclosure is limited to directors, officers, employees, attorneys, accountants and professional advisers, plus disclosure required by law and disclosure needed to enforce the TS. Disclosure to other persons requires the written consent of the other parties.',
 'Without Ridgeline’s written consent, the Charter cannot be filed: the increase in the senior class, the subordination of Series A and the change to its protective provisions each require a Series A class vote (DGCL §242(b)(2); Charter §4.3.4). Ridgeline may also hold preemptive or ROFR rights under the 2021 documents that the Series B issuance would trigger; we have not seen those documents. Approaching Ridgeline, Pacific Ridge or the SRA counterparty without Pinnacle’s written consent would breach §22 (which is binding), and §22(a) does not cover those audiences.',
 'Obtain Pinnacle’s written consent under §22 to the specific disclosures needed for Ridgeline, Pacific Ridge and the SRA counterparty. Prepare a Ridgeline consent package: a Series A class consent to the Charter, a waiver of any preemptive or ROFR rights, and termination or amendment of the 2021 IRA, ROFR and Voting Agreement. Make the Ridgeline consent a Company-controlled closing deliverable, and resolve the Charter’s stockholder approval mechanics (Common and Series A class votes) before signing.',
 None)

issue(13, 'Exclusivity runs longer than the TS and survives termination; BioVector fees uncapped',
 'SPA §6.9: no-shop from the Agreement Date until closing or 90 days, binding the Company and the Founders and their advisers; the Company must notify Lead of any approach. SPA §9.9(i): the no-shop survives termination for the full 90 days. SPA §6.10(b): BioVector’s fees are payable “without any cap.”',
 'TS §17 (binding): 60 days from October 10, to December 9, 2024. TS §18 (binding): BioVector fees are subject to a cap “to be agreed … prior to engagement.” Graystone is capped at $75,000.',
 'Under the SPA, the Company could be unable to talk to other investors, a bank or a partner for roughly three months after a failed deal. The uncapped BioVector obligation falls on the Company without the agreed cap that TS §18 requires. The TS cap must be agreed before BioVector is engaged. If BioVector has already been engaged, the Company may have exposure that must be assessed now.',
 'Align the no-shop to TS §17: ends December 9, 2024 (or on termination if earlier), with no survival beyond that date. Carve out bank financing, SRA and ordinary-course business arrangements. Confirm the BioVector cap in writing now and insert it in §6.10(b). Clarify that the Company’s obligation to reimburse Graystone is capped at $75,000 whether or not Closing occurs, as TS §18 says.',
 None)

issue(14, 'New pre-emptive right, overlapping pay-to-play, and Common ROFR without permitted-transfer carve-out',
 'IRA §4.1: a pre-emptive right for all Major Investors on any issuance of New Securities (any equity or convertible security, including notes and warrants), with 20-day notice, 15-day acceptance and 10-day re-offer periods. Its exclusions are narrow: they do not cover lender warrants, equipment leasing, CRO or advisor equity, or licensing unless the Board approves. IRA §5.1: a Company and investor ROFR on any Transfer of Common by any holder, including Founders, employees and other holders, and expressly including transfers to trusts, family members, estate-planning vehicles and charities. SPA §6.6 is a separate ROFR on the same Common transfers, with different periods (15 Business Days and five-day over-allotment, against the IRA’s 15 calendar days and 10 days) and different holders (Purchasers, not Investors). SPA §6.8 is a pay-to-play with a $5M threshold and a pro rata right computed on fully diluted shares, while IRA §4.1 computes pro rata on Common held. Charter Art. VIII says there are no preemptive rights except under the IRA.',
 'TS §12: ROFR on founder and key-holder transfers, “subject to customary permitted transfers (including transfers to family members, trusts established for estate planning purposes, and affiliates).” Co-sale on non-permitted transfers. There is no pre-emptive right in the TS, and TS §15 pay-to-play applies to any capital-raising round, with no $5M threshold.',
 'The pre-emptive right adds 45 days to any financing, including a venture-debt or small bridge. It would also let Ridgeline (a Major Investor under IRA §1 because it holds 2.8M Series A shares) participate in future rounds. The Common ROFR would apply to every employee sale, making the Company administer ROFR notices for the 3.5M shares held by other holders, and would impede estate planning for the Founders. The duplicated and inconsistent ROFR periods are a source of dispute.',
 'Delete IRA §4 or limit it to the Series B holders and to equity sales above an agreed size, with exclusions for lender warrants (up to a cap), equipment leasing, CRO and advisor grants, and licensing or collaboration equity. Conform the pay-to-play pro rata base to IRA §4 and make §6.8 the only pay-to-play. Limit the Common ROFR to Key Holders and insert the TS §12 permitted-transfer carve-out. Delete SPA §6.6 and put the ROFR in one place, the ROFR and Co-Sale Agreement, with one set of periods.',
 None)

issue(15, 'Founder re-vesting and lock-up',
 'SPA §6.3 and IRA §9.1: 25% of each Founder’s fully vested shares (1,550,000 for Narayanan and 1,275,000 for Heller) re-vest over 24 months with a 12-month cliff. Unvested shares are forfeited on termination for any reason, including death and disability. Three inconsistent mechanics apply: SPA §6.3 repurchases at the lower of Original Issue Price and fair market value; IRA §9.1(d) forfeits “for no consideration”; and IRA §9.3 repurchases at par. IRA §9.2 waives any acceleration in the Founders’ employment agreements and provides only 50% single-trigger acceleration on a Change of Control, with 50% forfeited. IRA §8.1: a two-year Founder lock-up, with transfers requiring Lead consent. IRA §9.4: a §83(b) election “may” be filed within 30 days.',
 'TS §14: each Founder’s shares are fully vested, and further vesting or lock-up “will be discussed in connection with the definitive agreements.” Nothing was agreed.',
 'Retention of the Founders is in the Company’s interest, but the mechanics are unworkable. Re-imposing a substantial risk of forfeiture on fully vested, fully paid stock raises tax issues under IRC §83. Without a timely §83(b) election, the Founders would have ordinary income as the shares vest, and the Company may have withholding and reporting obligations as the employer. The waiver of employment-agreement acceleration binds the Company to an arrangement it has not reviewed (the employment agreements are not in our file). The three forfeiture prices can produce a dispute over the amount due on termination.',
 'Take tax advice on the re-vesting now, and have Founders’ counsel review it. If retention is agreed, use one forfeiture mechanic: repurchase at the lower of cost and fair market value, on termination for any reason, for unvested shares only, with a single set of acceleration terms that is consistent with the employment agreements. Delete or shorten the IRA lock-up (for example, to 12 months and without Lead consent). Make the §83(b) election a condition the Founders must satisfy, with the timing set out in the document.',
 None)

issue(16, 'Redemption accretes dividends; Pinnacle controls every Series B majority',
 'Charter §4.4.8(b) and SPA §10.5: redemption at 1x OIP plus all accrued and unpaid dividends “whether or not declared.” Installments follow the TS. Redemption is triggered by 60% of Series B; Pinnacle holds 69.2%. The Series B majority also controls protective provisions, the drag-along, Series B director elections and the Series B consent to a DLE.',
 'TS §19: redemption at OIP plus “accrued and unpaid dividends thereon (if any),” three equal annual installments, 60% election after year four. The 60% and installment terms are consistent with the drafts. The accrued-dividend term is not, because the TS dividends do not accrue.',
 'At year four, the redemption price is about $35.4M under the drafts ($26.0M plus $9.4M accrued), against $26.0M under the TS. Pinnacle alone can trigger that obligation, and the Company would owe three installments on a cash position that may be negligible. DGCL §160 limits redemptions to surplus, and any unpaid installment may still accrue. The Company has no protection against a cross-default with the bank facility.',
 'Price the redemption at OIP plus declared but unpaid dividends only, per TS §19. Add a DGCL §160 limitation with payment deferred and no default or penalty for unpaid installments. Consider a supermajority for redemption election (for example, 75%, which would require a second Series B holder) and say so in the cover note as a request to rebalance control, recognizing it is a departure from the TS 60% figure. Confirm that Series B director designations are consistent with the TS.',
 'Keep the 60% election. Ensure no acceleration on default.')

issue(17, 'Information rights and governance add-ons beyond the TS',
 'IRA §2.1(c): monthly unaudited financials within 20 days, with budget comparison. IRA §2.1(d): annual budget subject to the vote of a Series B Director. IRA §2.2: inspection on 24 hours’ notice with no notice required if Lead “reasonably believes” a breach has occurred. IRA §2.1(a): audit by Atherton Park or another firm “reasonably acceptable to the Lead Investor.” IRA §10.3: a board observer for Cascadia with full board materials and no privilege carve-out. IRA §10.2: PIIAs from all employees and consultants within 30 days of signing. IRA §10.1: D&O insurance of at least $5M, “with a carrier … reasonably satisfactory to the Lead Investor,” obtained and maintained.',
 'TS §11: quarterly (30 days), annual audited (90 days, national firm), annual budget approved by the Board, and inspection on reasonable notice. TS §16(c): PIIAs for officers and employees. The TS says nothing about observers, D&O insurance or consultant PIIAs.',
 'Monthly reporting is a new cost and a new deadline the Company must meet. The observer right exposes privileged discussions about the IP and litigation matters. Consultant PIIAs within 30 days may be impossible to deliver for the CRO and other third-party consultants. The D&O requirement is a current covenant if it is effective at signing, and the Company must confirm its current coverage.',
 'Conform to TS §11. Delete monthly reporting or limit it to quarterly. Delete the Series B budget vote in IRA §2.1(d). Limit inspection to business hours on 5 business days’ notice. Cascadia observer: subject to exclusion for privileged and conflicted matters, with a confidentiality undertaking. Limit PIIAs to employees and officers, as TS §16(c) provides. Confirm the D&O position now; if the Company has less than $5M, negotiate a post-closing covenant.',
 None)

issue(18, 'Corporate-opportunity renunciation',
 'Charter Art. XIII renounces, to the fullest extent of DGCL §122(17), any interest in any business opportunity presented to Pinnacle, its GP, Cascadia, TerraPoint, Ridgeline and their partners, members, directors, officers, employees and affiliates. The carve-out for opportunities offered “expressly … in his or her capacity as a director” is narrow.',
 'Not in TS.',
 'Pinnacle and its affiliates are likely to hold other biotech and kinase-inhibitor positions. Under Art. XIII, a Company opportunity (a licence, a partnering approach, a competing asset) presented to a Pinnacle partner outside the director capacity can be taken without any duty to tell the Company. The renunciation survives, and the Company cannot recover on it.',
 'Delete Art. XIII, or limit it to opportunities that are not in the Company’s field (treatment-resistant solid tumors and kinase inhibitors), not presented to a director in that capacity, and not received from a counterparty already in discussions with the Company.',
 None)

issue(19, 'Conflicting forum, arbitration and fee provisions',
 'SPA §9.2: AAA arbitration in Boston before a single arbitrator, each side bearing its own costs. Charter Art. XII and IRA §11.3: Delaware Court of Chancery. IRA §11.9: prevailing-party fees. SPA §9.1: Delaware law. Founders’ covenants are governed by Delaware law in the SPA but would be tested under California law (Issue 4).',
 'TS §21: Delaware law for the TS and definitive agreements. TS is silent on forum.',
 'Disputes over the same facts may be split between an arbitral tribunal and the Chancery Court. Prevailing-party fee shifting under the IRA is inconsistent with the SPA’s no-fee-shifting rule and could be asserted against the Company in a dispute with a single investor.',
 'Use one forum. Our recommendation is the Court of Chancery for all disputes among the Company, the investors and the Founders, with carve-outs for injunctive relief. If arbitration is preferred, move all documents to arbitration. Delete IRA §11.9 or make fees shift only for bad-faith claims.',
 None)

# ---------- VI. P3-P4 ----------
doc.add_heading('VI. Priority 3–4 — Medium Issues and Cleanup', level=1)
rows3 = [
 ['20', 'P3', 'Authorized shares mismatch. SPA §3.3: 50,000,000 Common and 20,000,000 Preferred. Charter §4.1: 40,000,000 and 15,000,000. If the current charter authorizes 50M/20M, the reduction needs a Common class vote under DGCL §242(b)(2) unless the existing charter opts out. The DS says “to conform.”', 'Obtain the filed charter; conform SPA §3.3 and DS 3.2; calendar the class votes.'],
 ['21', 'P3', 'Pool increase approvals. SPA §2.4 requires stockholder approval “to the extent required.” For incentive-stock-option treatment, a plan increase generally needs stockholder approval within 12 months (IRC §422(b)(1)).', 'Include the pool increase in the stockholder consent package.'],
 ['22', 'P3', 'Pay-to-play mechanics. Trigger, pro rata base (fully diluted under SPA §6.8; Common under IRA §4), participation deadlines, and the self-executing conversion to Common (Charter §4.4.9) are unclear. Option grants and excluded issuances are not carved out.', 'Single mechanic; carve-outs match the anti-dilution carve-outs; procedure and deadlines stated.'],
 ['23', 'P3', 'Major Investor definitions differ: TS and SPA use 500,000 Series B shares; IRA §1 adds 1,000,000 Series A shares, which pulls in Ridgeline for information, pre-emptive and ROFR rights.', 'Conform to TS §11 (Series B only) or add Ridgeline expressly, with a deliberate decision.'],
 ['24', 'P3', 'Knowledge definition (SPA Art. 1) includes “each officer and director,” which after closing includes Series B designees.', 'Limit to named individuals’ actual knowledge after due inquiry; exclude Purchaser designees.'],
 ['25', 'P3', 'Protective-provision sunset: Charter §4.4.7 applies only while 1,000,000 Series B shares remain outstanding; SPA §6.2 applies while any share remains.', 'Use the Charter’s sunset in the SPA (favorable to the Company; keep).'],
 ['26', 'P3', 'Independent director (Charter §5.1(d); SPA §6.1(a)(iv)): no mechanism for deadlock or vacancy, and Series B and common majorities must agree.', 'Add a fallback: nominating committee or the Board fills the seat by majority vote if no agreement in 30 days.'],
 ['27', 'P3', 'Tax attributes: DS 3.8 reports NOLs of about $9.8M subject to IRC §382. The Series B round and later shifts may be an ownership change.', 'Obtain a §382 analysis before signing; disclose accurately in DS.'],
 ['28', 'P3', 'Financial-statement period: SPA §3.5 refers to nine-month interim financials; DS 3.7 refers to six-month financials plus monthly statements.', 'Confirm the delivered statements and conform both documents.'],
 ['29', 'P3', 'Share-price arithmetic: 7,951,070 × $3.27 = $25,999,998.90; the SPA aggregate is $26,000,000 (Exhibit A note). Immaterial, but the Charter and SPA should state the price and share number consistently.', 'Note in closing mechanics; use a rounding sentence.'],
 ['30', 'P3', 'Investor details inconsistent: Cascadia address (1201 Third Ave. in IRA vs. 1200 Fifth Ave. in SPA); TerraPoint address (600 Montgomery St. vs. 460 Park Ave.); signatories for Cascadia and TerraPoint differ between SPA and IRA.', 'Confirm with each investor; conform notice addresses.'],
 ['31', 'P3', 'Cross-reference error in the Transmittal: “Section 4.7 of the SPA” for re-vesting; re-vesting is SPA §6.3.', 'Note in comments.'],
 ['32', 'P3', 'Charter drafting: §4.4.5(c)(iv)(B) and (C) require Series B Director approval for carve-outs; §4.4.8(a) runs from “original issuance,” SPA §10.5 from Closing; §4.4.5(d) cash-dividend mechanics conflict with the 1x preference.', 'Conform defined terms once the economic points are settled.'],
 ['33', 'P3', 'Our legal opinion (SPA §7.2(l)): as drafted it could extend to enforceability of covenants and to matters we cannot opine on.', 'Narrow to customary corporate and enforceability opinions with standard exceptions; firm opinion committee to review.'],
 ['34', 'P3', 'Option and warrant data: DS placeholders for weighted-average exercise price and grant details; Schedule 3.2 says “to conform.”', 'Complete from the option ledger before signing.'],
 ['35', 'P3', 'Board observer and information-rights terms for Cascadia are not in the TS; Cascadia is also a Series A holder, which creates a double-status issue.', 'Address in the IRA negotiation (Issue 17).'],
]
table(['#', 'Pri.', 'Issue', 'Proposed action'], rows3, [0.4, 0.45, 3.65, 2.0], font=8)

para('**Favorable provisions to preserve.** Some drafting favors the Company and should not be reopened unless the investors reopen it: the Charter protective-provision sunset at 1,000,000 Series B shares; IRA §3.3 limit of two S-3 registrations in any 12-month period (less than the TS’s “unlimited”); IRA §3.1 $10M minimum demand size; SPA §8.2 Purchaser indemnity capped at purchase price; Charter Art. X exculpation and indemnification; Charter Art. XI requirement for Series B consent to charter amendments; SPA §6.8 pay-to-play threshold of $5M (narrower than TS §15); IRA §2.4 termination of information rights on reporting-company status.', after=4)

# ---------- VII. Internal corrections ----------
doc.add_heading('VII. Internal Work-Product Corrections (Before Anything Circulates)', level=1)
para('Our own workbook has errors that would embarrass the Company if circulated. None should go to Graystone until corrected.')
bullet('**Post-closing FD count.** Summary tab shows 29,951,070 (excluding the 2M pool increase); Detailed tab shows 31,951,070 (including it). Choose one after the pricing decision (Issue 6).')
bullet('**Waterfall, Series A conversion.** At $75M, Series A takes its preference (correct) but the label says “Convert.” At $100M and $200M, Series A should convert (about $11.4M and $31.2M on the draft economics, excluding options), but the tab shows $6.3M and $9.3M at $200M, which misallocates the common. Corrected figures are in Appendix A.')
bullet('**Waterfall denominators.** Common per share uses 14.8M shares, while conversion uses 29.95M. Options (1.74M granted; 1.26M unissued) are included in one and excluded from the other. The Series B conversion breakeven is about $164M on 26.95M shares and about $182M on 29.95M. Use one basis and state it.')
bullet('**Dividend figure.** The workbook and DS 3.2 show $9,370,982 of accrued dividends at year four. The correct figure at $3.27 × (1.08⁴ − 1) × 7,951,070 is about $9,372,713.')
bullet('**Placeholders.** Detailed tab refers to “SPA §[X]” in several places. The Option Pool tab says “SPA §[X]” for the pool increase. These should be filled in or removed.')
bullet('**DS 3.6 and 3.7 statements.** See Issue 9 (no Purchaser contracts is wrong; the financial-period statement is inconsistent).')

# ---------- VIII. Next steps ----------
doc.add_heading('VIII. Recommended Next Steps and Timing', level=1)
para('**Immediately (before the comment package is finalized)**', after=2)
numbered('**Client decisions.** Pricing ($3.27 or $3.00, Issue 6); cash plan and whether a bridge is needed (Issue 7); whether to accept, reject or trade the drag-along floor and redemption terms (Issues 3 and 16); Board and stockholder approvals required.')
numbered('**Founders’ separate counsel.** Write to Dr. Narayanan and Dr. Heller recommending independent counsel on the restrictive covenants, re-vesting, uncapped indemnity and drag-along, and noting our role is for the Company only.')
numbered('**TS §22 consent.** Ask Graystone for Pinnacle’s written consent to the disclosures needed to approach Ridgeline, Pacific Ridge and the SRA counterparty. No outreach until consent is in hand.')
numbered('**Confirm facts.** Whether the Vertex letter exists in the form described; whether an interference or derivation proceeding is live; whether an FDA Type B request has been filed; the SRA status; whether BioVector has been engaged and at what cost; D&O coverage; whether the §16600.1 notice was given; the Founders’ employment agreements.')
numbered('**Stop the DS.** Do not deliver the current DS. Strip internal notes and privilege legends from any copy that has left the firm.')
para('**By November 4 (comment deadline)**', after=2)
numbered('Send Graystone a cover letter that (a) states the drafts do not conform to the TS on the points listed in Part IV–VI, with section references; (b) corrects the Transmittal’s statements that the founder covenants are consistent with Delaware law and that the drafts reflect the TS; and (c) asks for a call before the Ridgeline outreach.')
numbered('Send a markup of the SPA, Charter and IRA that restores the TS language on Priority 1 and Priority 2 items, and a written issues list keyed to these section numbers.')
para('**Before the November 15 target signing**', after=2)
numbered('Resolve Priority 1 items with Graystone. If not resolved, propose a revised signing date. We recommend against signing on November 15 unless the cash condition, the FDA and SRA conditions, the drag-along and the IP veto are resolved.')
numbered('Obtain Ridgeline’s Series A consent and waivers; prepare the Common and Series A stockholder consents; calendar the DGCL §242 votes and the Charter filing.')
numbered('Deliver a corrected DS keyed to SPA Article 3 and a reconciled cap table.')
para('**Calendar.** TS exclusivity ends December 9, 2024. The SPA Outside Date is December 15, 2024, after which Lead may terminate. The SPA no-shop, as drafted, would run to about February 2025. Cash is projected below $3.0M from mid-November. The timetable is tight and the chance of a December close depends on the cash and FDA issues above.', after=4)

# ---------- IX. Documents needed ----------
doc.add_heading('IX. Documents to Obtain', level=1)
for x in [
 'Voting Agreement and Right of First Refusal and Co-Sale Agreement (both referenced in the SPA and TS but not provided).',
 'Current filed certificate of incorporation and bylaws; the October 22, 2021 Series A SPA, IRA, ROFR and Voting Agreement, and any side letters.',
 '2019 Equity Incentive Plan; option ledger with grant dates, vesting, exercise prices and any acceleration terms.',
 'Founders’ employment agreements (April 1, 2019, as amended); stock restriction agreements; PIIA forms (and whether they contain §2870 notice); §16600.1 notice (if any).',
 'Vertex Kinase Sciences letter; USPTO and PTAB (or derivation) papers; the seven patent applications with serial numbers and recorded assignments.',
 'Pacific Ridge Bank agreement, including the $500K revolver and any security or warrant terms; office lease (expires May 31, 2025); Clearfield MSA; Vasquez consulting agreement.',
 'BioVector engagement letter and any cap agreed under TS §18; Graystone fee statements to date.',
 'October 3, 2024 projections; interim financial statements (six- and nine-month, monthly).',
 'Sponsored research term sheet or correspondence; FDA correspondence; any Type B request.',
 'D&O insurance policy and binder; §382 analysis; 13-week cash-flow forecast.',
]:
    bullet(x)

# ---------- Appendix A ----------
doc.add_heading('Appendix A — Economic Illustrations', level=1)
para('All figures are illustrative and computed from the documents. Common assumed at 14.8M shares; option pool excluded; Series A and Series B each take the better of preference or conversion; no transaction costs.', italic=True, size=8.5)

doc.add_paragraph().add_run('Table 1 — Series B preference stack: TS versus drafts ($M, 7,951,070 shares)').bold = True
table(['Point in time', 'TS (1x, non-cumulative)', 'Drafts (1.5x + accrued 8% compounding)', 'Difference'], [
 ['At closing', '26.0', '39.0', '+13.0'],
 ['Year 1', '26.0', '41.1', '+15.1'],
 ['Year 2', '26.0', '43.3', '+17.3'],
 ['Year 3', '26.0', '45.8', '+19.8'],
 ['Year 4 (redemption eligibility)', '26.0 (redemption: 26.0)', '48.4 (redemption: 35.4)', '+22.4 (+9.4 on redemption)'],
 ['Year 5', '26.0', '51.2', '+25.2'],
], [1.9, 1.6, 2.2, 1.4], font=8.5)

doc.add_paragraph().add_run('Table 2 — Exit waterfall ($M; per common share in brackets)').bold = True
table(['Exit value', 'TS: Series B', 'TS: Series A', 'TS: Common', 'Drafts: Series B', 'Drafts: Series A', 'Drafts: Common'], [
 ['$39M (drag floor)', '26.0 (pref.)', '6.3 (pref.)', '6.7 [0.45]', '39.0 (pref.)', '0.0', '0.0 [0.00]'],
 ['$75M', '26.0 (pref.)', '10.8 (converts)', '38.2 [2.58]', '48.4 (pref.)', '6.3 (pref.)', '20.3 [1.37]'],
 ['$100M', '29.5 (converts)', '15.6 (converts)', '54.9 [3.71]', '48.4 (pref.)', '11.4 (converts)', '40.2 [2.72]'],
 ['$200M', '59.0 (converts)', '31.2 (converts)', '109.8 [7.42]', '59.0 (converts)', '31.2 (converts)', '109.8 [7.42]'],
], [1.05, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95], font=8)
para('Cap-table workbook (Waterfall tab) shows Series A at $6.3M and Common at $45.3M at $100M, and Series A at $9.3M at $200M. Those figures do not match the draft economics and are corrected here.', size=8.5)

doc.add_paragraph().add_run('Table 3 — Pricing: $3.27 versus $3.00 (pool in pre-money)').bold = True
table(['Metric', '$3.27 (SPA)', '$3.00 (TS “for all purposes”)'], [
 ['Pre-money fully diluted shares', '22,000,000 (pool at 3.0M)', '24,000,000 (pool at 5.0M)'],
 ['Series B shares for $26.0M', '7,951,070', '8,666,667 (+715,597)'],
 ['Post-closing FD shares', '31,951,070 (with pool) / 29,951,070 (SPA count)', '32,666,667'],
 ['Series B % post-closing FD', '24.89% (31.95M basis) / 26.55% (29.95M basis)', '26.53%'],
 ['Narayanan % post-closing FD', '19.40% (31.95M basis)', '18.98%'],
 ['Value of extra shares at $3.00', 'n/a', 'about $2.15M'],
], [2.2, 2.3, 2.0], font=8.5)

doc.add_paragraph().add_run('Table 4 — Anti-dilution: illustrative down-round (1,000,000 shares at $2.00)').bold = True
table(['Mechanic', 'New Conversion Price', 'Series B as-converted shares', 'Change vs. 1:1'], [
 ['TS / broad-based WA (illustrative: A = 31.95M)', 'about $3.23', 'about 8.05M', '+about 95,000'],
 ['Drafts / full ratchet', '$2.00', 'about 13.00M', '+about 5.05M'],
], [2.6, 1.4, 1.6, 1.0], font=8.5)

doc.add_paragraph().add_run('Table 5 — Cash runway vs. $3.0M minimum-cash condition').bold = True
table(['Date', 'Cash (assumed $4.1M at Sept. 30, burn $0.68M/month)', 'Status vs. $3.0M'], [
 ['September 30, 2024', '4.10', 'Above'],
 ['November 15, 2024 (target signing)', 'about 3.08', 'Above, barely'],
 ['About November 18, 2024', '3.00', 'Crosses below'],
 ['December 15, 2024 (Outside Date)', 'about 2.40', 'Below by about 0.6'],
], [2.4, 2.6, 1.5], font=8.5)

doc.add_paragraph().add_run('Table 6 — Control concentration').bold = True
table(['Metric', 'Value', 'Consequence'], [
 ['Pinnacle share of Series B', '5,504,587 / 7,951,070 = 69.2%', 'Alone satisfies every Series B majority: protective provisions, drag-along, redemption at 60%, Series B designations, DLE consent'],
 ['Ridgeline share of Series A', '2,800,000 / 4,200,000 = 66.7%', 'Alone supplies the Series A class vote for the Charter and Prior Agreement'],
 ['Founders’ share of Common', '11,300,000 / 14,800,000 = 76.4%', 'Founders together control Common majority (needed for independent director)'],
], [1.8, 2.2, 2.5], font=8.5)

para('— End of memorandum —', italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=8.5)

doc.save('/tmp/series-b-issue-memo.docx')
print('ok')
