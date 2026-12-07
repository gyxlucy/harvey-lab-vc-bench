from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUT = os.path.join(os.environ.get("OUTPUT_DIR", "output"), "term-sheet-summary.docx")
doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(0.7)
sec.top_margin = sec.bottom_margin = Inches(0.7)

st = doc.styles["Normal"]
st.font.name = "Calibri"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
for name, size in [("Heading 1", 14), ("Heading 2", 11.5)]:
    h = doc.styles[name]; h.font.name = "Calibri"; h.font.size = Pt(size)
    h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F); h.font.bold = True
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")

# header / footer
hp = sec.header.paragraphs[0]
hp.text = "PRIVILEGED & CONFIDENTIAL — DRAFT FOR COUNSEL REVIEW"
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for r in hp.runs: r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x66,0x66,0x66)

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
def field(par, instr):
    r = par.add_run(); f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); r._r.append(f1)
    r2 = par.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; r2._r.append(it)
    r3 = par.add_run(); f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r3._r.append(f2)
rr = fp.add_run("Arcturus Therapeutics — Series C Stockholder Agreement Review — Page "); rr.font.size = Pt(8)
field(fp, "PAGE")

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader"); el.set(qn("w:val"), "true"); trPr.append(el)

STATUS_COLORS = {
    "Consistent": "E2EFDA", "Deviation": "FCE4D6", "Issue": "F8CBAD", "Gap": "FFF2CC",
    "Addition": "EDEDED", "Not verifiable": "FFF2CC", "High": "F8CBAD", "Medium": "FFF2CC",
    "Low": "E2EFDA", "Ties": "E2EFDA", "Does not tie": "F8CBAD", "Medium-High": "F8CBAD",
    "Minor deviation": "FCE4D6", "Consistent (min. differs)": "E2EFDA",
}

def table(headers, rows, widths, status_col=None, size=8.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = doc.styles["Table Grid"]; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[i]*1440)))
    for i, col in enumerate(t.columns):
        col.width = Inches(widths[i])
    hdr = t.rows[0]; set_repeat_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]; c.width = Inches(widths[i]); c.text = ""
        p = c.paragraphs[0]; r = p.add_run(h); r.bold = True; r.font.size = Pt(size)
        shade(c, "1F3A5F"); r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
    for row in rows:
        rc = t.add_row().cells
        for i, val in enumerate(row):
            c = rc[i]; c.width = Inches(widths[i]); c.text = ""
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val)); r.font.size = Pt(size)
            if i == 0: r.bold = True
            if status_col is not None and i == status_col:
                key = str(val).split(" (")[0] if str(val) not in STATUS_COLORS else str(val)
                for k in STATUS_COLORS:
                    if str(val).startswith(k):
                        shade(c, STATUS_COLORS[k]); r.bold = True; break
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def para(text, bold=False, italic=False, size=None, after=4):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    return p

def bullets(items):
    for it in items:
        p = doc.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2)
        if isinstance(it, tuple):
            r = p.add_run(it[0]); r.bold = True; p.add_run(it[1])
        else:
            p.add_run(it)

def numbered(items):
    for it in items:
        p = doc.add_paragraph(style="List Number"); p.paragraph_format.space_after = Pt(2)
        if isinstance(it, tuple):
            r = p.add_run(it[0]); r.bold = True; p.add_run(it[1])
        else:
            p.add_run(it)

# ---------------- Title block ----------------
t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = t.add_run("Arcturus Therapeutics, Inc. — Series C Financing"); r.bold = True; r.font.size = Pt(16); r.font.color.rgb = RGBColor(0x1F,0x3A,0x5F)
t2 = doc.add_paragraph(); r = t2.add_run("Term Sheet Summary: Stockholder Agreement Material Terms, Cross-Document Deviations, and Issues"); r.bold = True; r.font.size = Pt(12)
para("Primary document: Stockholder Agreement dated as of February 15, 2025 (the “SHA”). Cross-checked against: Series C Summary of Terms dated November 18, 2024 (the “TS”); Brightfield Side Letter dated February 15, 2025 (the “SL”); Capitalization Table (xlsx); and S. Mendelsohn closing-checklist email dated February 14, 2025 (the “Email”).", size=9, after=6)

# ---------------- 1. Scope ----------------
doc.add_heading("1. Scope, Sources, and Limitations", level=1)
table(["Document", "Date", "Role in this review", "Observations"],
[
 ["Stockholder Agreement (SHA)", "As of Feb. 15, 2025", "Primary document summarized", "Page footer reads “Draft — Subject to Attorney-Client Privilege.” Confirm this is the execution version the Email describes."],
 ["Series C Summary of Terms (TS)", "Nov. 18, 2024", "Benchmark for deviations", "Non-binding except §§11.8 (expenses), 11.9 (exclusivity), 12. Copy provided is unsigned. Email calls it the “December 2024” term sheet."],
 ["Brightfield Side Letter (SL)", "Feb. 15, 2025", "Bilateral Company–Brightfield rights", "Cross-references to the SHA are largely wrong (see Section 8)."],
 ["Capitalization Table (xlsx)", "Undated; “Final” per Email", "Recomputed from holder-level inputs", "Workbook contains no formulas; every figure is hard-coded. Percentages do not tie (see Section 6)."],
 ["Closing checklist email", "Feb. 14, 2025", "Closing status and representations", "Several statements conflict with the underlying documents (see Section 7)."],
], [1.5, 1.1, 1.8, 2.7])
para("Not provided, and needed to close out open items:", bold=True, after=2)
bullets([
 "Restated Certificate of Incorporation. It controls the liquidation stack, dividends, conversion and automatic conversion, authorized preferred, board size, and the “Qualified IPO” definition the SL relies on. Items that depend on it are marked “Not verifiable.”",
 "Series C Preferred Stock Purchase Agreement (including the §6.2 cited by the Email), the 2023 Investor Rights, Voting, and ROFR/Co-Sale agreements the SHA supersedes, any June 2021 Series A investor documents, any observer letters or side letters for Aldersgate or Helios, the 2020 Equity Incentive Plan, option ledger, and stock ledger.",
 "The blackline and PDF attachments referenced in the Email.",
])
para("Method: every SHA term was extracted and compared against the TS. SL provisions were cross-checked against both. All arithmetic was recomputed. This is an issues list for review by responsible counsel. It is not a legal opinion.", italic=True, size=9)

