from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(8)
st.paragraph_format.line_spacing = 1.12

for s in doc.sections:
    s.top_margin = Inches(0.9); s.bottom_margin = Inches(0.9)
    s.left_margin = Inches(1); s.right_margin = Inches(1)

C = WD_ALIGN_PARAGRAPH.CENTER
J = WD_ALIGN_PARAGRAPH.JUSTIFY

def para(text='', bold=False, italic=False, align=None, size=None, space_after=None,
         space_before=None, underline=False, indent=None, color=None):
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None: p.paragraph_format.space_before = Pt(space_before)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    if text:
        r = p.add_run(text); r.bold=bold; r.italic=italic; r.underline=underline
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    return p

def rich(parts, align=None, space_after=None, space_before=None, indent=None, size=None):
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None: p.paragraph_format.space_before = Pt(space_before)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    for t in parts:
        text=t[0]; b=t[1] if len(t)>1 else False
        i=t[2] if len(t)>2 else False; u=t[3] if len(t)>3 else False
        r=p.add_run(text); r.bold=b; r.italic=i; r.underline=u
        if size: r.font.size=Pt(size)
    return p

def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14); p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text); r.bold=True; r.font.size=Pt(12.5)
    r.font.color.rgb = RGBColor(0x1F,0x3A,0x5F)
    return p

def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.bold=True; r.font.size=Pt(11)
    return p

def bullet(text, bold_lead=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    if bold_lead:
        r=p.add_run(bold_lead); r.bold=True
    p.add_run(text)
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear')
    shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexcolor)
    tcPr.append(shd)

def set_cell(cell, text, bold=False, size=9.5, align=None, color=None):
    cell.text=''
    p=cell.paragraphs[0]
    p.paragraph_format.space_after=Pt(2); p.paragraph_format.space_before=Pt(2)
    if align is not None: p.alignment=align
    r=p.add_run(text); r.bold=bold; r.font.size=Pt(size)
    r.font.name='Times New Roman'
    if color: r.font.color.rgb=color

# ================= HEADER =================
para("PRIVILEGED AND CONFIDENTIAL \u2014 ATTORNEY WORK PRODUCT", bold=True, align=C, size=9, space_after=2)
para("PRIVILEGED AND CONFIDENTIAL", bold=True, align=C, size=9, space_after=14)

para("MEMORANDUM", bold=True, align=C, size=15, space_after=12)

# Header table
t = doc.add_table(rows=5, cols=2)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.columns[0].width = Inches(1.1); t.columns[1].width = Inches(5.4)
rows = [
    ("TO:", "Catherine Whitford, Partner, Thorncastle & Ayers LLP"),
    ("FROM:", "James Restrepo, Associate, Thorncastle & Ayers LLP"),
    ("DATE:", "July 17, 2025"),
    ("RE:", "Meridian Bioworks, Inc. \u2014 Series B Preferred Stock Financing: Closing Issues Affecting the Officer's Closing Certificate and Closing Conditions"),
    ("CLOSING:", "July 18, 2025, 10:00 a.m. Eastern Time"),
]
for i,(a,b) in enumerate(rows):
    set_cell(t.rows[i].cells[0], a, bold=True, size=10)
    set_cell(t.rows[i].cells[1], b, size=10)
    t.rows[i].cells[0].width=Inches(1.1); t.rows[i].cells[1].width=Inches(5.4)

para("", space_after=6)

# ================= 1. PURPOSE =================
h1("1.  Purpose and Scope")
rich([("This memorandum identifies and analyzes the issues that must be resolved before the Company can "
       "deliver an unqualified Officer's Closing Certificate and satisfy the conditions to closing under "
       "Section 6.1 of the Series B Preferred Stock Purchase Agreement, dated as of July 11, 2025 (the ", False),
      ("\u201cSPA\u201d", False), ("), among Meridian Bioworks, Inc. (the ", False), ("\u201cCompany\u201d", False),
      (") and Cascadia Growth Ventures, Redpine Capital Partners, and Apex Horizons Fund II, L.P. (collectively, "
       "the ", False), ("\u201cInvestors\u201d", False),
      ("). It is based on the SPA, the Disclosure Schedules, the draft Restated Charter, the July 10, 2025 "
       "board resolutions, the closing checklist, the capitalization table, and the July 17, 2025 post-signing "
       "events memorandum.", False)], align=J)

