import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(0.9)
sec.top_margin = sec.bottom_margin = Inches(0.8)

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

def add_runs(p, text, size=None, color=None):
    parts = re.split(r'(\*\*.+?\*\*)', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            r = p.add_run(part[2:-2]); r.bold = True
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    return p

def para(text, size=None, italic=False, align=None, space_after=None, bold=False):
    p = doc.add_paragraph()
    add_runs(p, text, size=size)
    if italic:
        for r in p.runs: r.italic = True
    if bold:
        for r in p.runs: r.bold = True
    if align == 'center': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    return p

def bullets(items, size=None):
    for it in items:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        add_runs(p, it, size=size)

def numbered(items):
    for i, it in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.25)
        p.paragraph_format.space_after = Pt(3)
        add_runs(p, f"{i}.\t" + it)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def set_cell(cell, text, size=8.5, bold=False):
    cell.text = ''
    lines = text.split('\n')
    for i, line in enumerate(lines):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.0
        add_runs(p, line, size=size)
        if bold:
            for r in p.runs: r.bold = True


def fix_widths(t, widths):
    tbl = t._tbl
    tblPr = tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    grid = tbl.find(qn('w:tblGrid'))
    if grid is not None:
        for gc, w in zip(grid.findall(qn('w:gridCol')), widths):
            gc.set(qn('w:w'), str(int(w*1440)))
    for row in t.rows:
        for i, w in enumerate(widths):
            if i < len(row.cells):
                row.cells[i].width = Inches(w)

def table(headers, rows, widths, size=8.5, header_fill='1F3A5F'):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        set_cell(c, h, size=size, bold=True)
        for r in c.paragraphs[0].runs: r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(c, header_fill)
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            set_cell(cells[i], v, size=size)
    fix_widths(t, widths)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def issue_block(title, pairs, tier_fill='FCE4D6'):
    doc.add_heading(title, level=3)
    t = doc.add_table(rows=0, cols=2)
    t.style = 'Table Grid'; t.autofit = False
    for label, text in pairs:
        cells = t.add_row().cells
        set_cell(cells[0], label, size=8.5, bold=True)
        shade(cells[0], 'EAF0F8')
        set_cell(cells[1], text, size=8.5)
    fix_widths(t, [1.35, 5.35])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def add_page_number_footer(section):
    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run('Privileged & Confidential — Attorney Work Product — Page ')
    r.font.size = Pt(8)
    for code in ['PAGE']:
        run = fp.add_run()
        run.font.size = Pt(8)
        f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
        it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = code
        f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'end')
        run._r.append(f1); run._r.append(it); run._r.append(f2)
    hp = section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hp.add_run('WB-2024-07831 · NovaPulse Series B IRA · Markup Analysis')
    hr.font.size = Pt(8); hr.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

add_page_number_footer(sec)

# ---------- Title block ----------
para('**PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT**', size=9, align='center', space_after=2)
para('**MEMORANDUM**', size=14, align='center', space_after=8)
hdr = [
 ('To:', 'Samuel Okafor, Partner'),
 ('Cc:', 'Lena Vasquez, Associate'),
 ('From:', 'IRA deal team (draft for partner review)'),
 ('Date:', 'October [●], 2024'),
 ('Client / Matter:', 'Cerulean Ventures Fund III, L.P. — NovaPulse Therapeutics, Inc. Series B (Matter WB-2024-07831)'),
 ('Re:', 'Company markup of Investors\' Rights Agreement (received October 22, 2024): issues analysis, counterproposals, and escalation items'),
]
t = doc.add_table(rows=0, cols=2); t.autofit = False
for k, v in hdr:
    c = t.add_row().cells
    set_cell(c[0], k, size=10, bold=True); set_cell(c[1], v, size=10)
fix_widths(t, [1.4, 5.3])
doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ---------- 1. Bottom line ----------
doc.add_heading('1. Bottom Line', level=1)
para('The Company\'s October 22 markup is not the redline Tom Brennan\'s cover email describes, and its substance goes well beyond the "conforming or clarifying" changes the email characterizes. Our review found the following:')
bullets([
 '**The markup is not a tracked-changes redline against our October 3 draft.** The file contains no tracked insertions, deletions, or comments. It is a re-typed Article-format document (Articles 1–11) whose base text does not track our Section-format draft (Sections 1–11). It contains 54 bracketed [ADDED]/[DELETED] markers. We identified **more than 35 substantive changes with no marking at all** (Section 9). Some are adverse and material, including the demand-registration start date (3 to 5 years), deletion of the 60-day filing deadline, deletion of the Charter cross-reference in the anti-dilution carve-out, deletion of the key-person life insurance covenant, deletion of the option-vesting double-trigger guardrail, and deletion of the prior-IRA amend-and-restate language.',
 '**Several changes contradict the binding or agreed term sheet.** Most significantly, the Company\'s new §9.2(d) would let the Company disclose investor identities, holdings, and purchase prices to strategic partners and acquirers. Term Sheet §6.2 is a **binding** provision (Term Sheet §13) that prohibits exactly that. The Major Investor threshold (1,000,000 shares), the anti-dilution carve-out (20%), the standstill (14.9%, Board approval), and the monthly-report deletion also depart from agreed terms (Term Sheet §§2.4, 3.2(c), 3.3, 6.1).',
 '**Most Must-Have items have been changed.** These are demand registration (count, threshold, deferral), the monthly management report, the 90/45-day reporting deadlines, the 15% anti-dilution carve-out, the 500,000-share Major Investor threshold, the $5M D&O covenant, and the debt covenant. The registration-expense covenant and the pro rata ROFR are unchanged. Two Resist items have been inserted: pay-to-play (§4.12) and the $10M strategic-partnership carve-out (§5.1(l)).',
 '**Recommended posture.** Do not respond to the markup line by line as if it were a complete change list. Instead: (i) ask Caldwell to confirm the base text or run a full machine comparison against the October 3 draft; (ii) send a written rejection of the Must-Have and Resist changes now; (iii) reserve rights on all unmarked changes; and (iv) return our consolidated draft with a complete change schedule. Counterproposals are in Sections 4–7.',
 '**Our own materials need correction before we respond** (Section 3.4). The most important items: the playbook\'s 40% demand fallback does not work on the cap table (Cerulean holds 39.2% of Registrable Securities, so it could not initiate alone at 40%); the playbook\'s pay-to-play "preferred-basis" pro rata condition would increase, not reduce, the investor obligation; our October 3 draft lists Ridgepoint\'s Series A holding as 2,857,143 shares against 2,750,000 in the cap table; and the Apex notice address conflicts with the term sheet.',
])
para('**Priority escalations (playbook §XV, immediate to Samuel):** (1) demand registration — count, 50% threshold, 180-day deferral, 5-year start; (2) monthly management reports and reporting deadlines; (3) anti-dilution carve-out at 20%; (4) Major Investor threshold at 1,000,000; (5) D&O covenant; (6) pay-to-play insertion; (7) $10M strategic carve-out; (8) Board-discretion Deemed Liquidation Event; (9) Board-level standstill approval; (10) §9.2(d) investor-information disclosure (binding term sheet conflict).')

# ---------- 2. Scope ----------
doc.add_heading('2. Scope, Sources, and Method', level=1)
para('We reviewed: (a) the Company\'s markup (company-markup-ira.docx); (b) our initial draft circulated October 3, 2024 (initial-ira-draft.docx); (c) the Series B Summary of Terms dated September 8, 2024; (d) Caldwell\'s cover email dated October 22, 2024 (Brennan to Okafor); (e) the Okafor negotiation playbook dated September 30, 2024; and (f) the pre- and post-Series B capitalization workbook (novapulse-cap-table.xlsx).')
para('**Method and limits.** We extracted text from each document and compared the two IRAs by section, supplemented by targeted searches for each covenant in our draft to confirm whether it survives in the markup. This is a thorough manual review, not a machine compare. The unmarked-change list in Section 9 should be treated as a minimum. Section numbers below follow our October 3 draft unless marked "markup §". Dollar and share figures were recomputed from the cap table; see Section 8. We did not review the Charter, the Voting Agreement, the ROFR and Co-Sale Agreement, or the Stock Purchase Agreement, which are not in the file. Several conclusions depend on Charter provisions we have not seen (see §§4.3 and 4.12).')

# ---------- 3. Threshold issues ----------
doc.add_heading('3. Threshold Issues', level=1)
doc.add_heading('3.1 The markup is not a redline against the October 3 draft', level=2)
bullets([
 'No w:ins/w:del revision marks and no comments exist in the file. The only change indicators are 33 [ADDED] and 21 [DELETED] brackets, placed inconsistently. Some substantive changes are marked and many are not.',
 'The base structure differs from our draft (Articles vs. Sections; co-sale provisions in Article 4; a different protective-provisions article number (5.1 vs. our 4.7); a different D&O location (6.1 vs. our 4.10); no Board-meeting, successor-indemnity, QSBS, or option-pool covenants). A machine comparison will be needed to confirm the full delta.',
 'Because the base differs, the Company\'s email statement that the markup is "in redline showing tracked changes against the October 3 draft" is inaccurate, and we should say so in writing. We should ask Caldwell to confirm which base text they used and whether any other internal draft circulated to the Company or to Ridgepoint\'s counsel (Hargrove & Lindsey received the markup directly).',
 '**Recommendation:** Reserve rights on the entire markup and state that our response is based on our own consolidated draft, not on the Company\'s base. Do not accept any unmarked change by silence.',
])

