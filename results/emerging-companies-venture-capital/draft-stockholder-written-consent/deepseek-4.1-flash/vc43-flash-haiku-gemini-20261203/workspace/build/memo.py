# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
n = doc.styles['Normal']
n.font.name = 'Times New Roman'
n.font.size = Pt(11)
n.paragraph_format.space_after = Pt(8)
n.paragraph_format.line_spacing = 1.15
for s in doc.sections:
    s.top_margin=Inches(1.0); s.bottom_margin=Inches(1.0)
    s.left_margin=Inches(1.0); s.right_margin=Inches(1.0)

C=A.CENTER; J=A.JUSTIFY; L=A.LEFT

def para(t="", b=False, i=False, al=None, sz=None, sa=None, sb=None, u=False, ind=None):
    p=doc.add_paragraph()
    if al is not None: p.alignment=al
    if sa is not None: p.paragraph_format.space_after=Pt(sa)
    if sb is not None: p.paragraph_format.space_before=Pt(sb)
    if ind is not None: p.paragraph_format.left_indent=Inches(ind)
    if t:
        r=p.add_run(t); r.bold=b; r.italic=i; r.underline=u
        if sz: r.font.size=Pt(sz)
    return p

def rich(parts, al=None, sa=None, sb=None, ind=None, sz=None):
    p=doc.add_paragraph()
    if al is not None: p.alignment=al
    if sa is not None: p.paragraph_format.space_after=Pt(sa)
    if sb is not None: p.paragraph_format.space_before=Pt(sb)
    if ind is not None: p.paragraph_format.left_indent=Inches(ind)
    for t in parts:
        tx=t[0]; b=t[1] if len(t)>1 else False
        i=t[2] if len(t)>2 else False; u=t[3] if len(t)>3 else False
        r=p.add_run(tx); r.bold=b; r.italic=i; r.underline=u
        if sz: r.font.size=Pt(sz)
    return p

def bullet(parts, ind=0.25):
    p=doc.add_paragraph()
    p.paragraph_format.left_indent=Inches(ind)
    p.paragraph_format.space_after=Pt(4)
    r=p.add_run("\u2022  "); 
    for t in parts:
        tx=t[0]; b=t[1] if len(t)>1 else False
        i=t[2] if len(t)>2 else False
        r=p.add_run(tx); r.bold=b; r.italic=i
    return p

def hrule():
    p=doc.add_paragraph()
    pPr=p._p.get_or_add_pPr()
    pbdr=OxmlElement('w:pBdr')
    bt=OxmlElement('w:bottom')
    bt.set(qn('w:val'),'single'); bt.set(qn('w:sz'),'6')
    bt.set(qn('w:space'),'1'); bt.set(qn('w:color'),'000000')
    pbdr.append(bt); pPr.append(pbdr)
    p.paragraph_format.space_after=Pt(6)
    return p

def table(headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers))
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.stile='Table Grid'
    hdr=t.rows[0].cells
    for i,h in enumerate(headers):
        hdr[i].text=''
        r=hdr[i].paragraphs[0].add_run(h); r.bold=True; r.font.size=Pt(9)
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=''
            r=cells[i].paragraphs[0].add_run(str(v)); r.font.size=Pt(9)
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width=Inches(w)
    return t

# ============ TITLE ============
para("DRAFTING MEMORANDUM", b=True, al=C, sz=14, sa=2)
para("Lumivex Technologies, Inc. \u2014 Stockholder Written Consent", b=True, al=C, sz=12, sa=2)
para("Series B Preferred Stock Financing", i=True, al=C, sz=11, sa=10)

# ============ HEADER ==========
table(["", ""],
      [["TO:", "Board of Directors and Management, Lumivex Technologies, Inc."],
       ["FROM:", "Bridgeworth & Tessler LLP (Sarah Linden; James Okafor)"],
       ["DATE:", "April 28, 2025"],
       ["RE:", "Drafting of Stockholder Written Consent in Lieu of a Special Meeting"]],
      widths=[1.0, 5.5])
para("", sa=4)