# ---------------- 2. Priority issues ----------------
doc.add_heading("2. Priority Issues", level=1)
para("Ranked by deal risk. Severity reflects the likely consequence if the point is not resolved before the February 15 signing or promptly after it.", size=9)
table(["#", "Issue", "Source references", "Severity", "Recommended action"],
[
 ["1", "The SL’s Series C consent right is keyed to the wrong SHA sections. It covers “Sections 5.2–5.5.” In the SHA, §5.2 is the drag-along conditions and §§5.3–5.5 do not exist. The actual Series C protections are §3.2, §5.1(b)–(c), and §10.5(b). The SL also cites an “§11.5” amendment section that does not exist.", "SL §§1, 4.1–4.2, 8.4; SHA §§3.2, 5.1, 10.2, 10.5", "High", "Conform cross-references before signing. Confirm the consent right reaches §§3.2, 5.1(b), 5.1(c), and 10.5(b)."],
 ["2", "Brightfield holds 60.71% of Series C, which is 57,142 shares above the 60% threshold. Brightfield alone can approve §3.2 actions, terminate §3.2 (§3.3(b)(iii)), and consent to §10.5(b) amendments. The SL adds a personal veto over amendments, waivers, and terminations. Aldersgate and Helios (39.29% combined) cannot block anything.", "SHA §§2.1(a), 3.2, 3.3(b), 10.5(b); SL §§4.1–4.3; TS §3.4 (50% proposed)", "High", "Confirm Aldersgate and Helios accepted a 60% threshold and a Brightfield-only veto. Document the negotiated position. Note that any transfer of about 57,142 Series C shares removes Brightfield’s unilateral position."],
 ["3", "Brightfield-only rights and MFN exposure. The SL grants monthly financials, a second observer, and quarterly board materials, and bars disclosure to Ridgeline, Aldersgate, and Helios (SL §7.2). The MFN requires notice within 5 business days of any more favorable arrangement with another stockholder. The SHA’s observer grants to Aldersgate and Helios (SHA §2.3) arguably trigger it at signing.", "SL §§2, 3, 5, 7.2; SHA §2.3; TS §3.2 (one observer, Brightfield only)", "High", "Decide the disclosure approach. Analyze whether the MFN is already triggered. Consider notice to Brightfield, or amend the SL to carve out the existing SHA grants."],
 ["4", "Board: seven seats, six individuals. Dr. Ramanathan holds both the Common Director and CEO Director seats. The TS contemplated five seats. A natural person generally occupies one directorship, so the seven-seat structure cannot be filled as drafted. Authorization of seven seats in the charter is not evidenced.", "SHA §§2.1(c)–(d), 2.2(c), 2.4(c)–(d), 5.1(a)(i); TS §3.1; Email §II", "High", "Delaware counsel to confirm (i) how a dual-designated director is counted for quorum and “directors then in office” thresholds, (ii) charter authorization for seven seats, and (iii) whether the Series C/Preferred consent for the change from the TS was obtained."],
 ["5", "IPO definition. The SHA “IPO” is any underwritten offering with $50M gross proceeds and no price test. The TS “Qualified IPO” requires $75M gross and at least $17.50 per share (2.0x the Series C price). The SHA ends the protective provisions, preemptive rights, information rights, and voting agreement at any SHA-defined IPO. The SL uses a third term, “Qualified IPO,” defined in the charter.", "SHA Art. I, §§3.3, 7.4, 8.3, 9.3; SL §§2.5, 3.6, 8.9; TS §10", "High", "Conform to the TS Qualified IPO definition, or confirm the lower threshold is a deliberate change. Use one defined term across the SHA and SL."],
 ["6", "Non-party holders. Option-plan holders hold 4,500,000 Common shares (20.45% of Common) but are not Parties to the SHA. They are outside the drag-along, voting, ROFR/co-sale, and market standoff (§4.6 applies only to Stockholders with 1%+). They still count toward the Common majority that drag-along and amendments require.", "SHA preamble, Exhs. A–B, §§4.1, 4.6, 5.1(a)(iii), 10.5(a)(iii); TS §5 (“all stockholders”)", "High", "Obtain joinders or stock-plan agreements that bind option holders to the transfer, voting, and drag provisions, or document the gap and its effect on the Common majority."],
 ["7", "Share count of 22,000,000 Common. It includes the 4,500,000 option-plan shares, which the documents describe inconsistently: “issued/exercised” (TS §2.5), “issued or subject to outstanding option awards” (TS §11.3; SHA Exh. B), and as exercised (cap table). If any remain unexercised, outstanding Common, the majority math, and all pro rata percentages change.", "SHA Recitals, Exh. B; TS §§2.5, 11.3; cap table", "High", "Reconcile to the stock ledger and option ledger before closing. Correct the Recitals if needed."],
 ["8", "Valuation does not reconcile. $8.75 × 43,657,141 fully diluted shares = $382.0M, not the stated $365.0M post-money. $295.0M ÷ 35,657,142 pre-money fully diluted shares = $8.27 per share. The $17.0M gap is about 1.94M shares. The cap table attributes it to option-pool dilution, but the 1.5M unissued pool accounts for only $13.1M.", "SHA Recitals; TS §2.3; cap table, Summary and Fully Diluted tabs", "High", "Company and auditor to reconcile the pre-money share count and pricing before the Purchase Agreement capitalization representation is given."],
 ["9", "Cap table preemptive percentages are understated. The cap table uses a denominator of about 48.0M, which matches neither its own 43,657,141 total nor the SHA’s fully diluted base of 42,157,141. On the SHA definition, Brightfield is 11.52% (cap table 10.12%), Ridgeline 22.06% (19.37%), Aldersgate 5.42% (4.76%), and Helios 8.81% (7.74%).", "SHA §1.1 “Pro Rata Share,” Art. VII; cap table Fully Diluted tab", "High", "Correct the cap table. Confirm whether any Issuance Notice or allocation has already been sent using the wrong percentages."],
 ["10", "Founders’ Common is registrable and can drive demands. §6.1(c) adds 17.5M Founder shares, which are 46.5% of 37,657,141 registrable securities. The Founders alone exceed the 30% demand threshold. The TS covered only Preferred-conversion shares.", "SHA §§6.1, 6.2(a); TS §§6.1, 10", "High", "Confirm this is intended. If not, narrow §6.1(c) to Preferred-conversion shares."],
 ["11", "Budget approval is misdescribed and loosened. SHA §3.1(g) makes budget approval a Preferred-majority consent (10,078,571 shares) with a 110%-of-total test. The TS required a 10% line-item or 5% aggregate test. The Email says the budget needs a majority of “Preferred Directors” under “Section 5.3.” No such provision exists.", "SHA §§3.1(g), 8.1(c); TS §3.3(g); Email §IV", "High", "Correct the first post-closing board agenda. Decide whether to restore the TS budget test."],
 ["12", "SL survival conflicts with the SHA. The SL consent right survives an IPO and a Deemed Liquidation Event for as long as Brightfield holds any Series C (SL §8.9), while SHA §3.3(b) ends the Series C protections at an IPO. The SL uses three different Series C holding thresholds (1,000,000; 2,000,000; 500,000) for related rights.", "SL §§2.5, 3.6, 4, 8.9; SHA §3.3(b)", "Medium-High", "Align the sunset and thresholds, or document why they differ."],
 ["13", "Conflicting integration and amendment terms. SHA §10.4 supersedes contemporaneous agreements on the same subject matter and does not list the SL. SL §8.5 says the SHA and SL together are the entire agreement. SL §4.1 gives Brightfield an amendment veto, which conflicts with SHA §10.5(a) (amendments bind all Parties).", "SHA §§10.4, 10.5(a); SL §§4.1, 8.1, 8.5", "High", "Add an express cross-reference or carve-out in both documents, and confirm the SL is not superseded by SHA §10.4."],
 ["14", "Closing status and signatory. The Email reports Delaware filing confirmation at “2:15 PM EST today,” but the Email was sent at 06:47 UTC on Feb. 14 (1:47 AM EST). The Brightfield GP is named “Brightfield Capital GP III, LLC” in the SHA and SL but “Brightfield Capital Management III, LLC” in the TS.", "Email header and §I.1; SHA and SL signature pages; TS signature page", "Medium", "Verify the charter filing directly with the Delaware Secretary of State. Confirm the GP entity name and signing authority."],
], [0.3, 2.6, 1.5, 0.75, 1.95], status_col=3, size=8)

