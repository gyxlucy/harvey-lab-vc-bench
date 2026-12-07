# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import *
from helpers import _runs
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

d = new_doc()
add_footer(d, "Privileged and Confidential — Attorney Work Product")

# Header block
center(d, "PRIVILEGED AND CONFIDENTIAL \u2014 ATTORNEY WORK PRODUCT", bold=True, size=Pt(10), space_after=Pt(10))
center(d, "ASHWORTH & CALLOWAY LLP", bold=True, size=Pt(12), space_after=Pt(0))
center(d, "200 Clarendon Street, Suite 3500, Boston, MA 02116", size=Pt(10), space_after=Pt(12))
center(d, "DRAFTING MEMORANDUM", bold=True, size=Pt(13), space_after=Pt(12))

# Memo header table
t = d.add_table(rows=0, cols=2); t.style = 'Table Grid'
meta = [
    ("TO:", "Deal File \u2014 Silverleaf Therapeutics, Inc. / Series B Preferred Stock Financing"),
    ("FROM:", "Jennifer Ashworth, Ashworth & Calloway LLP"),
    ("DATE:", "November 27, 2024"),
    ("RE:", "Amended and Restated Right of First Refusal and Co-Sale Agreement \u2014 Drafting Decisions and Open Issues"),
]
for k, v in meta:
    cells = t.add_row().cells
    set_cell(cells[0], k, bold=True); set_cell(cells[1], v)
    cells[0].width = Inches(1.0); cells[1].width = Inches(5.5)
d.add_paragraph()

def sec(title):
    p = d.add_paragraph(); _runs(p, title, bold=True)
    p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    return p

def b(text, indent=Inches(0.0)):
    return body(d, text, indent=indent, space_after=Pt(8))

def bullet(text):
    p = d.add_paragraph(style='List Bullet')
    _runs(p, text)
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

def numbered(text):
    p = d.add_paragraph(style='List Number')
    _runs(p, text)
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

# ---------- 1. Purpose ----------
sec("1. Purpose and Scope of this Memorandum")
b("This memorandum accompanies the draft Amended and Restated Right of First Refusal and Co-Sale Agreement (the \u201cA&R ROFR Agreement\u201d) prepared for execution at the closing of the Series B Preferred Stock financing of Silverleaf Therapeutics, Inc. (the \u201cCompany\u201d), expected on or about December 2, 2024. It explains the principal drafting decisions reflected in the draft, identifies the points on which the draft departs from the executed Series B term sheet dated October 28, 2024 (the \u201cTerm Sheet\u201d), and flags the open issues and action items that must be resolved before the draft is circulated and finalized.")
b("The draft amends and restates in its entirety the Right of First Refusal and Co-Sale Agreement dated November 15, 2022 (the \u201cPrior ROFR Agreement\u201d), consistent with Section 5.1 of the Term Sheet and Section 13.2 of the Term Sheet (Prior Agreements). The draft is based on the Term Sheet, the Prior ROFR Agreement, the Amended and Restated Certificate of Incorporation (the \u201cRestated Certificate\u201d), the capitalization table, the Reyes employment agreement excerpt, and the negotiation notes dated November 22, 2024.")

# ---------- 2. Summary of key decisions ----------
sec("2. Summary of Principal Drafting Decisions")
b("The following table summarizes the principal substantive decisions reflected in the draft and the source for each. Each is discussed in greater detail in Section 3 below.")

t2 = d.add_table(rows=1, cols=3); t2.style = 'Table Grid'
for i, htxt in enumerate(["Provision", "Drafting Decision", "Source / Authority"]):
    set_cell(t2.rows[0].cells[i], htxt, bold=True); shade(t2.rows[0].cells[i])