rich([("The issues are presented in order of severity. ", False),
      ("Section 2", True), (" addresses a hard blocker that must be corrected before closing. ", False),
      ("Section 3", True), (" addresses issues that require a decision, disclosure, or qualification. ", False),
      ("Section 4", True), (" addresses documentation and consistency items to be cleaned up. ", False),
      ("Section 5", True), (" sets out recommended next steps.", False)], align=J)

# ================= 2. EXECUTIVE SUMMARY =================
h1("2.  Executive Summary")
rich([("The transaction is closeable, but it cannot close on the current paper without correction. One issue "
       "is a genuine legal blocker: the number of Series B shares the SPA requires the Company to issue exceeds "
       "the number of Series B shares the Restated Charter authorizes. That defect must be fixed by amendment "
       "before the Restated Charter is filed and the shares are issued. The remaining issues are disclosure, "
       "bring-down, and consistency matters that can be addressed through Schedule updates, a qualified or "
       "supplemented Officer's Certificate, and conforming corrections to the closing documents.", False)],
     align=J)

# Summary table
h2("Summary of Issues")
tbl = doc.add_table(rows=1, cols=4)
tbl.style = 'Table Grid'
hdr = tbl.rows[0].cells
for c,txt in zip(hdr, ["#","Issue","Severity","Disposition"]):
    set_cell(c, txt, bold=True, size=9.5, color=RGBColor(0xFF,0xFF,0xFF))
    shade(c, "1F3A5F")
data = [
 ("1","Series B shares to be issued (12,250,643) exceed Series B shares authorized in the Restated Charter (12,246,666)","BLOCKER","Amend SPA Schedule A and/or Restated Charter before filing"),
 ("2","SPA Schedule A share counts are internally inconsistent with the $3.878 price and the stated rounding methodology","High","Correct Schedule A; reconcile to purchase prices"),
 ("3","Board size conflict: SPA \u00a75.3 and UWC contemplate a 6-member board; Restated Charter \u00a75.1 states 5","High","Conform charter, UWC, and Voting Agreement"),
 ("4","USPTO Office Action (July 14) not reflected in Schedule 3.12; \u00a73.12(c) bring-down","High","Update Schedule 3.12; disclose in Certificate"),
 ("5","Mitsuhara termination \u2014 potential \u201cthreatened\u201d litigation under \u00a73.10","High","Update Schedule 3.10; disclose in Certificate"),
 ("6","Q2 2025 revenue decline \u2014 MAE analysis under \u00a76.1(g)/(j) and \u00a7\u00a73.8/3.9","High","Confirm pre-signing disclosure; update Schedule 3.9; disclose"),
 ("7","Disclosure Schedule numbering does not match SPA section numbers (3.13/3.14, 3.18, 3.19)","Medium","Re-label schedules to conform to SPA"),
 ("8","Original Issue Price discrepancies (Series A $3.00 vs $1.50; Series Seed $2.00 vs $0.50)","Medium","Conform Schedule 3.4 to charter"),
 ("9","Authorized Common Stock discrepancy (40,000,000 vs 60,000,000) in Schedule 3.4 Part A","Medium","Correct Schedule 3.4 Part A"),
 ("10","Cap table fully diluted totals contain arithmetic errors","Medium","Reconcile cap table"),
 ("11","Good standing certificate dates vs. the 5-business-day requirement of \u00a73.1/\u00a76.1(i)","Low","Confirm or refresh certificates"),
 ("12","Outstanding closing deliverables still in draft (legal opinion, management rights letters, Blue Sky)","Low","Complete before closing"),
]
for row in data:
    cells = tbl.add_row().cells
    set_cell(cells[0], row[0], bold=True, size=9, align=C)
    set_cell(cells[1], row[1], size=9)
    sev = row[2]
    col = RGBColor(0xB0,0x00,0x00) if sev=="BLOCKER" else (RGBColor(0xB0,0x60,0x00) if sev=="High" else RGBColor(0x40,0x40,0x40))
    set_cell(cells[2], sev, bold=True, size=9, align=C, color=col)
    set_cell(cells[3], row[3], size=9)
