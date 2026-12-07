from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for m in ("left_margin", "right_margin"):
    setattr(sec, m, Inches(0.9))
sec.top_margin = Inches(0.8); sec.bottom_margin = Inches(0.8)

st = doc.styles["Normal"]
st.font.name = "Calibri"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(4)
st.paragraph_format.line_spacing = 1.08
for name, size in (("Heading 1", 13), ("Heading 2", 11)):
    h = doc.styles[name]
    h.font.name = "Calibri"; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = NAVY
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    h.paragraph_format.space_before = Pt(10 if name == "Heading 1" else 7)
    h.paragraph_format.space_after = Pt(3)
    h.paragraph_format.keep_with_next = True

def shade(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)

def cell_text(cell, text, bold=False, size=8.5, color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    if align: p.alignment = align
    # support **bold** segments
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part)
        r.font.size = Pt(size); r.bold = bold or (i % 2 == 1)
        if color: r.font.color.rgb = color

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true"); trPr.append(el)

def table(headers, rows, widths, size=8.5, status_col=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]; repeat_header(hdr)
    for i, h in enumerate(headers):
        cell_text(hdr.cells[i], h, bold=True, size=size, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(hdr.cells[i], "1F3A5F")
    for r in rows:
        row = t.add_row()
        for i, v in enumerate(r):
            cell_text(row.cells[i], v, size=size)
        if status_col is not None:
            s = r[status_col].upper()
            color = None
            if s.startswith("GUARDRAIL") or s.startswith("PROHIBITED"): color = "F4CCCC"
            elif s.startswith("DEVIATION"): color = "FCE5CD"
            elif s.startswith("WITHIN"): color = "FFF2CC"
            elif s.startswith("CONFORMS"): color = "D9EAD3"
            elif s.startswith("GAP"): color = "D9E2F3"
            if color: shade(row.cells[status_col], color)
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def para(text, bold=False, italic=False, size=None, after=4, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    if align: p.alignment = align
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(0.25 + 0.25 * level)
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = (i % 2 == 1)
    return p

def numbered(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.1)
    p.paragraph_format.space_after = Pt(2)
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = (i % 2 == 1)
    return p

def add_field(paragraph, instr):
    r = paragraph.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    r.font.size = Pt(8)

# header / footer
hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
hr = hp.add_run("PRIVILEGED & CONFIDENTIAL — ATTORNEY WORK PRODUCT — DRAFT")
hr.font.size = Pt(7.5); hr.bold = True; hr.font.color.rgb = RGBColor(0x80, 0, 0)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = fp.add_run("Whitfield Biotech — Bridge NPA: CFV Markup Analysis  |  Page "); fr.font.size = Pt(8)
add_field(fp, "PAGE")

# ---------- Title block ----------
p = para("MEMORANDUM", bold=True, size=16, after=6)
p.runs[0].font.color.rgb = NAVY
tb = doc.add_table(rows=5, cols=2); tb.autofit = False
meta = [
    ("TO:", "Dr. Priya Nagarajan, Chief Executive Officer, Whitfield Biotech, Inc."),
    ("CC:", "Board of Directors (distribution at CEO's discretion; see Part 6, item 6.5 on director recusal)"),
    ("FROM:", "Linden Park LLP, Bridge Financing Deal Team (draft for partner review, S. Okonkwo)"),
    ("DATE:", "December 2024 (prepared following CFV counsel's transmittal email of December 9, 2024)"),
    ("RE:", "Cascade Frontier Ventures (CFV) markup of the Bridge Note Purchase Agreement: conformity with the Board-approved term sheet (November 18, 2024) and recommended response"),
]
tb.columns[0].width = Inches(0.8); tb.columns[1].width = Inches(5.9)
for i, (k, v) in enumerate(meta):
    cell_text(tb.rows[i].cells[0], k, bold=True, size=10)
    cell_text(tb.rows[i].cells[1], v, size=10)
    tb.rows[i].cells[0].width = Inches(0.8); tb.rows[i].cells[1].width = Inches(5.9)
rule = doc.add_paragraph(); rule.paragraph_format.space_after = Pt(2)
pPr = rule._p.get_or_add_pPr(); bdr = OxmlElement("w:pBdr"); b = OxmlElement("w:bottom")
b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "8"); b.set(qn("w:space"), "1"); b.set(qn("w:color"), "1F3A5F")
bdr.append(b); pPr.append(bdr)

# ---------- Part 1 ----------
doc.add_heading("1. Bottom line", level=1)
para("**The CFV markup does not conform to the Board-approved term sheet.** Nineteen provisions in the markup breach a Board guardrail or a term-sheet prohibition (16 guardrail breaches and 3 prohibited items). Under Section 11 of the term sheet, counsel may not agree to any guardrail breach without prior Board approval, and any deviation must be flagged to you immediately. This memo is that flag.")
bullet("**Valuation cap and dilution (largest economic issue).** CFV proposes a $48M **post-money** cap in place of the approved $55M **pre-money** cap. Both changes are outside the guardrails. Conversion shares rise from about 3.06M to 3.88M (+27%), and dilution to existing holders rises from about 8.1% to 10.0%. At an illustrative $2.00 Series B price, that is roughly $1.6M of value moved to noteholders. The 25% discount is largely illusory: the cap sets the conversion price for any Series B above about $1.65 per share.")
bullet("**Greystone debt.** CFV's $1.0M subordination cap would leave $1.0M of the Company's $2.0M Greystone debt outside the subordination carve-out. Its anti-layering covenant would make the existing Greystone facilities a breach on the closing date. Combined with a $100K cross-default trigger, a Greystone problem could cascade into an Event of Default under the Notes.")
bullet("**Operating control.** The markup adds a 90-day no-shop covering equity and debt financing, consent rights over spending above $150K and hiring above $200K (against a monthly burn of about $620K), CFV-only acceleration and amendment veto, a pay-to-play penalty, and a side-letter clause that lets CFV override the agreement. Together these move operating control to a non-equity creditor.")
bullet("**Process integrity.** Six provisions were inserted as untracked text, so they do not appear in Track Changes. The markup's base text also differs from the Company form circulated on November 22 in several places. Those silent changes include interest that compounds into principal and a fractional-share rule that rounds up. CFV's transmittal email also describes some provisions inaccurately (for example, it describes a 'fiduciary out' that is not in the text).")
bullet("**Our own documents need correction first.** Both our form (§11.3) and CFV's markup (§5.1(d)) state 20,000,000 common shares outstanding. The cap table shows 12.5M issued plus 7.5M reserved. A capitalization representation that is wrong at signing could become an Event of Default under our form (§7.1(d)) if the breach is material and not cured after notice, so it must be fixed before we send anything.")
para("**Recommendation.** (i) Do not negotiate the merits until you have approved the response. (ii) Respond with the counter-package in Part 5 (\"Scenario C\"), which uses only concessions already within Board authority. (iii) Reject outright the prohibited items: no-shop, pay-to-play, consent rights, side-letter override, Lead-only remedies, and automatic MFN. (iv) Seek Board action only if CFV will not move off the guardrail items. The fallback package (Scenario D) is the outer edge of existing authority. (v) Start the Greystone consent and subordination agreement now, because the January 15 closing depends on it.", after=6)

# ---------- Part 2 ----------
doc.add_heading("2. Scope, sources and method", level=1)
bullet("**Benchmark:** Board-approved term sheet (November 18, 2024), including the Board Guardrails in §§3–11. Guardrail ranges are applied as written.")
bullet("**Markup:** cfv-markup-npa.docx. We extracted every w:ins and w:del revision (68 revisions, all attributed to a generic 'Author' dated 2024-01-01, so attribution cannot be confirmed). We also extracted the untracked text, which includes bracketed '[ADDED]' sections and inline 'Comment [DK#]' notes.")
bullet("**Base comparison:** we compared the markup with all revisions rejected against our Company form (company-form-npa.docx). The two documents are not the same base. See Appendix A.")
bullet("**Economics:** the cap table (whitfield-cap-table.xlsx), including its pro forma tab, was recomputed independently. Assumptions are in Appendix B.")
bullet("**Other:** Greystone debt summary (November 30, 2024) and CFV counsel's transmittal email (December 9, 2024).")
bullet("**Not reviewed:** Series A charter and investor rights/voting agreements, the Greystone loan documents, the Series B term sheet (none exists yet), and any executed Board consent. Our conclusions on those points are provisional. See Part 6.")

# ---------- Part 3 ----------
doc.add_heading("3. Guardrail and term-sheet compliance dashboard", level=1)
para("Status key: **GUARDRAIL** = outside a Board range; counsel may not agree without Board approval. **PROHIBITED** = term sheet expressly forbids it. **DEVIATION** = departs from the approved term without a stated range; reject or narrow. **WITHIN AUTHORITY** = inside a permitted range; CEO sign-off required. **CONFORMS** = consistent with the term sheet. Shading follows the same key.", size=8.5)

dash = [
 ["1","Valuation cap (§1.1; §3.4)","$55M pre-money. Floor $52M.","$48M","GUARDRAIL — below $52M floor"],
 ["2","Cap denominator (FDC) (§1.1)","Pre-money; excludes note conversion shares.","Post-money; includes note shares (circular definition).","GUARDRAIL — post-money requires Board approval"],
 ["3","Discount (§1.1; §3.4)","20%. Up to 25% within authority.","25%","WITHIN AUTHORITY — CEO sign-off"],
 ["4","Interest rate (§3.1; Note ¶1)","5% simple. Range 5–8%.","7%","WITHIN AUTHORITY — CEO sign-off"],
 ["5","Interest mechanics (§3.1; Note ¶1)","Simple; not compounded; payable at maturity or conversion.","Accrues and is 'added to the principal ... for all purposes, including conversion'. Untracked base text.","DEVIATION — compounding; reject"],
 ["6","Default interest (§3.2, untracked; Note ¶2 tracked)","None.","12% automatic on any Event of Default.","GUARDRAIL — above 8% ceiling; untracked"],
 ["7","Maturity (§1.1; §3.3)","18 months (July 15, 2026). Floor 15 months.","12 months (January 15, 2026)","GUARDRAIL — below 15-month floor"],
 ["8","Qualified Financing (§1.1; §3.4)","≥ $15M. Floor $12M.","≥ $10M","GUARDRAIL — below $12M floor"],
 ["9","Change of Control payout (§3.5)","Greater of 1.5x + interest or as-converted at cap. Max 1.75x.","2.0x + interest","GUARDRAIL — above 1.75x"],
 ["10","Change of Control definition (§1.1)","Merger (<50% retained) or sale of substantially all assets.","Adds 'intellectual property' and any 'Board Turnover' (incumbents lose majority of board).","DEVIATION — reject both additions"],
 ["11","Subordination cap (§4.1)","Up to $2.0M. Floor $2.0M.","$1.0M","GUARDRAIL — below $2.0M floor"],
 ["12","Anti-layering (§4.2, untracked)","Not in term sheet. Only debt above $2M may be restricted.","66⅔% consent for any senior or pari passu debt; existing Greystone debt not permitted at $1M cap.","DEVIATION — reject or narrow to >$2M"],
 ["13","Events of Default: scope (§6.1(d))","Four triggers only. Rep breaches only, 45-day cure, majority notice.","Covenant breaches included; 15-day cure; Lead Investor notice.","GUARDRAIL — beyond four triggers"],
 ["14","Material Adverse Change EoD (§1.1; §6.1(e))","None. Resist MAC triggers.","MAC is an Event of Default.","GUARDRAIL — prohibited trigger"],
 ["15","Key-person EoD (§6.1(g))","None. Resist key-person triggers.","CEO ceasing to serve for any reason is an Event of Default.","GUARDRAIL — prohibited trigger"],
 ["16","Cross-default (§6.1(f))","Only if narrowly tailored.","Any other debt default above $100K, whether or not accelerated.","GUARDRAIL — not narrowly tailored"],
 ["17","Acceleration (§6.2)","Majority-in-interest. No single investor may accelerate.","CFV alone, in its 'sole discretion'.","GUARDRAIL — single-investor remedy"],
 ["18","Board observer (§7.2)","Non-voting. No committees or executive sessions. Privilege/conflict exclusion.","Committees and executive sessions; no exclusion right; 5-business-day advance notice.","DEVIATION — reject"],
 ["19","Consent rights (§7.3)","None over ordinary-course matters. Negative covenants limited to extraordinary transactions.","Consent over spending > $150K, hires > $200K, charter amendments, related-party transactions; silence = refusal after 10 business days.","GUARDRAIL — prohibited consent rights"],
 ["20","Information rights (§7.1)","Quarterly (45 days) and annual audited (120 days). Ends on conversion.","Adds monthly statements with 13-week cash forecast; inspection on 3 days' notice; survives conversion.","DEVIATION — reject extras"],
 ["21","No-shop / exclusivity (§7.4, untracked)","Prohibited absent Board approval.","90 days; covers equity, debt, merger and asset-sale proposals; Lead consent required.","PROHIBITED — untracked"],
 ["22","Most-favored nation (§7.5)","Elective by each holder. 12 months (up to 18 within authority).","Automatic amendment; open-ended period; Lead Investor decides comparability.","GUARDRAIL — must remain elective"],
 ["23","Pro rata rights (§7.6)","Qualified Financing only. Extension requires Board approval.","Extends to every subsequent equity financing until CFV exits.","GUARDRAIL — extension beyond QF"],
 ["24","Transfers and pledges (§8.1)","Company consent. Affiliate transfers allowed.","Pledge to any lender without Company consent; funds under same manager.","DEVIATION — reject pledge"],
 ["25","Amendment threshold (§8.2; 'Required Holders')","Majority-in-interest. Up to 60% within authority. Never above 66⅔%. No single-investor veto.","66⅔%, plus separate Lead Investor consent over §§6.2, 7.2, 7.3.","GUARDRAIL — threshold above 60%; Lead veto PROHIBITED"],
 ["26","Pay-to-play (§3.7, untracked)","Prohibited.","Holders not buying pro rata convert at the higher of cap and discount.","PROHIBITED — untracked"],
 ["27","Side letters (§9.3)","CEO approval and Linden Park review. No inconsistent terms without Board approval.","Lead side letter overrides the NPA and need not be disclosed to other purchasers.","PROHIBITED — term-sheet §10"],
 ["28","Legal fee reimbursement (§2.4, untracked)","Up to $50K for Ridgeway Sterne.","$50K cap.","CONFORMS — within authority; untracked"],
 ["29","Governing law and forum (§9.1)","Delaware.","Delaware, exclusive jurisdiction.","CONFORMS"],
 ["30","Greystone consent and subordination agreement (not addressed)","Subordination agreement to be negotiated among Company, Greystone and noteholders (§4).","Not addressed. Greystone's $250K debt covenant requires its consent.","GAP — add closing condition"],
]
g = sum(1 for r in dash if r[4].upper().startswith("GUARDRAIL"))
pr = sum(1 for r in dash if r[4].upper().startswith("PROHIBITED"))
dv = sum(1 for r in dash if r[4].upper().startswith("DEVIATION"))
wa = sum(1 for r in dash if r[4].upper().startswith("WITHIN"))
cf = sum(1 for r in dash if r[4].upper().startswith("CONFORMS"))
gp = sum(1 for r in dash if r[4].upper().startswith("GAP"))
print("counts", g, pr, dv, wa, cf, gp)
table(["#","Provision (CFV section)","Board term sheet","CFV markup","Status"], dash,
      [0.3,1.35,1.8,1.95,1.3], size=7.5, status_col=4)
para(f"**Count:** {g} guardrail breaches (rows 1, 2, 6–9, 11, 13–17, 19, 22, 23, 25); {pr} prohibited items (rows 21, 26, 27); {dv} term-sheet deviations (rows 5, 10, 12, 18, 20, 24); {wa} items within authority (rows 3, 4); {cf} conforming items (rows 28, 29); and {gp} gap (row 30).", size=8.5)

# ---------- Part 4 ----------
doc.add_heading("4. Critical issues", level=1)

doc.add_heading("4.1 Valuation cap, cap denominator and discount", level=2)
para("CFV's cap and denominator changes compound each other. Under the markup, the note shares are included in the denominator that sets the cap price, so the price is circular: P = ($48M − converting amount) ÷ 34.8M. Solved, the cap price is $1.2409, against $1.5805 under the Company form. That is an implied pre-money of about **$43.2M**, roughly 21.5% below the approved $55M and 17% below the $52M Board floor. The 25% discount does little work. The discount only binds when the Series B price is below about $1.65 (markup) versus about $1.98 (Company form), so the cap governs in practically any priced round.")
para("CFV's own comment (DK4) cites 'current Y Combinator SAFE methodology'. A SAFE post-money convention is not the same as the term sheet's approved pre-money basis, and the Board expressly reserved any move to post-money for its own approval.")
table(["Scenario","Cap / denominator","Discount / rate / maturity","CoC mult.","Conv. price at $2.00 QF","Conv. shares","Dilution to existing","Min. CoC payout (full term)"],
 [
  ["A. Board-approved Company form","$55M pre-money","20% / 5% / 18 mo","1.5x","$1.5805","3,060,818","8.08%","$7.09M"],
  ["B. Board floor only","$52M pre-money","20% / 5% / 18 mo","1.5x","$1.4943","3,237,404","8.51%","$7.09M"],
  ["C. Recommended counter (all within authority)","$55M pre-money","20% / 7% / 15 mo","1.75x","$1.5805","3,096,409","8.17%","$8.27M"],
  ["D. Outer fallback (all within authority)","$52M pre-money","25% / 7% / 15 mo, QF ≥ $12M","1.75x","$1.4943","3,275,048","8.60%","$8.27M"],
  ["E. CFV markup","$48M post-money (circular)","25% / 7% / 12 mo","2.0x","$1.2409","3,880,097","10.03%","$9.32M"],
 ], [1.2,0.9,1.1,0.55,0.7,0.8,0.7,0.75], size=7.5)
para("Scenario C keeps the approved cap and denominator, so it is the cleanest counter. It concedes interest (7%), maturity (15 months, the guardrail floor), and the CoC multiple (1.75x), each within authority. Scenario D is the most the Company can concede without a Board vote. All figures assume full-term accrual and an illustrative $2.00 Series B price (Appendix B).", size=9)

doc.add_heading("4.2 Subordination, anti-layering and Greystone", level=2)
para("The Company has $2.0M outstanding with Greystone ($1.5M term loan and $0.5M equipment line, fully drawn). Greystone requires that subsequent debt be expressly subordinated to its facilities, and its $250K additional-indebtedness covenant requires Greystone's prior written consent to the bridge. Neither draft addresses that consent, and the term sheet (§4) contemplates a subordination agreement among the Company, Greystone and noteholders that has not been started.")
bullet("**Cap of $1.0M (markup §4.1)** is below the $2.0M floor. It leaves the Greystone facilities only partly senior to the Notes, which is inconsistent with Greystone's subordination requirement.")
bullet("**Anti-layering (markup §4.2, untracked)** prohibits any senior or pari passu debt without 66⅔% consent. Existing Greystone debt is preserved only 'provided that the aggregate principal ... does not exceed the Senior Indebtedness cap', so at a $1.0M cap the existing facilities are not preserved. The covenant would breach on day one.")
bullet("**Cross-default (markup §6.1(f))** at $100K would be triggered by any Greystone default. The most likely near-term Greystone trigger is the bridge itself: if Greystone's consent is not obtained, issuing the Notes breaches its $250K covenant, which would then be an Event of Default under the Notes.")
bullet("**Our own form has a related gap.** Our §5 caps Senior Indebtedness at $2.0M 'at any time', which equals the Greystone balance and leaves no headroom for any future senior debt. Consider whether the cap should carry headroom; any increase is a noteholder-facing change and would need to be raised carefully.")
bullet("**Cash timing.** Cash was about $2.1M on November 30 with burn of about $620K per month. Estimated cash on January 15 is about $1.2M. The $500K Greystone minimum-cash covenant would be reached around mid-February 2025 (about 2.6 months). The bridge timetable is therefore a covenant issue, not just a commercial one. (Estimate assumes straight-line burn and that all cash sits at Greystone; confirm with finance.)")

doc.add_heading("4.3 No-shop (markup §7.4, untracked)", level=2)
para("The 90-day exclusivity restricts any equity financing, debt financing, merger, acquisition, asset sale or similar transaction, without CFV's consent. It would bar Series B discussions with other investors and any Greystone refinancing or amendment, during the period in which the Series B is supposed to be prepared. The only exception is a limited ability to respond to unsolicited inbound inquiries to 'determine the nature' of the inquiry, with notice to CFV. There is no fiduciary out permitting the Board to accept a superior proposal. CFV's email describes a 'customary fiduciary-out' that does not appear in the text. The Board has prohibited this provision outright unless it approves otherwise (term sheet §10). **Reject.**")

doc.add_heading("4.4 Consent rights and observer (markup §§7.2–7.3)", level=2)
para("Consent over any single expenditure above $150K outside the approved budget, and over any hire above $200K, would require CFV's sign-off on a substantial share of routine operations (about 24% of a month's burn in one payment). Silence for 10 business days is deemed refusal, so an absent CFV can block action. The markup also adds charter amendments and related-party transactions. The term sheet permits discussion only of negative covenants tied to extraordinary transactions (mergers, asset sales, debt above $2M). The observer right would extend to committees and executive sessions and would drop the privilege and conflict exclusion. CFV's comment DK15 presents these rights as 'lightweight' monitoring. They are not. **Reject §7.3 in full. Limit §7.2 to the term sheet's observer terms.**")

doc.add_heading("4.5 Events of Default, acceleration and voting control", level=2)
para("The markup adds three triggers the Board specifically said to resist (MAC, key-person and cross-default) and expands the covenant-breach trigger. It also gives CFV alone the right to accelerate 'in its sole discretion' (markup §6.2). **CFV's comment DK13 states its purpose directly: to act 'without the need to coordinate with other holders'.**")
para("The term sheet's own standard has a structural problem that we should fix before we respond. CFV holds 55.6% of the round. A 'majority-in-interest' standard under the term sheet therefore lets CFV act alone for acceleration, waiver and amendment. That conflicts with the Board's instruction that no single investor may have a unilateral acceleration right 'regardless of the size of such investor's commitment'.")
table(["Consenting holders","Share of principal","Meets >50%?","Meets 60%?","Meets 66⅔%?"],
 [
  ["CFV alone","55.6%","Yes (alone)","No","No"],
  ["CFV + Thorngate","82.2%","Yes","Yes","Yes"],
  ["CFV + Dr. Hale","66.7%","Yes","Yes","Yes (exactly 66⅔%)"],
  ["CFV + Ms. Tsai","62.2%","Yes","Yes","No"],
  ["Thorngate + Dr. Hale + Ms. Tsai (no CFV)","44.4%","No","No","No"],
 ], [2.2,1.1,1.1,1.0,1.3], size=8)
para("**Recommended fix (within authority):** a 60% threshold for amendments (the guardrail maximum without Board approval), and for acceleration, a 'majority-in-interest' that must include at least two Purchasers who are not Affiliates of one another. CFV then cannot act alone under either standard, and the term sheet's words are kept.", size=9.5)
para("**Key-person clause (markup §6.1(g)).** This makes your continued service an Event of Default and gives CFV a default right if the Board changes CEO for any reason. Because the clause affects your own position, we recommend that the disinterested directors decide this point, not management.", size=9.5)

doc.add_heading("4.6 Pay-to-play and the angel investors (markup §3.7, untracked)", level=2)
para("The term sheet prohibits pay-to-play. The markup's version converts a non-participating holder at the higher of the discount and cap prices, which removes the benefit of conversion entirely. The clause's 'Pro Rata Share' is a percentage of principal, but the obligation is stated as an amount of shares. That is ambiguous, and the markup does not say what dollar amount applies. On a $10M Qualified Financing, Dr. Hale and Ms. Tsai together would have a principal-based share of about $1.78M, roughly 2.2 times their $800K bridge commitment. The angels have no markup rights (term sheet §2), so they would be signing a clause that penalizes them for not reinvesting. **Reject. Brief Dr. Hale and Ms. Tsai on any change that affects them before they sign.**")

doc.add_heading("4.7 Change of Control expansion (markup §§1.1, 3.5)", level=2)
para("The 2.0x multiple exceeds the 1.75x guardrail. Its minimum payout rises to about $9.3M from $7.1M under the approved terms. Two definitional additions are not in the term sheet at all:")
bullet("**Board Turnover:** a change of incumbents such that they no longer form a majority of the board. On a three-person board, two new directors (for example, two Series B designees with one incumbent departing) would trigger a multi-million-dollar payout. That is a poison pill on Series B governance.")
bullet("**Intellectual property:** a sale, transfer or **exclusive license** of 'all or substantially all of the assets or intellectual property'. An exclusive license of a single program could be argued to qualify. That creates risk for any partnering or licensing deal (for example, WB-401 or WB-402), and the trigger should be deleted or limited to all or substantially all IP.")
para("**Reject both additions and cap the multiple at 1.75x.**")

doc.add_heading("4.8 Other provisions (MFN, pro rata, transfers, amendments, side letter)", level=2)
bullet("**MFN (§7.5):** the term sheet requires an elective right exercisable by each holder for 12 months (up to 18). The markup makes amendment automatic, removes the time limit (it runs 'prior to conversion or repayment'), and lets CFV decide comparability. **Reject automatic operation; restore the 12-month elective right.** The markup also drops the company form's exclusions for subsequent closings and senior refinancings.")
bullet("**Pro rata (§7.6):** extends the right to every subsequent financing. The term sheet limits it to the Qualified Financing, and extension requires Board approval. The markup also measures pro rata on an as-converted basis rather than the term sheet's fully diluted basis.")
bullet("**Transfers (§8.1):** lets any holder pledge Notes to any lender without consent. The term sheet prohibits pledges without consent. Accept the 'same manager' fund transfers, which fit the Affiliate concept.")
bullet("**Amendments (§8.2):** 66⅔% exceeds the 60% authority, and the separate CFV consent over §§6.2, 7.2 and 7.3 is an individual veto the term sheet prohibits. **Reject the veto; limit the threshold to 60%.**")
bullet("**Side letter (§9.3):** lets CFV document any term in a side letter that overrides the NPA, and says the side letter need not be disclosed to other purchasers. The term sheet permits side letters only with CEO approval, Linden Park review, and no inconsistency with the NPA absent Board approval. CFV's email describes the side letter as covering 'administrative' matters for its fund administrator (Pinnacle). The clause as drafted is not limited to that. **Reject the override clause. Any side letter should be limited to administrative terms, disclosed to the Company's counsel, and not affect economics or governance.**")

doc.add_heading("4.9 Maturity and Qualified Financing threshold", level=2)
para("A 12-month maturity (January 15, 2026) is below the 15-month guardrail. It also shortens the period in which a Series B can close before the Notes convert into Series A at the cap price on maturity. The $10M threshold is below the $12M floor. Together they let a smaller, possibly insider-led round force conversion of all Notes at the cap price, which the Board specifically addressed in its rationale (term sheet §3.6). CFV's email presents $10M as the level at which 'notes convert in a meaningful follow-on round', but it does not mention the Board floor.")

# ---------- Part 5 ----------
doc.add_heading("5. Recommended response", level=1)
para("The table below sets out a proposed response to CFV's counsel. It is designed to be sent only after you approve it. **Do not disclose the term sheet or cite Board guardrails to CFV or its counsel** (term sheet, cover page and §11). Frame each concession in market terms.", size=9.5)
counter = [
 ["Valuation cap / denominator","$48M post-money, FDC includes note shares","$55M pre-money; FDC excludes note shares (as in our form)","$52M pre-money (Scenario D only, as part of a package)"],
 ["Discount","25%","20%","25% (accept only with the $55M cap)"],
 ["Interest","7%, accruing and added to principal (compounding)","7% simple, not compounded, payable at maturity","7% accepted; compounding rejected"],
 ["Default interest (new)","12% automatic","Delete","Cap at 8% (within authority) if CFV insists"],
 ["Maturity","12 months","18 months (July 15, 2026)","15 months (April 15, 2026)"],
 ["Qualified Financing","≥ $10M","≥ $15M","≥ $12M"],
 ["Change of Control","2.0x; adds Board Turnover and IP triggers","1.5x; no Board Turnover; no IP trigger","1.75x; IP trigger limited to all or substantially all IP"],
 ["Subordination / anti-layering","$1.0M cap; 66⅔% consent to any senior or pari debt","$2.0M cap (Greystone carve-out); no anti-layering","Restrictions only above $2M of new debt, consistent with the term sheet"],
 ["Events of Default","MAC, key-person, $100K cross-default, covenant breaches, 15-day cure","Four triggers only; reps only; 45-day cure; majority-in-interest notice","Cross-acceleration only on indebtedness above $2M (not defaults)"],
 ["Acceleration / amendments","CFV alone (acceleration); 66⅔% plus Lead veto","Majority-in-interest; no single-investor remedy","60% amendments; acceleration by majority including two unaffiliated holders"],
 ["Consent rights","$150K spend, $200K hires, charter, related-party; deemed refusal","Delete","Negative covenants on mergers, asset sales and debt above $2M only"],
 ["Observer","Committees, executive sessions, no exclusion","Non-voting; no committees or executive sessions; privilege/conflict exclusion","Same as term sheet (no change)"],
 ["Information rights","Monthly + 13-week forecast; inspection; survives conversion","Quarterly and annual; ends on conversion","Quarterly and annual; monthly one-page cash summary only if you approve (see note)"],
 ["No-shop","90 days; equity, debt and M&A","Delete","Delete (no fallback)"],
 ["MFN","Automatic; open-ended; Lead decides","Elective; 12 months","Elective; up to 18 months"],
 ["Pro rata","Every subsequent financing","Qualified Financing only","Qualified Financing only"],
 ["Transfers / pledge","Pledge to any lender without consent","Affiliates and same-manager funds only; pledges need consent","Same-manager funds accepted; pledge clause deleted"],
 ["Pay-to-play","Conversion at higher price","Delete","Delete (no fallback)"],
 ["Side letters","Override NPA; undisclosed","Administrative side letter only; disclosed to counsel; no economics","Same"],
 ["Legal fees","$50K for Ridgeway Sterne","Accept, documented invoice, paid at closing","Accept"],
 ["Greystone","Not addressed","Closing condition: Greystone consent and subordination agreement","Same"],
]
table(["Term","CFV markup","Our counter (Scenario C)","Fallback (within authority)"], counter, [1.2,1.75,1.95,1.8], size=7.5)
para("**Information rights note.** The term sheet provides only quarterly and annual reporting. A monthly one-page cash summary would be a small deviation and is within your discretion as CEO, but we recommend against offering it unless CFV presses for it. Do not offer the 13-week forecast or inspection rights.", size=8.5)
para("**Items we can accept as drafted:** Delaware law and forum (§9.1); the $50K legal fee cap (§2.4), with a documented invoice; the elective MFN and QF-only pro rata, once the time and threshold points are fixed; affiliate transfers; the non-voting observer, once committee and executive-session rights are removed; and a 7% rate.", size=8.5)

# ---------- Part 6 ----------
doc.add_heading("6. Document integrity and Company-side issues", level=1)
para("These items should be corrected or verified before any draft goes out. Several affect representations the Company will be giving.", size=9.5)
numbered("**6.1 Capitalization representation is wrong in both drafts.** Our form (§11.3) and CFV's markup (§5.1(d)) say 20,000,000 common shares are issued and outstanding. The cap table shows 12,500,000 issued (10,000,000 founder plus 2,500,000 employee) and 7,500,000 reserved under the 2021 Plan, with 14,800,000 Series A outstanding. The fully diluted total of 34,800,000 is correct and the cap price is unaffected. The term sheet (§1) carries the same error; it should not be repeated to investors. Markup §5.1(d) also describes 10,000,000 shares 'issued to employees', which matches neither document.")
numbered("**6.2 Series A numbers do not reconcile.** The cap table shows Series A at $0.6216 per share ($9.2M for 14.8M shares). Series A ownership is shown as 42.5% of fully diluted shares. But $38M pre-money plus $9.2M raised implies a post-money of $47.2M, which would give the Series A roughly 19.5%. Also, 34.8M shares at $0.6216 is about $21.6M, not $47.2M. The 44.7% premium rationale in the term sheet relies on the $38M figure. Reconcile before citing it to investors. The cap table also shows 15,000,000 Series A authorized, while the NPA rep refers to 20,000,000 Preferred authorized with 14.8M designated. Confirm against the charter.")
numbered("**6.3 Greystone balances are internally inconsistent.** The term loan's interest-only period ended September 2024, yet the full $1.5M is shown as outstanding on November 30, after amortization should have begun. The equipment line's 36-month amortization would also have reduced the $500K balance. Obtain a payoff or balance letter from Greystone before finalizing §5 of the NPA.")
numbered("**6.4 Our form contains provisions the term sheet does not approve.** (a) §13.1(c) makes 'no material adverse change since the date of this Agreement' a condition to closing, which gives purchasers a walk right on a company with about 3 months of runway. Recommend deletion. (b) §13.1(e) requires a Linden Park legal opinion. That is unusual for a note bridge and should be reconsidered. (c) The Change of Control definition in our form adds a 50% beneficial-ownership trigger (clause (c)) that the term sheet does not include.")
numbered("**6.5 Director recusal and approval process.** Elena Voss is a director, a Thorngate Capital Partners representative, the holder of 70% of the Series A, and a $1.2M noteholder. Thorngate's interests diverge from the Company's on several points (for example, Thorngate benefits from a lower cap as a noteholder while bearing dilution as a Series A holder). Any Board action on the guardrail items should be approved by the disinterested directors, with Ms. Voss's interest disclosed and her recusal considered. Obtain advice on the DGCL §144 process. The copy of the November 18 unanimous written consent in our file has blank signature lines. Confirm that a fully executed consent exists before relying on it.")
numbered("**6.6 Thorngate's position needs confirming.** The term sheet records that Thorngate reviewed the form and will sign 'without substantive markup'. Ask Ms. Voss to confirm that Thorngate has not joined any part of CFV's markup, since several changes (cap, discount, pro rata, subordination) affect Thorngate.")
numbered("**6.7 Schedule of Purchasers addresses differ.** CFV's markup lists Thorngate in Houston, Ms. Tsai in Chicago and Dr. Hale in an apartment on Brattle Street. Our form lists Thorngate in Boston, Ms. Tsai in New York and Dr. Hale at 88 Brattle Street. These affect notices, KYC and possibly the accredited-investor record. Confirm each investor's address in writing.")
numbered("**6.8 Our spreadsheet has errors.** The pro forma tab shows Thorngate with 14,800,000 pre-bridge shares (it holds 10,360,000). The CFV-scenario totals differ by about 700 shares between the per-holder rows (3,880,249) and the algebraic result (3,880,949). The independent figure is 3,880,097. Correct before any figure is shown to CFV. The Thorngate combined percentage (29.52%) is shown only for the Company-form scenario; the equivalent under the markup is about 29.5%, which should be shown if the comparison is used.")
numbered("**6.9 Vesting statement.** The cap table describes Dr. Nagarajan's shares as 'fully vested (4-year vesting completed April 2025)'. That is internally inconsistent and should be corrected.")

# ---------- Part 7 ----------
doc.add_heading("7. Decisions needed and timeline", level=1)
table(["#","Decision or action","Owner","When"],
 [
  ["1","Approve the Part 5 response (Scenario C), and authorize Scenario D as the outer limit without further approval.","CEO","Before any response to CFV"],
  ["2","Confirm no Board action is needed for Scenario C. If CFV holds on any guardrail item, convene the disinterested directors (Dr. Kapoor and, for items other than the key-person clause, you) to consider approval. Ms. Voss's interest should be considered.","CEO / Board","Week of December 16"],
  ["3","Reject outright: no-shop, pay-to-play, consent rights, side-letter override, Lead-only acceleration and amendment veto, automatic MFN, key-person and MAC triggers.","CEO sign-off","Now"],
  ["4","Open Greystone discussions: consent under the $250K covenant, subordination agreement at $2.0M, and a payoff or balance letter.","CEO / Linden Park","Immediately"],
  ["5","Correct the capitalization representation in our form and reconcile the Series A figures (Part 6, items 6.1–6.2).","Finance / Linden Park","Before the call with CFV"],
  ["6","Ask CFV for a true redline against the November 22 Company form, and identify every untracked change (Appendix A).","Linden Park","Before the call with CFV"],
  ["7","Brief Dr. Hale and Ms. Tsai on the pay-to-play and pro rata changes, and confirm Thorngate's position.","CEO / Linden Park","Before NPA is finalized"],
  ["8","Target: NPA agreed by December 31; Greystone consent in hand by about January 10; closing January 15. Contingency: if closing slips past early February, Greystone's minimum-cash covenant becomes a live risk.","All","Dates as stated"],
 ], [0.3,4.0,1.2,1.2], size=8)

# ---------- Appendix A ----------
doc.add_heading("Appendix A. Untracked and silent changes", level=1)
para("CFV's markup does not show all of its changes in Track Changes, and its base text differs from the Company form circulated on November 22. The table lists the differences we found when comparing the markup, with all tracked changes rejected, against our form (company-form-npa.docx).", size=9)
appA = [
 ["§2.4 Legal fee reimbursement","Inserted as plain text marked '[ADDED]'.","Not in our form. Within $50K authority."],
 ["§3.2 Default interest 12%","Inserted as plain text marked '[ADDED]'.","Not in our form or term sheet. Above 8% ceiling."],
 ["§3.7 Pay-to-play","Inserted as plain text marked '[ADDED]'.","Prohibited by term sheet §10."],
 ["§4.2 Anti-layering","Inserted as plain text marked '[ADDED]'.","Not in our form or term sheet."],
 ["§7.3 Consent rights (heading)","Heading untracked; body is tracked.","Body is tracked and visible; heading is not."],
 ["§7.4 No-shop / exclusivity","Inserted as plain text marked '[ADDED]'.","Prohibited absent Board approval."],
 ["§3.1 and Note ¶1 interest","Base text reads 'Interest shall accrue and be added to the principal amount ... for all purposes, including conversion'. Our form: 'Interest shall not be compounded'; payable at maturity.","Silent compounding. Only the rate was tracked."],
 ["Note ¶4 fractional shares","Base text: 'round up to the nearest whole share'. Our form §4.4(c): 'rounded down'.","Silent; favors holders."],
 ["§5.1(j) No-MAC representation","Base text looks back to December 31, 2023. Our form §11.9 looks back to September 30, 2024.","Silent; broader look-back that the Company must give at closing."],
 ["§6.1(d) breach of representations","Base text covers 'representation, warranty, or covenant'. Our form covers Section 11 representations only, with a materiality test.","Silent expansion to covenants."],
 ["§7.2 Observer","Base text omits our form §6.2 privilege and conflict exclusion.","Silent removal of Company protection."],
 ["§7.1 Information rights","Base text extends rights to holders of conversion shares 'following conversion'. Our form runs only while any Note is outstanding.","Silent; term sheet §6.2 says rights end on conversion."],
 ["§7.5 MFN","Base text omits our form §8.1 exclusions for subsequent closings and senior refinancings.","Silent."],
 ["Structure","Base text omits our form §2.3 (subsequent closings), §6.1(c) (prompt notice), §6.3 (reservation of shares), and §13 (closing conditions).","Restructured draft; not a redline of our form."],
 ["Schedule of Purchasers","Addresses differ for Thorngate, Ms. Tsai and Dr. Hale.","Confirm (Part 6, item 6.7)."],
 ["Metadata and form","All 68 revisions are attributed to 'Author', dated 2024-01-01. The 'comments' are inline body text (DK1–DK18), not Word comments, and would survive an accept-all.","Ask CFV to re-issue as a clean redline against our form, with Word comments removed or confirmed."],
]
table(["Provision","What we found","Significance"], appA, [1.6,3.2,1.9], size=7.5)

# ---------- Appendix B ----------
doc.add_heading("Appendix B. Calculation notes and assumptions", level=1)
bullet("**Fully diluted capitalization:** 34,800,000 shares (20,000,000 common including 7,500,000 reserved, plus 14,800,000 Series A), per the term sheet and cap table. Assumes no option grants or pool increases before closing.")
bullet("**Converting amount:** principal plus simple interest for the full term (18 months for Scenario A/B; 15 months for C/D; 12 months for E). Early conversion on a Series B would accrue less interest. Interest is computed on a 365-day basis but shown on a months basis for simplicity.")
bullet("**Cap price, markup:** solved as P = (48,000,000 − converting amount) ÷ 34,800,000, because the note shares are included in the denominator. That gives P = $1.2409 and about 3,880,097 conversion shares, consistent with the spreadsheet's algebra.")
bullet("**Illustrative Series B price:** $2.00 per share, taken from the cap table's pro forma tab. Conversion price is the lower of the cap price and the discount price (1 − discount) × $2.00. The discount binds at prices below $1.98 (Company form) or $1.65 (markup).")
bullet("**Dilution:** conversion shares ÷ (34,800,000 + conversion shares). Value transfer = additional shares × $2.00.")
bullet("**Change of Control minimum payout:** principal × multiple + accrued interest for the full term, assuming the Change of Control closes at maturity.")
bullet("**Cash runway:** $2.1M on November 30, 2024, burn of $620K per month, and a $500K minimum-cash covenant. Assumes straight-line burn and that all cash is held at Greystone. Confirm with finance.")
bullet("**Voting arithmetic:** percentages are of the $4.5M aggregate principal: CFV $2.5M (55.6%), Thorngate $1.2M (26.7%), Dr. Hale $0.5M (11.1%), Ms. Tsai $0.3M (6.7%).")
bullet("**Not tax or accounting advice.** Conversion and CoC payout values are contractual illustrations, not valuations.")

# ---------- Appendix C ----------
doc.add_heading("Appendix C. Documents reviewed", level=1)
table(["Document","Date / version","Use in this memo"],
 [
  ["Board-approved term sheet (board-approved-term-sheet.docx)","Board consent dated November 18, 2024 (signature lines blank in our copy)","Benchmark; guardrails §§3–11"],
  ["CFV markup of Note Purchase Agreement (cfv-markup-npa.docx)","Undated; tracked changes attributed to 'Author' dated 2024-01-01","Subject of review"],
  ["Company-side form NPA (company-form-npa.docx)","Dated as of January 15, 2025 (circulated November 22, 2024 per term sheet)","Base comparison; our own drafting issues"],
  ["Ridgeway Sterne transmittal email (kellner-transmittal-email.eml)","December 9, 2024","CFV's stated positions; comparison with the text"],
  ["Greystone debt summary (greystone-debt-summary.docx)","As of November 30, 2024 (Linden Park internal)","Subordination, covenants, cash runway"],
  ["Cap table (whitfield-cap-table.xlsx)","Summary, holder detail and pro forma tabs","Capitalization, dilution and scenario analysis"],
 ], [2.5,2.5,1.7], size=8)

doc.save("/tmp/bridge-markup-analysis-memo.docx")
print("saved")
