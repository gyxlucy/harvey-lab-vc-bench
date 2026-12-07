# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ---- base styles ----
normal = doc.styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(8)
normal.paragraph_format.line_spacing = 1.15

for s in doc.sections:
    s.top_margin = Inches(1.0); s.bottom_margin = Inches(1.0)
    s.left_margin = Inches(1.0); s.right_margin = Inches(1.0)

def para(text="", bold=False, italic=False, align=None, size=None, space_after=None,
         space_before=None, underline=False, indent=None, style=None):
    p = doc.add_paragraph(style=style)
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None: p.paragraph_format.space_before = Pt(space_before)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    if text:
        r = p.add_run(text)
        r.bold = bold; r.italic = italic; r.underline = underline
        if size: r.font.size = Pt(size)
    return p

def rich(parts, align=None, space_after=None, space_before=None, indent=None, size=None):
    """parts: list of (text, bold, italic, underline)"""
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None: p.paragraph_format.space_before = Pt(space_before)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    for t in parts:
        text = t[0]; b = t[1] if len(t)>1 else False
        i = t[2] if len(t)>2 else False; u = t[3] if len(t)>3 else False
        r = p.add_run(text); r.bold=b; r.italic=i; r.underline=u
        if size: r.font.size = Pt(size)
    return p

def hrule():
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'),'single'); bottom.set(qn('w:sz'),'6')
    bottom.set(qn('w:space'),'1'); bottom.set(qn('w:color'),'000000')
    pbdr.append(bottom); pPr.append(pbdr)
    p.paragraph_format.space_after = Pt(6)
    return p

C = WD_ALIGN_PARAGRAPH.CENTER
J = WD_ALIGN_PARAGRAPH.JUSTIFY
L = WD_ALIGN_PARAGRAPH.LEFT

# ============================================================
# TITLE
# ============================================================
para("WRITTEN CONSENT OF THE STOCKHOLDERS", bold=True, align=C, size=13, space_after=2)
para("OF", bold=True, align=C, size=13, space_after=2)
para("LUMIVEX TECHNOLOGIES, INC.", bold=True, align=C, size=13, space_after=2)
para("IN LIEU OF A SPECIAL MEETING", bold=True, align=C, size=13, space_after=2)
para("Pursuant to Section 228 of the Delaware General Corporation Law", italic=True, align=C, size=10, space_after=10)

rich([("Dated: April 28, 2025", True)], align=C, space_after=12)

# ============================================================
# PREAMBLE
# ============================================================
para("PREAMBLE", bold=True, underline=True, space_after=6)

rich([("The undersigned, being stockholders of record of ", False),
      ("Lumivex Technologies, Inc.", True),
      (", a Delaware corporation (the \u201c", False), ("Corporation", True),
      ("\u201d), as of the Record Date (as defined below), acting pursuant to Section 228 of the General Corporation Law of the State of Delaware (the \u201c", False),
      ("DGCL", True),
      ("\u201d), Section 6.1 of the Corporation\u2019s Amended and Restated Certificate of Incorporation filed with the Secretary of State of the State of Delaware on June 18, 2021 (the \u201c", False),
      ("Existing Charter", True),
      ("\u201d), and the Corporation\u2019s Amended and Restated Bylaws (the \u201c", False),
      ("Bylaws", True),
      ("\u201d), and intending to act by written consent in lieu of a special meeting of stockholders, hereby adopt the following recitals and resolutions.", False)], align=J)

rich([("The Corporation\u2019s principal executive offices are located at 440 Folsom Street, Suite 1200, San Francisco, California 94105. The Corporation was incorporated in the State of Delaware on March 14, 2019, and its registered agent in the State of Delaware is Hargrove & Mills LLP, 1301 Market Street, Wilmington, Delaware 19801.", False)], align=J)

# ============================================================
# RECITALS
# ============================================================
para("RECITALS", bold=True, underline=True, space_after=6, space_before=6)

rich([("A. Board Approval.", True),
      (" On April 22, 2025, the Board of Directors of the Corporation (the \u201c", False),
      ("Board", True),
      ("\u201d), acting by unanimous written consent in lieu of a special meeting pursuant to Section 141(f) of the DGCL, duly adopted resolutions (i) approving and declaring advisable the Second Amended and Restated Certificate of Incorporation of the Corporation in substantially the form attached to such resolutions (the \u201c", False),
      ("Restated Charter", True),
      ("\u201d), (ii) approving and adopting, subject to stockholder approval, the Lumivex Technologies, Inc. 2025 Equity Incentive Plan (the \u201c", False),
      ("2025 Plan", True),
      ("\u201d), (iii) approving the issuance and sale of up to 7,200,000 shares of Series B Preferred Stock, par value $0.0001 per share (the \u201c", False),
      ("Series B Preferred Stock", True),
      ("\u201d), at a purchase price of $2.50 per share, and (iv) recommending that the stockholders of the Corporation approve and adopt each of the foregoing actions by written consent in lieu of a meeting.", False)], align=J)