for r in tbl.rows:
    r.cells[0].width=Inches(0.35); r.cells[1].width=Inches(2.9)
    r.cells[2].width=Inches(0.75); r.cells[3].width=Inches(2.5)

# ================= 3. BLOCKER =================
h1("3.  Blocker \u2014 Must Be Resolved Before Closing")

h2("Issue 1.  Series B Shares to Be Issued Exceed the Series B Shares Authorized")
rich([("The SPA requires the Company to issue and sell ", False), ("12,250,643", True),
      (" shares of Series B Preferred Stock at the Closing (SPA \u00a72.1 and Schedule A). The Restated Charter, "
       "however, authorizes only ", False), ("12,246,666", True),
      (" shares of Series B Preferred Stock (Restated Charter \u00a74.1; SPA Exhibit A; UWC). The Company would "
       "therefore be required to issue ", False), ("3,977 more shares than it is authorized to issue", True),
      (".", False)], align=J)

rich([("This is not a rounding matter. Under Section 3.3 of the SPA, the Company represents that the Series B "
       "shares \u201chave been duly authorized by the Restated Charter.\u201d Under Section 3.4, the Company "
       "represents that the capitalization table is complete and accurate. Under Section 6.1(c), the Restated "
       "Charter must be filed, accepted, and in full force and effect as a condition to closing. If the Company "
       "issues shares in excess of its authorized capital, those shares are not validly issued, and the "
       "Company's representations in Sections 3.3 and 3.4 would be inaccurate as of the Closing Date. The "
       "bring-down condition in Section 6.1(a) would fail, and the Investors would be entitled to refuse to "
       "close.", False)], align=J)

rich([("The defect is compounded by the fact that the aggregate Series B shares outstanding after closing "
       "(12,250,643) would also exceed the total Preferred Stock authorized (22,680,000) when combined with the "
       "Series Seed (3,100,000) and Series A (7,333,334) shares, producing total preferred outstanding of "
       "22,683,977 \u2014 3,977 shares over the authorized amount. The same 3,977-share overage appears in the "
       "post-money capitalization table.", False)], align=J)

rich([("Recommended resolution.", True),
      (" The Company should either (a) increase the authorized Series B share designation in the Restated "
       "Charter from 12,246,666 to at least 12,250,643 (and increase total authorized Preferred Stock "
       "accordingly), or (b) reduce the number of shares issued under SPA Schedule A to 12,246,666 or fewer. "
       "Because the share counts in Schedule A are themselves inconsistent with the stated purchase prices (see "
       "Issue 2), the cleanest fix is to correct Schedule A to the share counts that actually correspond to each "
       "Investor's purchase price and confirm that the resulting total does not exceed the authorized "
       "designation. Any change to the Restated Charter must be made before it is filed with the Delaware "
       "Secretary of State, and any change to Schedule A must be documented by an amendment or written "
       "correction executed by the Company and the Investors holding a majority of the shares being purchased "
       "(SPA \u00a78.7).", False)], align=J)

# ================= 4. HIGH =================
h1("4.  High-Priority Issues \u2014 Require a Decision, Disclosure, or Qualification")