# ---------------- 3. Economics ----------------
doc.add_heading("3. Verified Economics and Capitalization", level=1)
para("Each stated figure was recomputed from its inputs. “Ties” means the stated figure equals the recomputation.", size=9)
table(["Item", "Stated", "Recomputed / basis", "Result"],
[
 ["Series C shares", "7,999,999", "4,857,142 + 2,285,714 + 857,143 = 7,999,999", "Ties"],
 ["Series C aggregate price", "$69,999,991.25", "7,999,999 × $8.75", "Ties"],
 ["Brightfield / Aldersgate / Helios", "$42,499,992.50 / $19,999,997.50 / $7,500,001.25", "Each = shares × $8.75", "Ties"],
 ["Series B aggregate", "$20,849,997.00", "5,957,142 × $3.50 (Ridgeline $10.85M + Helios $9.999997M)", "Ties"],
 ["Series A aggregate", "$7,750,000.00", "6,200,000 × $1.25", "Ties"],
 ["Total Preferred invested", "$98,599,988.25", "Sum of series", "Ties"],
 ["Post-money valuation", "$364,999,991.25", "$295,000,000 + $69,999,991.25", "Ties"],
 ["Post-money ÷ FD shares", "Cap table note: “~$8.36”", "$364,999,991.25 ÷ 43,657,141 = $8.36 (≠ $8.75 OIP)", "Does not tie (Issue 8)"],
 ["Pre-money ÷ pre-money FD shares", "$295.0M at $8.75", "$295.0M ÷ 35,657,142 = $8.27; implied shares at $8.75 = 33,714,286", "Does not tie (Issue 8)"],
 ["Fully diluted at $8.75", "Implied post $365.0M", "43,657,141 × $8.75 = $382.0M", "Does not tie (Issue 8)"],
 ["Deemed Liquidation 3.0x threshold", "$209,999,973.75", "3 × $69,999,991.25", "Ties"],
 ["Series C 60% approval threshold", "4,800,000 shares (rounded)", "60% × 7,999,999 = 4,799,999.4; Brightfield is 57,142 above", "Ties (Brightfield unilateral)"],
 ["Series C majority", "4,000,000", "50% + 1 of 7,999,999", "Ties (Brightfield unilateral)"],
 ["Preferred majority (as-converted)", "10,078,571", "Brightfield + Aldersgate + Helios = 10,857,141 (no Ridgeline needed); Ridgeline + any one other holder also carries", "Ties"],
 ["Common majority", "11,000,001", "Ramanathan + Xu 13.7M; Ramanathan + Vasquez 12.3M; Xu + Vasquez 9.0M (short without ~4.5M option-holder shares)", "Ties"],
 ["Common / Preferred / total basic", "22,000,000 / 20,157,141 / 42,157,141", "Sum", "Ties"],
 ["Fully diluted incl. unissued pool", "43,657,141", "42,157,141 + 1,500,000", "Ties"],
 ["Registrable securities", "37,657,141", "20,157,141 + 17,500,000 (Founders)", "Ties; Founders = 46.5%"],
 ["Demand threshold (30%)", "—", "11,297,142 shares; Founders alone hold 17,500,000", "Founders can initiate alone"],
 ["Market standoff floor (1% FD)", "—", "1% × 43,657,141 = 436,571 shares", "SHA §4.6"],
 ["Option pool", "6,000,000 = 4,500,000 + 1,500,000", "Sum", "Ties"],
 ["Founder lock-up end", "Aug. 15, 2026", "18 months from Feb. 15, 2025", "Ties"],
 ["Series C dividend (TS §2.7)", "8% = $0.70/share", "8% × $8.75", "Ties (charter not provided)"],
], [1.8, 1.7, 2.7, 0.9], status_col=3, size=8)

# ---------------- 4. SHA terms ----------------
doc.add_heading("4. Stockholder Agreement: Material Terms and Comparison to Term Sheet", level=1)
para("Status key: Consistent = matches TS. Deviation = differs from TS. Gap = TS term missing from SHA. Addition = SHA term not in TS. Issue = internal or cross-document problem.", size=8.5, italic=True)
W = [1.15, 2.05, 1.8, 0.85, 1.25]
H = ["Term", "SHA (section)", "Term sheet (section)", "Status", "Comment"]