# ============ 1. PURPOSE ==========
para("1. Purpose and Scope", b=True, u=True, sb=6, sa=4)
rich([("This memorandum accompanies the draft Written Consent of the Stockholders of Lumivex Technologies, Inc. (the \u201c", False),
      ("Consent", True),
      ("\u201d) prepared in connection with the Series B Preferred Stock financing (the \u201c", False),
      ("Series B Financing", True),
      ("\u201d). The Consent approves and adopts, by written consent in lieu of a special meeting pursuant to Section 228 of the Delaware General Corporation Law (the \u201c", False),
      ("DGCL", True),
      ("\u201d): (i) the Second Amended and Restated Certificate of Incorporation (the \u201c", False),
      ("Restated Charter", True),
      ("\u201d); (ii) the 2025 Equity Incentive Plan (the \u201c", False),
      ("2025 Plan", True),
      ("\u201d); and (iii) the issuance of up to 7,200,000 shares of Series B Preferred Stock. This memorandum explains the key drafting decisions, identifies the stockholder approval thresholds, and flags several discrepancies and open items that require resolution before the Consent is circulated.", False)], al=J)

# ============ 2. APPROVAL THRESHOLDS ==========
para("2. Stockholder Approval Thresholds", b=True, u=True, sb=6, sa=4)
rich([("The Consent is structured around two independent approval requirements, both of which must be satisfied:", False)], al=J, sa=4)
bullet([("General stockholder approval. ", True),
        ("The affirmative consent of the holders of a majority of the outstanding shares of capital stock entitled to vote thereon, voting together as a single class. As of the Record Date (April 22, 2025), total voting power was 15,700,000 votes (10,200,000 shares of Common Stock plus 5,500,000 shares of Series A Preferred Stock voting on an as-converted basis at 1:1). The required majority is therefore 7,850,001 votes.", False)])
bullet([("Series A separate class approval. ", True),
        ("The affirmative consent of the holders of a majority of the outstanding shares of Series A Preferred Stock, voting as a separate class, as required by the protective provisions of the Existing Charter. The required threshold is 2,750,001 of the 5,500,000 outstanding shares of Series A Preferred Stock.", False)])
rich([("The three signing stockholder parties \u2014 Priya Narayanan (4,200,000 shares of Common Stock), Marcus Holt (3,800,000 shares of Common Stock), and Cascade Kestridge Ventures, L.P. (5,500,000 shares of Series A Preferred Stock, voting on an as-converted basis) \u2014 hold an aggregate of 13,500,000 votes, which satisfies both thresholds. The Consent is therefore achievable without any additional signatures.", False)], al=J)

# ============ 3. KEY DRAFTING DECISIONS ==========
para("3. Key Drafting Decisions", b=True, u=True, sb=6, sa=4)

para("3.1 Dual-Capacity Signature Structure for Cascade Kestridge Ventures, L.P.", b=True, sa=3)
rich([("As requested by investor counsel (Whitmore Finch LLP), the Consent contains two separate signature blocks for Cascade Kestridge Ventures, L.P. (", False),
      ("\u201cCascade", True),
      ("\u201d):", False)], al=J, sa=3)
bullet([("Part I \u2014 General Stockholder Approval. ", True),
        ("Cascade signs as the holder of 5,500,000 shares of Series A Preferred Stock, voting on an as-converted basis together with the Common Stock as a single class, contributing 5,500,000 votes toward the 7,850,001-vote general threshold.", False)])
bullet([("Part II \u2014 Series A Preferred Stock Separate Class Consent. ", True),
        ("Cascade signs as the holder of 5,500,000 shares of Series A Preferred Stock, voting as a separate class pursuant to the protective provisions, satisfying the 2,750,001-share threshold.", False)])
rich([("This dual structure is essential. A single undifferentiated signature line would not adequately evidence the separate class vote required by the protective provisions, and the failure to obtain the Series A class vote would render the Restated Charter and related corporate actions voidable. The Consent expressly states that the two votes are legally distinct.", False)], al=J)

para("3.2 Record Date Holdings Only \u2014 No Reference to Future Series B Holdings", b=True, sa=3)
rich([("The signature blocks for Cascade reference only the 5,500,000 shares of Series A Preferred Stock held as of the Record Date. The Consent does not reference Cascade\u2019s anticipated 1,200,000 shares of Series B Preferred Stock, which will not exist until the closing. Including any reference to Cascade\u2019s future Series B position could create ambiguity about the capacity in which Cascade is acting. This point was specifically flagged by investor counsel.", False)], al=J)

para("3.3 Effectiveness Provision and the Section 228(c) 60-Day Rule", b=True, sa=3)
rich([("Under Section 228(c) of the DGCL, a written consent is not effective unless, within sixty (60) days of the earliest dated consent delivered to the corporation, consents signed by a sufficient number of holders are delivered. The Consent includes an express effectiveness provision stating that it becomes effective only upon execution and delivery by holders representing sufficient votes to satisfy both the general threshold and the Series A class threshold. The Consent also contains a recital confirming that all signatures are delivered on the same date (April 28, 2025) and that such date falls within the 60-day window. If signatures are gathered over multiple days, the Consent should be revised to identify the earliest dated signature and confirm the 60-day outer limit (e.g., if the first signature is April 22, the outer limit is June 21, 2025; if April 28, the outer limit is June 27, 2025).", False)], al=J)