h2("Issue 2.  SPA Schedule A Share Counts Are Internally Inconsistent")
rich([("Schedule A states that shares were \u201ccalculated by dividing the applicable Aggregate Purchase Price "
       "by the Series B Original Issue Price of $3.878 per share, rounded down to the nearest whole share.\u201d "
       "Applying that methodology produces the following:", False)], align=J)

t2 = doc.add_table(rows=1, cols=5); t2.style='Table Grid'
for c,txt in zip(t2.rows[0].cells, ["Investor","Purchase Price","Shares per Schedule A","Shares at $3.878 (rounded down)","Variance"]):
    set_cell(c, txt, bold=True, size=9, color=RGBColor(0xFF,0xFF,0xFF)); shade(c,"1F3A5F")
rows2 = [
 ("Cascadia Growth Ventures","$28,500,000","7,350,696","7,349,149","+1,547"),
 ("Redpine Capital Partners","$11,000,000","2,836,513","2,836,513","0"),
 ("Apex Horizons Fund II, L.P.","$8,000,000","2,063,434","2,062,919","+515"),
 ("Total","$47,500,000","12,250,643","12,248,581","+2,062"),
]
for row in rows2:
    cells=t2.add_row().cells
    for i,v in enumerate(row):
        set_cell(cells[i], v, size=9, bold=(row[0]=="Total"), align=(C if i>0 else None))
for r in t2.rows:
    r.cells[0].width=Inches(1.7); r.cells[1].width=Inches(1.1)
    r.cells[2].width=Inches(1.3); r.cells[3].width=Inches(1.5); r.cells[4].width=Inches(0.8)

rich([("The Cascadia and Apex share counts do not correspond to their stated purchase prices at $3.878 per "
       "share. Cascadia's 7,350,696 shares imply a purchase price of $28,505,999, and Apex's 2,063,434 shares "
       "imply a purchase price of $8,001,997. Only Redpine's figure is correct. The aggregate share count of "
       "12,250,643 also does not equal the sum of the correctly rounded figures (12,248,581).", False)],
     align=J, space_before=6)

rich([("Recommended resolution.", True),
      (" Correct Schedule A so that each Investor's share count equals its purchase price divided by $3.878, "
       "rounded down, and confirm that the corrected total is within the authorized Series B designation. If the "
       "parties intend the Investors to receive the share counts currently stated in Schedule A, then the "
       "purchase prices or the per-share price must be adjusted, and the Restated Charter's authorized Series B "
       "designation must be increased to accommodate the total. Either way, the SPA, Schedule A, the Restated "
       "Charter, and the capitalization table must be reconciled to a single set of numbers before closing.", False)],
     align=J)

h2("Issue 3.  Board Size Conflict \u2014 Six Members vs. Five")
rich([("SPA Section 5.3 provides that, effective as of the Closing, the Board \u201cshall consist of six (6) "
       "members,\u201d and lists six designees, including one director designated by Cascadia Growth Ventures. "
       "The July 10, 2025 unanimous written consent (the \u201cUWC\u201d) likewise resolves to increase the Board "
       "from five to six members and to seat a Cascadia designee. The Restated Charter, however, states in "
       "Section 5.1 that \u201cthe initial number of directors constituting the Board of Directors under this "
       "Restated Certificate shall be five (5).\u201d", False)], align=J)

rich([("The charter provision is inconsistent with the SPA and the UWC. Because the charter is the operative "
       "governing document and is a condition to closing under Section 6.1(c), the discrepancy should be "
       "resolved before filing. In addition, the UWC describes Dr. Okonkwo as the \u201cCTO and Co-Founder "
       "designee,\u201d while SPA Section 5.3(b) describes him as a \u201cCommon Stock director designee\u201d; "
       "and the UWC identifies the Cascadia seat as the \u201cSeries B Lead Investor Director\u201d seat while "
       "SPA Section 5.3(d) refers to \u201cone (1) director designated by Cascadia Growth Ventures.\u201d These "
       "labels should be conformed across the SPA, the UWC, the Restated Charter, and the Voting Agreement.", False)],
     align=J)