rows = [
    ("Key Holders", "Expanded to include Marcus Reyes (VP of Engineering) alongside Dr. Mehta and Dr. Engel.", "Term Sheet \u00a7 5.2; Negotiation Notes \u00a7 2"),
    ("Company ROFR period", "15 Business Days from receipt of Transfer Notice.", "Term Sheet \u00a7 5.4; Prior ROFR Agreement \u00a7 2.2"),
    ("Investor ROFR period", "10 Business Days (not the 15 stated in the Term Sheet).", "Nov. 8, 2024 call; Negotiation Notes \u00a7 3"),
    ("Over-allotment", "Single additional round, 5 Business Days, no iterative rounds.", "Term Sheet \u00a7 5.6; Negotiation Notes \u00a7 6"),
    ("Co-sale period", "10 Business Days following the last ROFR exercise period.", "Term Sheet \u00a7 5.7; Prior ROFR Agreement \u00a7 6.2"),
    ("Drag-along", "Omitted entirely; not carried forward from Prior ROFR Agreement \u00a7 7.", "Term Sheet \u00a7\u00a7 5.1, 5.12; Negotiation Notes \u00a7 6"),
    ("Exempt Transfers", "Seven categories, including new charitable-transfer exemption and de minimis exception with defined measurement basis.", "Term Sheet \u00a7 5.8; Negotiation Notes \u00a7\u00a7 4, 6"),
    ("Competitor prohibition", "Applies to Key Holders only, with Board override (incl. Series B Director).", "Term Sheet \u00a7 5.9; Negotiation Notes \u00a7 6"),
    ("Lock-up", "180 days, tied to underwriter requirements with springing release.", "Term Sheet \u00a7 5.11; Negotiation Notes \u00a7 6"),
    ("Supersession of prior ROFRs", "Express supersession of the Reyes employment-agreement ROFR and all other transfer restrictions.", "Negotiation Notes \u00a7 2"),
    ("Permitted Transferee joinder", "Joinder required for estate-planning, de minimis, and charitable transfers; shares remain Key Holder Shares.", "Negotiation Notes \u00a7\u00a7 4, 5"),
    ("Spousal consents", "Exhibit D spousal consent required for all Key Holders.", "Negotiation Notes \u00a7 6"),
]
for r in rows:
    cells = t2.add_row().cells
    for i, v in enumerate(r): set_cell(cells[i], v, size=Pt(9.5))
d.add_paragraph()

# ---------- 3. Detailed discussion ----------
sec("3. Detailed Discussion of Drafting Decisions")

h3(d, "3.1 Key Holders \u2014 Addition of Marcus Reyes")
b("The Prior ROFR Agreement listed only Dr. Anisha Mehta and Dr. Thomas Engel as Key Holders. Consistent with Section 5.2 of the Term Sheet and the investors\u2019 request, the draft adds Marcus Reyes (VP of Engineering) as a Key Holder. Exhibit B reflects Reyes\u2019s 600,000 shares of Common Stock. The definition of \u201cKey Holder Shares\u201d in Section 1 has been conformed to the Term Sheet\u2019s formulation, capturing shares held directly or through a nominee or custodian, shares acquired on exercise of options or other convertible securities, and shares acquired by stock split or dividend. This ensures that Reyes\u2019s 150,000 options, once exercised, are automatically captured.")

h3(d, "3.2 Investor ROFR Exercise Period \u2014 10 Business Days (Departure from Term Sheet)")
b("This is the most significant departure from the executed Term Sheet and warrants particular attention. Section 5.5 of the Term Sheet states that Investors have \u201c15 business days\u201d following expiration of the Company\u2019s ROFR period. However, on the November 8, 2024 negotiation call, Michael Barrow (Redfield Barrow LLP), on behalf of the investors, agreed to reduce the Investor ROFR exercise period to 10 business days, consistent with the Prior ROFR Agreement. The rationale was that a combined 25-Business-Day window (15 + 10) is more market-standard than a 30-Business-Day window (15 + 15). All parties on the call, including Dr. Mehta for the Company and the Key Holders, concurred.")
b("The draft reflects the negotiated 10-Business-Day period in Section 3.1. Because the Term Sheet was not formally amended and the change was not memorialized in writing at the time of the call, we recommend obtaining written confirmation from Mr. Barrow (by email) that the 10-Business-Day period reflects the agreed term before the draft is circulated. This is Action Item 1 in Section 5 below. The Company\u2019s own 15-Business-Day period (Section 2.2) is consistent with both the Term Sheet and the Prior ROFR Agreement and is not in dispute.")

