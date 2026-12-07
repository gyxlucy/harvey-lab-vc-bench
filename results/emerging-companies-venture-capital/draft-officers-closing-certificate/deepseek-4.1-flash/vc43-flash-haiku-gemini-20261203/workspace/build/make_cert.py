from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# Base styles
st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(10)
st.paragraph_format.line_spacing = 1.15

for s in doc.sections:
    s.top_margin = Inches(1)
    s.bottom_margin = Inches(1)
    s.left_margin = Inches(1)
    s.right_margin = Inches(1)

def para(text='', bold=False, italic=False, align=None, size=None, space_after=None,
         underline=False, indent=None, first_line=None, style=None):
    p = doc.add_paragraph(style=style)
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    if first_line is not None: p.paragraph_format.first_line_indent = Inches(first_line)
    if text:
        r = p.add_run(text)
        r.bold = bold; r.italic = italic; r.underline = underline
        if size: r.font.size = Pt(size)
    return p

def rich(parts, align=None, space_after=None, indent=None, first_line=None):
    """parts: list of (text, bold, italic, underline)"""
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if indent is not None: p.paragraph_format.left_indent = Inches(indent)
    if first_line is not None: p.paragraph_format.first_line_indent = Inches(first_line)
    for t in parts:
        text = t[0]; b = t[1] if len(t)>1 else False
        i = t[2] if len(t)>2 else False; u = t[3] if len(t)>3 else False
        r = p.add_run(text); r.bold=b; r.italic=i; r.underline=u
    return p

C = WD_ALIGN_PARAGRAPH.CENTER
J = WD_ALIGN_PARAGRAPH.JUSTIFY

# ---------------- HEADER ----------------
para("EXECUTION VERSION", bold=True, align=C, size=9, space_after=2)
para("PRIVILEGED AND CONFIDENTIAL", bold=True, align=C, size=9, space_after=18)

para("OFFICER'S CLOSING CERTIFICATE", bold=True, align=C, size=15, space_after=4)
para("MERIDIAN BIOWORKS, INC.", bold=True, align=C, size=13, space_after=4)
para("Series B Preferred Stock Financing", italic=True, align=C, size=11, space_after=18)

para("Dated as of July 18, 2025", bold=True, align=C, space_after=18)

# ---------------- INTRO ----------------
rich([("To the Investors listed on the Schedule of Purchasers attached as Schedule A to the Series B "
       "Preferred Stock Purchase Agreement (each, an ", False),
      ("\u201cInvestor\u201d", False), (" and collectively, the ", False), ("\u201cInvestors\u201d", False),
      ("), and to Kessler Vance LLP, as counsel to the Investors:", False)], align=J)

rich([("Reference is made to that certain ", False),
      ("Series B Preferred Stock Purchase Agreement", True),
      (", dated as of July 11, 2025 (the ", False), ("\u201cPurchase Agreement\u201d", False),
      ("), by and among Meridian Bioworks, Inc., a Delaware corporation (the ", False),
      ("\u201cCompany\u201d", False), ("), and the Investors. Capitalized terms used but not otherwise defined "
       "in this certificate (this ", False), ("\u201cCertificate\u201d", False),
      (") have the respective meanings ascribed to them in the Purchase Agreement.", False)], align=J)

rich([("The undersigned, Dr. Priya Nagarajan, in her capacity as President and Chief Executive Officer of "
       "the Company, and not in her individual capacity, hereby certifies to the Investors, pursuant to "
       "Section 6.1(d) of the Purchase Agreement, as follows:", False)], align=J)

# ---------------- 1. REPRESENTATIONS ----------------
para("1.  Representations and Warranties.", bold=True, space_after=6)
rich([("The representations and warranties of the Company set forth in Article 3 of the Purchase Agreement "
       "are true and correct in all respects as of the Signing Date, and are true and correct in all respects "
       "as of the Closing Date as though made on and as of the Closing Date (except for representations and "
       "warranties that speak as of a specific date, which are true and correct in all respects as of such "
       "specific date), except where the failure of such representations and warranties to be true and correct "
       "as of the Closing Date (disregarding all qualifications and exceptions contained therein relating to "
       "materiality or Material Adverse Effect for purposes of determining the accuracy thereof) would not, "
       "individually or in the aggregate, reasonably be expected to have a Material Adverse Effect.", False)],
     align=J, indent=0.3)

rich([("Without limiting the generality of the foregoing, and as required by Section 6.1(a) of the Purchase "
       "Agreement, the undersigned further confirms that the Disclosure Schedules delivered by the Company to "
       "the Investors on the Signing Date remain true, correct, and complete in all material respects as of "
       "the Closing Date, subject to the matters described in ", False),
      ("Paragraph 4", True), (" of this Certificate.", False)], align=J, indent=0.3)