rich([("Recommended resolution.", True),
      (" Conform Restated Charter Section 5.1 to reflect a six-member Board (or otherwise align the charter, "
       "the UWC, the SPA, and the Voting Agreement on a single board size and composition). Confirm that the "
       "Voting Agreement's board provisions match the final charter language, and confirm that the Cascadia "
       "designee has been identified and, if required, that an indemnification agreement has been executed "
       "(closing checklist item 23).", False)], align=J)

h2("Issue 4.  USPTO Office Action \u2014 Bring-Down of Section 3.12")
rich([("On July 14, 2025, the Company received a non-final Office Action rejecting all claims of pending U.S. "
       "patent application No. 17/891,204 under 35 U.S.C. \u00a7 103. Section 3.12(c) of the SPA represents that "
       "\u201cno pending patent application is subject to any outstanding office action, rejection, or "
       "interference proceeding, except as disclosed on Schedule 3.12.\u201d Schedule 3.12, as delivered at "
       "signing, lists application No. 17/891,204 as \u201cUnder examination\u201d and does not disclose the "
       "Office Action. As of the Closing Date, the representation in Section 3.12(c) would therefore be "
       "inaccurate unless Schedule 3.12 is updated.", False)], align=J)

rich([("The Office Action does not affect the Company's twelve issued U.S. utility patents, and outside "
       "counsel at Barnwell Pryor LLP considers the rejection routine and the claims amendable. The issue is "
       "therefore a disclosure and bring-down matter rather than a substantive defect in the Company's IP "
       "estate. It should nonetheless be addressed, because Section 3.12(c) is a flat representation and the "
       "Office Action is a post-signing event that falls squarely within it.", False)], align=J)

rich([("Recommended resolution.", True),
      (" Update Schedule 3.12 to disclose the July 14, 2025 Office Action on application No. 17/891,204, and "
       "disclose the matter in the Officer's Closing Certificate under Section 5.5. Confirm with the CTO whether "
       "the technology covered by the application is material to any current or near-term commercial product; "
       "if it is, consider whether additional disclosure to the Investors is warranted. Note that, under Section "
       "5.5(a), the Schedule update does not cure any breach as of the Signing Date, but it is taken into account "
       "for the Closing Date bring-down under Section 6.1(a).", False)], align=J)

h2("Issue 5.  Mitsuhara Termination \u2014 Potential \u201cThreatened\u201d Litigation Under Section 3.10")
rich([("On July 15, 2025, the Company terminated Karen Mitsuhara for cause. The Company's HR department has "
       "indicated that Ms. Mitsuhara retained counsel prior to her departure and that the Company anticipates "
       "she may assert a wrongful termination claim. As of the date of this memorandum, no demand letter, EEOC "
       "charge, or lawsuit has been filed.", False)], align=J)

rich([("Section 3.10 of the SPA represents that, except as set forth on Schedule 3.10, there is no Proceeding "
       "\u201cpending or, to the Company's knowledge, threatened in writing\u201d against the Company. Schedule "
       "3.10, as delivered at signing, disclosed only the Xenolix matter. The Mitsuhara matter did not exist at "
       "signing. The question for the bring-down is whether, as of the Closing Date, a claim by Ms. Mitsuhara is "
       "\u201cthreatened in writing.\u201d The representation is limited to threats \u201cin writing,\u201d so "
       "the analysis turns on whether any written communication evidencing an intent to sue has been received. "
       "The retention of counsel, standing alone, is not a written threat, but it is a fact that heightens the "
       "risk and should be confirmed.", False)], align=J)