doc.add_heading('3.2 The cover email does not accurately describe the changes', level=2)
table(['Cover email says', 'What the markup actually does', 'Source'], [
 ['Reporting timelines adjusted "to better reflect realistic preparation cycles"', 'Annual audited 90→120 days; quarterly 45→60 days; monthly management report deleted; CFO certificate on annual statements silently removed. Term Sheet §3.2 specifies 90/45/30.', 'markup §3.1; TS §3.2'],
 ['Monthly reports "burdensome" for 73 employees; quarterly reports adequate', 'Monthly report is a red line for Cerulean (playbook §IV.A). It should be a management report the CFO already produces for the Board. If it is not produced, that is a governance concern in itself.', 'Playbook §IV.A'],
 ['Pay-to-play is "customary" and "virtually all Series B deals"', 'Not in our draft or the term sheet. Automatic conversion to Common (not shadow preferred), no notice or cure, applies to Series A shares as well as Series B, $5M trigger. The playbook treats pay-to-play at Series B as unusual.', 'markup §4.12; playbook §VI.C'],
 ['Strategic carve-out with a "meaningful guardrail" of $10M', 'No investor consent at any size; $10M equals 36% of the $28M Series B. The language may reach protective provisions (f) and (g) (sale or exclusive license of substantially all assets/IP).', 'markup §5.1(l)'],
 ['"Modest adjustment" to Major Investor definition', 'Doubles the threshold to 1,000,000 shares. Removes TerraVerde (571,428 shares) from all Major Investor rights. Term Sheet §3.3 states all four Investors are expected to qualify.', 'markup §1.1; TS §3.3'],
 ['"Tightening of registration rights to reflect market norms"', 'Demand count 2→1; threshold 35%→50%; deferral 90→180 days; $5M minimum (unmarked); 30% cutback floor deleted (unmarked); Company controls underwriter selection (unmarked); S-3 capped at two per 12 months (unmarked); registration rights end at 3 years post-IPO rather than 5.', 'markup §§2.1–2.2, 2.11'],
 ['"Clean-up" of the non-compete to focus on Cambridge executives', 'Removes the CTO (Oyelaran) and VP Engineering (Menon) from the non-compete, the non-solicit, and key-person protection. Both are San Francisco-based. Also narrows scope and deletes the remedies and waiver-consent paragraphs.', 'markup §§1.1, 7.1–7.4'],
 ['"Updates to ROFR mechanics and exercise windows"', 'ROFR exercise 15→10 business days; over-allotment right deleted; strategic and "commercial relationship" issuances excluded on Board approval alone (our draft required Preferred majority too).', 'markup §§4.2–4.3, 4.1, 1.1'],
 ['"Standstill" and "termination" as housekeeping', 'Standstill 9.9%→14.9% with Board-majority approval. Termination threshold 60%→majority; Board may designate a Deemed Liquidation Event at its discretion.', 'markup §§8.1, 10.1, 1.1'],
 ['Not mentioned', 'Anti-dilution carve-out 15%→20% with Charter-override language; D&O $5M covenant replaced with "commercially reasonable efforts"; key-person provision deleted; debt covenant $500k→$1M; investor-information disclosure right added.', 'markup §§3.1(d), 6.1, 6.4, 5.1(i), 9.2(d)'],
], [1.9, 3.9, 0.9], size=8)

doc.add_heading('3.3 Errors and inconsistencies in the markup', level=2)
bullets([
 '**Apex address.** Markup Schedule A and the Apex signature block show 375 Park Avenue. Term Sheet §1.6 and our draft show 380 Park Avenue. Notices could go to the wrong address. Correct to 380 and confirm with Apex.',
 '**Schedule B (Series A holders)** lists Cerulean and Apex as Series A holders. Under the cap table, Series A holders are Ridgepoint (2,750,000 shares), Canopy Growth (500,000), Meridian Health (250,000), and Valemont (166,667). Cerulean and Apex hold no Series A. Delete.',
 '**Investor e-mail addresses** in Schedule A (notices@ceruleanventures.com, etc.) are not in the term sheet or our draft. Each investor should confirm its notice details. Cerulean\'s must be confirmed by the client.',
 '**Key Holder definition** (§1.1) now covers any founder, former founder, or employee holding more than 1% (as-converted). Term Sheet §3.5 names four Key Holders (Ellingham, Thornton, Oyelaran, Menon). The markup has no Key Holder schedule. Conform the definition and the schedule. The broader definition is favorable for co-sale purposes and we can accept it subject to conforming changes.',
 '**Board composition** (markup §5.2): the Common Director designation no longer excludes shares issued on conversion of Preferred; the independent director is now chosen by "the other directors then serving" rather than the three designating parties. Both changes are unmarked. The second is a material change to the independent-director mechanism.',
 '**Investor-designation thresholds** (Term Sheet §4.1: Cerulean keeps two seats while holding 2,000,000 Series B shares; Ridgepoint keeps its seat while holding 500,000 Series A shares) appear in neither the markup nor our draft. They belong in the Voting Agreement, but we should confirm that the Voting Agreement reflects them.',
])

doc.add_heading('3.4 Errors and gaps in our own materials (fix before responding)', level=2)
table(['#', 'Item', 'Problem', 'Recommended fix'], [
 ['O-1', 'Playbook §III.A demand fallback (40%)', 'Says Cerulean can still initiate alone at 40%. On the cap table Cerulean holds 39.18% of Registrable Securities (Series A + B). At 40% it cannot act alone; it needs Ridgepoint.', 'Withdraw the 40% fallback. Hold at 35%. Any movement above 35% to be a Samuel/Priya decision with the joint-threshold analysis in §8.2.'],
 ['O-2', 'Playbook §VI.C pay-to-play condition 3', 'Says a fully diluted pro rata "inflates" the obligation and requires a preferred-only denominator. The math is reversed. Preferred-only gives Cerulean 39.2% of a round; fully diluted gives 20.0%. A preferred-only basis roughly doubles the obligation.', 'Do not adopt condition 3 as written. If any pay-to-play fallback is ever authorized, use the fully diluted basis (same as our ROFR §4.2 and the markup\'s own §4.12(b) formula). See §6.'],
 ['O-3', 'Our draft Schedule B', 'Ridgepoint Series A shown as 2,857,143. Cap table and term sheet: 2,750,000 (at $3.00 = $8,250,000).', 'Correct to 2,750,000. Check the Series A Prior Agreement recitals against the stock ledger.'],
 ['O-4', 'Our draft §4.7(i) debt covenant', 'Our $500,000 threshold is tighter than Term Sheet §2.6(h) ($2,000,000, excluding trade payables and credit card obligations). Caldwell will cite the term sheet.', 'Client decision (see §4.7). Recommend holding $500k in the first turn with a documented fallback to $1M.'],
 ['O-5', 'Our draft §4.7(j) related-party', 'Our draft uses a 5% holder threshold and an arm\'s-length test. Term Sheet §2.6(j): holders of more than 1% and transactions over $250,000 require disinterested Board approval.', 'Consider re-tightening to the term-sheet standard. Not a markup issue, but it weakens our negotiating position if we do not.'],
 ['O-6', 'Our draft §4.7 (class vote)', 'Term Sheet §2.6 requires consent of a majority of the Series B voting as a separate class. Our draft and the playbook use a majority of all Preferred (Series A + B). On the cap table, Cerulean controls the Series B class alone (57.1%) but not the combined Preferred vote (39.2%).', 'Strategic decision for Priya. Raising it now may reopen Series A protections and irritate Ridgepoint. See §8.5.'],
 ['O-7', 'Our draft §3.4 / §10.1 sunset', 'Term Sheet §8(c) terminates information rights on the fifth anniversary of Closing. Our draft has no such sunset (information rights run to IPO or the 10-year outside date). Ours is more protective than the term sheet.', 'Decide whether to conform. Do not raise it, but be ready if the Company does.'],
 ['O-8', 'Option pool and plan name', 'Our draft §5.5 reserves 3,428,571 shares under the "2024 Equity Incentive Plan." Term Sheet §5.1 says "2020." Cap table says "2019." Cap table total plan authorization is 4,090,476 (3,350,000 granted + 740,476 unallocated), about 17.9% of post-money fully diluted, not 15%.', 'Obtain a certified cap table and plan documents. Reconcile before signing. See §8.3.'],
 ['O-9', 'Seed Preferred and party status', 'The IRA defines Preferred Stock as Series A and B only. Seed Preferred (2,250,000 shares; Luminary 750,000, Weitzman 500,000) is not Registrable Securities. The cap table\'s Major Investor analysis counts seed holders. Series A holders other than Ridgepoint are not named parties.', 'Confirm which holders are parties. Confirm the Prior Agreement amendment consents (see I-19).'],
 ['O-10', 'Key Holder schedule', 'Our Schedule B lists two Key Holders (Ellingham, Thornton). Term Sheet §3.5 lists four.', 'Conform to Term Sheet §3.5 or confirm the narrower list.'],
 ['O-11', 'Playbook section references', 'Playbook numbering does not match our draft (e.g., registration expenses playbook §III.E = our §2.6; protective provisions playbook §VII = our §4.7; D&O playbook §VIII.A = our §4.10).', 'Use the draft numbering in all client-facing material.'],
 ['O-12', 'Term sheet execution status', 'The copy in our file has blank signature lines. The playbook says it was executed September 8, 2024. Our binding-§6.2 argument (§4.11) depends on it.', 'Pull the executed copy from the deal file before the first response.'],
], [0.45, 1.45, 2.85, 2.05], size=7.8)

# ---------- 4. Priority issues ----------
doc.add_heading('4. Priority Issues: Analysis and Counterproposals', level=1)
para('Each item below lists the markup change, our October 3 draft, the term sheet, the playbook tier, our analysis, the counterproposal to send, and any fallback. Fallbacks marked "escalate" are not authorized by the playbook and require Samuel\'s approval, and in some cases Priya\'s, before they are offered.')