rich([("B. Record Date.", True),
      (" Pursuant to Section 213(b) of the DGCL, the Board fixed April 22, 2025 as the record date (the \u201c", False),
      ("Record Date", True),
      ("\u201d) for determining the stockholders of the Corporation entitled to execute a written consent in lieu of a meeting with respect to the actions set forth herein.", False)], align=J)

rich([("C. Outstanding Shares and Voting Power as of the Record Date.", True),
      (" As of the Record Date, the Corporation had issued and outstanding (i) 10,200,000 shares of Common Stock, par value $0.0001 per share (the \u201c", False),
      ("Common Stock", True),
      ("\u201d), and (ii) 5,500,000 shares of Series A Preferred Stock, par value $0.0001 per share (the \u201c", False),
      ("Series A Preferred Stock", True),
      ("\u201d), all of which shares of Series A Preferred Stock are held of record by Cascade Kestridge Ventures, L.P. (\u201c", False),
      ("Cascade", True),
      ("\u201d). Each share of Common Stock is entitled to one (1) vote, and each share of Series A Preferred Stock is entitled to one (1) vote per share on an as-converted basis (based on the initial one-to-one (1:1) conversion ratio in effect as of the Record Date). Accordingly, the total voting power of the Corporation as of the Record Date was 15,700,000 votes, and the minimum number of votes necessary to authorize the actions set forth herein at a meeting at which all shares entitled to vote thereon were present and voted is 7,850,001 votes.", False)], align=J)

rich([("D. Series A Protective Provisions.", True),
      (" The Existing Charter contains protective provisions set forth in Section 4.3.7 thereof (the \u201c", False),
      ("Series A Protective Provisions", True),
      ("\u201d) that require, for so long as at least 2,750,000 shares of Series A Preferred Stock remain outstanding, the prior written consent or affirmative vote of the holders of at least a majority of the then-outstanding shares of Series A Preferred Stock, voting as a separate class, before the Corporation may take certain actions, including, without limitation: (i) amending, altering, or repealing any provision of the Existing Charter in a manner that adversely affects or alters the rights, preferences, privileges, or powers of the Series A Preferred Stock (Section 4.3.7(a)); (ii) increasing or decreasing the total authorized number of shares of Common Stock or Preferred Stock (Section 4.3.7(b)); and (iii) authorizing or issuing, or obligating the Corporation to authorize or issue, any equity security having rights, preferences, or privileges senior to or on parity with the Series A Preferred Stock with respect to dividends, liquidation preference, redemption, or voting (Section 4.3.7(c)). The minimum number of shares of Series A Preferred Stock necessary to give the separate class consent required by the Series A Protective Provisions is 2,750,001 shares.", False)], align=J)

rich([("E. Implication of the Series A Protective Provisions.", True),
      (" The actions approved by this written consent implicate each of clauses (a), (b), and (c) of Section 4.3.7 of the Existing Charter, in that the Restated Charter (i) amends and restates the Existing Charter in its entirety and restructures the Corporation\u2019s preferred stock framework, (ii) increases the total authorized number of shares of Preferred Stock from 7,000,000 to 15,000,000, and (iii) designates 8,000,000 shares of Series B Preferred Stock, which ranks senior to the Series A Preferred Stock with respect to the distribution of assets upon a liquidation, dissolution, or winding up of the Corporation (and upon a Deemed Liquidation Event). Accordingly, the approval of the holders of at least a majority of the outstanding shares of Series A Preferred Stock, voting as a separate class, is required in addition to the approval of the holders of a majority of the outstanding shares of capital stock entitled to vote thereon, voting together as a single class.", False)], align=J)

rich([("F. Sufficiency of Consents.", True),
      (" The stockholders executing this written consent hold, in the aggregate, 13,500,000 votes, consisting of 8,000,000 votes attributable to shares of Common Stock and 5,500,000 votes attributable to shares of Series A Preferred Stock voting on an as-converted basis. Such votes constitute (i) at least a majority of the total outstanding voting power of the Corporation (13,500,000 votes, exceeding the 7,850,001 votes required to satisfy the general stockholder approval requirement) and (ii) at least a majority of the outstanding shares of Series A Preferred Stock, voting as a separate class (5,500,000 shares, exceeding the 2,750,001 shares required to satisfy the Series A Protective Provisions).", False)], align=J)