doc.add_heading("4.1 Board, Governance, and Observers (Art. II)", level=2)
table(H, [
 ["Board size", "7 seats (§2.1)", "5 seats (§3.1)", "Deviation", "Adds CEO Director and a second Independent seat. Email says the TS had six seats. The TS says five."],
 ["Series C Director", "1; designated by majority of Series C; Thomas Whittaker (§2.1(a))", "Same (§3.1(a))", "Consistent", "Brightfield alone elects (60.71%)."],
 ["Series A Director", "1; majority of Series A; Samantha Cho (§2.1(b))", "Same (§3.1(b))", "Consistent", "Ridgeline holds 100% of Series A."],
 ["Common Directors", "2; majority of Common; Ramanathan and Xu (§2.1(c))", "Same (§3.1(c))", "Consistent", "Ramanathan + Xu hold 62.3% of Common. See CEO Director row."],
 ["CEO Director", "Seat held by sitting CEO; vacates automatically on CEO exit; filled by successor CEO, or left vacant until one is appointed (§§2.1(d), 2.2(c))", "Not in TS (§3.1)", "Deviation", "Ramanathan holds two seats. Her Common seat continues after she leaves the CEO role. Email flags this as open; no fix in the SHA."],
 ["Independent Directors", "2; mutually agreed by Series C Dir., Series A Dir., and CEO; seat stays vacant without agreement; initial: Dr. Anita Krishnamurthy and Robert Huang (§2.1(e))", "1; not an officer, employee, consultant, or Investor affiliate; mutually agreed by same three (§3.1(d))", "Deviation", "SHA drops TS independence restrictions. CEO has a veto and deadlock leaves the seat empty."],
 ["Quorum", "Majority of directors in office, including at least one Investor Director (§2.4(c))", "Not addressed", "Addition", "Investor directors can block quorum by staying away."],
 ["Meetings and notice", "Quarterly; special meetings called by CEO, Chair, or 2 directors; 5 business days’ notice (regular), 2 (special) (§2.4(a)–(b))", "Not addressed", "Addition", "—"],
 ["Board observers", "Aldersgate (Marcus Ellenbogen) and Helios (David Okafor) named as observers (§2.3)", "Brightfield only; ends at Qualified IPO (§3.2)", "Deviation", "TS did not contemplate these observers. Email asks whether Aldersgate and Helios will designate, though the SHA already names them."],
 ["Committees", "Audit and Compensation committees must include an Independent Director (§2.5)", "Not addressed", "Addition", "—"],
 ["D&O insurance", "At least $5M per occurrence while any Investor holds Preferred (§2.6(b))", "Not addressed", "Addition", "Confirm the policy is bound at closing."],
 ["Director and observer expenses", "Reimbursed (§2.6(a))", "Not addressed", "Addition", "—"],
], W, status_col=3, size=8)

doc.add_heading("4.2 Protective Provisions (Art. III)", level=2)
table(H, [
 ["General Preferred consent", "Majority of all Preferred, as-converted, for items (a)–(i) (§3.1)", "Same concept (§3.3)", "Consistent", "Itemized differences below."],
 ["Debt", ">$5M aggregate, excluding up to $3M equipment financing (§3.1(f))", "Same, plus Series C Director affirmative vote for debt over the threshold (§3.3(f))", "Deviation", "Series C Director vote is dropped from the SHA."],
 ["Budget", "Approve budget; material deviation = total expenditure >110% (§3.1(g))", "Approve budget; material deviation = >10% of any line item or >5% of aggregate (§3.3(g))", "Deviation", "SHA drops the line-item test and makes the aggregate test looser."],
 ["Product lines", "Change principal business or enter a materially different business (§3.1(h))", "Also discontinuing a material product line or service (§3.3(h))", "Deviation", "Discontinuance is not covered."],
 ["Redemptions", "Repurchase at cost or lower of cost and FMV on termination; ROFR-based repurchases (§3.1(e))", "Unvested shares at cost only (§3.3(e))", "Deviation", "Broader carve-out in SHA."],
 ["Agreements to act", "Only the DLE clause expressly covers “enter into any agreement” (§3.1(i))", "Covers any agreement to do each listed act (§3.3(j))", "Gap", "Add a general clause."],
 ["Series C approval threshold", "60% of Series C, separate class, while ≥2,000,000 Series C outstanding (§3.2)", "50% proposed; “subject to further negotiation” (§3.4 note)", "Deviation", "See Issue 2. Brightfield at 60.71%."],
 ["Series C 3.0x DLE test", "Aggregate consideration including escrow and contingent, at face; threshold $209,999,973.75 (§3.2(a))", "Same threshold (§3.4(a))", "Consistent", "Drag-along carve-out (§5.1(b)) values the same consideration at Board FMV. See §4.4."],
 ["Down round", "Any equity issued below $8.75, with no carve-out (§3.2(b))", "Excludes Board-approved equity plan issuances (§3.4(b))", "Deviation", "Option grants below $8.75 would need Series C 60% consent. Conflicts with §7.1(a) and TS §11.3."],
 ["Board size cap", "No more than 7 (§3.2(c))", "No more than the §3.1 size, which was 5 (§3.4(c))", "Deviation", "The cap now equals the current size, so any expansion needs Series C consent."],
 ["Related-party transactions", "Over $250,000 in any 12 months, Series C 60% (§3.2(d))", "Same (§3.4(d))", "Consistent", "SHA’s “Related Party” includes any holder of more than 5% of any class, which captures each Investor."],
 ["Sunset: General", "Ends at IPO (SHA definition) or when no Preferred remains (§3.3(a))", "Runs for so long as Preferred is outstanding; no IPO sunset", "Deviation", "IPO definition issue (Issue 5)."],
 ["Sunset: Series C", "Ends at IPO, if fewer than 2,000,000 Series C remain, or on 60% Series C consent (§3.3(b))", "No sunset stated", "Deviation", "Brightfield alone can end these protections (Issue 2)."],
], W, status_col=3, size=8)

doc.add_heading("4.3 Transfer Restrictions (Art. IV)", level=2)
table(H, [
 ["General restriction", "Transfers only in compliance with Art. IV; noncompliant transfers void (§4.1)", "Same concept (§4.1 TS)", "Consistent", "—"],
 ["Company ROFR", "30 days from Transfer Notice (§4.2(b))", "30 days (§4.1)", "Consistent", "—"],
 ["Investor ROFR", "15 days after Company period; pro rata on Investor FD ownership (§4.2(c))", "15 days; pro rata on FD basis (§4.1)", "Consistent", "—"],
 ["Completion window", "90 days after the Investor/co-sale period; price not below notice price (§4.2(d))", "Not addressed", "Addition", "—"],
 ["Co-sale (tag-along)", "Founder transfers. Investor pro rata = Common held by Investor ÷ (Investor + Founder) Common, as-converted (§4.3(a)). Notice within 5 business days; 15 days to elect (§4.3(b))", "Pro rata on fully diluted basis; 15 days from notice (§4.2)", "Deviation", "The formula assumes Investors hold Common. They hold only Preferred, so the formula is undefined. Redraft on an FD basis."],
 ["Founder lock-up", "18 months to Aug. 15, 2026; covers all Equity Securities held by Founders (§4.4)", "18 months from Closing (§4.3)", "Consistent", "—"],
 ["Permitted transfers", "(a) Founder to Immediate Family Member or estate-planning vehicle; (b) Investor to Affiliate. Conditions: Exh. C joinder, prior notice, securities-law compliance (§4.5)", "(a) any stockholder to family; (b) trusts; (c) Investor to affiliate; joinder “acceptable to Company and Lead Investor” (§4.4)", "Deviation", "Family-transfer exemption is limited to Founders. Joinder form is fixed (Exh. C) instead of approved by the Lead Investor."],
 ["Market standoff", "180 days after IPO prospectus, on request; applies only to Stockholders holding 1%+ FD (§4.6)", "180 days; “apply equally to all stockholders” (§4.5)", "Deviation", "Floor excludes holders below 436,571 shares. Compounds Issue 6."],
], W, status_col=3, size=8)