issue_block('4.1 Demand registration (§2.1) — Must-Have (red line)', [
 ('Markup', 'Count 2→1 (§2.1(b)) [marked]. Threshold 35%→50% [marked]. Start date 3 years after the Effective Date→5 years after the date hereof [UNMARKED]. $5M minimum offering [UNMARKED]. Company, not Initiating Holders, selects managing underwriter (§2.1(c)) [UNMARKED]. 30% holder-cutback floor deleted [UNMARKED]. Board deferral 90→180 days and effectiveness blackout 90→180 days (§2.1(c)–(d)) [marked]. Restriction on the Company registering its own or other securities during a deferral period deleted [UNMARKED]. Company\'s 60-day filing deadline deleted [UNMARKED].'),
 ('Oct 3 draft / TS', 'Draft §2.1: 35%; three years after Effective Date; two registrations; 90-day deferral, once per 12 months; 30% floor; 60-day filing. TS §3.1.1: 35%; two registrations; three years after Closing; 90-day deferral.'),
 ('Analysis', 'One registration exhausts the demand right after one attempt, even if the offering fails for market reasons. A 50% threshold means Cerulean (39.2%) cannot initiate alone; it would need Ridgepoint (combined 77.4%). A five-year start extends the demand window well beyond the term sheet\'s three years from Closing. Underwriter control and the deleted 30% floor let the Company shrink an offering that Holders have requested. The 180-day deferral would block investor liquidity for half a year. Each of these is individually material, and the unmarked changes make the package worse.'),
 ('Counterproposal', 'Restore draft §2.1(a)–(d) in full: 35%; three years after Closing (conforming to TS §3.1.1; we can accept "Closing" in place of "Effective Date" since they are simultaneous); two registrations; 90-day deferral once per 12 months; 60-day filing; 30% cutback floor; Initiating Holders select underwriter, subject to the Company\'s reasonable approval; and the no-own-account restriction during deferral. Delete the $5M minimum or conform it to the $3M S-3 floor.'),
 ('Fallback', 'Count: none (red line; escalate to Priya before any move). Deferral: 90 days is firm (playbook). Threshold: the playbook\'s 40% fallback should be withdrawn (see O-1). If the Company presses, offer no movement above 35% in the first turn. Any move above 35% should be paired with a condition that Ridgepoint is a party to the demand process, and needs Samuel\'s approval. Start date: no authorized fallback; term sheet governs.'),
 ('Escalate', 'Yes. Count, threshold, deferral, and start date each require immediate escalation under playbook §XV.'),
])

issue_block('4.2 Information rights — monthly reports and reporting deadlines (§3.1) — Must-Have (red line)', [
 ('Markup', 'Monthly management report (draft §3.1(c)) deleted [marked]. Annual audited 90→120 days [marked]. Quarterly 45→60 days [marked]. CFO completeness certificate on annual statements removed [UNMARKED]. Quarterly CFO certification softened to "fairly presenting in all material respects" and made "subject to the limitations set forth above" [UNMARKED]. Electronic delivery or data-room posting permitted, with notice [UNMARKED; see §5 item I-24].'),
 ('Oct 3 draft / TS', 'Draft §3.1(a)–(c): 90 days (audited, with CFO certificate); 45 days (quarterly, CFO-certified); 30 days after each month-end (monthly, with cash position, burn, runway, budget variance, and business update). TS §3.2(a)–(c): 90 / 45 / 30 days.'),
 ('Analysis', 'NovaPulse is pre-revenue, has 73 employees, and is consuming capital on an AI-platform research timeline. A quarter is too long to go without financial and operating visibility between board meetings. The Company\'s "burden" argument is weak because the monthly report draws on information the CFO should already be preparing for management and the Board. The Company\'s own term sheet specifies the 90/45/30 cadence (executed per the playbook; confirm the signed copy). Its "comparable life sciences deals" claim is unsupported; ask Caldwell to identify them. Pemberton\'s concern about timing is a reason to ask Pemberton, not a reason to change the contract. The CFO certificate removal lowers accountability and is unmarked.'),
 ('Counterproposal', 'Restore §3.1(a)–(c) in full, including the CFO certificate and the monthly report content. Accept the electronic-delivery sentence on the conditions in §5 item I-24. As a non-substantive accommodation (not in the playbook; needs Samuel\'s approval), offer that the first monthly report is due 30 days after the first full month-end following Closing.'),
 ('Fallback', 'Annual 100 days and quarterly 50 days, only as a last resort and only if monthly reporting is preserved intact (playbook §IV.A). Monthly reporting: no fallback.'),
 ('Escalate', 'Yes. Monthly reporting is a red line and Priya has given express instructions.'),
])

issue_block('4.3 Anti-dilution carve-out (§3.1(d)) — Must-Have (red line)', [
 ('Markup', 'Carve-out for equity-plan issuances increased from 15% (3,428,571 shares) to 20% of fully diluted capitalization (4,571,429 shares) [marked]. Carve-out applies "notwithstanding anything to the contrary in the Certificate of Incorporation" [marked]. The Plan Share Cap number is gone, and the reference to Charter Excluded Securities carve-outs is deleted [UNMARKED].'),
 ('Oct 3 draft / TS', 'Draft §3.1(d): 15%, 3,428,571 shares, Plan Share Cap defined. TS §2.4: 15% (3,428,571), with standard Board-approved carve-outs for strategic transactions, equipment leasing, and debt financing.'),
 ('Analysis', 'The 20% figure equals 4,571,429 shares, which is Cerulean\'s entire Series B allocation. The difference is 1,142,858 shares, or $4.0M at $3.50, a 33% larger carve-out. That is headroom to issue equity without anti-dilution adjustment, which is the economic risk the playbook flags (§IV.C). The IRA cannot override the Charter, which is the instrument that actually grants anti-dilution protection. A "notwithstanding the Charter" override creates a conflict and an enforceability question. Deleting the Charter cross-reference also leaves the scope of other Excluded Securities uncertain.'),
 ('Counterproposal', 'Restore 15% and the 3,428,571 Plan Share Cap. Delete the "notwithstanding" override and restore the cross-reference to the Charter\'s Excluded Securities. Confirm the Charter draft uses 15% and the TS §2.4 carve-outs. Require a reconciled pool (see §8.3) so the Company cannot argue that the cap is inconsistent with its own capitalization.'),
 ('Fallback', 'None on the percentage (red line). If the Company says the pool is larger than 15%, that is a capitalization problem to be solved in the cap table, not by enlarging the carve-out.'),
 ('Escalate', 'Yes.'),
])

issue_block('4.4 Major Investor threshold (§1.1) — Must-Have (red line)', [
 ('Markup', '500,000 Registrable Securities→1,000,000 [marked].'),
 ('Oct 3 draft / TS', 'Draft §1.1: 500,000. TS §3.3: 500,000, with the statement that "all four Investors are expected to qualify" as Major Investors at Closing.'),
 ('Analysis', 'TerraVerde (571,428) loses Major Investor status and with it ROFR, information, and inspection rights. Apex (1,142,857) clears by only 142,857 shares; its holding would need to fall by about 12.5% to lose status, so a partial transfer or a restructuring that moves shares to a fund affiliate could strip Apex too. The Company\'s email calls this a "modest adjustment" to "capture the most engaged institutional holders"; the effect is to exclude the only strategic investor and create information asymmetry among the four Series B investors. The Company accepted 500,000 in the term sheet and no new facts justify a change.'),
 ('Counterproposal', 'Restore 500,000 and cite TS §3.3 directly. Confirm §11.11 aggregation applies so affiliated holdings count together.'),
 ('Fallback', 'None (red line). Any other form of narrowing requires Priya.'),
 ('Escalate', 'Yes.'),
])

issue_block('4.5 Pay-to-play (§4.12; "Qualified Financing") — Resist', [
 ('Markup', 'New §4.12 automatically converts a Major Investor\'s Preferred Stock (including Series A) to Common if it does not fund its full Pro Rata Share in any Qualified Financing (≥$5M). No notice, no cure period. Applies only to Major Investors at closing. Former holders lose all Preferred rights.'),
 ('Oct 3 draft / TS', 'Not in our draft. Not in the term sheet.'),
 ('Analysis and response', 'Full analysis and counterproposal are in Section 6.'),
 ('Counterproposal', 'Delete §4.12 and the "Qualified Financing" definition in full.'),
 ('Fallback', 'Only if Samuel and Priya approve after the deletion request fails. The fallback conditions are in §6.3.'),
 ('Escalate', 'Yes (playbook §VI.C requires escalation before any acceptance).'),
])

issue_block('4.6 Strategic-partnership carve-out (§5.1(l)) — Resist', [
 ('Markup', 'Protective provisions in §5.1 "shall not apply to" strategic partnerships, JVs, licensing, and collaboration agreements in the ordinary course, up to $10M aggregate consideration in any 12-month period. No investor consent at any size.'),
 ('Oct 3 draft / TS', 'No carve-out. TS §2.6 has none.'),
 ('Analysis and response', 'Full analysis is in Section 7. The carve-out reads on its face to disapply §5.1(f) and (g), which cover sale or exclusive license of substantially all assets or IP and liquidation. A $10M exclusive license could escape Preferred consent. The playbook §VII.B requires deletion.'),
 ('Counterproposal', 'Delete §5.1(l). Offer an expedited five-business-day written-consent process for qualifying transactions as a speed accommodation (see §7.3).'),
 ('Fallback', 'Narrow carve-out per playbook §VII.B, with a $500,000 per-transaction cap, $1M per 12 months, and disinterested Preferred consent for any TerraVerde-related transaction (see §7.2).'),
 ('Escalate', 'Yes.'),
])