para("3.4 Northpoint Growth Partners, L.P. Is Not a Signing Party", b=True, sa=3)
rich([("Northpoint Growth Partners, L.P. is not a stockholder of record as of the Record Date and is not a signatory to the Consent. Northpoint will become a stockholder only upon the closing of the Series B Financing, when it receives 6,000,000 shares of Series B Preferred Stock. The Consent expressly recites this fact and is circulated only to stockholders of record as of the Record Date.", False)], al=J)

para("3.5 Officer Authorization and Filing Sequencing", b=True, sa=3)
rich([("The Consent includes officer authorization language empowering the officers to execute and file the Restated Charter with the Secretary of State of the State of Delaware at such time as the Board directs. The Consent also expressly provides that no shares of Series B Preferred Stock may be issued, and the closing may not occur, until the Restated Charter has been filed with and accepted by the Secretary of State. This reflects the requirement that the Series B Preferred Stock is designated only in the Restated Charter and cannot be validly issued under the Existing Charter.", False)], al=J)

para("3.6 Notice to Non-Consenting Stockholders", b=True, sa=3)
rich([("The Consent recites the Corporation\u2019s obligation to deliver prompt written notice of the actions taken to each non-consenting stockholder of record. The controlling deadline is the ten (10)-day period in Section 3.4 of the Investors\u2019 Rights Agreement dated June 18, 2021 (the \u201c", False),
      ("IRA", True),
      ("\u201d), which is more restrictive than the \u201cprompt\u201d standard of Section 228(e) of the DGCL. The IRA provides that the more restrictive deadline controls. The non-consenting stockholders as of the Record Date are Anita Desai (600,000 shares), Thomas Brennan (400,000 shares), and various other employees and advisors holding an aggregate of 1,200,000 shares.", False)], al=J)

# ============ 4. DISCREPANCIES ==========
para("4. Discrepancies and Open Items Requiring Resolution", b=True, u=True, sb=6, sa=4)
rich([("The source materials contain several inconsistencies that should be resolved before the Consent is finalized and circulated. These are flagged below in order of priority.", False)], al=J, sa=4)

para("4.1 Common Stock Outstanding \u2014 Investor Counsel\u2019s Share Count Is Incorrect", b=True, sa=3)
rich([("Investor counsel\u2019s April 18, 2025 email states that the Corporation has \u201c8,000,000 shares of Common Stock outstanding (Priya Narayanan holding 4,200,000 and Marcus Holt holding 3,800,000).\u201d This is incorrect. The Board resolutions, the term sheet, and the cap table all confirm that 10,200,000 shares of Common Stock are outstanding, including Anita Desai (600,000), Thomas Brennan (400,000), and other employees and advisors (1,200,000). The email\u2019s total voting power figure of 15,700,000 is nevertheless correct, because it is derived from the correct 10,200,000 Common figure. The Consent uses the correct 10,200,000 figure. ", False),
      ("Action: ", True),
      ("Confirm the correct Common Stock figure with investor counsel to avoid any confusion in the closing record.", False)], al=J)

para("4.2 Mis-Citation of the Series A Protective Provisions", b=True, sa=3)
rich([("The Board resolutions cite the Series A protective provisions as \u201cArticle IV, Section B.3.4\u201d of the Existing Charter. That citation is erroneous. The Existing Charter\u2019s protective provisions are set forth in ", False),
      ("Section 4.3.7", True),
      (" (with board representation rights in Section 4.3.6). The Consent cites Section 4.3.7 correctly. ", False),
      ("Action: ", True),
      ("Correct the citation in the Board resolutions and any related closing documents so that all documents reference the same provision.", False)], al=J)

para("4.3 Board Size and Composition Conflicts", b=True, sa=3)
rich([("The source documents describe the post-closing Board inconsistently:", False)], al=J, sa=3)
bullet([("Board resolutions: ", True), ("four (4) directors following the closing (Priya Narayanan, Marcus Holt, Ellen Chao, and David Korelitz).", False)])
bullet([("Term sheet: ", True), ("five (5) directors (one Series A Director, one Series B Director, two Common Directors, and one Independent Director).", False)])
bullet([("Restated Charter (draft): ", True), ("initial size of three (3), expanded to up to five (5) upon the closing.", False)])
bullet([("IRA (Section 5.2): ", True), ("three (3) members.", False)])
rich([("These provisions cannot all be correct. The Consent does not itself fix the Board size (that is a Board and charter matter), but the inconsistency should be resolved across the transaction documents. ", False),
      ("Action: ", True),
      ("Reconcile the Board size and composition provisions in the Restated Charter, the Amended and Restated Voting Agreement, and the Amended IRA before closing.", False)], al=J)