rich([("G. Notice to Non-Consenting Stockholders.", True),
      (" Promptly following the effectiveness of this written consent, and in any event within ten (10) days after the date on which this written consent becomes effective, the Corporation shall deliver written notice of the actions taken hereby to each stockholder of record as of the Record Date who did not execute this written consent, in accordance with Section 228(e) of the DGCL and Section 3.4 of that certain Investors\u2019 Rights Agreement, dated as of June 18, 2021, by and among the Corporation, Cascade Kestridge Ventures, L.P., Priya Narayanan, and Marcus Holt (the \u201c", False),
      ("IRA", True),
      ("\u201d).", False)], align=J)

rich([("H. Northpoint Growth Partners, L.P.", True),
      (" Northpoint Growth Partners, L.P. (\u201c", False), ("Northpoint", True),
      ("\u201d) is not a stockholder of record of the Corporation as of the Record Date and, accordingly, is not entitled to execute, and has not executed, this written consent. Northpoint will become a stockholder of the Corporation only upon the closing of the Series B Preferred Stock financing, at which time it is expected to acquire 6,000,000 shares of Series B Preferred Stock.", False)], align=J)

rich([("I. Effectiveness.", True),
      (" This written consent shall become effective only upon the execution and delivery to the Corporation of this written consent by stockholders holding a sufficient number of votes to satisfy both (i) the general stockholder approval requirement described in Recital C and (ii) the separate class vote requirement under the Series A Protective Provisions described in Recital D. The Corporation shall record the date on which the last such signature is delivered as the effective date of this written consent (the \u201c", False),
      ("Effective Date", True),
      ("\u201d).", False)], align=J)

# ============================================================
# RESOLUTIONS
# ============================================================
para("RESOLUTIONS", bold=True, underline=True, space_after=6, space_before=8)

rich([("NOW, THEREFORE, BE IT RESOLVED,", True),
      (" that the undersigned stockholders, constituting the holders of the requisite votes required to take the following actions under the DGCL, the Existing Charter, and the Bylaws, hereby consent to and adopt the following resolutions:", False)], align=J)

# --- Resolution 1 ---
para("1. Approval and Adoption of the Second Amended and Restated Certificate of Incorporation.", bold=True, space_before=6, space_after=4)
rich([("RESOLVED,", True),
      (" that the Second Amended and Restated Certificate of Incorporation of the Corporation, in substantially the form approved by the Board on April 22, 2025 and attached to the Board\u2019s resolutions as Exhibit A (the \u201c", False),
      ("Restated Charter", True),
      ("\u201d), is hereby approved and adopted in its entirety, and the Corporation is hereby authorized to file the Restated Charter with the Secretary of State of the State of Delaware pursuant to Sections 242 and 245 of the DGCL.", False)], align=J)
rich([("RESOLVED FURTHER,", True),
      (" that the Restated Charter, among other things: (a) increases the total number of authorized shares of capital stock of the Corporation from 25,000,000 to 45,000,000; (b) increases the authorized number of shares of Common Stock from 18,000,000 to 30,000,000; (c) increases the authorized number of shares of Preferred Stock from 7,000,000 to 15,000,000; (d) designates 8,000,000 shares of Preferred Stock as Series B Preferred Stock; and (e) continues the designation of 7,000,000 shares of Preferred Stock as Series A Preferred Stock, with the rights, preferences, privileges, and restrictions of the Series A Preferred Stock preserved and unchanged except as expressly set forth in the Restated Charter.", False)], align=J)

# --- Resolution 2 ---
para("2. Approval and Adoption of the 2025 Equity Incentive Plan.", bold=True, space_before=6, space_after=4)
rich([("RESOLVED,", True),
      (" that the Lumivex Technologies, Inc. 2025 Equity Incentive Plan, in substantially the form approved by the Board on April 22, 2025 and attached to the Board\u2019s resolutions as Exhibit B (the \u201c", False),
      ("2025 Plan", True),
      ("\u201d), is hereby approved and adopted, including the reservation of 4,000,000 shares of Common Stock for issuance upon the exercise, vesting, or settlement of awards granted thereunder, and including the evergreen provision providing for automatic annual increases in the number of shares reserved for issuance thereunder on January 1 of each calendar year, commencing January 1, 2026, in an amount equal to the lesser of (a) five percent (5%) of the fully diluted outstanding shares of the Corporation as of the preceding December 31, (b) 2,000,000 shares, or (c) such lesser number of shares as may be determined by the Board.", False)], align=J)