h3(d, "3.3 Over-Allotment Right \u2014 Single Round")
b("Section 3.3 implements the over-allotment right described in Section 5.6 of the Term Sheet. Consistent with the parties\u2019 agreement (and the NVCA model form), the over-allotment is structured as a single additional round with a 5-Business-Day exercise period following the Company\u2019s notice to the Exercising Investors of the available shares. The draft expressly provides that the right \u201cshall be exercised in a single round only and shall not be subject to any iterative or successive over-allotment rounds,\u201d which resolves the ambiguity in the Term Sheet\u2019s reference to mechanics \u201cto be set forth in greater detail in the definitive ROFR Agreement.\u201d")

h3(d, "3.4 Co-Sale Right")
b("Section 6 carries forward the co-sale mechanics of the Prior ROFR Agreement, with the exercise period conformed to the negotiated timeline. The co-sale notice period is 10 Business Days measured from the expiration of the last applicable ROFR exercise period, including any over-allotment period under Section 3.3. The pro rata co-sale formula in Section 6.1 is unchanged from the Prior ROFR Agreement and is consistent with the Term Sheet. Section 6.3 retains the \u201cbackstop\u201d purchase obligation \u2014 if the Proposed Transferee refuses to purchase co-sale shares, the selling Key Holder must purchase them on the same terms \u2014 which is a Key Holder-protective provision carried forward from the Prior ROFR Agreement.")

h3(d, "3.5 Drag-Along \u2014 Omitted")
b("The Prior ROFR Agreement contained a drag-along provision in Section 7. Section 5.1 of the Term Sheet states that the drag-along provisions \u201cshall not be carried forward into the ROFR Agreement,\u201d and Section 5.12 confirms \u201cDrag-Along: None.\u201d The negotiation notes reiterate this instruction. Accordingly, the draft contains no drag-along provision. Drag-along rights, if any, will be addressed exclusively in the Amended and Restated Voting Agreement. This is a deliberate omission and should be confirmed against the final Voting Agreement to ensure the drag-along is in fact captured there.")

h3(d, "3.6 Exempt Transfers \u2014 New Charitable and De Minimis Provisions")
b("Section 4 sets out seven categories of Exempt Transfers. Categories (a) through (e) track the Term Sheet (transfers to the Company; estate-planning transfers; Investor affiliate transfers; repurchases; and Board-approved pledges). Two categories require explanation:")
bullet("**De Minimis Exception (Section 4(f)).** The Term Sheet\u2019s de minimis exception (1% of outstanding Common Stock in any 12-month period) left the measurement basis undefined. The capitalization table flags three possible denominators: 1% of outstanding Common Stock (86,000 shares), 1% of total outstanding as-converted shares (200,000 shares), or 1% of fully diluted shares (210,000 shares). The draft resolves this by defining \u201coutstanding Common Stock\u201d as shares of Common Stock actually issued and outstanding, excluding Preferred Stock on an as-converted basis and excluding options, warrants, and the option pool. This is the most Key Holder-favorable of the three alternatives and is consistent with the plain meaning of \u201coutstanding Common Stock.\u201d This choice should be confirmed with investor counsel (see Open Issue 4.3).")
bullet("**Charitable Transfers (Section 4(g)).** Charitable donations were not an exempt category in the Term Sheet. Dr. Engel wishes to donate approximately 25,000 shares to the Engel Foundation, a 501(c)(3) organization. Rather than rely on the ambiguous de minimis carve-out, the draft adds a specific charitable-transfer exemption, consistent with the approach Mr. Barrow indicated the investors would likely accept. The exemption is conditioned on (i) the charitable transferee executing a joinder and (ii) a 1% annual cap per Key Holder, with Board approval (including the Series B Director) required for amounts above the cap. This is Open Issue 4.2 below.")