para("4.4 Fully Diluted Share Count Discrepancy", b=True, sa=3)
rich([("The term sheet and the 2025 Plan summary state a post-Series B fully diluted share count of 29,700,000. The cap table\u2019s \u201cPost-Series B\u201d tab states 27,300,000, applying a \u201c2,400,000 double count adjustment.\u201d The two figures are inconsistent. The Consent does not rely on the fully diluted count (the voting thresholds are based on outstanding voting shares only), but the discrepancy should be resolved for the closing record and for the 2025 Plan\u2019s evergreen calculation. ", False),
      ("Action: ", True),
      ("Reconcile the fully diluted share count and confirm the treatment of the 2025 Plan pool and the 800,000 designated-but-unissued Series B shares.", False)], al=J)

para("4.5 Entity Name Inconsistency \u2014 \u201cCascade Kestridge\u201d vs. \u201cCascade Ridge\u201d", b=True, sa=3)
rich([("The source documents use \u201cCascade Kestridge Ventures, L.P.\u201d and \u201cCascade Ridge Ventures, L.P.\u201d interchangeably (the term sheet signature block and the IRA signature block use \u201cCascade Ridge\u201d, while the Board resolutions and cap table use \u201cCascade Kestridge\u201d). The Consent uses \u201cCascade Kestridge Ventures, L.P.\u201d consistently. ", False),
      ("Action: ", True),
      ("Confirm the correct legal name of the entity and conform all documents.", False)], al=J)

para("4.6 Series A Director and Protective Provision Thresholds", b=True, sa=3)
rich([("The Existing Charter conditions the Series A Director right (Section 4.3.6) and the protective provisions (Section 4.3.7) on at least 2,750,000 shares of Series A Preferred Stock remaining outstanding. The Restated Charter (draft) changes the protective provision trigger to \u201cso long as any shares of Series A Preferred Stock remain outstanding\u201d (Section 5.7). This is a substantive change to the Series A rights and should be confirmed as intentional and acceptable to Cascade. ", False),
      ("Action: ", True),
      ("Confirm with Cascade that the change in the protective provision trigger is intended.", False)], al=J)

para("4.7 2025 Plan ISO Limitation", b=True, sa=3)
rich([("The Board resolutions and the 2025 Plan summary both provide that only the initial 4,000,000 shares reserved under the 2025 Plan are eligible for issuance as incentive stock options (ISOs), and that shares added through the evergreen provision are not ISO-eligible unless separately approved by the stockholders within the time periods required by Section 422 of the Internal Revenue Code. The Consent reflects this limitation. ", False),
      ("Action: ", True),
      ("Confirm that the 2025 Plan document itself contains this limitation, as the Board resolutions direct.", False)], al=J)

# ============ 5. CLOSING CHECKLIST ==========
para("5. Closing Checklist", b=True, u=True, sb=6, sa=4)
bullet([("Confirm the correct Common Stock outstanding figure (10,200,000) with investor counsel.", False)])
bullet([("Correct the protective provision citation in the Board resolutions to Section 4.3.7.", False)])
bullet([("Reconcile the Board size and composition provisions across the Restated Charter, Voting Agreement, and IRA.", False)])
bullet([("Reconcile the fully diluted share count (29,700,000 vs. 27,300,000).", False)])
bullet([("Confirm the correct legal name of Cascade Kestridge / Cascade Ridge Ventures, L.P.", False)])
bullet([("Confirm the Series A protective provision trigger change with Cascade.", False)])
bullet([("Confirm the 2025 Plan ISO limitation is reflected in the Plan document.", False)])
bullet([("Obtain all three signatures on the same date (target: April 28, 2025).", False)])
bullet([("File the Restated Charter with the Delaware Secretary of State prior to or simultaneously with the closing.", False)])
bullet([("Deliver notice to non-consenting stockholders within ten (10) days after the Effective Date.", False)])

# ============ 6. DISCLAIMER ==========
hrule()
rich([("This memorandum is prepared by Bridgeworth & Tessler LLP for the internal use of the Board and management of Lumivex Technologies, Inc. It is a drafting memorandum and does not constitute legal advice to any stockholder. It is privileged and confidential attorney work product.", False, True)], al=J, sz=9)

doc.save('/workspace/output/drafting-memorandum.docx')
print("saved memo")