# ---------------- 2. COVENANTS ----------------
para("2.  Performance of Covenants.", bold=True, space_after=6)
rich([("The Company has performed and complied in all material respects with all covenants, agreements, and "
       "conditions contained in the Purchase Agreement that are required to be performed or complied with by "
       "the Company on or before the Closing Date, including, without limitation, the covenants set forth in "
       "Section 5.1 (Filing of Restated Charter), Section 5.2 (Blue Sky Compliance), Section 5.5 (Disclosure "
       "Schedule Updates), Section 5.6 (Management Rights Letters), and Section 5.7 (Conduct of Business).", False)],
     align=J, indent=0.3)

# ---------------- 3. NO MAE ----------------
para("3.  No Material Adverse Effect.", bold=True, space_after=6)
rich([("No Material Adverse Effect has occurred since December 31, 2024, and no Material Adverse Effect has "
       "occurred since the Signing Date and is continuing as of the Closing Date, in each case as contemplated "
       "by Sections 6.1(g) and 6.1(j) of the Purchase Agreement. In making this certification, the undersigned "
       "has taken into account the matters described in ", False), ("Paragraph 4", True),
      (" of this Certificate and has concluded that none of such matters, individually or in the aggregate, "
       "constitutes or would reasonably be expected to constitute a Material Adverse Effect.", False)],
     align=J, indent=0.3)

# ---------------- 4. DISCLOSURE OF POST-SIGNING MATTERS ----------------
para("4.  Disclosure of Post-Signing Matters.", bold=True, space_after=6)
rich([("In accordance with Section 5.5 of the Purchase Agreement, the Company hereby discloses to the "
       "Investors the following events, occurrences, and developments that arose or were discovered after the "
       "Signing Date. The disclosures in this Paragraph 4 are made for purposes of determining the accuracy of "
       "the Company's representations and warranties as of the Closing Date under Section 6.1(a) and for "
       "purposes of determining whether the conditions set forth in Section 6.1 have been satisfied as of the "
       "Closing Date. Consistent with Section 5.5(a) of the Purchase Agreement, these disclosures do not cure "
       "any breach of any representation or warranty made as of the Signing Date.", False)], align=J, indent=0.3)

rich([("(a)  USPTO Office Action \u2014 U.S. Patent Application No. 17/891,204.", True),
      (" On July 14, 2025, the Company received a non-final Office Action from the United States Patent and "
       "Trademark Office rejecting all claims of pending U.S. patent application No. 17/891,204, titled "
       "\u201cMethods for Enhanced Terpene Biosynthesis,\u201d under 35 U.S.C. \u00a7 103. The Company's outside "
       "patent counsel, Barnwell Pryor LLP, has advised that the claims can be amended to overcome the rejection "
       "and considers the rejection routine. The Office Action does not constitute a final rejection, does not "
       "result in abandonment of the application, and does not affect the Company's ownership of, or the "
       "validity or enforceability of, any of the Company's twelve (12) issued U.S. utility patents. The Company "
       "has updated Schedule 3.12 of the Disclosure Schedules to reflect this matter.", False)], align=J, indent=0.3)

rich([("(b)  Termination of Karen Mitsuhara.", True),
      (" On July 15, 2025, the Company terminated the employment of Karen Mitsuhara, a Director-level employee, "
       "for cause. Ms. Mitsuhara held options to purchase 85,000 shares of Common Stock under the 2020 Equity "
       "Incentive Plan, of which 53,125 shares were vested and 31,875 shares were unvested as of the termination "
       "date. The 31,875 unvested options were forfeited upon termination in accordance with the terms of the "
       "2020 Equity Incentive Plan, and the 53,125 vested options remain subject to the post-termination exercise "
       "period set forth in the Plan. As of the Closing Date, no demand letter, charge, complaint, arbitration, "
       "or other proceeding has been filed or, to the knowledge of the Company, threatened in writing against "
       "the Company by Ms. Mitsuhara or her counsel. The Company has updated Schedule 3.10 of the Disclosure "
       "Schedules to reflect this matter.", False)], align=J, indent=0.3)

rich([("(c)  Second Quarter 2025 Revenue.", True),
      (" The Company's revenue for the fiscal quarter ended June 30, 2025 was approximately $890,000, as "
       "compared to revenue of approximately $1,425,000 for the fiscal quarter ended March 31, 2025. Management "
       "attributes the sequential decline to the timing of purchase orders from two industrial customers and "
       "expects revenue to recover in the third fiscal quarter of 2025 as the delayed orders are fulfilled. The "
       "Company has updated Schedule 3.9 of the Disclosure Schedules to reflect this matter.", False)],
     align=J, indent=0.3)