h3(d, "3.7 Competitor Transfer Prohibition \u2014 Key Holders Only, with Board Override")
b("Section 7 implements the Term Sheet\u2019s prohibition on transfers to Competitors (entities deriving more than 25% of revenue from RNA-based therapeutics). Consistent with the November 8 call and Pinecrest\u2019s position, the prohibition applies only to Key Holder transfers and expressly does not apply to Investor transfers (Section 7.2, final sentence). The draft also includes a Board override mechanism (Section 7.2), permitting a transfer to an otherwise-prohibited Competitor if approved in advance by the Board, including the Series B Director. The Term Sheet did not resolve whether an override would be available; the draft proposes one and flags it for confirmation (Open Issue 4.4).")

h3(d, "3.8 Lock-Up")
b("Section 5.11 of the Term Sheet provides for a 180-day lock-up in connection with a Qualified IPO. Consistent with the November 8 discussion, the draft ties the lock-up to the underwriter\u2019s requirements rather than a fixed 180-day period, with a springing release if the underwriter releases other similarly situated holders. This is the market-standard approach and was agreed as reasonable by Mr. Barrow. The lock-up is implemented through the requirement that each Key Holder execute a lock-up agreement in customary form as requested by the managing underwriter.")

h3(d, "3.9 Supersession of the Reyes Employment-Agreement ROFR")
b("Section 8 of Marcus Reyes\u2019s employment agreement dated September 1, 2022 contains a separate Company right of first refusal with a 30-calendar-day exercise period, conflicting with the 15-Business-Day period in this Agreement. Section 10.12 of the draft expressly supersedes and replaces all prior transfer restrictions applicable to Key Holder Shares, including the Reyes employment-agreement ROFR, and provides that this Agreement controls in the event of any conflict. Section 10.12 also obligates each Key Holder to execute further instruments, including any amendment or waiver letter, to give effect to the supersession. As recommended in the negotiation notes, we should also prepare a short amendment to Section 8 of the Reyes employment agreement and obtain Reyes\u2019s signature at or before closing (Action Item 2).")

h3(d, "3.10 Permitted Transferee Joinder and the Mehta Family Trust")
b("The Prior ROFR Agreement\u2019s exempt-transfer provision lacked robust \u201ctransferee bound\u201d language. The draft cures this gap in two ways. First, Section 4 requires a joinder (Exhibit C) for estate-planning, de minimis, and charitable transfers, and defines \u201cPermitted Transferee\u201d accordingly. Second, the final paragraph of Section 4 provides that Permitted Transferees hold shares subject to all terms of the Agreement, that such shares remain \u201cKey Holder Shares,\u201d and that the transferring Key Holder remains liable for the obligations. Exhibit B includes a note confirming that the 50,000 shares held by the Mehta Family Irrevocable Trust (EIN 61-7894532; Vikram Mehta, Trustee) remain subject to the Agreement and that the trust will execute a joinder (Action Item 3).")

h3(d, "3.11 Spousal Consents")
b("Massachusetts is an equitable-distribution state, and the Key Holders are Massachusetts residents. Consistent with NVCA practice, the draft includes a form of spousal consent as Exhibit D and requires each married Key Holder to obtain spousal consent (Section 10.13). Spousal consents will be required for Dr. Mehta, Dr. Engel, and Marcus Reyes. Section 10.13 provides that failure to obtain a spousal consent does not affect the enforceability of the Agreement against the Key Holder, which protects the Company and the Investors.")

h3(d, "3.12 Pro Rata Calculations")
b("The Investor Pro Rata Portion formula in Section 1 is calculated on an as-converted basis across all series of Preferred Stock, consistent with the Term Sheet and the Prior ROFR Agreement. Based on the post-closing capitalization, the pro rata portions are: Horizon Seed Partners Fund I, LP \u2014 36.84% (4,200,000 as-converted shares, combining 3,000,000 Series A and 1,200,000 Series B); Pinecrest Ventures, LP \u2014 42.11% (4,800,000 Series B); and Northbridge Health Capital, LLC \u2014 21.05% (2,400,000 Series B). These figures are stated in Exhibit A for the parties\u2019 reference.")