issue_block('4.7 Protective provisions: debt covenant and deleted covenants (§5.1) — Must-Have (debt is on the playbook\'s protective list)', [
 ('Markup', 'Debt threshold $500,000→$1,000,000, with a carve-out for "existing credit facilities disclosed" [UNMARKED]. Capex covenant (draft §4.7(h): $1M per item / $2.5M per year outside budget) deleted [UNMARKED]. CEO/CTO hire-or-terminate covenant (draft §4.7(k)) deleted [UNMARKED]. Redemption carve-outs broadened to cover "settlement of disputes or separation arrangements" [UNMARKED]. Dividend and liquidation covenants added (favorable; restores TS §2.6(d) and (a)).'),
 ('Oct 3 draft / TS', 'Draft §4.7: $500k; capex; CEO/CTO. TS §2.6(h): $2,000,000 (excluding trade payables and credit card obligations); TS §2.6 has no capex or CEO/CTO item.'),
 ('Analysis', 'A $1M threshold lets the Company add $500,000 of debt without consent. The Stonebridge carve-out is appropriate and should stay. The CEO/CTO covenant is the principal consent right over management change and should not be deleted at the same time the key-person provision is deleted (§4.9). The capex covenant is not in the playbook but is in our draft and is a standard investor protection. Caldwell will rely on TS §2.6(h) ($2M), so our $500k position needs a rationale.'),
 ('Counterproposal', 'Restore the draft §4.7 text: $500,000 debt with the Stonebridge credit facility carve-out (accept the markup\'s wording on that point); restore capex; restore CEO/CTO; restore the redemption language as drafted. Accept the dividend and liquidation covenants.'),
 ('Fallback', 'Client decision, not in the playbook: $1M debt threshold with the Stonebridge carve-out and a trade-payables exclusion, if needed to close. Do not go below TS §2.6(h) ($2M) without Priya\'s approval. Capex: no fallback proposed.'),
 ('Escalate', 'Yes for the debt threshold and the CEO/CTO covenant. The capex point can be handled at the associate level if it is conceded.'),
])

issue_block('4.8 D&O insurance (§6.1) — Must-Have (firm requirement)', [
 ('Markup', 'Hard covenant ("shall obtain and at all times maintain" $5M per occurrence and aggregate, with Aldersgate) replaced with "commercially reasonable efforts" to maintain insurance "customary for similarly situated companies" in an amount the Board determines [marked]. Side A coverage (draft §4.10) deleted [UNMARKED]. Preferred consent to reduce, cancel, or lapse coverage deleted [UNMARKED]. Six-year successor tail (draft §5.4) deleted [UNMARKED].'),
 ('Oct 3 draft / TS', 'Draft §4.10: $5M per occurrence and aggregate; Side A; Preferred consent to reduce or cancel; Aldersgate. TS §4.4: $5M, Aldersgate, coverage for each Investor-designated director.'),
 ('Analysis', 'The playbook is categorical: a hard covenant, $5M, no efforts qualifier (§VIII.A). "Commercially reasonable efforts" and a Board-determined amount together let management decide whether and how much coverage to buy, which is the decision the covenant is meant to control. The designees (Chandrasekaran, the second Cerulean designee, and Guo) carry personal exposure. Aldersgate has confirmed availability and cost, per the playbook.'),
 ('Counterproposal', 'Restore draft §4.10 in full, including Side A, the Preferred consent right, and the broker. Restore the six-year successor tail (§5.4). Ask the Company for its current Aldersgate quotation to resolve the cost argument quickly.'),
 ('Fallback', 'None. If the Company claims $5M is unavailable, require written evidence from Aldersgate or another nationally recognized broker, and a minimum of $3M as a last resort with breach if not maintained. The $3M floor is a playbook-level escalation point.'),
 ('Escalate', 'Yes, to Samuel before any fallback is discussed.'),
])

issue_block('4.9 Key person, key employees, and restrictive covenants (§§1.1, 6, 7) — Important (playbook); mixed', [
 ('Markup', 'Key-person provision (CEO and CTO) deleted entirely [marked]. Key-person life insurance ($2M per policy on CEO and CTO; draft §6.1) deleted [UNMARKED]. Devotion-of-time covenant (draft §6.2) deleted [UNMARKED]. Five-business-day departure notice (draft §6.3) deleted [UNMARKED]. Key Employee narrowed to CEO and CFO [marked]. Non-compete scope narrowed to "AI-driven drug discovery platforms or therapeutics for rare autoimmune diseases" [UNMARKED]; the "computational biology" and "any competing business" limbs deleted. Non-solicit (a) no longer bars hiring [UNMARKED]. Remedies paragraph (draft §7.3) and Company enforcement and waiver-consent paragraph (draft §7.4) deleted [UNMARKED].'),
 ('Oct 3 draft / TS', 'Draft §§6.1–6.4, 7.1–7.4. TS §5.3 (key person: Ellingham or Oyelaran); TS §5.4 (non-compete for four Key Employees, 12 months); TS §5.5 (non-solicit, 18 months); TS §7(h) (each Key Employee to sign the covenants as a closing condition).'),
 ('Analysis', 'Dr. Oyelaran is the co-founder and CTO who leads the platform team (880,000 fully diluted shares including 600,000 options). Removing her from the key-person provision and from both restrictive covenants leaves the technical lead with no protection. Term Sheet §7(h) makes execution of the covenants by each Key Employee a closing condition, so the narrowing also changes the closing checklist.\n**California.** Dr. Oyelaran and Mr. Menon are based in San Francisco. Cal. Bus. & Prof. Code §16600 voids post-employment non-competes, and §16600.5 (effective January 1, 2024) applies that rule regardless of where the agreement was signed. The non-compete is therefore very likely unenforceable against them. The playbook\'s suggestion that a non-solicit can substitute (§IX.A) needs care: California courts have also invalidated many employee non-solicits (see AMN Healthcare, Inc. v. Aya Healthcare Services, Inc. (Cal. Ct. App. 2018)). California employment counsel should confirm the enforceable scope before we rely on it.'),
 ('Counterproposal', 'Restore the four-person Key Employee definition. Restore key-person coverage for the CEO and CTO, including the insurance, devotion-of-time, and departure-notice covenants. Restore draft §7.1 scope, the "hire" limb of §7.2(a), and §§7.3–7.4. For California-based Key Employees, state that the non-compete applies only "to the extent permitted by applicable law," and rely on the confidentiality, invention-assignment, and non-solicit covenants (subject to California counsel review).'),
 ('Fallback', 'The playbook suggests dropping the non-compete for the two California employees while keeping it for Ellingham and Thornton, and strengthening the non-solicit (§IX.A). Use only after California counsel confirms the non-solicit is enforceable, and frame it as "to the extent permitted by law" rather than an admission. CTO key-person coverage: no fallback (playbook §VIII.B). Key-person life insurance: may be limited to the CEO and CTO, which the draft already does. Any reduction to the search-firm or management-committee mechanics: escalate.'),
 ('Escalate', 'Yes for key-person deletion and CTO removal. Associate-level discussion is appropriate for the California scope language once counsel has reviewed it.'),
])

issue_block('4.10 TerraVerde standstill (§8) — Important (playbook)', [
 ('Markup', 'Ceiling 9.9%→14.9% of fully diluted capital [marked]. Approval by majority of Preferred→majority of the Board [marked]. New exceptions in §8.2 for purchases under the Purchase Agreement, preemptive rights, and pro rata participation in subsequent financings (other than limited pro rata exception already in draft §8.2(a)) [UNMARKED]. Five-year sunset (draft §8.3) deleted [UNMARKED; favorable to investors if it extends the restriction for as long as TerraVerde holds shares].'),
 ('Oct 3 draft / TS', 'Draft §8.1: 9.9%; majority of Preferred (voting as a single class). TS §6.1: 9.9%, Preferred majority.'),
 ('Analysis', 'At 14.9% of fully diluted capital (3,405,714 shares), TerraVerde\'s headroom above its current 571,428 shares rises from about 1.69M to about 2.83M shares. A Board-majority approval standard is a management-influence problem: three of five seats (Common Director Ellingham, the independent director, plus one more) can approve a TerraVerde acquisition, including in the scenario the standstill is meant to police (playbook §X.A). Preferred-majority approval gives Cerulean and Ridgepoint (77.4% combined) the decisive vote.'),
 ('Counterproposal', 'Restore 9.9% and Preferred-majority consent, excluding TerraVerde and its affiliates from the vote (the playbook\'s stated design, which our draft omits; see the note below). Accept the pro rata exception in §8.2 only as limited by the 9.9% cap. Do not raise the duration point; the markup\'s "for so long as TerraVerde holds shares" is more protective, though TerraVerde may later ask for a sunset.'),
 ('Fallback', 'Playbook: up to 12% (2,742,857 shares) only with Preferred-majority consent. Board-only approval: no fallback.'),
 ('Escalate', 'Yes if the Company repeats the Board-approval position.'),
])
para('Note: the playbook (§X.A) describes the standstill vote as excluding TerraVerde\'s shares, but our October 3 draft (§8.1) does not include that exclusion. Decide whether to add it to our draft. We recommend adding it, because it prevents the standstill from being waived by its own beneficiary.', size=8.5, italic=True)