doc.add_heading("4.4 Drag-Along (Art. V)", level=2)
table(H, [
 ["Approval triggers", "DLE approved by (i) Board majority, (ii) majority of Preferred, (iii) majority of Common (§5.1(a))", "Same (§5)", "Consistent", "—"],
 ["Who is bound", "“Each Stockholder,” meaning Parties only (§§4.1, 5.1)", "“All stockholders” (§5)", "Deviation", "Option holders are not Parties (Issue 6)."],
 ["Obligations", "Vote and consent; waive appraisal; sign ancillary documents; take further actions (§5.1(a)(1)–(4))", "Vote; waive dissenters’ rights; take actions (§5)", "Consistent", "SHA adds ancillary-document signing."],
 ["3.0x Series C exemption", "At 3.0x or more, no separate Series C 60% consent (§5.1(b)); escrow and contingent consideration valued at Board’s good-faith FMV", "No such exemption", "Issue", "Board valuation conflicts with §3.2(a), which counts that consideration at face. The Board could value it down to reach 3.0x."],
 ["Below 3.0x", "60% Series C consent required; drag not effective until obtained (§5.1(c))", "Series C consent below 3.0x at 50% (§3.4(a))", "Deviation", "60% vs. 50%."],
 ["Conditions to drag", "Pro rata allocation per charter (§5.2(a)); equal treatment (§5.2(b)); reps limited to title, authority, liens (§5.2(c)); indemnity capped at lesser of pro rata share of an “aggregate indemnification cap” or net proceeds (§5.2(d))", "None", "Addition", "Protective of holders. §5.2(d) refers to an aggregate cap that is not set anywhere. If none is set, the cap is indeterminate."],
], W, status_col=3, size=8)

doc.add_heading("4.5 Registration Rights (Art. VI)", level=2)
table(H, [
 ["Registrable Securities", "Preferred-conversion shares, dividend shares, and Founders’ Common; 37,657,141 (§6.1)", "Preferred-conversion shares and dividend shares only (§10)", "Deviation", "Adds 17.5M Founder shares (Issue 10)."],
 ["Demand registration", "After earlier of Feb. 15, 2028 or 180 days post-IPO; 30% of Registrable Securities; up to 2 (§6.2(a)–(b))", "Same; $15M net minimum (§6.1)", "Consistent", "SHA minimum is $15M gross (§6.2(c)), which is looser."],
 ["Demand deferral", "Up to 90 days, once in any 12 months (§6.2(e))", "Not addressed", "Addition", "—"],
 ["S-3 registration", "10%; 2 per 12 months; $5M gross minimum; unlimited otherwise (§6.4)", "10%; 2 per 12 months; $5M net minimum (§6.3)", "Consistent", "Gross vs. net minimum."],
 ["Piggyback", "20-day notice; 10-day election; cutback order: Company, then demand holders, then pro rata (§6.3)", "Same priorities (§6.2)", "Consistent", "—"],
 ["Registration expenses", "Company pays all costs, including one holder counsel up to $50,000 per registration (§6.5)", "Company pays; excludes underwriting, commissions, transfer taxes; no holder counsel (§6.4)", "Deviation", "Adds a Company-paid holder-counsel fee."],
 ["Lock-up", "7 days before to 90 days after, on request (§6.6)", "Same window; limited to holders given a chance to participate (§6.5)", "Deviation", "Participation limit dropped."],
 ["Indemnification", "Company indemnifies holders; holders indemnify Company, capped at net proceeds (§6.7)", "Not addressed", "Addition", "—"],
 ["Termination", "Earlier of 5th anniversary of IPO or Rule 144 freedom (§6.8)", "Not addressed", "Addition", "—"],
], W, status_col=3, size=8)

doc.add_heading("4.6 Preemptive Rights (Art. VII)", level=2)
table(H, [
 ["Major Investor", "Holds 1,000,000+ Preferred, affiliates aggregated (§§1.1, 10.12); Brightfield, Ridgeline, Aldersgate, Helios (§7.3)", "Same (§10)", "Consistent", "—"],
 ["Issuance notice", "At least 20 days before issuance (§7.2(a))", "At least 15 days before closing (§8)", "Deviation", "Longer notice favors Investors."],
 ["Exercise periods", "15 days to elect; 10-day over-allotment (§7.2(b)–(c))", "Same (§8)", "Consistent", "—"],
 ["Exclusions", "Board-approved option plans (with an Independent Director vote); Board-approved strategic deals up to 2%; conversions; existing options and warrants; splits; equity issued with approved debt financing (§7.1(a)–(f))", "Option plans; strategic up to 2%; conversions; options; splits (§8)", "Deviation", "Debt-linked equity exclusion (§7.1(e)) is not in the TS."],
 ["Pro rata share", "Holdings ÷ FD outstanding (§1.1)", "“Fully diluted” (§8)", "Issue", "Cap table understates Pro Rata percentages (Issue 9)."],
 ["Termination", "On IPO or Agreement termination (§7.4)", "Not addressed", "Issue", "Depends on IPO definition (Issue 5)."],
], W, status_col=3, size=8)

doc.add_heading("4.7 Information Rights (Art. VIII)", level=2)
table(H, [
 ["Audited annual", "Within 120 days; GAAP; Aldermere & Thatch, P.C. (§8.1(a))", "Same (§7(a))", "Consistent", "—"],
 ["Quarterly", "Q1–Q3 within 45 days (§8.1(b))", "Same (§7(b))", "Consistent", "—"],
 ["Budget", "At least 30 days before fiscal year, Board-approved (§8.1(c))", "Same; “reasonably acceptable to the Board” (§7(c))", "Consistent", "—"],
 ["Inspection", "5 business days’ notice (§8.1(d))", "Reasonable notice (§7(d))", "Consistent", "—"],
 ["Confidentiality", "Major Investors bound (§8.2)", "Not addressed", "Addition", "—"],
 ["Termination", "At IPO (§8.3)", "At Qualified IPO (§7)", "Deviation", "Issue 5."],
], W, status_col=3, size=8)

doc.add_heading("4.8 Voting (Art. IX)", level=2)
table(H, [
 ["Voting covenant", "Vote to elect and keep the Board as constituted (§9.1)", "Same (§9)", "Consistent", "—"],
 ["Irrevocable proxy", "To the Company and any officer the Board designates, on failure to vote (§9.2)", "Not addressed", "Addition", "A management-controlled proxy over investor shares. Confirm scope and enforceability."],
 ["Termination", "IPO; DLE; or consent of Company, Preferred majority, and Common majority (§9.3)", "Same triggers (§9)", "Consistent", "IPO definition (Issue 5)."],
], W, status_col=3, size=8)