h3(d, "3.13 Other Conforming Changes")
bullet("**Qualified IPO definition.** The draft uses the Term Sheet\u2019s definition ($50,000,000 gross proceeds and $150,000,000 pre-money valuation), which differs from the $40,000,000 threshold in the Restated Certificate\u2019s \u201cQualified Public Offering\u201d definition. The two definitions serve different instruments and need not be identical, but the difference should be noted (Open Issue 4.5).")
bullet("**Deemed Liquidation Event.** The draft cross-references the definition in the Restated Certificate, which is the operative definition for the Series B financing.")
bullet("**Governing law / forum.** Delaware law governs, consistent with the Term Sheet and the Prior ROFR Agreement.")
bullet("**Entire agreement.** Section 10.7 has been updated to reference the Amended and Restated Investors\u2019 Rights Agreement and Amended and Restated Voting Agreement dated December 2, 2024, and to confirm that the Prior ROFR Agreement is superseded.")

# ---------- 4. Open issues ----------
sec("4. Open Issues Requiring Resolution")
b("The following issues remain open and should be resolved before the draft is finalized. Each is cross-referenced to the corresponding action item in Section 5.")

h3(d, "4.1 Investor ROFR Period \u2014 Written Confirmation Needed")
b("The draft uses the negotiated 10-Business-Day Investor period, which departs from the executed Term Sheet\u2019s 15-Business-Day period. Because the change was agreed orally and never papered, we should obtain written confirmation from Mr. Barrow before circulating the draft. If the investors insist on the Term Sheet\u2019s 15-Business-Day period, Section 3.1 must be revised and the co-sale timing in Section 6.2 conformed accordingly.")

h3(d, "4.2 Charitable Transfer Exemption \u2014 Investor Confirmation Needed")
b("The charitable-transfer exemption in Section 4(g) reflects Mr. Barrow\u2019s informal indication that the investors would likely accept such an exemption if conditioned on transferee joinder and a 1% annual cap. Mr. Barrow has not confirmed this position with Pinecrest Ventures or Northbridge Health Capital. We should obtain written confirmation from the investor group before finalizing Section 4(g). If the investors decline the exemption, Dr. Engel\u2019s proposed 25,000-share donation would need to rely on the de minimis exception in Section 4(f) (which it would satisfy on the Common-Stock-only measurement basis) or be subject to the full ROFR and co-sale process.")

h3(d, "4.3 De Minimis Measurement Basis \u2014 Confirmation Needed")
b("The draft defines the de minimis denominator as shares of Common Stock actually issued and outstanding (86,000 shares at 1%). This is the most Key Holder-favorable reading and is consistent with the plain meaning of the Term Sheet\u2019s phrase \u201coutstanding Common Stock.\u201d However, the capitalization table flags two alternative bases (as-converted and fully diluted). We should confirm the measurement basis with investor counsel. Note that the choice of basis affects both the de minimis exception (Section 4(f)) and the charitable-transfer cap (Section 4(g)).")

h3(d, "4.4 Competitor Prohibition \u2014 Scope and Board Override")
b("The draft limits the competitor prohibition to Key Holder transfers and includes a Board override (including the Series B Director). Both points reflect the November 8 discussion but were not finally resolved. We should confirm with Mr. Barrow that (i) the prohibition applies only to Key Holders and (ii) the Board override mechanism is acceptable. If the investors prefer no override, Section 7.2 should be deleted.")

h3(d, "4.5 Qualified IPO Definition \u2014 Internal Consistency")
b("The draft\u2019s Qualified IPO definition ($50,000,000 / $150,000,000) follows the Term Sheet, while the Restated Certificate defines \u201cQualified Public Offering\u201d at $40,000,000. The definitions govern different instruments, but the parties may wish to conform them to avoid confusion. This is a low-priority item but should be confirmed.")