rich([("Recommended resolution.", True),
      (" Confirm with Dr. Nagarajan and HR whether Ms. Mitsuhara or her counsel has made any written "
       "communication suggesting an intent to pursue legal action. If any such communication exists, update "
       "Schedule 3.10 to add the matter and disclose it in the Officer's Closing Certificate. If no written "
       "threat exists, the Company may still choose to disclose the termination as a precaution, given the "
       "retention of counsel. The forfeiture of 31,875 unvested options and the status of the 53,125 vested "
       "options are consistent with standard plan mechanics and do not create a capitalization concern, but the "
       "option pool arithmetic should be confirmed with the Corporate Secretary (see Issue 10).", False)],
     align=J)

h2("Issue 6.  Q2 2025 Revenue Decline \u2014 Material Adverse Effect Analysis")
rich([("The Company's Q2 2025 revenue (April 1 \u2013 June 30, 2025) was approximately $890,000, a decline of "
       "$535,000, or approximately 37.5%, from Q1 2025 revenue of $1,425,000. Management attributes the decline "
       "to delayed purchase orders from two industrial customers and expects recovery in Q3 2025.", False)],
     align=J)

rich([("Two closing conditions are implicated. Section 6.1(g) requires a Compliance Certificate confirming "
       "that no Material Adverse Effect has occurred since December 31, 2024. Section 6.1(j) requires that no "
       "Material Adverse Effect shall have occurred since the Signing Date and be continuing as of the Closing "
       "Date. The SPA's definition of Material Adverse Effect (Section 1.1) carves out general economic and "
       "industry conditions, changes in law, changes in GAAP, force majeure events, and actions taken at the "
       "Investors' request. It does not carve out a decline in revenue or a failure to meet projections. The "
       "definition does provide, however, that a failure to meet internal or published projections is not, in "
       "and of itself, a Material Adverse Effect, though the underlying causes may be considered.", False)],
     align=J)

rich([("Three points drive the analysis. ", False),
      ("First", True), (", the Q2 period ended June 30, 2025, before the July 11, 2025 Signing Date, so the "
       "decline is not a post-signing event for purposes of Section 6.1(j); the relevant question under Section "
       "6.1(g) is whether the decline, once known, constitutes a Material Adverse Effect measured from December "
       "31, 2024. ", False), ("Second", True), (", whether the Investors had access to the Q2 results before "
       "signing is material: if the Q2 data was shared with the Investors before or at signing, the risk that "
       "the decline constitutes a Material Adverse Effect is substantially reduced. ", False),
      ("Third", True), (", Delaware case law sets a high bar for a Material Adverse Effect, generally requiring "
       "a sustained, durationally significant impact on earnings power rather than a single quarter's "
       "customer-timing variance. A one-quarter sequential decline attributed to order timing, without evidence "
       "of structural deterioration, is unlikely by itself to meet that bar, but the conclusion should be "
       "documented and the Company's recovery expectations should be supported by pipeline or customer data.", False)],
     align=J)

rich([("Recommended resolution.", True),
      (" Confirm whether preliminary or final Q2 figures were shared with the Investors or their counsel before "
       "or at signing. If they were not, disclose the Q2 results to the Investors before closing and update "
       "Schedule 3.9 (which currently discloses no items) to reflect the decline. Address the matter expressly "
       "in the Officer's Closing Certificate and the Compliance Certificate, and document management's basis "
       "for concluding that no Material Adverse Effect has occurred. If the Investors are not satisfied, the "
       "parties may need to negotiate a waiver of the Section 6.1(g) and 6.1(j) conditions.", False)], align=J)

# ================= 5. MEDIUM =================
h1("5.  Documentation and Consistency Issues")