rich([("RESOLVED FURTHER,", True),
      (" that, consistent with Section 422 of the Internal Revenue Code of 1986, as amended, and the Treasury Regulations promulgated thereunder, the maximum aggregate number of shares that may be issued pursuant to incentive stock options under the 2025 Plan shall be limited to the initial 4,000,000 shares reserved thereunder, and that shares added to the 2025 Plan through the annual evergreen provision shall not be eligible for issuance as incentive stock options unless and until such additional shares are separately approved by the stockholders of the Corporation within the time periods required by Section 422 of the Internal Revenue Code.", False)], align=J)
rich([("RESOLVED FURTHER,", True),
      (" that the Corporation\u2019s 2019 Equity Incentive Plan (the \u201c", False), ("2019 Plan", True),
      ("\u201d) is hereby terminated as to new grants effective upon the effectiveness of the 2025 Plan, provided that all outstanding awards under the 2019 Plan (including options to purchase an aggregate of 2,800,000 shares of Common Stock) shall survive such termination and shall continue to be governed by and subject to the terms and conditions of the 2019 Plan as in effect immediately prior to such termination.", False)], align=J)

# --- Resolution 3 ---
para("3. Ratification of the Issuance of Series B Preferred Stock.", bold=True, space_before=6, space_after=4)
rich([("RESOLVED,", True),
      (" that the issuance and sale by the Corporation of up to 7,200,000 shares of Series B Preferred Stock at a purchase price of $2.50 per share, for aggregate gross proceeds of up to $18,000,000, to Northpoint Growth Partners, L.P. (6,000,000 shares for $15,000,000) and Cascade Kestridge Ventures, L.P. (1,200,000 shares for $3,000,000), on the terms and conditions set forth in the Series B Preferred Stock Purchase Agreement and the related transaction documents, is hereby ratified, approved, and confirmed in all respects.", False)], align=J)
rich([("RESOLVED FURTHER,", True),
      (" that the Corporation shall not issue any shares of Series B Preferred Stock, and the closing of the Series B Preferred Stock financing shall not occur, unless and until the Restated Charter has been filed with, and accepted by, the Secretary of State of the State of Delaware and has become effective.", False)], align=J)

# --- Resolution 4 ---
para("4. Authorization of Officers.", bold=True, space_before=6, space_after=4)
rich([("RESOLVED,", True),
      (" that the Chief Executive Officer, the Chief Technology Officer, the Secretary, and any other proper officers of the Corporation be, and each of them hereby is, authorized and empowered, acting singly or jointly, for and on behalf of the Corporation, to take any and all actions and to execute and deliver any and all documents, certificates, instruments, and filings as may be necessary, appropriate, or desirable to carry out the purposes and intent of the foregoing resolutions, including, without limitation, to (a) execute and file the Restated Charter with the Secretary of State of the State of Delaware at such time as the Board may direct, and to make such ministerial and non-substantive changes thereto as may be required for acceptance of the filing; (b) execute and deliver the Series B Preferred Stock Purchase Agreement and the other transaction documents; and (c) deliver notice to non-consenting stockholders as required by Section 228(e) of the DGCL and Section 3.4 of the IRA.", False)], align=J)

# --- Resolution 5 ---
para("5. Ratification of Prior Actions.", bold=True, space_before=6, space_after=4)
rich([("RESOLVED,", True),
      (" that all actions heretofore taken by the officers and directors of the Corporation in connection with, or in furtherance of, the matters approved by the foregoing resolutions are hereby ratified, confirmed, and approved in all respects as the acts and deeds of the Corporation.", False)], align=J)

# ============================================================
# EFFECTIVENESS / 228(c)
# ============================================================
para("EFFECTIVENESS AND SECTION 228(c) CONFIRMATION", bold=True, underline=True, space_before=8, space_after=6)
rich([("This written consent is executed and delivered pursuant to Section 228 of the DGCL. This written consent shall not be effective to take the corporate actions referred to herein unless and until written consents signed by the holders of outstanding stock having not less than the minimum number of votes that would be necessary to authorize or take such actions at a meeting at which all shares entitled to vote thereon were present and voted \u2014 that is, (i) at least 7,850,001 votes voting together as a single class and (ii) at least 2,750,001 shares of Series A Preferred Stock voting as a separate class \u2014 have been delivered to the Corporation within sixty (60) days of the earliest dated consent delivered to the Corporation, as required by Section 228(c) of the DGCL.", False)], align=J)
rich([("The undersigned acknowledge and confirm that all signatures to this written consent are being delivered to the Corporation on the same date, April 28, 2025, and that such date is within sixty (60) days of the earliest dated consent delivered to the Corporation. The Effective Date of this written consent is April 28, 2025, being the date on which the last of the requisite signatures was delivered to the Corporation.", False)], align=J)