h3(d, "4.6 Reyes Employment-Agreement Amendment")
b("Section 10.12 of the draft supersedes the Reyes employment-agreement ROFR as a matter of contract between the parties to this Agreement. To eliminate any ambiguity in a future dispute, we should also prepare a short amendment to Section 8 of the Reyes employment agreement and obtain Reyes\u2019s signature at or before closing. This is a belt-and-suspenders measure recommended by both us and Mr. Barrow.")

h3(d, "4.7 Mehta Family Trust Joinder")
b("The Mehta Family Irrevocable Trust is not currently a party to the Prior ROFR Agreement. The draft requires the trust to execute a joinder (Exhibit C) at or before closing. We should confirm the trust\u2019s willingness to execute and obtain the trustee\u2019s signature (Vikram Mehta, Trustee).")

h3(d, "4.8 Spousal Consents")
b("We should confirm that spousal consents will be obtained from the spouses of all three Key Holders and prepare the Exhibit D forms for execution at closing.")

# ---------- 5. Action items ----------
sec("5. Action Items")
b("The following action items must be completed before the draft is circulated and finalized. Target circulation date: November 27, 2024; target closing date: December 2, 2024.")
items = [
    "**Investor ROFR Period Confirmation.** Obtain written confirmation from Michael Barrow (Redfield Barrow LLP) that the Investor ROFR exercise period is 10 Business Days, not 15 as stated in the Term Sheet. Confirm via email for the record.",
    "**Reyes Employment Agreement Amendment.** Prepare an amendment to Section 8 of Marcus Reyes\u2019s employment agreement (dated September 1, 2022) to eliminate or conform the 30-day Company ROFR to this Agreement\u2019s 15-Business-Day period. Obtain Reyes\u2019s signature at or before closing.",
    "**Mehta Family Trust Joinder.** Prepare a joinder agreement for the Mehta Family Irrevocable Trust (Vikram Mehta, Trustee) covering the 50,000 shares transferred August 3, 2023. Obtain execution at or before closing.",
    "**Charitable Transfer Exemption.** Confirm with Pinecrest Ventures and Northbridge Health Capital (via Michael Barrow) that the charitable-transfer exemption in Section 4(g) \u2014 conditioned on transferee joinder and subject to a 1% annual cap per Key Holder \u2014 is acceptable to the investor group.",
    "**De Minimis Measurement Basis.** Confirm the measurement basis for the de minimis exception (Section 4(f)) and the charitable-transfer cap (Section 4(g)).",
    "**Competitor Transfer Scope.** Confirm the competitor-transfer prohibition applies only to Key Holder transfers and that the Board override mechanism is acceptable.",
    "**Spousal Consents.** Confirm spousal consent forms will be required for all Key Holders (Dr. Mehta, Dr. Engel, and Marcus Reyes) and prepare the Exhibit D forms.",
    "**Qualified IPO Definition.** Confirm whether the parties wish to conform the Qualified IPO definition in this Agreement to the Qualified Public Offering definition in the Restated Certificate.",
    "**Draft Circulation.** Circulate the draft A&R ROFR Agreement for review by all parties in advance of the December 2, 2024 closing.",
]
for it in items:
    numbered(it)

# ---------- 6. Closing ----------
sec("6. Closing")
b("This memorandum is protected by the attorney-client privilege and constitutes attorney work product. It is intended solely for the deal file and should not be disclosed to third parties without the prior consent of the undersigned. Please contact the undersigned with any questions or comments on the draft.")
p = d.add_paragraph(); _runs(p, "Jennifer Ashworth", bold=True); p.paragraph_format.space_after = Pt(0)
p = d.add_paragraph(); _runs(p, "Partner, Ashworth & Calloway LLP"); p.paragraph_format.space_after = Pt(0)
p = d.add_paragraph(); _runs(p, "200 Clarendon Street, Suite 3500, Boston, MA 02116"); p.paragraph_format.space_after = Pt(8)
p = d.add_paragraph(); _runs(p, "cc: Deal file \u2014 Silverleaf Therapeutics, Inc. / Series B Preferred Stock Financing", italic=True)

out = os.path.join(os.environ.get('OUTPUT_DIR', 'output'), 'drafting-memorandum.docx')
d.save(out)
print("saved", out)