h2("Issue 7.  Disclosure Schedule Numbering Does Not Match the SPA")
rich([("Several Disclosure Schedules are numbered inconsistently with the corresponding SPA sections. The SPA "
       "defines Section 3.13 as \u201cAgreements; Actions\u201d (material contracts) and Section 3.14 as "
       "\u201cRelated Party Transactions,\u201d but the schedule captioned \u201cSchedule 3.14\u201d contains the "
       "material contracts list, which corresponds to Section 3.13. Similarly, the SPA defines Section 3.18 as "
       "\u201cEnvironmental Matters\u201d and Section 3.19 as \u201cReal Property,\u201d but the schedules "
       "captioned \u201cSchedule 3.18\u201d and \u201cSchedule 3.19\u201d contain Employee Matters and Insurance, "
       "respectively. The SPA's cross-reference list at the end of the agreement also omits Schedules 3.1, 3.8, "
       "3.18, and 3.19.", False)], align=J)
rich([("Recommended resolution.", True),
      (" Re-label the schedules to conform to the SPA section numbers (material contracts as Schedule 3.13, "
       "employee matters as Schedule 3.15, insurance as Schedule 3.17, and so on), and update the SPA's "
       "cross-reference list. Because the SPA provides that each schedule qualifies only the section to which it "
       "expressly relates, mismatched numbering creates ambiguity about which representations are qualified.", False)],
     align=J)

h2("Issue 8.  Original Issue Price Discrepancies")
rich([("The Restated Charter and the SPA state the Series A Original Issue Price as $3.00 per share and the "
       "Series Seed Original Issue Price as $2.00 per share. Schedule 3.4, however, states the Series A Original "
       "Issue Price as $1.50 per share and the Series Seed Original Issue Price as $0.50 per share. The "
       "capitalization table uses $3.00 and $2.00, consistent with the charter. The Schedule 3.4 figures appear "
       "to be erroneous and should be corrected, because the Original Issue Price drives the liquidation "
       "preference and conversion mechanics under the charter.", False)], align=J)

h2("Issue 9.  Authorized Common Stock Discrepancy")
rich([("Schedule 3.4, Part A states that the Company is authorized to issue 40,000,000 shares of Common Stock "
       "under its current Second Amended and Restated Certificate of Incorporation. The capitalization table "
       "states 60,000,000. The SPA's Section 3.4(a) describes the pre-closing authorized capital as 60,000,000 "
       "shares of Common Stock. The pre-closing authorized figure should be confirmed against the current "
       "charter and conformed across Schedule 3.4, the SPA, and the capitalization table.", False)], align=J)

h2("Issue 10.  Capitalization Table Arithmetic")
rich([("The capitalization table contains internal arithmetic errors. The pre-money \u201cTotal Fully "
       "Diluted\u201d line states 21,443,334 shares but the components (17,263,334 basic + 2,310,000 options + "
       "1,640,000 available) sum to 21,213,334, and the table's own note flags a 230,000-share discrepancy. The "
       "post-money \u201cTotal Fully Diluted\u201d line states 33,513,977 but the components sum to 33,463,977. "
       "The implied price per share of $6.94 is computed using 33,463,977, not the stated total. In addition, "
       "the option pool detail sheet shows 2,341,875 options granted less 31,875 forfeited equals 2,310,000 "
       "outstanding, and notes that the 31,875 forfeited shares should return to the available pool (increasing "
       "available shares to 1,671,875), which has not yet been reflected. These figures should be reconciled and "
       "the cap table corrected before it is delivered as a closing deliverable.", False)], align=J)

# ================= 6. LOW =================
h1("6.  Lower-Priority and Administrative Items")

h2("Issue 11.  Good Standing Certificate Dates")
rich([("Section 3.1 and Section 6.1(i) require certificates of good standing dated within five (5) business "
       "days of the Closing Date. The Delaware certificate is dated July 15, 2025 and the Massachusetts "
       "certificate is dated July 14, 2025, both within the window. The California certificate is dated July 10, "
       "2025. Measuring business days from July 10 to the July 18 closing (excluding weekends) yields six "
       "business days, which is outside the five-business-day requirement. The California certificate should be "
       "refreshed or the requirement confirmed as satisfied.", False)], align=J)