doc.add_heading("4.9 General Provisions (Art. X) and Key Definitions", level=2)
table(H, [
 ["Governing law and forum", "Delaware; exclusive Court of Chancery, with fallbacks (§§10.1–10.2)", "Delaware (§11.5)", "Consistent", "Fallback order differs from SL §8.4."],
 ["Amendments: general", "Company + majority of Preferred + majority of Common (§10.5(a))", "Same (§11.4)", "Consistent", "—"],
 ["Amendments: Series C", "60% Series C required for §3.2, §5.1(b), §5.1(c), and defined terms (§10.5(b))", "50% of Series C for any provision specifically relating to Series C rights (§11.4)", "Deviation", "Narrower scope, higher threshold."],
 ["Entire agreement", "Supersedes Sept. 15, 2023 IRA, Voting, ROFR/Co-Sale (Recitals, §10.4). Side letter not referenced.", "Single omnibus document contemplated (§11.1(ii))", "Issue", "See Issue 13. Confirm no June 2021 Series A investor-rights agreement survives."],
 ["Waiver", "Written and signed by the waiving Party (§10.5(c))", "—", "Consistent", "—"],
 ["Expenses", "Each Party bears its own, except §2.6(a) and §6.5 (§10.13)", "Company reimburses Calloway Prichard (≤$75K) and Kensington Whitmore (≤$25K) at Closing; binding (§11.8)", "Gap", "Not in SHA. Confirm in funds flow."],
 ["Deemed Liquidation Event", "(i) merger with under 50% retained voting power; (ii) sale, lease, or exclusive license of all or substantially all assets; (iii) exclusive irrevocable license of all or substantially all IP (§1.1)", "(iii) exclusive license transferring “substantial value” of IP (§10)", "Deviation", "SHA’s IP prong is narrower."],
 ["IPO", "Underwritten primary offering with $50M+ gross proceeds; no price test (§1.1)", "Qualified IPO: $75M+ gross and $17.50+ per share (§10)", "Deviation", "Issue 5."],
 ["Related Party", "Director or officer; holder of more than 5% of any class; affiliates and family (§1.1)", "Holder of more than 5% of outstanding capital stock (§10)", "Deviation", "Minor; captures every Investor."],
 ["Fully Diluted", "Outstanding plus as-converted Preferred plus all options and warrants; excludes unissued pool (§1.1)", "Not defined", "Addition", "Cap table FD tab uses a different base (Issue 9)."],
], W, status_col=3, size=8)

doc.add_heading("4.10 Terms Outside the SHA (Charter Not Provided)", level=2)
table(["Term", "TS provision", "Status", "Comment"],
[
 ["Conversion", "1:1 at holder option; automatic conversion at Qualified IPO or on Series C majority consent (§2.6)", "Not verifiable", "Charter controls. Confirm the auto-conversion trigger."],
 ["Dividends", "8% non-cumulative ($0.70/share), when declared; no Common dividends until equivalent preferred dividends (§2.7)", "Not verifiable", "No dividends declared to date (TS)."],
 ["Liquidation", "Non-participating; stacked: Series C 1.0x first, then Series B 1.0x, then Series A 1.0x; remainder as-converted (§2.8)", "Not verifiable", "SHA is silent. Confirm the stack and the seniority of Series C over B and A."],
 ["Authorized preferred", "Not stated in TS; Email says Restated Certificate authorizes Series A, B, and C", "Not verifiable", "Cap table shows authorized equals outstanding for each series, so no headroom."],
], [1.2, 3.0, 1.0, 1.9], status_col=2, size=8)

# ---------------- 5. Side letter ----------------
doc.add_heading("5. Brightfield Side Letter: Terms and Issues", level=1)
table(["Provision", "Summary", "Assessment"],
[
 ["§1 Definitions", "“Series C Specific Protective Provisions” = SHA §§5.2–5.5 (items (i)–(iv)). “Board” = SHA Article III.", "High. Wrong cross-references (should be §3.2 and Art. II). The four items match SHA §3.2(a)–(d) in substance."],
 ["§2.1 Monthly financials", "Unaudited GAAP statements within 30 days of month-end; auditor not required to review. Brightfield only.", "Medium. Not in SHA or TS. Information asymmetry. Cross-reference to “Section 7.1” should be §8.1."],
 ["§2.2 Monthly narrative", "CEO or CFO narrative: developments, KPIs, headcount (147), budget comparison, cash runway.", "Medium. New. Brightfield only."],
 ["§2.3 Board materials", "Copies of all quarterly Board materials, at the same time as directors.", "Medium. Overlaps the observer right."],
 ["§2.5 Termination", "Ends at IPO or when Brightfield holds fewer than 1,000,000 Series C.", "Medium. Threshold differs from §3.6 (2,000,000) and §8.9(d) (500,000)."],
 ["§3.1–3.2 Observer", "One non-voting observer (not Whittaker), plus committee observer rights. In addition to Brightfield’s Series C Director.", "High. TS gave Brightfield one observer. SHA §2.3 also gives Aldersgate and Helios observers. Cross-reference “§3.1(a)” should be §2.1(a). Feeds the MFN (§5)."],
 ["§3.3 Exclusions", "Only privilege or direct conflict; narrow and issue-specific; good faith.", "Medium. Narrower than SHA §2.3 (advice of counsel, bona fide conflict). Favors Brightfield; Aldersgate and Helios may ask for parity."],
 ["§3.5 Expenses", "Reimbursement of travel for Board and committee meetings.", "Low. Duplicates SHA §2.6(a)."],
 ["§3.6 Termination", "Ends at IPO or when Brightfield holds fewer than 2,000,000 Series C.", "Medium. See §2.5 and §8.9(d) thresholds."],
 ["§4.1–4.3 Amendment consent", "Brightfield’s personal consent required for any amendment, waiver, or termination of “Sections 5.2–5.5” (SHA), “notwithstanding §11.5.” Stated to be in addition to any Series C vote.", "High. Wrong provisions (Issue 1). Conflicts with SHA §10.5(a) (Issue 13). The SHA does not disclose the veto to other Investors. Creates a second amendment gate."],
 ["§4.2 Scope", "Covers reducing the 60% threshold, changing defined terms (DLE, OIP, Related Party), adding carve-outs, narrowing protections, and altering remedies.", "High. Same wrong cross-references. Once corrected, the scope items reach terms defined in SHA Art. I (DLE, OIP, Related Party), which is the intended reach."],
 ["§4.3 Acknowledgments", "Investment made in reliance; irreparable harm; specific performance.", "Low."],
 ["§5 MFN", "Notice to Brightfield within 5 business days of any more favorable arrangement with another stockholder (SL, SHA, or similar); 15-day election; excludes a new lead investing $25M+ and standard registration rights on the same terms.", "High. The SHA’s Aldersgate and Helios observer grants may already trigger notice at signing. The MFN covers future financings too."],
 ["§5.4 Company rep", "No undisclosed side letter or IRA with any other stockholder, Series C or prior.", "Medium. Confirm the Aldersgate and Helios observer arrangements and the 2021 and 2023 agreements. None are in the file."],
 ["§6 Reps", "Mutual authority, enforceability, no conflict with charter, bylaws, or material agreements.", "Low. Company rep (§6.1(c)) is inaccurate if the SL conflicts with SHA §10.5(a)."],
 ["§7.1 Confidentiality", "Confidential, with exceptions for advisers, LPs, auditors, law, and transferees.", "Low."],
 ["§7.2 Non-disclosure to other investors", "Company will not voluntarily disclose SL terms to Ridgeline, Aldersgate, Helios, or any other stockholder, except as required by law or by MFN.", "Medium-High. Concealment from other Major Investors on governance and information terms. Interacts with the MFN."],
 ["§8.1 Relationship", "SL controls as between Company and Investor; does not amend the SHA among all Parties.", "High. Contradicted by §4.1, which is an amendment veto."],
 ["§8.2 Assignment", "Affiliates or transferee of all (not less than all) Series C; joinder required.", "Low. Note the “all but not less than all” limit differs from SHA §4.5."],
 ["§8.4 Disputes", "Per SHA §11.8, then any federal or state court in Wilmington.", "Medium. §11.8 should be §10.2. The fallback courts differ from SHA §10.2 (Superior Court, then D. Del.)."],
 ["§8.5 Entire agreement", "SL, SHA, SPA, and charter are the entire agreement with Investor.", "High. Conflicts with SHA §10.4 (Issue 13)."],
 ["§8.8 Notices", "Company counsel listed with no address. Other notices per SHA §10.3.", "Low."],
 ["§8.9 Termination", "On Qualified IPO (charter definition, not provided), DLE, mutual agreement, or Brightfield holding under 500,000 Series C. §4 survives while Brightfield holds any Series C; not ended by IPO or DLE.", "High. Post-IPO veto over amendments to provisions that the SHA ends at IPO (Issue 12)."],
], [1.35, 3.0, 2.75], size=8)

