from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUT = os.path.join(os.environ.get("WORKSPACE_DIR", "."), "output", "series-b-issue-memo.docx")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

doc = Document()
NAVY = RGBColor(0x1F, 0x3A, 0x5F)

st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.08

for name, size in [("Heading 1", 13), ("Heading 2", 11), ("Heading 3", 10)]:
    h = doc.styles[name]
    h.font.name = "Calibri"
    h.font.size = Pt(size)
    h.font.bold = True
    h.font.color.rgb = NAVY
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    h.paragraph_format.space_before = Pt(10 if name == "Heading 1" else 7)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(1)
sec.top_margin = sec.bottom_margin = Inches(0.9)

def add_page_number_footer(section):
    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("Privileged & Confidential | Attorney-Client Communication | Attorney Work Product    Page ")
    r.font.size = Pt(8)
    for code in ["PAGE"]:
        run = fp.add_run()
        run.font.size = Pt(8)
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = code
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
        run._r.append(f1); run._r.append(it); run._r.append(f2)

add_page_number_footer(sec)

def shade(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true")
    trPr.append(el)

def para(text, bold_lead=None, size=None, italic=False, align=None, space_after=None):
    p = doc.add_paragraph()
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
        if size: r.font.size = Pt(size)
    r = p.add_run(text); r.italic = italic
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    return p

def bullets(items, size=None):
    for it in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        if isinstance(it, tuple):
            r = p.add_run(it[0]); r.bold = True
            if size: r.font.size = Pt(size)
            r2 = p.add_run(it[1])
            if size: r2.font.size = Pt(size)
        else:
            r = p.add_run(it)
            if size: r.font.size = Pt(size)

def table(headers, rows, widths, size=8.5, header_fill="1F3A5F"):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    hdr = t.rows[0]
    repeat_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        c.width = Inches(widths[i])
        c.text = ""
        p = c.paragraphs[0]
        r = p.add_run(h); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        p.paragraph_format.space_after = Pt(0)
        shade(c, header_fill)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            c = cells[i]
            c.width = Inches(widths[i])
            c.text = ""
            fill = None
            txt = str(val)
            if txt.startswith("!!"):
                fill = "F4CCCC"; txt = txt[2:]
            elif txt.startswith("!H"):
                fill = "FCE5CD"; txt = txt[2:]
            elif txt.startswith("!M"):
                fill = "FFF2CC"; txt = txt[2:]
            parts = txt.split("\n")
            for pi, part in enumerate(parts):
                p = c.paragraphs[0] if pi == 0 else c.add_paragraph()
                p.paragraph_format.space_after = Pt(1)
                r = p.add_run(part); r.font.size = Pt(size)
            if fill: shade(c, fill)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def set_landscape():
    s = doc.add_section()
    s.orientation = WD_ORIENT.LANDSCAPE
    s.page_width, s.page_height = Inches(11), Inches(8.5)
    s.left_margin = s.right_margin = Inches(0.6)
    s.top_margin = s.bottom_margin = Inches(0.7)
    return s

def set_portrait():
    s = doc.add_section()
    s.orientation = WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(1)
    s.top_margin = s.bottom_margin = Inches(0.9)
    return s

# ---------------- HEADER BLOCK ----------------
p = para("PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION — ATTORNEY WORK PRODUCT", size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
p.runs[0].bold = True
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("MEMORANDUM"); r.bold = True; r.font.size = Pt(16); r.font.color.rgb = NAVY
t.paragraph_format.space_after = Pt(6)

hb = doc.add_table(rows=5, cols=2)
hb.autofit = False
hb.columns[0].width = Inches(1.5); hb.columns[1].width = Inches(5.0)
vals = [
    ("TO:", "Jonathan Whitmore, Lead Partner"),
    ("FROM:", "[Associate — name to be inserted]"),
    ("DATE:", "October [●], 2024"),
    ("CLIENT / MATTER:", "Helios Therapeutics, Inc. — Series B Preferred Stock Financing"),
    ("RE:", "Draft Series B documents reviewed against the executed term sheet dated October 10, 2024 — prioritized issues adverse to the Company"),
]
for i, (a, b) in enumerate(vals):
    hb.rows[i].cells[0].width = Inches(1.5); hb.rows[i].cells[1].width = Inches(5.0)
    hb.rows[i].cells[0].text = ""; hb.rows[i].cells[1].text = ""
    ra = hb.rows[i].cells[0].paragraphs[0].add_run(a); ra.bold = True; ra.font.size = Pt(10)
    rb = hb.rows[i].cells[1].paragraphs[0].add_run(b); rb.font.size = Pt(10)
    if a == "RE:": rb.bold = True
    for c in hb.rows[i].cells: c.paragraphs[0].paragraph_format.space_after = Pt(2)
line = doc.add_paragraph(); line.paragraph_format.space_after = Pt(4)
pPr = line._p.get_or_add_pPr(); bdr = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
bt.set(qn("w:val"), "single"); bt.set(qn("w:sz"), "8"); bt.set(qn("w:space"), "1"); bt.set(qn("w:color"), "1F3A5F")
bdr.append(bt); pPr.append(bdr)

# ---------------- 1. BOTTOM LINE ----------------
doc.add_heading("1. Bottom Line", level=1)
para("The Graystone Mitchell drafts (Series B SPA, Amended and Restated Certificate, and Amended and Restated Investors’ Rights Agreement) and our draft Disclosure Schedules do not implement the executed term sheet. We count more than twenty departures, and most of them favor Pinnacle and work against the Company. Graystone’s October 25 cover email says the drafts “reflect the economic and governance terms … memorialized in the executed term sheet.” That statement is not accurate, and it is our main negotiating lever. The term sheet’s own Appendix A says the body controls over the summary.")
bullets([
    ("Economics. ", "The drafts use a 1.5x non-participating preference (term sheet: 1x) and cumulative, compounding 8% dividends that accrue whether or not declared and are payable in cash on conversion (term sheet: non-cumulative, payable only if declared). Anti-dilution is a full ratchet (term sheet: broad-based weighted average). At a $39.0M exit, the Series B preference absorbs all proceeds and Common and Series A receive nothing."),
    ("Control. ", "The Charter gives each Series B director an individual veto over any IP license, sale, or encumbrance; the term sheet has no such right. The protective-provision list reaches hiring, compensation, capex, budgets, and affiliate transactions. A drag-along can be triggered by a majority of Series B without Board approval. Pinnacle holds 69.2% of the Series B and therefore controls the Series B vote on each of these."),
    ("Founders. ", "The drafts impose a 36-month, worldwide non-compete and post-employment invention assignment on two founders who work in South San Francisco. Those covenants are very likely void under California law (Bus. & Prof. Code § 16600 et seq.). Making them a closing condition creates exposure for the Company rather than protection."),
    ("Liability. ", "The Company and the Founders would be jointly and severally liable, without cap, for six years, under pro-sandbagging language and unqualified “no knowledge” and “full disclosure” representations. Given matters the Company has already disclosed, those representations would be inaccurate at signing."),
    ("Three items need action before our comments go out. ", "(a) The Vertex paragraph IV letter and the PTAB proceeding: the 45-day suit window appears to have run on or about September 28, 2024, and the proceeding is described in a way that does not fit current patent procedure. (b) The $3.0M minimum-cash closing condition, which current burn projects to be breached around November 18, 2024. (c) The Disclosure Schedules are numbered against the wrong SPA sections, so they would not qualify the representations they are meant to qualify."),
    ("Pricing is internally inconsistent. ", "The $3.27 price is computed on 22.0M pre-money shares, which excludes the 2.0M-share pool increase. The term sheet says the increase is included in the pre-money. Pinnacle can therefore argue for $3.00, which would give Series B 715,597 additional shares. Our cap-table workbook also contains errors, including a sign error on value transfer, that must be corrected before anyone relies on it."),
    ("Recommendation. ", "Send a term-sheet conformance markup and issues letter by November 4, leading with the term-sheet departures. Ask for a realistic outside date and a cash bridge plan. Tell the Founders now that they need their own counsel."),
])

# ---------------- 2. SCOPE ----------------
doc.add_heading("2. Scope, Sources, and Assumptions", level=1)
bullets([
    ("Client. ", "We represent the Company only. The Founders are individual parties to the SPA, carry personal indemnity and covenant exposure, and have interests that diverge from the Company’s on re-vesting, covenants, and indemnity. See Section 9."),
    ("Reviewed. ", "Executed term sheet dated October 10, 2024 (the copy in our file has blank signature lines; confirm a fully executed counterpart is on file); Graystone cover email of October 25, 2024; draft SPA with Exhibits A–D; draft A&R Certificate; draft A&R IRA (October 25 draft); our draft Disclosure Schedules; and the cap-table workbook (four tabs)."),
    ("Not in the package. ", "The 2021 Series A documents (SPA, charter, IRA, ROFR/co-sale, voting agreement) and the prior charter; the Voting Agreement and ROFR & Co-Sale Agreement that the SPA cross-references but does not attach; stock restriction agreements; the Founders’ and key employees’ employment agreements; Founder PIIAs; the Pacific Ridge facility; the October 3, 2024 projections; the BioVector engagement; the Vertex letter and patent docket; and the 2022–2023 audited statements and 2024 interim statements."),
    ("Binding effect. ", "The term sheet is non-binding except Sections 17 (exclusivity), 18 (expenses), and 22 (confidentiality) (TS § 23). That limits what we can enforce, but not our leverage: Graystone has presented the drafts as term-sheet-conforming."),
    ("Legal authorities. ", "The California, Delaware, patent, and FDA points below are preliminary issue-spotting, not opinions. Citations should be cite-checked, and the California employment and patent points confirmed by specialist counsel, before we put them in writing to Graystone."),
    ("Numbers. ", "All calculations are ours, from term-sheet and draft figures. The waterfall in Section 6 uses outstanding shares only (14.8M Common, 4.2M Series A, 7.95M Series B), excludes options and unissued pool, and assumes no transaction costs."),
])

# ---------------- 3. PRIORITY MATRIX (landscape) ----------------
set_landscape()
doc.add_heading("3. Prioritized Issue Matrix", level=1)
para("Priority key: CRITICAL (red) = resolve before signing; must be fixed or the Company should not proceed on the current terms. HIGH (orange) = must be negotiated. MODERATE (yellow) = clean-up before circulation. “TS” = executed term sheet, October 10, 2024. Section references are to the document named in the column.", size=8.5, italic=True)

M = [
 ["1", "!!CRITICAL", "Vertex paragraph IV letter; PTAB proceeding (Interference No. 106,987)", "Not addressed", "Sched. 3.4, 3.5, 3.9; SPA §§ 3.8, 3.9, 3.18", "Verify within 48 hours: whether the 45-day suit window (about Sept. 28, 2024) was met; what the PTAB proceeding is; and whether the PIV letter has legal effect on a pending application. Correct the schedules."],
 ["2", "!!CRITICAL", "Liquidation preference", "§ 5 and App. A: 1x OIP, non-participating", "SPA § 10.1; Charter § 4.4.3(b): 1.5x ($4.905/sh; $39.0M aggregate)", "Restore 1x. Treat as a non-negotiable."],
 ["3", "!!CRITICAL", "Dividends and conversion payments", "§ 4: 8% non-cumulative; no accrual; payable only if declared", "SPA § 10.2; Charter §§ 4.4.2(a)–(d): 8% cumulative, compounding, accrues whether declared; § 4.4.5(d): accrued dividends paid in cash on conversion", "Non-cumulative, declared-only. Delete compounding and cash-on-conversion; keep TS parity language for Common dividends."],
 ["4", "!!CRITICAL", "Anti-dilution", "§ 7: broad-based weighted average; four carve-outs incl. equipment leasing and splits", "SPA § 10.4; Charter § 4.4.5(c): full ratchet; carve-outs narrowed; Series B director approval required for plan and strategic carve-outs", "Broad-based weighted average with the TS carve-outs. Delete the director-approval conditions."],
 ["5", "!!CRITICAL", "Price per share and option pool", "§§ 3, 10: $3.27 on 22.0M FD; pool increase “included in pre-money … for all purposes”", "SPA §§ 2.1, 2.4, 3.3: $3.27 on 22.0M; § 2.4 says pool dilution must not reduce Series B %", "Hold $3.27 on 22.0M. The pool increase dilutes all holders including Series B. Strike the last sentence of § 2.4. Get Pinnacle’s written confirmation. Correct the cap table."],
 ["6", "!!CRITICAL", "Series B IP veto", "None. § 9 addresses board seats only", "Charter § 5.3; SPA § 6.1(b): each Series B director may block any IP license (exclusive or not), sale, or encumbrance, regardless of value", "Delete. Fallback: Series B majority protective vote over an exclusive license or sale of all or substantially all material IP only."],
 ["7", "!!CRITICAL", "Founder non-compete, non-solicit, invention assignment", "§ 14: “customary” covenants in a form reasonably acceptable to Lead", "SPA §§ 6.4(a)–(c): 36-month worldwide non-compete; 36-month non-solicit; invention assignment for 24 months regardless of relation to business; closing condition § 7.2(j)", "Delete the post-employment non-compete and non-solicit. Limit invention assignment to Cal. Lab. Code § 2870 scope. Delete § 7.2(j)."],
 ["8", "!!CRITICAL", "Indemnity and representation package", "Silent on indemnity", "SPA §§ 3.6, 3.18, 3.19, 8.1–8.4: uncapped; joint and several with Founders; 6-year survival; pro-sandbagging; knowledge-free catch-all and full-disclosure reps", "Exclusive remedy; cap at purchase price; 12–18 month survival; basket; no Founder indemnity except fraud; delete §§ 3.18 and 3.19; delete § 8.3."],
 ["9", "!!CRITICAL", "Disclosure Schedule numbering and content", "n/a", "Schedules do not track SPA Art. 3 or Exh. D; internal “work product” notes embedded; cross-references wrong (§ 3.7(c), § 3.9)", "Renumber to SPA sections; add express qualifications to §§ 3.6, 3.9, 3.18, 3.19; strip internal notes before any delivery."],
 ["10", "!!CRITICAL", "Minimum cash condition; runway", "§ 16(d): $3.0M minimum cash at Closing", "SPA § 7.2(f): cash ≥ $3.0M “as of the Closing Date”; § 6.9 no-shop limits bridge options", "Define measurement (before Closing proceeds; before closing costs). Seek lower threshold or bridge. Obtain Pinnacle consent to any bridge."],
 ["11", "!!CRITICAL", "MAC definition; bring-down; sole-discretion diligence out", "§ 16(a): diligence “reasonable discretion”", "SPA Art. 1 MAE includes “prospects”; § 7.2(a) “sole and absolute discretion”; § 7.2(b) reps true “in all respects”; § 7.2(c) no MAC", "Delete “prospects”; carve out disclosed matters; materiality bring-down; schedule-update right; reasonable discretion."],
 ["12", "!!CRITICAL", "Drag-along", "§ 13: majority Series B “acting together with the Board”; threshold to be agreed", "SPA § 6.7: no Board approval; pro rata uncapped escrow and indemnity. Charter § 6.1: $39M floor. IRA § 7: Board required; several, capped indemnity", "Require Board approval. Price floor above the full preference stack. Several, capped indemnity. Conform all three documents."],
 ["13", "!!CRITICAL", "Protective provisions", "§ 8: four items; $500K debt threshold", "SPA § 6.2: 10 items at $250K. Charter § 4.4.7: 12 items incl. comp and hiring for employees over $120K, budget approval, capex, affiliate transactions with 5% holders, authorized shares", "Restore the TS list and $500K threshold. Delete budget, compensation, 5%-holder, and authorized-share items. Conform SPA to Charter."],
 ["14", "!!CRITICAL", "Required consents and gating items", "§§ 2, 22 (confidentiality binds disclosure of TS terms)", "Series A class vote (Charter § 4.3.4); DGCL § 242(b)(2) class vote; Ridgeline pre-emptive right (IRA § 4.1, Series A Major Investor); Pacific Ridge consents", "Consent matrix this week. Ridgeline waiver. Pinnacle written consent to disclose TS terms to Ridgeline and lender (TS § 22)."],
 ["15", "!!CRITICAL", "Authorized share capital", "n/a", "SPA § 3.3: 50M Common / 20M Preferred. Charter § 4.1: 40M Common / 15M Preferred (55M total)", "Conform. Rep § 3.3 is false as drafted against the Charter."],
 ["16", "!HHIGH", "Redemption", "§ 19: after year 4; 60% of Series B elects; 3 annual installments (mechanics match)", "SPA § 10.5; Charter § 4.4.8: adds accrued cumulative dividends (≈$35.4M at year 4). Pinnacle (69%) alone can elect", "Keep TS mechanics. Remove accrued dividends. Add DGCL § 160 and legally-available-funds limits. No default remedies. Consider 66⅔% threshold."],
 ["17", "!HHIGH", "Founder re-vesting (25% of founder shares)", "§ 14: founder shares fully vested; further vesting “to be discussed”", "SPA § 6.3 (2,825,000 shares; 24-month vesting; CoC 50/50); IRA § 9 (repurchase price inconsistent); § 7.2(i) closing condition", "Company decides retention strategy. If any re-vesting: single repurchase price (par), double-trigger acceleration, consistent with employment agreements; coordinate § 83(b)."],
 ["18", "!HHIGH", "Founder 2-year lock-up", "None", "IRA § 8.1", "Delete; rely on market standoff (IRA § 3.7)."],
 ["19", "!HHIGH", "Exclusivity / no-shop", "§ 17: 60 days (to Dec. 9, 2024); Company only; binding", "SPA §§ 6.9, 9.9: 90 days from signing (about Feb. 13, 2025 if signed Nov. 15); binds Founders; survives termination", "Conform to TS: 60 days, Company only. End on termination or Outside Date. No Founder obligations."],
 ["20", "!HHIGH", "Expenses", "§ 18: Graystone ≤ $75K; BioVector cap “to be agreed … prior to engagement”", "SPA § 6.10: Graystone ≤ $75K; BioVector uncapped", "Agree and document a BioVector cap now, before further work is billed."],
 ["21", "!HHIGH", "Closing conditions beyond the TS", "§ 16: diligence; definitive agreements; PIIAs; minimum cash; “customary”", "SPA § 7.2(d) sponsored research agreement with “Tier 1” center; (e) FDA pre-IND “positive feedback”; (g) PIIAs in Lead-approved form; (i)–(j) Founder agreements; (k) agreements “reasonably satisfactory to Lead”", "Strike (d) and (e). Make (g), (i), and (j) objective and Company-controllable, or delete. Use objective standards only."],
 ["22", "!HHIGH", "Legal opinion from Whitmore & Castellan", "Not in TS", "SPA § 7.2(l)", "Delete or limit to customary DGCL matters. Firm risk-management sign-off required."],
 ["23", "!HHIGH", "Transfer ROFR and co-sale", "§ 12: investors’ ROFR on founder and key-holder transfers; customary permitted transfers", "SPA § 6.6: all Common holders (incl. employees); no permitted transfers; no Company ROFR. IRA § 5: different sequence and scope", "One ROFR & Co-Sale Agreement per TS. Key Holders only. Permitted transfers. Company ROFR first."],
 ["24", "!HHIGH", "Pre-emptive rights on new issuances", "Not in TS", "IRA § 4.1: Major Investors; 20-day notice plus 15 and 10-day periods; few exclusions (no venture debt, equipment leasing)", "Delete, or limit to Series B participation with exclusions for debt warrants, equipment leasing, strategic transactions, and financing mechanics."],
 ["25", "!HHIGH", "Pay-to-play", "§ 15: pro rata participation; non-participants’ Series B converted; specifics to definitive docs", "SPA § 6.8: $5M trigger; self-executing; conversion 1:1 into Common; no notice or cure. Charter § 4.4.9", "Notice (≥20 business days); oversubscription; cure; Board-approved financing; define pro rata."],
 ["26", "!HHIGH", "Information rights", "§ 11: quarterly (30 days); annual audited (90 days; nationally recognized firm); budget (30 days); inspection", "IRA § 2.1(c): monthly within 20 days; § 2.1(d): Series B director vote on budget; § 2.2: inspection on 24 hours’ notice, none if Lead “believes” breach. SPA § 6.5", "Conform to TS. Delete monthly reporting. Add privilege and trade-secret carve-outs. Confirm Atherton Park qualifies."],
 ["27", "!HHIGH", "Board observer", "Not in TS", "IRA § 10.3 (Cascadia)", "Delete, or limit to an NDA-bound observer with privilege and conflict recusal."],
 ["28", "!HHIGH", "D&O insurance", "Not in TS", "IRA § 10.1: $5M minimum with carrier acceptable to Lead", "Confirm current program and cost. Accept only if priced and in place by Closing."],
 ["29", "!HHIGH", "Corporate opportunity renunciation", "Not in TS", "Charter Art. XIII: renounces opportunities presented to four funds and their affiliates", "Narrow: exclude the Company’s field (kinase inhibitors) and opportunities offered to directors in director capacity."],
 ["30", "!HHIGH", "Deemed Liquidation Event definitions", "§ 5: (a) merger; (b) sale, lease, or exclusive license of all or substantially all assets; (c) others agreed", "SPA Art. 1: adds any exclusive license of all or substantially all IP. Charter § 4.4.4(a)(iii): majority stock sale", "Conform to TS. An IP licensing transaction should not trigger the preference waterfall or a Series B consent."],
 ["31", "!HHIGH", "Governing law and dispute resolution", "§ 21: Delaware law", "SPA § 9.2: AAA arbitration seated in Boston. IRA § 11.3 and Charter Art. XII: Delaware Chancery", "Harmonize on Delaware Chancery (or agreed forum). Address Cal. Lab. Code § 925 for Founder covenants."],
 ["32", "!HHIGH", "Financial statement and projection representations", "n/a", "SPA § 3.5 (9-month interim; no cash-flow statement); § 3.6 (projections “accurate” and “achievable”). Sched. 3.7 says six-month interim statements", "Conform financial-statement description to what exists. Good-faith and reasonable-assumptions standard for projections. Fix cross-references."],
 ["33", "!HHIGH", "IP chain of title; PIIAs", "SPA § 3.8; TS §§ 14, 16(c)", "Founder PIIAs and recorded assignments for all seven applications are not in the package; consultant PIIAs (Dr. Vasquez; Clearfield). IRA § 10.2 (30 days after signing) conflicts with SPA § 7.2(g) (closing condition)", "Confirm before signing. Reconcile PIIA timing. Confirm patent inventor assignments are recorded."],
 ["34", "!HHIGH", "Founder representation conflicts", "n/a", "Founders are SPA parties with joint and several indemnity; CEO compliance certificate (§ 7.2(n)) is personal to Dr. Narayanan", "Separate counsel for each Founder now. Written conflict note to file. Review CEO certificate before it is drafted."],
 ["35", "!MMODERATE", "Clean-up items", "n/a", "See Section 7", "Correct before any circulation."],
]
table(["#", "Priority", "Issue", "Term sheet (TS)", "Draft (where)", "Recommended position"], M,
      [0.3, 0.85, 1.6, 2.0, 2.85, 2.2], size=7.5)

# ---------------- back to portrait ----------------
set_portrait()
doc.add_heading("4. Critical Issues — Discussion", level=1)

doc.add_heading("4.1 Vertex PIV letter and PTAB proceeding (verify this week)", level=2)
para("Sched. 3.4 says the Company received on or about August 14, 2024 a paragraph IV certification letter from counsel to Vertex Kinase Sciences relating to Application HT-2020-002. Sched. 3.5 says the Company “acknowledges the possibility” that it must sue within 45 days of receipt to trigger a 30-month stay. Forty-five days from August 14 is September 28, 2024. The schedules say patent counsel is “evaluating” and mention no suit. If that window has closed, the stay is likely lost, and the schedules should say so accurately.")
para("Two further points require patent counsel’s written analysis before we rely on either the schedules or the risk allocation:")
bullets([
    "A paragraph IV certification is ordinarily made against patents listed in the Orange Book for an approved reference product. A pending application is usually not listable. We need to know whether the Vertex letter has the legal effect it claims, or whether it was sent under a different framework.",
    "Sched. 3.5 describes Interference No. 106,987 as a “patent interference” declared May 3, 2024 on an application filed February 28, 2022, and refers to a “senior filing date.” Applications with effective filing dates on or after March 16, 2013 are governed by first-inventor-to-file under the AIA, and pre-AIA interferences generally do not apply to them. The proceeding may be a derivation proceeding under 35 U.S.C. § 135, which asserts that the Company derived the claimed invention from Meridian. That would be a title and ownership issue for the crystal-form claims, not merely a priority dispute.",
])
para("Immediate steps: obtain the August 14 letter, all related correspondence, and the USPTO/PTAB docket; get written confirmation of whether any response or suit was filed, and when; and get patent counsel’s view on both points above. Until that is done, the schedules should not be finalized, and no SPA language about these matters (including § 3.18) should be accepted.", bold_lead="Action. ")

doc.add_heading("4.2 Liquidation preference (1.5x)", level=2)
para("Term sheet § 5 provides for a 1x Original Issue Price preference, non-participating, plus declared but unpaid dividends. SPA § 10.1 and Charter § 4.4.3(b) provide for 1.5x ($4.905 per share, $39.0M aggregate) plus accrued dividends whether or not declared. The increase is $13.0M of senior preference at every exit value, before dividends. At a $39.0M exit, the Series B takes everything and Common and Series A get zero (Section 6). Note also that the SPA’s Article 10 says the Charter controls, while the Charter is the document that states the 1.5x. Both must be fixed.")
para("Restore 1x non-participating. This is a term-sheet point, not a negotiating preference.", bold_lead="Position. ")

doc.add_heading("4.3 Dividends (cumulative, compounding, cash-on-conversion)", level=2)
para("Term sheet § 4 says dividends are non-cumulative, do not accrue, and are payable only if declared. The drafts make them cumulative and compounding, accrue them whether or not declared (SPA § 10.2; Charter § 4.4.2(a)–(b)), block all junior dividends until they are paid (§ 4.4.2(d)), and require payment in cash on conversion unless the Series B majority agrees otherwise (§ 4.4.5(d)). On 7,951,070 shares:")
table(["Years from issuance", "Accrued per share", "Aggregate accrued", "Practical effect"], [
    ["1", "$0.26", "$2.08M", "Adds to preference from day one"],
    ["2", "$0.54", "$4.33M", "Cash due on automatic conversion in a Qualified IPO"],
    ["4", "$1.18", "$9.37M", "Redemption price about $35.4M (OIP plus accrued)"],
    ["5", "$1.53", "$12.20M", "1.5x preference plus accrued ≈ $51.2M, before any other class"],
], [1.3, 1.3, 1.4, 2.5], size=8.5)
para("The cash-on-conversion requirement is the most practically dangerous item. A Qualified IPO would trigger an automatic conversion that requires the Company to pay accrued dividends in cash, which is a multi-million-dollar cash call on the day the Company is trying to raise money. It is also a potential IPO impediment, and the cost falls on the Company rather than on the investor. Restore non-cumulative, declared-only dividends, delete compounding and cash-on-conversion, and keep the TS parity language for Common dividends.", bold_lead="Why it matters. ")

doc.add_heading("4.4 Anti-dilution (full ratchet)", level=2)
para("Term sheet § 7 provides for broad-based weighted average adjustment. The drafts (SPA § 10.4; Charter § 4.4.5(c)) provide for a full ratchet: any issuance below the Conversion Price, regardless of size, resets the Conversion Price to the issue price. The Charter also narrows the carve-outs. It omits the TS carve-outs for equipment leasing and stock splits, dividends, and recapitalizations, and requires approval by a Series B director for the plan and strategic carve-outs. That approval requirement hands Pinnacle a veto over ordinary equity grants.")
table(["Illustrative down round", "Full ratchet (drafts): added shares to Series B", "Broad-based weighted average (TS): added shares to Series B"], [
    ["$5.0M raised at $2.00/sh", "≈ 5.05M", "≈ 0.25M"],
    ["$5.0M raised at $1.00/sh", "≈ 18.05M", "≈ 0.88M"],
], [2.2, 2.2, 2.1], size=8.5)
para("Weighted-average figures use the 29.95M FD denominator and standard formula. Full-ratchet figures are (3.27/new price − 1) × 7,951,070.", italic=True, size=8.5)
para("Restore broad-based weighted average with the four TS carve-outs. Delete the Series B director approval conditions, or limit them to grants above the plan’s share reserve.", bold_lead="Position. ")

doc.add_heading("4.5 Price per share and option pool", level=2)
para("The term sheet fixes pre-money at $72.0M on 22.0M fully diluted shares, which yields $3.27. But § 3 and § 10 also say the 2.0M-share pool increase “shall be included in the pre-money fully-diluted capitalization for all purposes.” Read literally, the pre-money denominator is 24.0M and the price is $3.00. The SPA picks $3.27 and states in § 3.3 that the 22.0M figure does not include the increase. But § 2.4 then says the pool dilution is to be borne by Common and Series A and “shall not reduce the percentage ownership of the Series B.” Those two statements cannot both be true. The 2.4 sentence is an investor protection that would require a price adjustment, and it should be struck.")
table(["Scenario", "Price", "Series B shares", "Post-closing FD", "Series B %", "Narayanan %", "Comment"], [
    ["A. SPA as drafted; cap table detail (pool included post-closing)", "$3.27", "7,951,070", "31,951,070", "24.89%", "19.40%", "Series B diluted by pool, contrary to § 2.4"],
    ["A′. SPA § 3.3 denominator (pool excluded)", "$3.27", "7,951,070", "29,951,070", "26.55%", "20.70%", "Not achievable once the pool is increased"],
    ["B. TS “pool in pre-money” reading", "$3.00", "8,666,667", "32,666,667", "26.53%", "18.98%", "+715,597 shares to Series B relative to A"],
    ["C. SPA § 2.4 read literally (Series B keeps 26.55% post-closing, incl. pool)", "≈ $3.00", "≈ 8,674,000", "≈ 32.67M", "26.55%", "≈ 18.98%", "Same economics as B. § 2.4 and the TS point to $3.00, not $3.27"],
], [1.65, 0.55, 0.8, 0.85, 0.65, 0.9, 1.5], size=7.5)
para("Scenario C matters: the SPA’s own § 2.4 protection, applied literally, produces the same price as the term sheet’s pool-in-pre-money language. The $3.27 price is consistent only with Scenario A′ (pool outside the price), which is the reading of § 3.3 and contradicts § 2.4. The drafts must pick one.", italic=True, size=9)
para("Our position should be: $3.27 on 22.0M pre-money shares; the pool increase dilutes all holders, including Series B; strike the last sentence of § 2.4; and obtain Pinnacle’s written confirmation now. The term sheet language gives Pinnacle a credible argument for Scenario B. If Pinnacle presses that point, any compromise must be modeled and reflected in the Charter share counts, which are hard-coded at 7,951,070.", bold_lead="Position. ")
para("Our cap-table workbook (which bears our firm’s attribution but was transmitted in Graystone’s package; confirm version control) has errors that must be corrected before anyone relies on it:", bold_lead="Cap-table errors. ")
bullets([
    "The Summary tab’s post-money FD (29,951,070) omits the 2.0M pool increase that SPA § 2.4 requires before Closing. The Detailed tab shows 31,951,070.",
    "The Option Pool tab computes a $2,146,789 “Aggregate Benefit to Series B Investors” as 7,951,070 × $0.27 and describes it as value transferred from existing holders to Series B. That is wrong in direction and method. At $3.27, Series B pays more per share and receives fewer shares than at $3.00, so $3.27 favors existing holders. The economically relevant difference is 715,597 shares (about 1.6 points of Series B ownership).",
    "The Option Pool tab says Series B has “no dilution,” while the Detailed tab shows Series B at 24.89% post-closing. Both cannot be right.",
    "The Waterfall tab shows Series A “converting” at $75M and $100M while distributing its preference; at $200M it shows $9.3M to Series A, although its own per-share as-converted figure ($6.68) implies about $28M. Its denominator also includes the 3.0M reserved pool, of which 1.26M is unissued and receives no proceeds.",
])

doc.add_heading("4.6 Series B IP veto", level=2)
para("Charter § 5.3 provides that the Company may not sell, assign, license (exclusive or non-exclusive), sublicense, encumber, pledge, or otherwise dispose of any Intellectual Property without the prior written consent of each Series B director, “regardless of the value, scope, or nature” of the transaction. The term “Intellectual Property” includes clinical data, regulatory filings and data, and know-how. The veto cannot be overridden by the Board, and SPA § 6.1(b) cannot be amended without each Series B director’s consent. The term sheet has nothing comparable; § 9 governs only board composition.")
bullets([
    "Scope. Ordinary-course licenses and data-sharing arrangements (including CRO agreements and the Clearfield MSA), the sponsored research agreement that is itself a closing condition (SPA § 7.2(d)), any venture-debt or Pacific Ridge facility with IP collateral, and any partnering or settlement of the Vertex or Meridian matters would all need consent.",
    "Control. Pinnacle designates both Series B seats (SPA § 6.1(a)(i); Charter § 5.1(a)), so one investor would control the veto.",
    "Inconsistency. The SPA version covers “material” IP and requires both directors to vote in favor. The Charter version covers all IP and requires each director’s consent. The two documents cannot both be right.",
    "Enforceability. A Board-level approval right assigned to particular directors in a charter or contract raises DGCL § 141(a) questions. The Delaware Court of Chancery’s 2024 decision in West Palm Beach Firefighters’ Pension Fund v. Moelis & Co., and the 2024 amendments to DGCL § 122(18), bear on the question. We should not assume the veto is enforceable, and we should not accept a provision that would need a court to strike it down.",
])
para("Delete Charter § 5.3, SPA § 6.1(b), and the IP-committee requirement in Charter § 5.4. If Pinnacle needs protection, offer a Series B majority protective vote over an exclusive license or sale of all or substantially all material IP, with express carve-outs for ordinary-course, non-exclusive, CRO, data, and sponsored research arrangements.", bold_lead="Position. ")

doc.add_heading("4.7 Founder restrictive covenants and invention assignment", level=2)
para("SPA § 6.4 imposes (a) a 36-month post-termination non-compete covering any therapeutic or diagnostic product “targeting kinase pathways,” worldwide; (b) a 36-month non-solicit extending to any collaborator or academic researcher who had any interaction with the Company; and (c) an invention assignment for 24 months after termination, expressly “regardless of whether such inventions relate to the Company’s business.” Closing condition § 7.2(j) requires the Founders to sign these covenants. The cover email says they are “consistent with Delaware law.” We disagree, for these reasons:")
bullets([
    "Both Founders are employees working in South San Francisco (Sched. 3.10). California Bus. & Prof. Code § 16600 voids employee non-competes. Section 16600.5 (effective January 1, 2024) makes them void regardless of where or when signed, makes it unlawful to attempt to enforce them, and gives the employee a private right of action with attorneys’ fees. The Company, as the party that would enforce them, takes on that exposure.",
    "The sale-of-business exception in § 16601 does not apply. The Founders are not selling all or substantially all of their ownership. They are retaining their shares, and the Series B purchasers are not buying them out.",
    "The 36-month non-solicit of employees and collaborators is also likely void in California (see AMN Healthcare, Inc. v. Aya Healthcare Services, Inc. (Cal. Ct. App. 2018)).",
    "Cal. Lab. Code § 2870 limits an employee invention assignment to inventions that do not qualify as developed entirely on the employee’s own time without company resources, or that relate to the employer’s business or R&D. SPA § 6.4(c) expressly reaches inventions that do not. Section 2872 also requires written notice. Delaware choice of law does not displace these rules for California employees, and Cal. Lab. Code § 925 limits choice-of-law and forum clauses imposed on California employees as a condition of employment.",
    "Delaware courts have repeatedly refused to blue-pencil overbroad covenants (e.g., Kodiak Building Partners, LLC v. Adams (Del. Ch. 2022)). A choice-of-law clause will not rescue these covenants.",
    "Diligence point: the Founders’ existing employment agreements, as amended (Sched. 3.6, item 9), and any employee agreements may already contain non-competes. If so, the § 16600.1 notice obligation (February 14, 2024) should be checked. That could be an existing compliance issue.",
])
para("Delete the post-employment non-compete and non-solicit in SPA § 6.4(a)–(b) and delete § 7.2(j). Limit § 6.4(c) to § 2870-compliant assignment with § 2872 notice. Retain in-term covenants, confidentiality, and trade-secret protections. If Pinnacle wants founder retention, use equity and retention tools instead. Our fallback is to have California employment counsel draft compliant covenants. Those drafts must be reviewed by the Founders’ own counsel.", bold_lead="Position. ")

doc.add_heading("4.8 Indemnity, representations, and disclosure schedules", level=2)
para("SPA § 8.1 makes the Company and each Founder jointly and severally liable, without cap, basket, or deductible, for any breach of any representation in Article 3 or Article 5, any covenant breach under any Transaction Agreement, and any Losses (including attorneys’ fees) arising from the matters listed. Section 8.4 gives six-year survival. Section 8.3 is a pro-sandbagging clause. Under Delaware law, that clause would preserve claims even where the investor knew of the breach, including from our disclosures. Section 3.18 represents that the Company has “no knowledge of any facts … that might give rise to any claim,” and § 3.19 is a full-disclosure representation. Section 7.2(b) requires the representations to be true “in all respects” at Closing. Given the Vertex and PTAB matters, §§ 3.18 and 3.19 would be inaccurate at signing, and there is nothing in the SPA that would let the Company update the schedules before Closing.")
para("Company-level indemnity is atypical in a priced preferred financing, and the proposed package goes well beyond what we would recommend under any market view. The Company’s position should be: exclusive remedy; cap at purchase price; 12–18 month survival; a deductible (for example, 1% of purchase price); materiality scrape limited to determining damages; no Founder indemnity except for the Founder’s own fraud; deletion of §§ 3.18, 3.19, and 8.3; and a right to supplement the schedules before Closing with a closing condition tied to material changes.", bold_lead="Position. ")
para("The draft schedules are numbered against the wrong SPA sections. Under the SPA’s lead-in, each schedule qualifies only the correspondingly numbered representation. As drafted, most of our disclosures would not qualify what they are meant to qualify:")
table(["Disclosure Schedule", "Schedule subject", "Qualifies SPA section", "What that section actually covers"], [
    ["3.2", "Capitalization", "§ 3.2", "Authorization (should be § 3.3)"],
    ["3.4", "Intellectual Property (incl. PIV letter)", "§ 3.4", "Subsidiaries (should be § 3.8)"],
    ["3.5", "Litigation (PTAB; PIV)", "§ 3.5", "Financial statements (should be § 3.9)"],
    ["3.6", "Material contracts", "§ 3.6", "Projections (should be § 3.12)"],
    ["3.7", "Financial statements; projections", "§ 3.7", "Absence of changes (should be § 3.5/3.6)"],
    ["3.8", "Tax", "§ 3.8", "Intellectual Property (should be § 3.11)"],
    ["3.9", "Absence of changes; undisclosed liabilities", "§ 3.9", "Litigation (should be § 3.7/§ 3.16)"],
    ["3.10", "Employees", "§ 3.10", "Compliance with laws (should be § 3.13)"],
    ["3.11", "Compliance with laws", "§ 3.11", "Tax (should be § 3.10)"],
], [1.1, 2.1, 1.3, 2.0], size=8)
para("Exh. D to the SPA lists yet another set of schedule numbers (3.3, 3.5, 3.8, 3.9, 3.12, 3.13, 3.18). Our schedules also cross-refer to “Section 3.7(c)” for the projections representation (which is § 3.6) and to “Section 3.9” for the catch-all (which is § 3.18). Renumber all schedules to the SPA sections, add express cross-qualifications to §§ 3.6, 3.9, 3.18, and 3.19, and remove the bracketed internal notes and the “attorney work product” legend before anything is sent to Graystone. Those notes describe our negotiating strategy and must not be produced to the other side.", bold_lead="Mapping problem. ")

doc.add_heading("4.9 Closing certainty: cash, MAC, bring-down, and exclusivity", level=2)
para("Schedule 3.7 reports $4.1M of cash at September 30, 2024, a monthly burn of about $0.68M, and roughly six months of runway. The SPA closing condition (§ 7.2(f)) requires at least $3.0M of cash “as of the Closing Date.” Using the burn rate:")
table(["Date (2024)", "Estimated cash", "Position vs. $3.0M condition"], [
    ["September 30 (SPA § 3.5)", "$4.10M", "Above"],
    ["October 31", "≈ $3.41M", "Above"],
    ["November 15 (target signing)", "≈ $3.07M", "Barely above"],
    ["About November 18", "$3.00M", "Crosses below"],
    ["December 15 (Outside Date)", "≈ $2.40M", "Below; condition fails absent new money"],
], [2.3, 1.5, 2.7], size=8.5)
para("On these numbers, the minimum-cash condition will fail on the Outside Date unless the Company raises money first or the closing is accelerated. Measurement matters. The condition should be tested immediately before Closing, excluding the Series B proceeds and net of transaction expenses, and the threshold should be reduced or converted into a covenant to maintain cash. The Company also needs a bridge plan. TS § 17 bars entertaining proposals for any equity financing, and SPA § 6.9 bars facilitating or discussing any financing with third parties during the Exclusivity Period. A bridge from Ridgeline or another existing holder would likely breach at least one of them unless Pinnacle consents in writing (a debt-only bridge would fall under SPA § 6.9 but not TS § 17). We should raise this with Graystone before we propose bridge terms.")
para("The MAC definition includes the Company’s “prospects.” Section 7.2(c) conditions Closing on no MAC since signing, and § 3.7 represents no MAC since September 30, 2024. Clinical and regulatory results, the PIV and PTAB matters, and the burn rate could each be characterized as a change in prospects. Delete “prospects,” carve out disclosed matters and general industry and clinical-development risk, and make the bring-down a materiality standard with a right to supplement the schedules. Section 7.2(a) (diligence “in its sole and absolute discretion”) should be reasonable discretion, as TS § 16(a) provides.")
para("The term sheet’s pre-closing protections are the Company’s best leverage. Ask Graystone to move the Outside Date to a date that is realistic given the non-term-sheet conditions (for example, January 31, 2025), with a corresponding reduction in the cash test.", bold_lead="Position. ")

doc.add_heading("4.10 Drag-along", level=2)
para("Term sheet § 13 provides that a majority of Series B, acting together with the Board, may require stockholders to approve a sale, with a minimum consideration threshold to be agreed. The drafts drop the Board requirement in SPA § 6.7 and Charter § 6.1, and set the threshold at 1.5x the aggregate Series B Original Issue Price, or about $39.0M. The waterfall shows that a $39.0M sale pays the entire Series B preference and leaves Common and Series A with nothing (Section 6). A majority of Series B (Pinnacle alone, at 69.2%) could therefore compel a sale at a price that wipes out the Common and Series A. SPA § 6.7 also makes every stockholder bear a pro rata share of escrow, holdback, and indemnity obligations without cap, while the Charter and IRA make those obligations several and cap them at proceeds received.")
para("Require Board approval (as the TS and IRA § 7.1 already do). Set a price floor at or above the full liquidation stack, including the Series A preference and some value for Common. Make indemnity several and capped at proceeds received. Conform SPA § 6.7, Charter Art. VI, and IRA Art. 7. The Company’s directors should also consider their own fiduciary position before any drag-along is put to them.", bold_lead="Position. ")

doc.add_heading("4.11 Protective provisions", level=2)
para("Term sheet § 8 lists four protective items with a $500,000 debt threshold. The SPA (§ 6.2) adds to that list and lowers the debt threshold to $250,000. The Charter (§ 4.4.7) adds further items. Taken together, they would require Series B consent for: any hire or termination of an employee earning over $120,000 or any change in that employee’s pay (18 of 28 current employees exceed that level, per Sched. 3.10); any capex over $100,000 (or $500,000 per year); the annual budget and any variance over 10%; any transaction with a 5% holder; any increase or decrease in authorized shares of any class; and any dividend on Common or Series A. The $250,000 debt threshold would also block the $500,000 Pacific Ridge line (Sched. 3.6, item 8) once it is drawn beyond $250,000.")
para("Restore the TS list and $500,000 threshold. Delete the budget, compensation, 5%-holder, and authorized-share items. Conform SPA § 6.2 to the Charter, and do not allow the two to diverge again.", bold_lead="Position. ")

doc.add_heading("4.12 Required consents and gating items", level=2)
para("The following items are on the critical path to Closing and are not yet in motion:")
bullets([
    ("Series A class consent. ", "The existing Series A protective provision (the prior charter is not in the package; draft Charter § 4.3.4 carries the same concept) requires Series A majority consent to any charter amendment that adversely affects Series A. The restated charter subordinates Series A to a 1.5x Series B preference and changes its dividend and conversion terms. Ridgeline holds 66.7% of Series A and is not participating in the Series B."),
    ("DGCL § 242(b)(2). ", "Increasing the authorized Preferred stock may require a class vote of the Preferred and possibly the Common, unless the existing charter opts out. We need the prior charter to confirm. Stockholder written consent must comply with DGCL § 228(e) (notice to non-consenting holders)."),
    ("Ridgeline pre-emptive right. ", "The IRA draft makes Ridgeline a Major Investor (≥1,000,000 Series A shares) and gives it a pro rata right on New Securities, which could be asserted for roughly $2.4M–$3.3M of the $26M round, depending on the denominator. IRA § 4.1 requires 20 days’ notice and up to 25 more days to respond. The 2021 IRA may contain its own rights. We need a written waiver."),
    ("Pacific Ridge Bank. ", "Confirm whether the credit facility requires consent to new equity, a change in control, or the Series B protective provisions. The cover email asks the Company to coordinate with the bank."),
    ("Confidentiality. ", "TS § 22 prohibits disclosure of the term sheet to third parties, other than advisors, without the consent of the other parties. Approaching Ridgeline or Pacific Ridge will require Pinnacle’s written consent."),
    ("Board and stockholder approvals. ", "Board approval of the Amended Certificate and the option-pool increase, and stockholder consent, must be in place before signing (SPA §§ 2.4, 3.2)."),
])

doc.add_heading("4.13 Authorized share capital", level=2)
para("SPA § 3.3 represents 50,000,000 Common and 20,000,000 Preferred authorized. Charter § 4.1 authorizes 40,000,000 Common and 15,000,000 Preferred (55,000,000 total). The Series B and Series A designations and the 2,848,930 undesignated shares are consistent with the Charter’s 15,000,000 Preferred. The Charter must be correct, and the SPA rep conformed. The Charter also hard-codes 7,951,070 Series B shares, so it will have to change if the price or share count changes.")

# ---------------- 5. TIER 2 ----------------
doc.add_heading("5. High-Priority Items — Summary", level=1)
para("These need to be negotiated but are not structural. Each is covered in the Section 3 matrix.")
bullets([
    ("Redemption (Item 16). ", "The mechanics track TS § 19: 60% election, after year four, three annual installments. The drafts add accrued cumulative dividends, so the redemption amount at year four is about $35.4M. Pinnacle alone (69.2%) can elect. DGCL § 160 limits redemptions out of capital, and the Company has about $4M of cash. Insufficient-funds language (Charter § 4.4.8(d)) pays pro rata but says nothing about consequences of non-payment, and § 4.4.8(e) would freeze junior payments. Fallback: 66⅔% threshold; legally-available-funds limit; no default remedy; no cumulative dividends."),
    ("Founder re-vesting and lock-up (Items 17–18). ", "TS § 14 says the founder shares are fully vested and that further vesting will be “discussed.” The drafts require re-vesting of 25% of founder shares (2,825,000 shares) as a closing condition. The repurchase price is inconsistent: SPA § 6.3 says lower of OIP or fair market value; IRA § 9.1(d) says forfeiture for no consideration; IRA § 9.3 says $0.0001. The IRA also adds a two-year lock-up on founder shares (§ 8.1) that the TS does not contemplate. Founder employment agreements may contain their own acceleration or severance terms that conflict with IRA § 9.2’s claim to be the “sole and exclusive” acceleration. The Company decides its retention position; the Founders decide their own. Section 83(b) elections must be filed within 30 days of the transfer; IRA § 9.4 ties that period to Closing, and the Founders need their own tax advice."),
    ("Exclusivity and expenses (Items 19–20). ", "The TS no-shop is 60 days (to December 9, 2024), binding on the Company only. The SPA makes it 90 days from signing (about February 13, 2025 if we sign November 15), binds the Founders, prohibits facilitating inquiries and entering term sheets, and survives termination for the full period. Conform to the TS. For expenses, the TS requires a BioVector cap to be agreed before engagement. The SPA leaves BioVector uncapped. Note also that TS § 18 makes the Graystone payment obligation binding on signing and does not expressly condition it on Closing, while SPA § 6.10 says the Company bears its own costs if Closing does not occur. The SPA position is favorable to the Company, but Graystone may cite TS § 18, so we should be prepared for that point."),
    ("Closing conditions (Items 21–22). ", "Sponsored research agreement (SPA § 7.2(d)): a third-party counterparty that the Lead Investor must find acceptable, likely involving IP that the veto would then block. FDA pre-IND (§ 7.2(e)): a Type B meeting is scheduled and minuted on FDA’s timetable, and “positive feedback” is undefined. Neither is in the TS, and neither is realistic before December 15. PIIAs in a Lead-approved form (§ 7.2(g)) are in tension with IRA § 10.2, which allows 30 days after signing. The Whitmore & Castellan legal opinion (§ 7.2(l)) should be deleted or limited to customary DGCL matters, with firm risk-management sign-off."),
    ("Transfer ROFR and pre-emptive rights (Items 23–24). ", "TS § 12 gives investors a ROFR on founder and key-holder transfers, subject to customary permitted transfers. SPA § 6.6 extends the ROFR to every Common holder (including roughly 3.5M shares held by employees and early advisors), removes permitted transfers, and omits any Company ROFR. IRA § 5 sets out a different sequence (Company first, then investors). IRA § 4.1 adds a pre-emptive right on all New Securities with a 45-day process and few exclusions. Neither is in the TS, and together they can delay a financing by more than six weeks."),
    ("Pay-to-play (Item 25). ", "TS § 15 contemplates pro rata participation with conversion for non-participants, with the details left to definitive documents. SPA § 6.8 sets a $5M trigger and makes conversion self-executing and irrevocable 1:1 into Common, with no notice, election period, cure, or oversubscription mechanics. Charter § 4.4.9 cross-refers to it. The mechanics need to be workable for the Company, which would administer them."),
    ("Information rights and observer (Items 26–28). ", "IRA § 2.1(c) requires monthly financials within 20 days, which is not in TS § 11. IRA § 2.1(d) requires a Series B director vote on the budget. IRA § 2.2 permits inspection on 24 hours’ notice, with no notice at all if the Lead “reasonably believes” a breach has occurred. IRA § 10.3 gives Cascadia a board observer. IRA § 10.1 requires $5M of D&O coverage. Each should be conformed to the TS or deleted. Add privilege and trade-secret carve-outs. The audit requirement is “nationally recognized” under TS § 11(b), and we should confirm that Atherton Park qualifies."),
    ("Corporate opportunity (Item 29). ", "Charter Art. XIII renounces the Company’s interest in opportunities presented to four funds and their partners, affiliates, and portfolio contacts. It has no TS basis. Narrow it so that it does not reach the Company’s field or opportunities presented to directors in their capacity as directors."),
    ("Deemed Liquidation Event (Item 30). ", "TS § 5 treats a sale, lease, or exclusive license of all or substantially all assets as a Liquidation Event, and that is acceptable. The SPA definition adds any exclusive license of all or substantially all IP, and the Charter adds a majority stock sale by stockholders. Those two additions would route a licensing transaction through the preference waterfall and require Series B consent. Conform to the TS."),
    ("Governing law and forum (Item 31). ", "TS § 21 provides for Delaware law. SPA § 9.2 provides for AAA arbitration in Boston. IRA § 11.3 and Charter Art. XII provide for the Delaware Court of Chancery. A South San Francisco company should not arbitrate in Boston. Harmonize on Delaware Chancery, and address Cal. Lab. Code § 925 for the Founder covenants (if any survive)."),
    ("Representations (Items 32–33). ", "SPA § 3.5 describes nine-month interim statements with no cash-flow statement, while Sched. 3.7 describes six-month statements. The IRA requires cash-flow statements. SPA § 3.6 represents the projections as “accurate” and “achievable,” which we cannot give; the Company can represent good faith and reasonable assumptions. SPA § 3.8 represents that all current employees and consultants have signed PIIAs. Confirm that for each person, including Dr. Vasquez and Clearfield personnel. Confirm recorded assignments from both Founders for all seven applications (SPA § 3.8 says Dr. Heller is inventor on all seven and Dr. Narayanan on three). The file has no Founder PIIAs."),
    ("Founder conflicts (Item 34). ", "See Section 9."),
])

# ---------------- 6. ECONOMIC ILLUSTRATIONS ----------------
doc.add_heading("6. Economic Illustrations", level=1)
para("Waterfall at four exit values, drafts versus term sheet. We model outstanding shares only (Common 14.8M; Series A 4.2M; Series B 7.95M) and each class choosing its better outcome (preference or conversion). Drafts assume a four-year hold so that accrued dividends total $9.37M. Figures in $M.")
table(["Exit", "Drafts: Series B", "Drafts: Series A", "Drafts: Common (per sh.)", "TS: Series B", "TS: Series A", "TS: Common (per sh.)"], [
    ["$39M", "39.00 (pref)", "0.00", "0.00 ($0.00)", "26.00 (pref)", "6.30 (pref)", "6.70 ($0.45)"],
    ["$75M", "48.37 (pref)", "6.30 (pref)", "20.33 ($1.37)", "26.00 (pref)", "10.83 (conv.)", "38.17 ($2.58)"],
    ["$100M", "48.37 (pref)", "11.41 (conv.)", "40.21 ($2.72)", "29.50 (conv.)", "15.58 (conv.)", "54.91 ($3.71)"],
    ["$200M", "59.00 (conv.)", "31.17 (conv.)", "109.83 ($7.42)", "59.00 (conv.)", "31.17 (conv.)", "109.83 ($7.42)"],
], [0.7, 1.0, 1.0, 1.2, 1.0, 1.0, 1.2], size=8)
para("Reading the table: at $39M, the TS structure leaves $6.7M for Common; the drafts leave zero. The Series B does not convert until an exit of roughly $164M on our share count (about $182M on the cap table’s 29.95M count), because its preference plus accrued dividends (about $6.08 per share at year four) exceeds its as-converted value below that level. The drag-along threshold ($39M) is exactly the preference the drafts create, which is why the drag-along point in Section 4.10 is important.", size=9)

# ---------------- 7. CLEAN-UP ----------------
doc.add_heading("7. Moderate Items — Clean-up Before Circulation", level=1)
bullets([
    "Term sheet copy in our file has blank signature lines. Confirm that a fully executed counterpart is on file before we cite it to Graystone.",
    "Notice and signature blocks do not match: Cascadia (SPA Exh. A: 1200 Fifth Avenue, Seattle, signatory David Rosen; IRA Exh. A: 1201 Third Avenue, Suite 3400, signatory “[●]”). TerraPoint (SPA: 460 Park Avenue, New York, signatory Katherine Engel; IRA: 600 Montgomery Street, San Francisco, signatory “[●]”).",
    "SPA Exh. A rounding: 7,951,070 × $3.27 = $25,999,998.90 against the $26,000,000 stated total. Investor-level amounts should be stated as exact figures, or the total should be stated as $25,999,998.90.",
    "Pricing figures do not reconcile: $72.0M ÷ 22.0M is $3.2727 (rounded to $3.27); 22.0M × $3.27 = $71.94M; 29.95M × $3.27 = $97.94M, not $98.0M.",
    "The SPA and Charter hard-code 7,951,070 shares, the 22.0M and 29.95M figures, and 1.5x. Any change to the price will require conforming changes in all of them and in the cap table.",
    "Section 382: confirm whether the financing creates an ownership change for the NOLs (Sched. 3.8, about $9.8M). Tax advisers should confirm the share-count mechanics.",
    "Section 409A: confirm the current 409A valuation reflects the Series B price and that option grants since the term sheet were priced at fair market value.",
    "Securities compliance: Form D within 15 days of first sale (Rule 503); California notice filing (Cal. Corp. Code § 25102.1(d)); other state notices as needed. Not in SPA; add a Company covenant and a closing checklist item.",
    "Massachusetts foreign qualification (Sched. 3.1) if the sponsored research counterparty is in Massachusetts. Confirm before the SPA § 3.1 representation is given.",
    "Series A Major Investor definition (IRA § 1) extends Series B-level information rights to Series A holders with ≥1M shares. That is a new right and should be a deliberate decision.",
    "SPA § 3.12 represents that all material contracts have been “made available.” Confirm the data-room index covers every item on Sched. 3.6.",
    "SPA § 3.13 represents that all employees signed “at-will” agreements. Reconcile with the Founder employment agreements (Sched. 3.6, item 9).",
    "SPA § 8.5(b): the Company should have control of IP-related third-party claims (PIV, PTAB) where it is the patent owner, and the Purchasers should be restricted from settling them without consent.",
    "IRA amendment mechanics: Pinnacle and Cascadia together hold about 69% of Registrable Securities, and IRA § 11.1 requires a majority of Registrable Securities held by Investors plus the Company and a majority of Key Holder Common. Confirm the Company’s position on who can amend.",
    "The cap table is labelled “Prepared by Whitmore & Castellan.” It was transmitted in Graystone’s package. Establish which version is current, and correct it before it is shared again.",
])

# ---------------- 8. NEGOTIATION POSTURE ----------------
doc.add_heading("8. Negotiation Posture and Response to the Graystone Email", level=1)
para("The cover email makes several statements we should address directly in writing:")
table(["Graystone statement (Oct. 25 email)", "Our response"], [
    ["The drafts “reflect the economic and governance terms … memorialized in the executed term sheet.”", "Not accurate. At least a dozen economic and governance terms depart from TS §§ 4, 5, 7, 8, 12, 14, 15, 17, 18, and 19 (see Section 3). Ask Graystone to identify where each departure appears in the TS."],
    ["“Standard protective provisions.”", "The protective provisions go well beyond TS § 8 (Section 4.11)."],
    ["The founder non-compete, non-solicit, and invention assignment are “consistent with Delaware law.”", "Disagree for the reasons in Section 4.7. California law governs in practice. Ask Graystone to identify California authority supporting enforceability."],
    ["Founder re-vesting is “in line with what we have seen in comparable life sciences financings.”", "The TS says founder shares are fully vested. The re-vesting is a new condition, and the 36-month worldwide non-compete is not one we would characterize as market. Ask for specific examples."],
    ["“Standard protective provisions, information rights, ROFR and co-sale provisions, and registration rights.”", "Not standard as to protective provisions (Section 4.11). Information rights exceed TS § 11 (monthly reporting). ROFR and pre-emptive rights exceed TS § 12 (Section 5)."],
], [2.8, 3.7], size=8.5)
para("Our overall approach: (1) send a term-sheet conformance markup of the SPA, Charter, and IRA on November 4, with a cover letter listing each departure and the TS section it contravenes; (2) ask Pinnacle for written confirmation of the pricing approach; (3) ask for an outside-date extension and an agreed cash plan; (4) hold back any HIGH-priority concessions until the CRITICAL items are settled; and (5) do not accept Company-level costs in exchange for terms that benefit the Founders or investors individually.")

# ---------------- 9. CONFLICTS ----------------
doc.add_heading("9. Professional Responsibility and Conflicts", level=1)
bullets([
    ("Founders. ", "The Founders are individual parties to the SPA, personally liable for the Company’s representations, bound to restrictive covenants, and subject to a re-vesting condition. Their interests diverge from the Company’s, particularly on the covenants, re-vesting, and indemnity. We should tell both Founders in writing that we represent the Company only and that they should retain separate counsel. Any joint representation would require informed written consent and a conflict analysis. Our disclosure schedules and draft CEO certificate (SPA § 7.2(n)) should be reviewed with that in mind."),
    ("Dr. Narayanan as CEO. ", "The CEO compliance certificate would personally certify that the conditions in SPA §§ 7.1 and 7.2 are satisfied, including the sole-discretion diligence condition and the founder covenant conditions. She should not sign any certificate on conditions the Company cannot satisfy."),
    ("Our firm’s opinion. ", "SPA § 7.2(l) requires a Whitmore & Castellan legal opinion. Given the California issues and the IP veto, we should not give the opinion in its current form. Firm risk management should be consulted before any opinion is discussed."),
    ("Disclosure and privilege. ", "The draft schedules contain internal notes about negotiating strategy and privilege. They must not be delivered to Graystone or the co-investors in that form. Patent counsel’s analysis of the PIV and PTAB matters should be kept privileged to the extent possible, while the underlying facts are disclosed accurately."),
    ("Disclosure obligations. ", "The Company cannot use the schedules to withhold facts that make a representation inaccurate. The PIV and PTAB facts must be disclosed accurately once verified. That is a reason to verify them quickly, not a reason to soften the description."),
])

# ---------------- 10. ACTION PLAN ----------------
doc.add_heading("10. Timeline and Action Plan", level=1)
table(["When", "Action", "Responsible"], [
    ["This week", "Verify PIV suit window and PTAB characterization with patent counsel (Item 1). Obtain the Vertex letter, docket, and any filings.", "Whitmore (patent counsel to be engaged)"],
    ["This week", "Client call: cash plan, bridge options (subject to exclusivity and TS § 17), and minimum-cash strategy (Item 10).", "Whitmore / Company CFO"],
    ["This week", "Agree and document BioVector cap (Item 20). Instruct that no further BioVector work be billed without a cap.", "Whitmore / Company"],
    ["This week", "Written notice to Founders that we represent the Company only; recommend separate counsel. Conflict note to file.", "Whitmore"],
    ["This week", "Hold distribution of draft schedules and cap table. Correct cap table (Section 4.5). Strip internal notes from schedules.", "Associate"],
    ["By Nov. 1", "Engage California employment counsel on the covenants (Item 7). Confirm existing non-competes and § 16600.1 notices.", "Whitmore"],
    ["By Nov. 1", "Confirm executed term sheet; obtain prior Series A documents and prior charter; obtain missing documents in Section 2.", "Associate"],
    ["By Nov. 4", "Deliver term-sheet conformance markup and issues letter to Graystone. Request pricing confirmation, outside-date extension, and exclusivity conformed to TS § 17.", "Whitmore"],
    ["Week of Nov. 4", "Consent package for Ridgeline (Series A class vote; pre-emptive waiver); Pacific Ridge; Pinnacle consent to disclosure under TS § 22.", "Whitmore / Graystone"],
    ["Week of Nov. 4", "Form D and state notice checklist; D&O quote (Item 28).", "Associate"],
    ["Nov. 15 (target signing)", "Sign only if CRITICAL items 1–15 are resolved and the Founders have independent counsel.", "All"],
    ["Dec. 9", "TS exclusivity expires under TS § 17 (if not superseded by SPA).", "—"],
    ["Dec. 15 (Outside Date)", "At risk under current drafts (SRA and FDA conditions; cash test). Seek extension.", "Whitmore / Graystone"],
], [1.3, 3.9, 1.3], size=8.5)

# ---------------- 11. OPEN ITEMS ----------------
doc.add_heading("11. Documents and Information Needed", level=1)
bullets([
    "Executed term sheet (fully signed counterpart).",
    "Series A Preferred Stock Purchase Agreement, Investors’ Rights Agreement, ROFR & Co-Sale Agreement, and Voting Agreement (all October 22, 2021), and the prior Certificate of Incorporation as amended.",
    "Draft Voting Agreement and ROFR & Co-Sale Agreement referenced in SPA Art. 1 and TS § 16(b); stock restriction agreements for both Founders.",
    "Founder and key employee employment agreements, as amended; offer letters; any non-competes or acceleration provisions.",
    "Founder PIIAs; recorded patent assignments for all seven applications; consultant agreements (Dr. Vasquez, Clearfield).",
    "Vertex letter (August 14, 2024), all related correspondence, and USPTO/PTAB docket for Interference No. 106,987.",
    "Pacific Ridge banking and credit agreements.",
    "Projections dated October 3, 2024 and the assumptions behind them.",
    "BioVector engagement letter and any cap agreed with Pinnacle.",
    "Audited financial statements for 2022 and 2023; 2024 interim statements (with cash-flow statement); current 409A valuation.",
    "Current D&O and clinical-trial insurance policies.",
    "Pre-IND correspondence with FDA, if any, and the proposed Type B meeting request.",
    "Status of sponsored research discussions and the proposed counterparty’s jurisdiction.",
])

# ---------------- CLOSING ----------------
doc.add_heading("12. Recommendation", level=1)
para("The drafts should not be signed in their current form, and the Company should not accept them as term-sheet-conforming. Our recommendation is to (1) verify the PIV and PTAB facts this week; (2) resolve the cash and closing-certainty points before the November 4 comments go out; (3) send a term-sheet conformance markup that leads with the economic departures (preference, dividends, anti-dilution, pricing) and the control departures (IP veto, protective provisions, drag-along); (4) strike the founder covenants and the Company’s uncapped indemnity; and (5) ask the Founders to retain separate counsel. We are available to walk through the matrix with you before the markup is prepared.")

doc.save(OUT)
print("saved", OUT)
