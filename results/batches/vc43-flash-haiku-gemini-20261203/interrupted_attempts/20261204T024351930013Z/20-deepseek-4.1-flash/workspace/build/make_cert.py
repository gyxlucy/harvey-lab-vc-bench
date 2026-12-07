from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# Base style
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(10)
style.paragraph_format.line_spacing = 1.15

for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

def para(text="", bold=False, italic=False, align=None, size=None, space_after=None, underline=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.underline = underline
        if size:
            r.font.size = Pt(size)
    return p

def rich(parts, align=None, space_after=None, indent=None):
    """parts: list of (text, bold, italic, underline)"""
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if indent is not None:
        p.paragraph_format.left_indent = Inches(indent)
    for t in parts:
        text = t[0]
        bold = t[1] if len(t) > 1 else False
        italic = t[2] if len(t) > 2 else False
        underline = t[3] if len(t) > 3 else False
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.underline = underline
    return p

C = WD_ALIGN_PARAGRAPH.CENTER
J = WD_ALIGN_PARAGRAPH.JUSTIFY
L = WD_ALIGN_PARAGRAPH.LEFT

# ---------- HEADER ----------
para("OFFICER'S CLOSING CERTIFICATE", bold=True, align=C, size=14, space_after=2)
para("MERIDIAN BIOWORKS, INC.", bold=True, align=C, size=12, space_after=2)
para("Series B Preferred Stock Financing", italic=True, align=C, size=11, space_after=2)
para("Dated as of July 18, 2025", align=C, size=11, space_after=14)

# ---------- INTRO ----------
rich([("Reference is made to that certain ", False),
      ("Series B Preferred Stock Purchase Agreement", True),
      (", dated as of July 11, 2025 (the \u201c", False),
      ("Purchase Agreement", True),
      ("\u201d), by and among ", False),
      ("Meridian Bioworks, Inc.", True),
      (", a Delaware corporation (the \u201c", False),
      ("Company", True),
      ("\u201d), and the investors listed on the Schedule of Purchasers attached thereto as Schedule A (each, an \u201c", False),
      ("Investor", True),
      ("\u201d and collectively, the \u201c", False),
      ("Investors", True),
      ("\u201d). Capitalized terms used but not otherwise defined in this certificate (this \u201c", False),
      ("Certificate", True),
      ("\u201d) have the respective meanings ascribed to them in the Purchase Agreement.", False)], align=J)

rich([("This Certificate is delivered by the undersigned, in her capacity as President of the Company, pursuant to ", False),
      ("Section 6.1(d)", True),
      (" of the Purchase Agreement, in connection with the closing of the purchase and sale of shares of the Company\u2019s Series B Preferred Stock contemplated by the Purchase Agreement (the \u201c", False),
      ("Closing", True),
      ("\u201d). The undersigned hereby certifies, in her capacity as an officer of the Company and not in her individual capacity, as of the Closing Date, as follows:", False)], align=J)

# ---------- SECTION 1 ----------
para("1.  Representations and Warranties (Section 6.1(a)).", bold=True, space_after=6)
rich([("The representations and warranties of the Company contained in Article 3 of the Purchase Agreement are true and correct in all respects as of the Signing Date, and are true and correct in all respects as of the Closing Date as though made on and as of the Closing Date (except for representations and warranties that speak as of a specific date, which are true and correct in all respects as of such specific date), in each case except where the failure of such representations and warranties to be true and correct as of the Closing Date (disregarding all qualifications and exceptions contained therein relating to materiality or Material Adverse Effect) would not, individually or in the aggregate, reasonably be expected to have a Material Adverse Effect; ", False),
      ("provided, however", True),
      (", that the foregoing certification is subject to the matters set forth on ", False),
      ("Schedule 1", True),
      (" attached hereto and incorporated herein by reference, which matters have been disclosed to the Investors in writing.", False)], align=J)

# ---------- SECTION 2 ----------
para("2.  Performance of Covenants (Section 6.1(b)).", bold=True, space_after=6)
rich([("The Company has performed and complied in all material respects with all covenants, agreements, and conditions contained in the Purchase Agreement that are required to be performed or complied with by the Company on or before the Closing Date, ", False),
      ("provided, however", True),
      (", that the foregoing certification is subject to the matters set forth on ", False),
      ("Schedule 1", True),
      (" attached hereto.", False)], align=J)

# ---------- SECTION 3 ----------
para("3.  Restated Charter (Section 6.1(c)).", bold=True, space_after=6)
rich([("The Third Amended and Restated Certificate of Incorporation of the Company (the \u201c", False),
      ("Restated Charter", True),
      ("\u201d), in the form attached as Exhibit A to the Purchase Agreement, has been filed with, and accepted by, the Secretary of State of the State of Delaware and is in full force and effect as of the Closing.", False)], align=J)

# ---------- SECTION 4 ----------
para("4.  No Material Adverse Effect (Sections 6.1(j) and 3.9).", bold=True, space_after=6)
rich([("No Material Adverse Effect has occurred since the Signing Date and is continuing as of the Closing Date, and no Material Adverse Effect has occurred since December 31, 2024, in each case subject to the matters set forth on ", False),
      ("Schedule 1", True),
      (" attached hereto. The Company acknowledges that the certification in this Section 4 is separate from, and does not limit, the Compliance Certificate delivered pursuant to Section 6.1(g) of the Purchase Agreement.", False)], align=J)

# ---------- SECTION 5 ----------
para("5.  Capitalization and Valid Issuance (Sections 3.3 and 3.4).", bold=True, space_after=6)
rich([("The shares of Series B Preferred Stock to be issued and sold to the Investors at the Closing, when issued, sold, and delivered in accordance with the terms of, and for the consideration set forth in, the Purchase Agreement, will be validly issued, fully paid, and nonassessable, and will be issued in compliance with the Restated Charter and all applicable federal and state securities laws. The Company\u2019s capitalization as of immediately prior to the Closing is as set forth on ", False),
      ("Schedule 2", True),
      (" attached hereto.", False)], align=J)

# ---------- SECTION 6 ----------
para("6.  No Legal Impediment.", bold=True, space_after=6)
rich([("No order, judgment, injunction, decree, or ruling of any court or governmental authority is in effect that prohibits or restrains the consummation of the transactions contemplated by the Purchase Agreement, and no Proceeding seeking any such order, judgment, injunction, decree, or ruling is pending or, to the knowledge of the undersigned, threatened.", False)], align=J)

# ---------- SECTION 7 ----------
para("7.  Authority.", bold=True, space_after=6)
rich([("The undersigned is the duly elected, qualified, and acting President of the Company and is authorized to execute and deliver this Certificate on behalf of the Company pursuant to the resolutions of the Board of Directors of the Company adopted by unanimous written consent effective as of July 10, 2025.", False)], align=J)

# ---------- SECTION 8 ----------
para("8.  Reliance; No Personal Liability.", bold=True, space_after=6)
rich([("The undersigned executes this Certificate solely in her capacity as an officer of the Company and not in her individual capacity, and the Investors and their respective counsel are entitled to rely upon this Certificate in connection with the Closing. Nothing in this Certificate shall be deemed to create any personal liability on the part of the undersigned.", False)], align=J)

# ---------- SIGNATURE ----------
para("", space_after=6)
rich([("IN WITNESS WHEREOF", True),
      (", the undersigned has executed this Officer\u2019s Closing Certificate as of the Closing Date first written above.", False)], align=J)
para("", space_after=10)

para("MERIDIAN BIOWORKS, INC.", bold=True, space_after=18)
para("By: ______________________________________", space_after=2)
para("Name: Dr. Priya Nagarajan", space_after=2)
para("Title: President and Chief Executive Officer", space_after=2)
para("Date: July 18, 2025", space_after=2)

doc.add_page_break()

# ================= SCHEDULE 1 =================
para("SCHEDULE 1", bold=True, align=C, size=13, space_after=2)
para("Disclosed Exceptions and Qualifications", bold=True, align=C, size=11, space_after=2)
para("to the Officer\u2019s Closing Certificate", italic=True, align=C, size=10, space_after=12)

rich([("The certifications set forth in Sections 1, 2, and 4 of the Officer\u2019s Closing Certificate are qualified by the following matters, each of which has been disclosed to the Investors in writing. Each disclosure below is made solely for purposes of the bring-down of the Company\u2019s representations and warranties to the Closing Date and the related closing conditions, and shall not be deemed to cure any breach of any representation or warranty made as of the Signing Date or to limit any right or remedy of the Investors under the Purchase Agreement.", False)], align=J)

para("A.  USPTO Office Action \u2014 U.S. Patent Application No. 17/891,204 (Section 3.12).", bold=True, space_after=6)
rich([("On July 14, 2025, the Company received a non-final Office Action from the United States Patent and Trademark Office rejecting all claims of pending U.S. patent application No. 17/891,204, titled \u201cMethods for Enhanced Terpene Biosynthesis,\u201d under 35 U.S.C. \u00a7 103. Application No. 17/891,204 is one of the Company\u2019s six pending U.S. patent applications. The Company\u2019s outside intellectual property counsel, Barnwell Pryor LLP, has reviewed the Office Action and has advised that the claims can be amended to overcome the rejection and that the rejection is routine and does not indicate a fundamental patentability deficiency. The Office Action does not constitute a final rejection, does not result in abandonment of the application, and does not affect the Company\u2019s ownership of, or rights in, any of its twelve (12) issued U.S. utility patents. The Company has confirmed that the technology covered by Application No. 17/891,204 is not material to any current commercial product of the Company. The Company has updated Schedule 3.12 of the Disclosure Schedules to reflect this Office Action.", False)], align=J)

para("B.  Termination of Karen Mitsuhara (Sections 3.10 and 3.15).", bold=True, space_after=6)
rich([("On July 15, 2025, the Company terminated the employment of Karen Mitsuhara, formerly Director of Business Development, for cause based on the falsification of expense reports. Ms. Mitsuhara held options to purchase 85,000 shares of Common Stock under the 2020 Equity Incentive Plan, of which 53,125 were vested and 31,875 were unvested as of the termination date. The 31,875 unvested options were forfeited upon termination in accordance with the terms of the Plan, and the 53,125 vested options remain subject to the Plan\u2019s post-termination exercise provisions. As of the Closing Date, no demand letter, charge, complaint, arbitration, or lawsuit has been filed or, to the knowledge of the undersigned, threatened in writing by or on behalf of Ms. Mitsuhara. The Company is aware that Ms. Mitsuhara retained counsel prior to her departure and that she may assert a claim relating to her termination. The Company has updated Schedule 3.10 of the Disclosure Schedules to disclose this matter. The Company does not believe that this matter, individually or in the aggregate, would reasonably be expected to have a Material Adverse Effect.", False)], align=J)

para("C.  Q2 2025 Revenue Results (Sections 3.8, 3.9, and 6.1(j)).", bold=True, space_after=6)
rich([("The Company\u2019s revenue for the fiscal quarter ended June 30, 2025 was approximately $890,000, representing a decline of approximately $535,000 (approximately 37.5%) from the Company\u2019s revenue of approximately $1,425,000 for the fiscal quarter ended March 31, 2025. Management attributes the decline to the timing of purchase orders from two industrial customers and expects revenue to recover in the third quarter of 2025 as the delayed orders are fulfilled. The Company has provided the Investors with the Company\u2019s preliminary and final Q2 2025 revenue results. The Company does not believe that this decline, individually or in the aggregate, constitutes or would reasonably be expected to result in a Material Adverse Effect, and the Company has updated Schedule 3.9 of the Disclosure Schedules to reflect this matter.", False)], align=J)

para("D.  Xenolix Corporation Cease-and-Desist Letter (Section 3.10).", bold=True, space_after=6)
rich([("The cease-and-desist letter from Xenolix Corporation dated April 22, 2025, previously disclosed on Schedule 3.10 of the Disclosure Schedules, remains unchanged in status. As of the Closing Date, no lawsuit, arbitration, or other formal proceeding has been commenced by Xenolix, and no further written communication has been received from Xenolix or its counsel since the Company\u2019s May 20, 2025 response. The Company\u2019s outside intellectual property counsel, Barnwell Pryor LLP, continues to assess the claim as without substantial merit.", False)], align=J)

para("E.  IRS Review of FY 2023 Research and Development Tax Credit (Section 3.16).", bold=True, space_after=6)
rich([("The Company\u2019s claim for a federal research and development tax credit of approximately $412,000 for the fiscal year ended December 31, 2023, previously disclosed on Schedule 3.16 of the Disclosure Schedules, remains under review by the Internal Revenue Service. As of the Closing Date, the Company has not received any determination letter, notice of proposed adjustment, statutory notice of deficiency, or other adverse communication from the IRS with respect to this review.", False)], align=J)

para("F.  Good Standing Certificates (Sections 3.1 and 6.1(i)).", bold=True, space_after=6)
rich([("The Company has delivered certificates of good standing from the Secretary of State of the State of Delaware (dated July 15, 2025) and the Secretary of the Commonwealth of Massachusetts (dated July 14, 2025). The certificate of good standing from the Secretary of State of the State of California is dated July 10, 2025, which is more than five (5) business days prior to the Closing Date. The Company has requested, and expects to deliver prior to or promptly following the Closing, an updated California certificate of good standing dated within five (5) business days of the Closing Date.", False)], align=J)

para("G.  Series B Share Authorization and Issuance (Sections 2.1, 3.3, and 3.4).", bold=True, space_after=6)
rich([("The Restated Charter authorizes 12,246,666 shares of Series B Preferred Stock. The Schedule of Purchasers to the Purchase Agreement provides for the issuance of an aggregate of 12,250,643 shares of Series B Preferred Stock, which exceeds the number of authorized shares of Series B Preferred Stock by 3,977 shares. The Company and the Investors have agreed to reconcile the number of shares to be issued with the authorized share count, and the Company will not issue any shares of Series B Preferred Stock in excess of the number authorized under the Restated Charter. See ", False),
      ("Schedule 2", True),
      (" for the Company\u2019s capitalization as of immediately prior to the Closing.", False)], align=J)

doc.add_page_break()

# ================= SCHEDULE 2 =================
para("SCHEDULE 2", bold=True, align=C, size=13, space_after=2)
para("Capitalization as of Immediately Prior to the Closing", bold=True, align=C, size=11, space_after=12)

rich([("The following sets forth the capitalization of the Company as of immediately prior to the Closing, after giving effect to the filing of the Restated Charter but prior to the issuance of the Series B Preferred Stock:", False)], align=J)

# Table
rows = [
    ("Class / Series", "Shares Authorized", "Shares Outstanding / Reserved"),
    ("Common Stock", "60,000,000", "6,830,000 outstanding"),
    ("Series Seed Preferred Stock", "3,100,000", "3,100,000 outstanding"),
    ("Series A Preferred Stock", "7,333,334", "7,333,334 outstanding"),
    ("Series B Preferred Stock", "12,246,666", "0 outstanding"),
    ("2020 Equity Incentive Plan (reserved)", "\u2014", "3,950,000 reserved (2,310,000 outstanding options; 1,640,000 available)"),
    ("Total", "82,680,000", "\u2014"),
]
table = doc.add_table(rows=0, cols=3)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, r in enumerate(rows):
    cells = table.add_row().cells
    for j, val in enumerate(r):
        cells[j].text = ""
        p = cells[j].paragraphs[0]
        run = p.add_run(val)
        run.font.size = Pt(9.5)
        run.font.name = 'Times New Roman'
        if i == 0 or i == len(rows)-1:
            run.bold = True

para("", space_after=8)
rich([("Note:", True),
      (" The number of shares of Series B Preferred Stock to be issued at the Closing is subject to reconciliation with the 12,246,666 shares of Series B Preferred Stock authorized under the Restated Charter, as described in paragraph G of Schedule 1.", False)], align=J)

doc.save("output/officers-closing-certificate.docx")
print("Saved certificate")