issue_block('4.11 Investor information disclosure (§9.2(d)) — binding term-sheet conflict', [
 ('Markup', 'New §9.2(d) lets the Company disclose investor identities, share holdings, purchase prices, and material agreement terms to potential strategic partners, acquirers, licensees, and their advisers under a "customary" NDA [marked]. The sentence in our draft prohibiting such disclosure without consent is deleted [marked]. §9.2(b) adds "financing sources" and "prospective financing sources" as permitted recipients of Confidential Information, which includes the agreement\'s terms [UNMARKED].'),
 ('Oct 3 draft / TS', 'Draft §9.3: the Company may not disclose any Investor\'s identity, holdings, or investment amount without that Investor\'s consent, and expressly may not disclose to strategic partners, acquirers, or licensees in business development. TS §6.2 is BINDING (listed in TS §13 with §§10 and 12). It prohibits disclosure of identity, share amounts, and investment amounts to any third party without consent, except (a) required by law, (b) to counsel and auditors, and (c) to enforce the Company\'s rights.'),
 ('Analysis', 'The markup would require the Company to breach a binding term-sheet provision that the playbook records as executed on September 8, 2024. The copy in our file has blank signature lines, so the executed version must be confirmed before we rely on it in correspondence. This is our strongest procedural leverage and should be cited in the first response. Strategic counterparties and TerraVerde\'s parent are exactly the audience that Cerulean\'s portfolio positioning and deal economics should not reach. An NDA does not cure the breach. Note that the playbook\'s lender carve-out (§XI.A) is not one of the TS §6.2 exceptions, so it would need Cerulean\'s written consent, which Priya or her designee can give by email.'),
 ('Counterproposal', 'Delete §9.2(d). Restore the deleted sentence. Delete "prospective financing sources" as a recipient of Investor Information. Cite TS §6.2 expressly.'),
 ('Fallback', 'Lenders and regulators only, per playbook §XI.A: prompt written notice to the affected Investor, recipient confidentiality agreement, and the affected Investor\'s written consent for lenders.'),
 ('Escalate', 'Flag to Samuel before the first response because the binding-term argument is a litigation-type point.'),
])

issue_block('4.12 Termination, Deemed Liquidation Event, and the 60% threshold (§§1.1, 10.1) — Important (playbook)', [
 ('Markup', 'DLE expanded to include "at the discretion of the Board, any acquisition of the Company or substantially all of its assets" (§1.1 and §10.1) [marked]. Survival-on-DLE threshold reduced from 60% to a majority [marked]. Our draft\'s sentence stating that "the Board shall not have the discretion to designate any transaction as a Deemed Liquidation Event" is deleted [UNMARKED]. Company-plus-60% written-consent termination (draft §10.1(c)) and ten-year outside date (draft §10.1(d)) deleted [UNMARKED]. Termination on Rule 144 availability for all Registrable Securities added [UNMARKED].'),
 ('Oct 3 draft / TS', 'Draft §10.1(b): 60%; DLE as defined in the Charter; Board may not expand it. TS §8(b): rights survive a DLE unless holders of 60% vote to preserve them.'),
 ('Analysis', 'A Board-designated DLE lets management and the Common Director (with the independent director) convert any acquisition into a rights-terminating event. The Charter defines DLE for Preferred-protection purposes, and this turns it into a management tool. The threshold matters: at 60%, any termination coalition must include Cerulean (Cerulean + Ridgepoint = 77.4%; Ridgepoint + Apex + TerraVerde = 53.0%, not enough). At a simple majority, Ridgepoint, Apex, and TerraVerde (53.0%) could terminate Cerulean\'s rights without Cerulean\'s consent. The 10-year sunset deletion is a point the Company may later use, and the Rule 144 termination is standard and acceptable per holder.'),
 ('Counterproposal', 'Delete the Board-discretion language in §1.1 and §10.1. Restore the "Board shall not have discretion" sentence. Restore 60%. Restore the ten-year outside date and the Company-plus-60% consent termination. Accept the per-holder Rule 144 termination.'),
 ('Fallback', 'None on Board discretion. The playbook (§XII.A) says to resist any lowering of 60%.'),
 ('Escalate', 'Yes.'),
])

# ---------- 5. Other issues ----------
doc.add_heading('5. Other Issues: Response Schedule', level=1)
para('"M" = marked in the markup; "U" = unmarked. "Tier" is the playbook classification where one exists; "Not in playbook" items are our recommendation for Samuel\'s review. Direction: A = adverse to investors; F = favorable; N = neutral.', size=8.5, italic=True)
table(['ID', 'Markup §', 'Change (M/U; direction)', 'Tier', 'Response', 'Fallback'], [
 ['I-1', '§2.1(c)', 'Company selects underwriter; 30% floor deleted (U; A)', 'Important (within red-line demand)', 'Restore draft §2.1(c)–(d).', 'None proposed.'],
 ['I-2', '§2.2', 'S-3: 20% holder threshold; two S-3 per 12 months; 60-day pre / 90-day post blackout; 60-day deferral; 45-day filing deleted (U; A)', 'Important', 'Restore unlimited S-3 and 45-day filing. Delete 20% threshold and the two-per-year cap.', 'One blackout of up to 90 days in aggregate per 12 months (not in playbook; Samuel).'],
 ['I-3', '§2.3', 'Piggyback limited to offerings "solely for cash"; "commercially reasonable efforts" replaces "cause"; cutback language garbled on investor-versus-insider priority (U; A)', 'Important', 'Restore "shall include"; delete "solely for cash"; restore investor-first cutback over employee and founder sellers (playbook §III.C).', 'None proposed.'],
 ['I-4', '§2.11', 'Registration rights end three years after IPO, not five (M; A)', 'Not in playbook', 'Restore five years.', 'Four years (not in playbook; Samuel).'],
 ['I-5', '§4.2', 'ROFR exercise 15→10 business days (M; A)', 'Important', 'Restore 15 business days.', '12 business days (playbook floor).'],
 ['I-6', '§4.3', 'Over-allotment deleted (M; A)', 'Important', 'Restore §4.3 in full.', 'None.'],
 ['I-7', '§§4.1, 1.1 (Excluded Securities (d))', 'Strategic and "commercial relationship" issuances excluded on Board approval alone; our draft required Preferred majority (U; A)', 'Important (ROFR); Nice (carve-outs)', 'Restore the Preferred-majority approval condition for strategic issuances (draft §4.1(vi)). Delete "commercial relationships."', 'Board-approved equipment and lender issuances acceptable (playbook §XIII.C).'],
 ['I-8', '§1.1 (Excluded Securities (f)); §3.1(d)', 'Lender and bank warrants excluded, naming Stonebridge (M for (f) in part; U for scope; N)', 'Nice-to-have', 'Accept, provided the Board-approved credit arrangement is subject to the debt covenant (§4.7). Cap new lender warrants.', 'Accept as drafted with cap.'],
 ['I-9', '§3.2', 'Inspection: five-business-day notice removed; once-per-quarter limit removed (F); Company may withhold information it is contractually barred from disclosing; "at Major Investor\'s expense" (U; mixed)', 'Important', 'Accept the removal of the notice and frequency limits. Narrow the withholding ground to information the Company is legally prohibited from disclosing and privileged information. Strike "at Major Investor\'s expense" or limit it to unreasonable inspections.', 'Accept as drafted if the withholding ground is narrowed.'],
 ['I-10', '§3.3', 'Observer may be excluded for special committee matters, employee compensation, and "other matters for which observer participation would be inappropriate" (U; A)', 'Important (observer)', 'Limit exclusions to privilege and conflict of interest, as in draft §4.8. Accept a confidentiality undertaking by the observer.', 'Add special committee and employee compensation only if limited to the relevant matter.'],
 ['I-11', '§3.1(f)–(g)', 'New material-adverse-event notice and additional-information rights (U; F)', 'Not in playbook', 'Accept. Confirm the Company intends them.', 'N/A.'],
 ['I-12', '§3.1(e)', 'Budget: content specified; delivery 30 days before year-end (U; N)', 'Nice-to-have', 'Accept.', 'Trade chip: 45 days (playbook §XV).'],
 ['I-13', '§3.1(a)', 'Audit firm: "selected by the Company and approved by the Board" (U; A)', 'Important', 'Restore "Pemberton Audit Group LLP or another firm approved by the Board."', 'Accept Board-approved change of firm.'],
 ['I-14', '§5.2', 'Common Director designation no longer excludes Preferred conversion shares; independent director chosen by other directors (U; A)', 'Not in playbook', 'Restore draft §4.8(c)–(d).', 'N/A.'],
 ['I-15', '§6.3', 'Double-trigger acceleration and Cerulean-director approval for single trigger deleted; four-year vesting floor waivable by Board (U; A)', 'Not in playbook (see draft §5.2)', 'Restore draft §5.2 text, including the Cerulean-director vote for single-trigger acceleration.', 'N/A.'],
 ['I-16', 'Absent (draft §5.4)', 'Successor indemnification and six-year D&O tail deleted (U; A)', 'Not in playbook', 'Restore draft §5.4.', 'N/A.'],
 ['I-17', 'Absent (draft §5.5)', 'Option-pool covenant (3,428,571 shares) and plan-share cap deleted (U; A)', 'Not in playbook', 'Restore with the plan name confirmed (O-8).', 'N/A.'],
 ['I-18', 'Absent (draft §5.3)', 'QSBS covenant ("commercially reasonable efforts" to preserve §1202 status) deleted (U; A)', 'Not in playbook', 'Restore. Low cost to the Company.', 'Accept a narrower form if the Company objects.'],
 ['I-19', 'Recitals; §11.9 (draft §11.8)', 'Amendment and restatement of 2022 IRA deleted (U; A)', 'Not in playbook', 'Restore. Confirm the consents required under the Prior Agreement (O-9).', 'N/A.'],
 ['I-20', 'Absent (draft §4.9)', 'Quarterly Board meetings and expense reimbursement deleted (U; A)', 'Not in playbook', 'Restore.', 'Accept an "at least quarterly" standard in place of a fixed cadence.'],
 ['I-21', 'Schedule A', 'Apex address 375 vs. 380 Park Avenue; investor emails added (U; A)', 'Housekeeping', 'Correct to 380. Each investor to confirm email for notices.', 'N/A.'],
 ['I-22', 'Schedule B', 'Cerulean and Apex listed as Series A holders; Ridgepoint Series A count missing (U; A)', 'Housekeeping', 'Delete Cerulean and Apex. List Ridgepoint at 2,750,000 (O-3) and the other Series A holders by name.', 'N/A.'],
 ['I-23', '§§4.5–4.11', 'Co-sale article added to the IRA; Key Holder broadened (U; F/N)', 'Not in playbook (TS §6.3)', 'Accept the substance. Move to the ROFR and Co-Sale Agreement per TS §6.3 to avoid two sources of rules, and conform the Key Holder definition.', 'Keep in IRA if the Company prefers; conform.'],
 ['I-24', '§3.1 (last paragraph); §11.5', 'Electronic delivery and data-room posting; email notice (M for §11.5; U for delivery; N)', 'Nice-to-have (playbook §XIII.B)', 'Accept email notice only if receipt is confirmed. Email may not substitute for physical notice for demands, ROFR notices, or protective-provision consents. For data-room delivery: notice by email with a direct link, persistent access for at least 90 days, and no change to the reporting deadlines.', 'Trade chip for electronic notice (playbook §XV).'],
 ['I-25', '§§11.10–11.12', 'Delaware Chancery forum; jury waiver; prevailing-party fee shifting (U; N)', 'Not in playbook', 'Accept forum and jury waiver. Fee shifting is mutual; ask Priya whether she wants it.', 'Accept.'],
 ['I-26', '§11.1', 'Assignment: 500,000-share transferee threshold and joinder removed (U; F)', 'Not in playbook', 'Accept, but restore a written joinder requirement (draft Exhibit B).', 'N/A.'],
 ['I-27', '§11.6', 'Amendment protection now per adversely affected Holder (U; F)', 'Not in playbook', 'Accept.', 'N/A.'],
 ['I-28', '§6.6 (M)', 'Indemnification and advancement for Investor directors and observer (M; F)', 'Acceptable (playbook §XIII.D)', 'Accept. Also restore the separate indemnification agreements in draft §4.11(c).', 'N/A.'],
 ['I-29', '§2.10', 'Market stand-off: "upon request" trigger; 18-day regulatory extension removed (U; N)', 'Nice-to-have (IPO lockup)', 'Accept.', 'Trade chip (playbook §XV(a)).'],
 ['I-30', '§7.2(b)', 'Non-solicit of customers and partners: wording broadened to "client, vendor, licensor" (U; F)', 'Important (non-solicit)', 'Accept the broader wording.', 'N/A.'],
 ['I-31', 'Schedule A (notices)', 'Company notice copy to "outside counsel as designated" (U; N)', 'Housekeeping', 'Restore Caldwell Strauss & Fitch (Thomas Brennan) as the copy recipient.', 'N/A.'],
], [0.4, 0.95, 2.05, 0.95, 1.85, 0.9], size=7.3)