h2("Issue 12.  Outstanding Closing Deliverables")
rich([("Several closing deliverables remain in draft as of the date of this memorandum: the legal opinion of "
       "Company Counsel (Section 6.1(f)), the management rights letters for each Investor (Section 6.1(h)), and "
       "the Blue Sky confirmations for Delaware, Massachusetts, California, and Washington (Section 6.1(i)). "
       "These must be finalized and delivered before the Company can certify that all Section 6.1 conditions "
       "have been satisfied. The Form D filing is a post-closing obligation, due within 15 days after closing.", False)],
     align=J)

h2("Issue 13.  Employee Headcount and Schedule Consistency")
rich([("The closing checklist notes that headcount was reduced from 69 to 68 following the Mitsuhara "
       "termination, and the SPA and Schedule 3.18 both state 68 employees as of signing. The Company should "
       "confirm the current headcount as of the Closing Date and ensure that the Section 3.15 employee "
       "representations remain accurate. In addition, Ms. Mitsuhara is described as \u201cDirector of Business "
       "Development\u201d in the post-signing events memorandum but as \u201cDirector of Process Engineering\u201d "
       "in Schedule 3.4; the title should be conformed.", False)], align=J)

# ================= 7. NEXT STEPS =================
h1("7.  Recommended Next Steps")
steps = [
 ("Resolve the share-count blocker (Issue 1) first.", " Convene the Company, Thorncastle & Ayers, and Kessler Vance to agree on a single set of Series B share counts and confirm that the Restated Charter's authorized Series B designation accommodates the total. Amend Schedule A and/or the charter before the charter is filed."),
 ("Correct Schedule A (Issue 2).", " Recompute each Investor's share count as purchase price divided by $3.878, rounded down, and reconcile the SPA, Schedule A, the charter, and the cap table."),
 ("Conform the board provisions (Issue 3).", " Align the Restated Charter, the UWC, the SPA, and the Voting Agreement on board size and composition, and confirm the Cascadia designee and any indemnification agreement."),
 ("Update the Disclosure Schedules (Issues 4, 5, 6, 7).", " Update Schedule 3.12 (USPTO Office Action), Schedule 3.10 (Mitsuhara matter, if a written threat exists), and Schedule 3.9 (Q2 revenue), and re-label the schedules to conform to the SPA."),
 ("Confirm the Q2 disclosure history (Issue 6).", " Determine whether Q2 figures were shared with the Investors before signing; if not, disclose before closing and document the Material Adverse Effect analysis."),
 ("Correct the consistency items (Issues 8, 9, 10, 13).", " Fix the Original Issue Price and authorized-share figures in Schedule 3.4, reconcile the cap table arithmetic, and conform the Mitsuhara title and headcount."),
 ("Finalize the closing deliverables (Issues 11, 12).", " Complete the legal opinion, management rights letters, and Blue Sky confirmations, and refresh the California good standing certificate."),
 ("Finalize the Officer's Closing Certificate.", " Once the foregoing are resolved, confirm that the certificate can be delivered unqualified, or include the Section 5.5 disclosures and any necessary qualifications."),
]
for i,(lead,rest) in enumerate(steps,1):
    p = doc.add_paragraph()
    p.paragraph_format.space_after=Pt(5); p.paragraph_format.left_indent=Inches(0.3)
    p.paragraph_format.first_line_indent=Inches(-0.3)
    r=p.add_run(f"{i}.  "); r.bold=True
    r=p.add_run(lead); r.bold=True
    p.add_run(rest)

para("", space_after=4)
rich([("This memorandum is preliminary and based on the documents made available to us as of the date hereof. "
       "It does not constitute a legal opinion and is subject to revision as additional facts are confirmed, "
       "particularly with respect to the Q2 disclosure history and the status of the Mitsuhara matter.", False)],
     align=J, space_before=6)
para("JR", space_before=8)

doc.save('output/closing-issues-memo.docx')
print("saved")