rich([("(d)  Landlord Rent Increase Notice.", True),
      (" On July 16, 2025, the Company's landlord for its laboratory and office space at 440 Genome Way, Suite "
       "310, Cambridge, Massachusetts provided written notice of a 4.2% increase in monthly base rent, from "
       "$38,500 to $40,117, effective September 1, 2025. The increase is within the maximum annual escalation "
       "permitted under the Company's existing lease and does not constitute a breach of, or default under, any "
       "representation, warranty, or covenant of the Company under the Purchase Agreement.", False)],
     align=J, indent=0.3)

rich([("(e)  Xenolix Corporation Matter \u2014 No Change.", True),
      (" The cease-and-desist letter from Xenolix Corporation dated April 22, 2025, previously disclosed on "
       "Schedule 3.10 of the Disclosure Schedules, remains unchanged. As of the Closing Date, no lawsuit, "
       "arbitration, or other formal proceeding has been commenced by Xenolix Corporation, and the Company has "
       "received no further written communication from Xenolix Corporation or its counsel since the Company's "
       "May 20, 2025 response.", False)], align=J, indent=0.3)

rich([("(f)  IRS Research and Development Tax Credit Review \u2014 No Change.", True),
      (" The Company's claim for a federal research and development tax credit of approximately $412,000 for "
       "the fiscal year ended December 31, 2023, previously disclosed on Schedule 3.16 of the Disclosure "
       "Schedules, remains under review by the Internal Revenue Service. As of the Closing Date, the Company has "
       "received no notice of proposed disallowance, adjustment, or assessment with respect to such claim.", False)],
     align=J, indent=0.3)

# ---------------- 5. CLOSING CONDITIONS ----------------
para("5.  Satisfaction of Closing Conditions.", bold=True, space_after=6)
rich([("Each of the conditions set forth in Section 6.1 of the Purchase Agreement that is required to be "
       "satisfied by the Company on or prior to the Closing Date has been satisfied or, to the extent permitted "
       "under the Purchase Agreement, waived in writing by the Investors holding a majority of the shares of "
       "Series B Preferred Stock being purchased thereunder, including, without limitation, the filing of the "
       "Restated Charter with, and the acceptance and certification thereof by, the Secretary of State of the "
       "State of Delaware, and the delivery of the Secretary's Certificate, the Compliance Certificate, the "
       "legal opinion of Company Counsel, and the management rights letters required under Section 6.1(h).", False)],
     align=J, indent=0.3)

# ---------------- 6. AUTHORITY ----------------
para("6.  Authority.", bold=True, space_after=6)
rich([("The undersigned is the duly elected, qualified, and acting President and Chief Executive Officer of "
       "the Company and is authorized to execute and deliver this Certificate on behalf of the Company pursuant "
       "to the resolutions duly adopted by the Board of Directors of the Company on July 10, 2025, which "
       "resolutions remain in full force and effect and have not been rescinded, amended, or modified. This "
       "Certificate is delivered pursuant to, and constitutes the Officer's Certificate contemplated by, "
       "Section 6.1(d) of the Purchase Agreement.", False)], align=J, indent=0.3)

# ---------------- 7. CAPACITY / RELIANCE ----------------
para("7.  Capacity; Reliance.", bold=True, space_after=6)
rich([("The undersigned executes this Certificate solely in her capacity as an officer of the Company and not "
       "in her individual capacity, and no personal liability is assumed or created by the execution and "
       "delivery of this Certificate. The Investors are entitled to rely on this Certificate in connection with "
       "the consummation of the transactions contemplated by the Purchase Agreement.", False)], align=J, indent=0.3)

# ---------------- SIGNATURE ----------------
para("", space_after=6)
rich([("IN WITNESS WHEREOF", True),
      (", the undersigned has executed this Officer's Closing Certificate as of the date first written above.", False)],
     align=J, space_after=24)

para("MERIDIAN BIOWORKS, INC.", bold=True, space_after=24)
para("By: ______________________________________", space_after=2)
para("Name:  Dr. Priya Nagarajan", space_after=2)
para("Title:  President and Chief Executive Officer", space_after=2)
para("Date:  July 18, 2025", space_after=18)

para("Signature Page to Officer's Closing Certificate", italic=True, align=C, size=9)

doc.save('output/officers-closing-certificate.docx')
print("saved")