# ---------------- 6. Cap table ----------------
doc.add_heading("6. Capitalization Table Reconciliation", level=1)
para("Pro rata (SHA basis) = holdings ÷ 42,157,141 (SHA “Fully Diluted” base: outstanding Common plus as-converted Preferred, excluding the unissued 1,500,000 pool). “Cap table preemptive %” is the figure shown on the cap table’s Fully Diluted tab.", size=8.5, italic=True)
table(["Holder", "Common", "Preferred", "SHA pro rata", "Cap table %", "Governance role (SHA)"],
[
 ["Dr. Priya Ramanathan", "8,500,000", "—", "20.16%", "17.70% (FD col.)", "Common Director + CEO Director (two seats)"],
 ["Dr. James Xu", "5,200,000", "—", "12.33%", "10.83% (FD col.)", "Common Director"],
 ["Elena Vasquez", "3,800,000", "—", "9.01%", "7.91% (FD col.)", "None"],
 ["Option holders (not Parties)", "4,500,000", "—", "10.67%", "9.37% (FD col.)", "None; not bound (Issue 6)"],
 ["Brightfield", "—", "4,857,142 Series C", "11.52%", "10.12%", "Series C Director (60.71% of Series C)"],
 ["Ridgeline", "—", "6,200,000 A + 3,100,000 B = 9,300,000", "22.06%", "19.37%", "Series A Director (100% of Series A)"],
 ["Aldersgate", "—", "2,285,714 Series C", "5.42%", "4.76%", "Observer (SHA §2.3)"],
 ["Helios", "—", "2,857,142 B + 857,143 C = 3,714,285", "8.81%", "7.74%", "Observer (SHA §2.3)"],
 ["Total", "22,000,000", "20,157,141", "100%", "—", "Board: 7 seats, 6 individuals"],
], [1.5, 0.9, 1.6, 0.85, 1.05, 1.2], size=8)
para("Defects in the cap table:", bold=True, after=2)
bullets([
 "The workbook is all hard-coded values. Nothing can be audited by formula.",
 "Fully Diluted percentages use a denominator of about 48.0M. The workbook’s own total is 43,657,141, so every FD column is misstated.",
 "The Summary tab’s Fully Diluted column shows Founders at 36.46%; on 43,657,141 the figure is 40.09%. Series C is shown at 16.66% against 18.32%.",
 "The implied-price note attributes the $8.36 vs. $8.75 gap to option-pool dilution. The pool explains $13.1M of the $17.0M gap (Issue 8).",
 "The Summary tab says “Prepared by Hawthorne, Garrett & Solis LLP.” The Email says it was prepared by Aldermere & Thatch, P.C. and reviewed by company counsel.",
 "The cap table lists the 4.5M option shares as both outstanding Common and “issued options (as-exercised).” The stock and option ledgers must confirm which (Issue 7).",
])
para("Voting thresholds on the cap table, recomputed:", bold=True, after=2)
table(["Threshold", "Required", "Who can carry it (per cap table)"],
[
 ["Common majority (drag, Common consent, amendments)", "11,000,001 of 22,000,000", "Ramanathan + Xu (13.7M) or Ramanathan + Vasquez (12.3M). Xu + Vasquez (9.0M) need option holders (13.5M total)."],
 ["Preferred majority (as-converted)", "10,078,571 of 20,157,141", "Ridgeline + any one other holder; or Brightfield + Aldersgate + Helios (10.86M). Ridgeline alone (46.1%) cannot."],
 ["Series C majority (Series C Director; general Series C action)", "4,000,000 of 7,999,999", "Brightfield alone (60.71%)."],
 ["Series C 60% (protective provisions, §10.5(b) amendments, termination)", "4,800,000 of 7,999,999", "Brightfield alone (57,142 shares above). Aldersgate + Helios (39.29%) cannot block."],
 ["Demand registration (30% of Registrable)", "11,297,142 of 37,657,141", "Founders alone (17.5M, 46.5%). Ridgeline alone (24.7%) cannot."],
], [2.3, 1.7, 3.1], size=8)