# ---------- 6. Pay-to-play ----------
doc.add_heading('6. Pay-to-Play: Analysis and Response', level=1)
doc.add_heading('6.1 What the markup does', level=2)
bullets([
 '**Trigger:** any Preferred issuance by the Company with gross proceeds over $5M (the "Qualified Financing"), including insider-led bridges and extension rounds.',
 '**Obligation:** a Major Investor must buy its "Pro Rata Share," defined as its as-converted fully diluted holding divided by total fully diluted common outstanding (§4.12(b)). On the cap table that is 20.0% for Cerulean, 19.5% for Ridgepoint, 5.0% for Apex, and 2.5% for TerraVerde (TerraVerde falls outside Major Investor status at 1,000,000 shares).',
 '**Penalty:** automatic, one-for-one conversion of **all** the holder\'s Preferred Stock into Common at closing of the Qualified Financing, with no notice, no cure, and no right to participate later (§4.12(a), (c)). The conversion reaches Series A holdings too. For Ridgepoint, that is 2,750,000 Series A shares in addition to its Series B.',
 '**Loss on conversion:** all liquidation preference, anti-dilution, dividend, and class-vote rights (§4.12(d)).',
])
doc.add_heading('6.2 Why it should be deleted', level=2)
bullets([
 'Not in the term sheet, not in our draft, and the playbook treats it as a Resist item (§VI.C). Series B investors are already protected by the pro rata ROFR in Article 4.',
 'The penalty is wildly disproportionate. A missed follow-on converts a $16M liquidation preference into common stock. The penalty falls on investors who simply decline one round, which is a reason an investor might have that has nothing to do with confidence in the company.',
 'It penalizes smaller and less flexible funds (Apex, and any future investor), which is the playbook\'s stated concern. It also discourages co-investors in future syndicates.',
 'It likely requires Charter-level authority. A contractual automatic conversion of Preferred Stock is not something the IRA can do on its own; the Charter sets the conversion mechanics (see DGCL §§151 and 242). Delaware counsel should confirm. This is a second, independent reason to delete rather than to revise.',
 'The Company\'s "virtually all Series B deals" assertion is unsupported. Ask Caldwell for examples.',
])
doc.add_heading('6.3 Counterproposal and conditional fallback', level=2)
para('**Counterproposal:** delete §4.12 and the "Qualified Financing" definition. Say that the pro rata ROFR in Article 4 is the parties\' agreed mechanism for future participation.')
para('**Fallback (escalation only; not to be offered without Samuel and Priya).** If the Company insists after deletion is refused, the playbook conditions apply (§VI.C). Three corrections are needed:')
numbered([
 '**Pro rata basis.** Use the fully diluted as-converted basis (same as the ROFR and the markup\'s own §4.12(b)). **Do not** use the preferred-only basis the playbook describes; that basis would require Cerulean to fund 39.2% of any round versus 20.0% under the fully diluted basis (see O-2).',
 '**Cure and notice.** At least 30 days from actual written notice (not board approval) to cure by funding its pro rata share at the same price and terms. No automatic conversion without notice.',
 '**Shadow preferred, not Common.** Non-participating holders convert to a non-voting shadow series (for example, Series B-1) that preserves liquidation, dividend, and anti-dilution economics and removes the holder\'s protective-provision, board-designation, and information rights. Requires Charter authority.',
 '**Threshold.** Qualified Financing of at least $10M. Apply only to Series B holdings, not Series A, unless Ridgepoint agrees. Measure Major Investor status at the Qualified Financing closing.',
 '**Waiver.** The Preferred majority (excluding the affected holder) may waive the obligation for a specific round.',
])
para('Expected effect of the fallback at a $10M round: Cerulean\'s obligation would be $2.0M (fully diluted basis) rather than $3.9M (preferred basis). Ridgepoint\'s Series A exposure would be eliminated under point 4.', size=9)

# ---------- 7. Strategic carve-out ----------
doc.add_heading('7. Strategic-Partnership Carve-Out: Analysis and Response', level=1)
doc.add_heading('7.1 What the markup does and why it is dangerous', level=2)
bullets([
 '**No consent at any size.** Protective provisions in §5.1 (all of them, on the literal text) do not apply to strategic partnerships, JVs, licensing, and collaborations "in the ordinary course" up to $10M aggregate consideration (payable or receivable) per 12 months.',
 '**Size.** $10M is 36% of the $28M Series B. A single license can be priced to fit under the cap, and the cap resets each year.',
 '**Reach into the most important covenants.** Because the carve-out disapplies "the protective provisions set forth in this Section 5.1," it reaches §5.1(f) (merger or disposition, including exclusive license of substantially all assets) and §5.1(g) (liquidation). A $10M exclusive license of platform IP could therefore escape Preferred consent. This is the most significant drafting point in the markup and the Company should be asked directly whether it intended that result.',
 '**Counterparty conflict.** TerraVerde is the venture arm of a pharmaceutical company. A carve-out that lets management license to, or collaborate with, pharma counterparties without investor oversight is the conflict the playbook describes (§XV, TerraVerde dynamics).',
 '**The "guardrail" is not one.** The $10M cap is a per-year ceiling with no investor visibility, no notice, and no related-party test. The Company\'s speed argument is answered by the expedited-consent proposal in §7.3.',
])
doc.add_heading('7.2 Counterproposal and fallback', level=2)
para('**Counterproposal:** delete §5.1(l). Say that the Company\'s speed concern is addressed by the expedited consent process in §7.3.')
para('**Fallback (playbook §VII.B; Samuel to approve):** a narrow carve-out for ordinary-course non-exclusive arrangements, drafted as follows:')
para('"No consent under Section 5.1 is required for a non-exclusive collaboration, material transfer, or clinical services arrangement entered into in the ordinary course of business, other than consent required under Sections 5.1(c), (f), (g), and (j), provided that (i) no single arrangement involves consideration payable or receivable above $500,000 and all such arrangements in any twelve-month period do not exceed $1,000,000; (ii) no such arrangement is an exclusive license of, or sale of, Company intellectual property material to its platform; (iii) any arrangement with TerraVerde Capital, LLC or any Affiliate of TerraVerde or its parent requires the prior written consent of a majority of the Preferred Stock held by Holders other than TerraVerde and its Affiliates; and (iv) the Company notifies each Major Investor in writing within ten business days after entering into any such arrangement."', size=9)
para('Note that the fallback drafting uses the playbook\'s cap figures and leaves §5.1(c), (f), (g), and (j) in force. The Company should not be allowed to disapply those.', size=8.5, italic=True)
doc.add_heading('7.3 Speed accommodation', level=2)
para('Offer an expedited written-consent process for qualifying transactions above the fallback thresholds: the Company submits a request with the term sheet of the transaction; holders of the Preferred respond within five business days; silence is not consent. This addresses the Company\'s stated concern about competitive pace without giving up investor oversight. Not in the playbook; Samuel to approve. The same process should apply to the ROFR Excluded Securities in I-7.')