# ============================================================
# SIGNATURE BLOCKS
# ============================================================
doc.add_page_break()
para("SIGNATURES", bold=True, underline=True, align=C, space_after=8)
rich([("IN WITNESS WHEREOF, the undersigned, being stockholders of record of Lumivex Technologies, Inc. as of the Record Date, have executed this Written Consent of the Stockholders in Lieu of a Special Meeting as of April 28, 2025.", False)], align=J, space_after=10)

# --- Block 1: General vote ---
para("PART I \u2014 GENERAL STOCKHOLDER APPROVAL", bold=True, space_before=4, space_after=2)
rich([("(Voting together as a single class on all matters presented for stockholder approval)", False, True)], space_after=8)

def sig_block(name, capacity, shares_line, votes_line):
    rich([("By: ______________________________________", False)], space_after=2)
    rich([("Name: ", True), (name, False)], space_after=2)
    rich([("Capacity: ", True), (capacity, False)], space_after=2)
    rich([(shares_line, False)], space_after=2)
    rich([(votes_line, False)], space_after=2)
    rich([("Date: April 28, 2025", False)], space_after=10)

sig_block("Priya Narayanan",
          "Stockholder (holder of Common Stock)",
          "Shares of Common Stock held as of the Record Date: 4,200,000",
          "Votes cast on an as-converted basis: 4,200,000")

sig_block("Marcus Holt",
          "Stockholder (holder of Common Stock)",
          "Shares of Common Stock held as of the Record Date: 3,800,000",
          "Votes cast on an as-converted basis: 3,800,000")

sig_block("Cascade Kestridge Ventures, L.P.",
          "Stockholder (holder of Series A Preferred Stock), voting together with the holders of Common Stock as a single class on an as-converted basis",
          "Shares of Series A Preferred Stock held as of the Record Date: 5,500,000",
          "Votes cast on an as-converted basis: 5,500,000")

rich([("By: ______________________________________", False)], space_after=2)
rich([("Name: Ellen Chao", False)], space_after=2)
rich([("Title: Managing Partner, Cascade Kestridge Ventures GP, LLC, its General Partner", False)], space_after=10)

# --- Block 2: Series A separate class vote ---
para("PART II \u2014 SERIES A PREFERRED STOCK SEPARATE CLASS CONSENT", bold=True, space_before=6, space_after=2)
rich([("(Voting as a separate class pursuant to the Protective Provisions set forth in Section 4.3.7 of the Amended and Restated Certificate of Incorporation filed June 18, 2021)", False, True)], space_after=8)

rich([("The undersigned, being the holder of record of all of the outstanding shares of Series A Preferred Stock of Lumivex Technologies, Inc. as of the Record Date, hereby consents, voting as a separate class pursuant to the Series A Protective Provisions, to each of the resolutions set forth in this written consent, including the approval and adoption of the Restated Charter, the increase in the authorized number of shares of Preferred Stock, and the designation and issuance of the Series B Preferred Stock.", False)], align=J, space_after=8)

rich([("By: ______________________________________", False)], space_after=2)
rich([("Name: Ellen Chao", False)], space_after=2)
rich([("Capacity: ", True), ("Holder of Series A Preferred Stock, voting as a separate class", False)], space_after=2)
rich([("Entity: Cascade Kestridge Ventures, L.P.", False)], space_after=2)
rich([("Title: Managing Partner, Cascade Kestridge Ventures GP, LLC, its General Partner", False)], space_after=2)
rich([("Shares of Series A Preferred Stock held as of the Record Date: 5,500,000", False)], space_after=2)
rich([("Shares of Series A Preferred Stock consenting as a separate class: 5,500,000 (exceeding the 2,750,001 shares required)", False)], space_after=2)
rich([("Date: April 28, 2025", False)], space_after=10)

# ============================================================
# FOOTER NOTE
# ============================================================
hrule()
rich([("Note: ", True, True),
      ("This written consent is being executed by stockholders of record as of the Record Date only. Northpoint Growth Partners, L.P. is not a stockholder of record as of the Record Date and is not a signatory hereto. Prompt written notice of the actions taken by this written consent will be delivered to each stockholder who did not execute this written consent within ten (10) days after the Effective Date, in accordance with Section 228(e) of the DGCL and Section 3.4 of the IRA.", False, True)], align=J, size=9)

doc.save('/workspace/output/stockholder-written-consent.docx')
print("saved consent")