# ---------------- 7. Email ----------------
doc.add_heading("7. Closing Checklist Email: Discrepancies", level=1)
table(["Email statement", "What the documents show", "Severity"],
[
 ["Original term sheet dated “December 2024”", "TS is dated November 18, 2024.", "Low"],
 ["TS contemplated a six-member board with two independents", "TS §3.1 provides five seats with one Independent Director.", "Medium"],
 ["CEO Director added Feb. 12; approved by all parties", "Documents show the change from five to seven seats but no record of approval by the Series C or Preferred holders, or of charter authorization for seven seats. See Issue 4.", "High"],
 ["CEO Director seat set out at “Section 3.1(e)”", "CEO Director is SHA §2.1(d); succession is §2.2(c).", "Low"],
 ["Board observers under “Section 4.7”; Aldersgate and Helios asked whether they will designate", "Observers are SHA §2.3. SHA already names Marcus Ellenbogen (Aldersgate) and David Okafor (Helios).", "Medium"],
 ["Independent directors “mutually agreed upon by the other directors”", "SHA §2.1(e): by Series C Director, Series A Director, and CEO. The Email’s description omits the CEO’s role and the Investor-director mechanics.", "Low"],
 ["First-meeting budget approval by majority of “Preferred Directors” under “Section 5.3”", "No Preferred Directors concept exists. Budget approval is a Preferred-stockholder consent under SHA §3.1(g). No §5.3 exists.", "High"],
 ["Delaware filing confirmed at 2:15 PM EST “today”", "Email is timestamped 06:47 UTC Feb. 14 (1:47 AM EST). The stated confirmation time is later than the send time.", "Medium"],
 ["Restated Certificate authorizes 50M Common and A, B, C Preferred", "No preferred authorized numbers given. Cap table shows authorized equal to outstanding per series.", "Low"],
 ["Post-closing cap table due within 5 business days “under Section 6.2 of the Purchase Agreement”", "Purchase Agreement not provided. Cannot verify.", "Not verifiable"],
 ["Ridgeline counsel: Jonathan Park, jpark@kensingtonwhitmore.com", "SHA §10.3 lists Michael Torres, mtorres@kensingtonwhitmore.com.", "Low"],
 ["Email domains for Brightfield, Aldersgate, Helios, and Hawthorne", "SHA §10.3 uses brightfieldcap.com, crestviewhealth.com, heliosbio.com, and hgslaw.com. Email uses brightfieldcapital.com, crestviewhif.com, heliosbiocapital.com, and hawthornegarsol.com. A notice to a wrong address may be ineffective under §10.3(d).", "Medium"],
 ["Hawthorne address: One Federal Street, Suite 3600", "SHA §10.3 copy address: One International Place, Suite 3500.", "Low"],
], [2.3, 3.8, 1.0], status_col=2, size=8)

# ---------------- 8. Cross-references ----------------
doc.add_heading("8. Cross-Reference and Drafting Errors", level=1)
table(["Document", "Provision", "Says", "Should refer to / issue"],
[
 ["SL", "§1 “Series C Specific Protective Provisions”", "SHA §§5.2–5.5", "SHA §3.2 (and §§5.1(b)–(c), 10.5(b))"],
 ["SL", "§1 “Board”", "Article III", "Article II (§2.1)"],
 ["SL", "§§2.1, 2.4", "SHA §7.1 (information)", "SHA Art. VIII (§8.1)"],
 ["SL", "§3.1", "SHA §3.1(a) (Series C Director)", "SHA §2.1(a)"],
 ["SL", "§4.1", "“Section 11.5” of the SHA", "No such section; amendments are §10.5"],
 ["SL", "§4.2(a)–(e)", "Sections 5.2–5.5", "As for §1"],
 ["SL", "§8.4", "SHA §11.8 (disputes)", "SHA §10.2"],
 ["SL", "§8.9(a), SL §§2.5, 3.6", "“Qualified IPO” (charter); “IPO” (SHA)", "Single defined term; charter not provided"],
 ["SL", "§8.5", "SHA, SPA, charter as entire agreement", "SHA §10.4 omits SL (Issue 13)"],
 ["SHA", "§2.1(e) vs. Email", "Two Independents (SHA) vs. one (TS)", "TS §3.1(d)"],
 ["SHA", "§5.2(d)", "“aggregate indemnification cap applicable to all stockholders”", "Undefined. No such cap in SHA."],
 ["SHA", "§4.6", "“Stockholder” (Parties only)", "Option holders excluded (Issue 6)"],
 ["SHA", "§1.1 “Investor Director”", "Used in §2.4(c) without a definition", "Define or use “Series C or Series A Director”"],
 ["SHA", "§6.1(c)", "Founders’ Common “Registrable”", "Unlike TS §10 (Issue 10)"],
 ["SHA", "§3.3(b)(iii)", "Series C consent to terminate", "Brightfield-only; consider conforming to §10.5(b)"],
 ["Email", "“Section 3.1(e),” “4.7,” “5.3”", "CEO Director, observers, budget", "§§2.1(d)–2.2(c), 2.3, 3.1(g) / 8.1(c)"],
], [0.7, 1.9, 2.2, 2.3], size=8)

# ---------------- 9. Next steps ----------------
doc.add_heading("9. Recommended Next Steps", level=1)
para("Before signing (February 15):", bold=True, after=2)
numbered([
 "Conform SL cross-references (§§1, 3.1, 4.1–4.2, 8.4, 8.9) and resolve the §8.5 and SHA §10.4 integration conflict (Issues 1 and 13).",
 "Confirm the Series C threshold (60% vs. 50%) and Brightfield’s unilateral position in writing from Aldersgate and Helios (Issue 2).",
 "Reconcile the 22,000,000 Common count and option status to the stock and option ledgers (Issue 7).",
 "Reconcile pre-money share count and pricing to the $295M pre-money and $365M post-money (Issue 8). Correct the cap table’s FD and preemptive percentages (Issue 9).",
 "Confirm the 7-seat board is authorized by the charter and address dual-director counting for quorum and voting thresholds (Issue 4).",
 "Verify the Delaware filing and the Brightfield GP entity and signing authority (Issue 14). Verify notice addresses and email domains (Section 7).",
 "Decide whether the Founders’ Common is registrable (Issue 10) and whether the IPO definition should be conformed to the TS (Issue 5).",
])
para("Before or immediately after closing:", bold=True, after=2)
numbered([
 "Analyze and, if needed, give MFN notice under SL §5 (Issue 3). Decide the disclosure position under SL §7.2.",
 "Obtain joinders or stock-plan agreements for option holders (Issue 6).",
 "Confirm the Series C 3.0x and drag-along valuation standard (SHA §5.1(b) vs. §3.2(a)) and an aggregate indemnity cap for §5.2(d).",
 "Correct the first post-closing board agenda: budget approval is a Preferred-majority consent under §3.1(g), not a Preferred Director vote (Issue 11).",
 "Confirm the TS §11.8 expense reimbursements ($75K Calloway Prichard; $25K Kensington Whitmore) are in the funds flow, and whether any placement agent fee is owed to Northbridge (not quantified in any document).",
 "Obtain the Restated Certificate, Purchase Agreement, prior investor agreements, and any Aldersgate or Helios observer letters to verify the items marked “Not verifiable.”",
 "Schedule the open CEO-seat succession question from the Email for the first post-closing board meeting, and draft a clarifying amendment (SHA §§2.1(d), 2.2(c)).",
])
para("This document is an issues summary for review by responsible counsel. It does not constitute a legal opinion, and conclusions that depend on the Restated Certificate or the Purchase Agreement are flagged as not verifiable.", italic=True, size=8.5)

doc.save(OUT)
print("saved", OUT)