# ---------- 8. Cap table ----------
doc.add_heading('8. Capitalization Analysis', level=1)
para('All figures from the novapulse-cap-table.xlsx pro forma (22,857,143 fully diluted shares post-Series B; 11,666,667 Series A and B preferred shares, which is the IRA\'s Registrable Securities base). Percentages are rounded.', size=9)
doc.add_heading('8.1 Ownership and voting base', level=2)
table(['Holder', 'Registrable Securities (A+B)', '% of RS base', '% of fully diluted', '% of Series B', 'Notes'], [
 ['Cerulean Ventures Fund III', '4,571,429 (B)', '39.2%', '20.0%', '57.1%', 'Lead; 2 board seats'],
 ['Ridgepoint Biosciences', '4,464,286 (A 2,750,000 + B 1,714,286)', '38.3%', '19.5%', '21.4%', 'Series A lead; 1 board seat'],
 ['Apex Health Innovation II', '1,142,857 (B)', '9.8%', '5.0%', '14.3%', 'Observer; 142,857 shares over 1M threshold'],
 ['TerraVerde Capital', '571,428 (B)', '4.9%', '2.5%', '7.1%', 'CVC; standstill party'],
 ['Other Series A (Canopy, Meridian, Valemont)', '916,667 (A)', '7.9%', '4.0%', 'n/a', 'Canopy at exactly 500,000'],
 ['Total Registrable Securities base', '11,666,667', '100%', '51.0%', '100%', 'Rest of FD: common, options, seed, pool, warrants'],
], [1.6, 1.65, 0.8, 0.9, 0.8, 1.6], size=8)
doc.add_heading('8.2 Threshold tests under the draft and the markup', level=2)
table(['Test', 'Oct 3 draft / TS', 'Markup', 'Result'], [
 ['Demand initiation at 35%', 'Cerulean alone (39.2%)', 'n/a', 'Passes alone.'],
 ['Demand initiation at 40% (playbook fallback)', 'Cerulean alone fails (39.2%)', 'n/a', 'Playbook fallback does not work. Requires Ridgepoint (77.4% combined).'],
 ['Demand initiation at 50% (markup)', 'n/a', 'Cerulean alone fails', 'Requires Ridgepoint; Cerulean cannot act alone.'],
 ['Major Investor threshold', '500,000: all four Series B qualify', '1,000,000: TerraVerde out; Apex by 142,857', 'Markup removes TerraVerde.'],
 ['Majority of Preferred (A+B), Cerulean + Ridgepoint', '77.4%', '77.4%', 'Cerulean and Ridgepoint together control.'],
 ['Majority of Preferred, Ridgepoint + Apex + TerraVerde (without Cerulean)', '53.0%', '53.0%', 'These three can carry any Preferred-majority consent without Cerulean. Governance point; see §8.5.'],
 ['DLE survival termination at 60% / majority', 'At 60%, Cerulean must be in a coalition', 'At majority, RP+Apex+TV (53.0%) can terminate without Cerulean', 'See §4.12.'],
 ['Series B-only majority (TS §2.6 basis)', 'Cerulean alone: 57.1%', 'n/a', 'Term sheet structure would give Cerulean unilateral control. Not in our draft. See §8.5.'],
 ['TerraVerde standstill headroom', '9.9% = 2,262,857 FD shares; headroom 1,691,429', '14.9% = 3,405,714 FD shares; headroom 2,834,286', 'Markup nearly doubles headroom. 12% fallback = 2,742,857 shares.'],
 ['Pay-to-play pro rata (per $10M round)', 'Fully diluted basis: Cerulean 20.0% = $2.0M', 'Preferred basis (playbook condition 3): Cerulean 39.2% = $3.9M', 'Basis matters. See O-2 and §6.3.'],
], [1.9, 1.55, 1.6, 1.65], size=7.8)
doc.add_heading('8.3 Option pool and anti-dilution reconciliation', level=2)
bullets([
 'Term sheet and our draft: 15% of 22,857,143 = **3,428,571** shares (Plan Share Cap). Markup: 20% = **4,571,429**, which exceeds the agreed figure by **1,142,858** shares ($4.0M at $3.50). Carve-out grows by 33%.',
 'Cap table total plan authorization: 3,350,000 granted + 740,476 unallocated = **4,090,476** shares, or 17.9% of post-money fully diluted, which is 661,905 shares above the 15% target. To match 15%, the unallocated reserve would need to be 78,571 shares.',
 'The 22,857,143 fully diluted figure (and therefore the $80M post-money and the 20.0% Cerulean ownership) assumes the 740,476 unallocated shares are in the pool. The pre-money 14,857,143 includes them too. If the Company trims the pool to 15%, fully diluted shares and percentages change. The Company must confirm which figure is correct before the Charter and IRA numbers are fixed.',
 'Plan name: "2019 Equity Incentive Plan" (cap table), "2020" (term sheet §5.1), "2024" (our draft §5.5). Confirm against the adopted plan documents.',
])
doc.add_heading('8.4 Price and valuation check', level=2)
para('Pre-money $52,000,000 / 14,857,143 shares = $3.50 (ties). Post-money 22,857,143 x $3.50 = $80,000,000 (ties). Series B share counts tie to investment amounts within rounding ($16,000,001.50 for Cerulean; $1,999,998 for TerraVerde). Cerulean: 20.0% fully diluted.', size=9)
doc.add_heading('8.5 Governance observations (for Priya; not for the first response)', level=2)
bullets([
 'Cerulean holds 39.2% of the Preferred vote. Ridgepoint, Apex, and TerraVerde together hold 53.0%. Any Preferred-majority consent (standstill waiver, protective-provision waiver, key-person search trigger under the current draft, related-party approval) can be given without Cerulean. Any IRA amendment by majority of Registrable Securities has the same result.',
 'The term sheet (§2.6) specifies a Series B-only class vote for protective provisions. Cerulean alone would control that vote (57.1%). Our draft used the combined Preferred vote, which is weaker for Cerulean. Raising this now would reopen the protective-provision architecture and would be resisted by Ridgepoint, which would lose its Series A-based vote. Recommend a decision by Priya before the first response, not during it.',
 'An alternative that protects Cerulean without a class vote: a Cerulean consent right over amendments that adversely and disproportionately affect the Series B lead rights (designation, standstill waiver, pay-to-play waiver).',
])

# ---------- 9. Unmarked changes ----------
doc.add_heading('9. Unmarked Changes Index', level=1)
para('These changes appear in the markup without bracketed marking. Each should be addressed by the response (see IDs in Section 5). "A" = adverse to investors; "F" = favorable; "N" = neutral; "M" = mixed.', size=8.5, italic=True)
table(['#', 'Markup §', 'Unmarked change', 'Dir.'], [
 ['1', '§2.1(a)', 'Demand start: 3 years after Effective Date → 5 years after date hereof', 'A'],
 ['2', '§2.1(a)', 'New $5M minimum offering for demand registration', 'A'],
 ['3', '§2.1(a), (e)', '60-day filing deadline deleted; notice and inclusion windows lengthened', 'A'],
 ['4', '§2.1(c)', 'Company selects managing underwriter (Holders approve)', 'A'],
 ['5', '§2.1(c)', '30% floor on Holder cutback deleted', 'A'],
 ['6', '§2.1(c)', 'Company may not register its own shares during deferral: restriction deleted', 'A'],
 ['7', '§2.1(g)', 'Company may require MNPI confirmation from Holders', 'N'],
 ['8', '§2.2', 'S-3: 20% threshold; two per 12 months; 60/90-day blackout; 60-day deferral; 45-day filing deleted', 'A'],
 ['9', '§2.3', 'Piggyback limited to "solely for cash"; "commercially reasonable efforts"; cutback wording', 'A'],
 ['10', '§3.1(a)–(b)', 'CFO certificate on annual statements removed; quarterly certification softened and made "subject to" the limitations', 'A'],
 ['11', '§3.1(f)–(g)', 'Material-adverse-event notice; additional-information rights', 'F'],
 ['12', '§3.1 (final)', 'Electronic delivery and data-room posting', 'M'],
 ['13', '§3.2', 'Inspection: notice and frequency limits removed; new withholding grounds; expense language', 'M'],
 ['14', '§3.3', 'Observer exclusion for special committee, compensation, and "other matters"', 'A'],
 ['15', '§1.1; §4.1; Excl. Sec. (d)', 'Strategic and "commercial relationship" issuances: Board approval only', 'A'],
 ['16', '§5.1(d)', 'Redemption carve-out for dispute settlements and separation arrangements', 'A'],
 ['17', '§5.1(i)', 'Debt covenant $500k→$1M', 'A'],
 ['18', '§5.1 (absent (h), (k))', 'Capex covenant and CEO/CTO hire-or-terminate covenant deleted', 'A'],
 ['19', '§5.1(e), (g)', 'Dividend and liquidation covenants added', 'F'],
 ['20', '§5.2', 'Common Director excludes conversion shares no longer stated; independent director chosen by other directors', 'A'],
 ['21', '§6.1 (absent draft §6.1)', 'Key-person life insurance ($2M per CEO/CTO) deleted', 'A'],
 ['22', '§6 (absent draft §§6.2–6.3)', 'Devotion-of-time covenant and five-business-day departure notice deleted', 'A'],
 ['23', '§6.3', 'Double-trigger and Cerulean-director approval deleted; four-year vesting waivable by Board', 'A'],
 ['24', 'Absent (draft §5.3)', 'QSBS covenant deleted', 'A'],
 ['25', 'Absent (draft §5.4)', 'Successor indemnification and six-year D&O tail deleted', 'A'],
 ['26', 'Absent (draft §5.5)', 'Option-pool covenant and plan-share cap deleted', 'A'],
 ['27', '§7.1', 'Non-compete scope narrowed to "AI-driven drug discovery platforms or therapeutics for rare autoimmune diseases"', 'A'],
 ['28', '§7.2(a)', '"Hire" limb of non-solicit deleted', 'A'],
 ['29', 'Absent (draft §§7.3–7.4)', 'Remedies paragraph and Company enforcement/waiver-consent paragraph deleted', 'A'],
 ['30', '§8.2', 'New exceptions: purchases under Purchase Agreement; preemptive rights; pro rata participation', 'M'],
 ['31', '§8.3 (absent)', 'Five-year standstill sunset deleted (standstill runs while TerraVerde holds shares)', 'F'],
 ['32', '§9.2(b)', '"Financing sources" and "prospective financing sources" added as recipients of Confidential Information', 'A'],
 ['33', '§10.2', 'Indefinite survival of Article 9 (draft: three years)', 'N'],
 ['34', '§10.1(c)–(d)', 'Company-plus-60% termination and ten-year outside date deleted; Rule 144 termination added', 'M'],
 ['35', '§10.1 (final)', '"Board shall not have discretion" sentence on DLE deleted', 'A'],
 ['36', 'Recitals; §11.9', 'Amendment and restatement of 2022 IRA deleted', 'A'],
 ['37', 'Schedules A and B', 'Apex address changed to 375; Cerulean and Apex listed as Series A holders', 'A'],
 ['38', '§1.1 "Key Holder"', 'Definition broadened to any founder or employee holding more than 1%', 'F/N'],
 ['39', '§§4.5–4.11', 'Co-sale article added to the IRA', 'N'],
 ['40', '§11.1', 'Assignment threshold and joinder removed', 'F'],
 ['41', '§11.6', 'Amendment protection per adversely affected Holder', 'F'],
 ['42', '§§11.10–11.12', 'Delaware forum; jury waiver; prevailing-party fees', 'N'],
], [0.35, 1.55, 4.5, 0.4], size=7.8)

# ---------- 10. Response plan ----------
doc.add_heading('10. Recommended Response Plan', level=1)
doc.add_heading('10.1 Sequence', level=2)
numbered([
 '**Today:** send this memo to Samuel. Samuel to brief Priya on the ten escalation items in Section 1 and on the binding-term conflict (§4.11).',
 '**Before any reply to Caldwell:** coordinate with Hargrove & Lindsey (Ridgepoint). Align on demand, Major Investor, information rights, protective provisions, standstill, and confidentiality. Do not share the playbook or this memo, which are privileged and internal to Cerulean. Confirm our engagement scope: term sheet and playbook describe Whitestone & Barr as counsel to Cerulean. Do not speak for Apex or TerraVerde unless they confirm they want us to do so in writing.',
 '**First written response to Caldwell (short):** (a) the markup is not a redline against the October 3 draft; ask them to confirm the base or run a machine compare; (b) reserve all rights on unmarked changes; (c) reject, in writing, the Must-Have and Resist changes (Section 4 items and Sections 6 and 7); (d) cite binding TS §6.2 on §9.2(d); (e) accept the non-controversial items listed in Section 5 (I-11, I-12, I-24, I-25, I-26, I-27, I-28, I-29, I-30).',
 '**Second response:** our consolidated draft and a complete change schedule covering every item in Sections 5 and 9, with our counterproposal language.',
 '**Call:** accept Brennan\'s offer of a Thursday or Friday call, but only after Samuel has approved the written response. Cover the escalation items first.',
])
doc.add_heading('10.2 Timeline', level=2)
para('Target signing November 8; target closing November 22; exclusivity under term sheet §10 expires November 30 (binding), and the outside date is December 31. Exclusivity is shorter than the outside date. If the negotiation slips past November 30, the Company is free to talk to others. We should treat November 30 as the practical deadline for Must-Have agreement and be prepared to say so. Timeline pressure should not drive concessions on Must-Have items (playbook §XV).')
doc.add_heading('10.3 Client decisions required', level=2)
numbered([
 'Approve the withdrawal of the playbook\'s 40% demand fallback (O-1) and the correction to pay-to-play condition 3 (O-2).',
 'Debt covenant: hold $500k, or authorize $1M as a fallback (§4.7).',
 'Standstill fallback at 12% with Preferred consent, and whether to add the TerraVerde exclusion to our draft (§4.10).',
 'Whether to raise the Series B-only class vote from term sheet §2.6 (§8.5). Recommend a decision before the first response.',
 'Whether to conform our information-rights sunset to term sheet §8(c) (O-7).',
 'Whether to accept prevailing-party fee shifting (I-25).',
 'Speed accommodation for strategic transactions (§7.3) and the expedited-consent concept.',
 'Whether the first monthly report timing accommodation (§4.2) may be offered.',
])
doc.add_heading('10.4 Open facts to confirm with the Company or the client', level=2)
bullets([
 'Certified cap table and plan documents; plan name; reserved shares; whether 740,476 unallocated shares are in the pool (O-8; §8.3).',
 'Whether Series A holders other than Ridgepoint and seed holders are parties to the IRA; Prior Agreement amendment consents (O-9; I-19).',
 'Correct notice address and email for Apex and TerraVerde; Cerulean\'s notice email (I-21).',
 'Identity of Cerulean\'s second board designee (term sheet §4.1(a)).',
 'Whether NovaPulse currently produces monthly management reports for its Board. If it does, §4.2 is an easy yes. If it does not, that is a governance point.',
 'Pemberton Audit Group\'s view on the 90-day audit timetable, which the Company says is "tight."',
 'Which "comparable life sciences deals" the Company relies on for 120 days and for pay-to-play.',
 'Whether the Company intended §5.1(l) to disapply §5.1(f) and (g).',
 'Executed copy of the September 8 term sheet. The file copy is unsigned; the playbook says it was executed. Confirm before relying on binding §6.2 or any other term-sheet point.',
 'Whether the Company intended the 5-year demand start, the 50% threshold, and the Board-discretion DLE, or whether these are drafting artifacts of a different base.',
])
doc.add_heading('10.5 Specialist input needed', level=2)
bullets([
 '**California employment counsel:** enforceability of the non-compete and non-solicit for Dr. Oyelaran and Mr. Menon (Cal. Bus. & Prof. Code §§16600, 16600.1, 16600.5; AMN Healthcare). Required before §4.9 fallback.',
 '**Delaware counsel:** whether a pay-to-play or any Preferred conversion mechanic must sit in the Charter; whether an IRA override of Charter anti-dilution is enforceable; Charter alignment on Excluded Securities and Plan Share Cap.',
])

# ---------- Appendix ----------
doc.add_heading('Appendix A — Section Cross-Reference (Oct 3 draft ↔ markup)', level=1)
table(['Topic', 'Oct 3 draft (Section)', 'Markup (Article/Section)'], [
 ['Definitions', '§1.1', '§1.1 (Article 1)'],
 ['Demand registration', '§2.1', '§2.1'],
 ['S-3 registration', '§2.2', '§2.2'],
 ['Piggyback', '§2.3', '§2.3'],
 ['Expenses', '§2.6', '§2.4'],
 ['Indemnification (registration)', '§2.8', '§2.7'],
 ['Registration termination', '§2.12', '§2.11'],
 ['Financial and other information', '§3.1(a)–(e)', '§3.1(a)–(g)'],
 ['Inspection', '§3.2', '§3.2'],
 ['Observer', '§4.8 (Board)', '§3.3 and §5.3'],
 ['ROFR (new securities)', '§4.1–4.6', '§4.1–4.4'],
 ['Co-sale (not in draft)', 'Separate ROFR & Co-Sale Agreement (TS §6.3)', '§4.5–4.11 (added to IRA)'],
 ['Pay-to-play (not in draft)', 'None', '§4.12'],
 ['Protective provisions', '§4.7', '§5.1'],
 ['Board composition', '§4.8', '§5.2'],
 ['Board meetings and expenses', '§4.9', 'None'],
 ['D&O insurance', '§4.10', '§6.1'],
 ['Indemnification and advancement', '§4.11', '§6.6'],
 ['PIIA and employee agreements', '§5.1', '§6.2'],
 ['Option vesting', '§5.2', '§6.3'],
 ['QSBS', '§5.3', 'None'],
 ['Successor indemnification', '§5.4', 'None'],
 ['Option pool', '§5.5', 'None'],
 ['Key-person life insurance; devotion; notice', '§6.1–6.3', 'None'],
 ['Key-person provision', '§6.4', 'Deleted (in brackets)'],
 ['Non-compete / non-solicit / remedies / waiver', '§7.1–7.4', '§7.1–7.2'],
 ['TerraVerde standstill', '§8.1–8.3', '§8.1–8.2'],
 ['Confidentiality', '§9.1–9.4', '§9.1–9.3'],
 ['Termination', '§10.1–10.2', '§10.1–10.2'],
 ['Successors; governing law; notices; amendments; entire agreement', '§11.1–11.11', '§11.1–11.12'],
 ['Schedules', 'A (investors); B (Key Holders; Series A)', 'A (investors); B (Series A)'],
], [2.4, 2.3, 2.3], size=8)

out = '/sessions/' if False else None
doc.save('/workspace/output/ira-markup-analysis-memo.docx')
print('saved')
