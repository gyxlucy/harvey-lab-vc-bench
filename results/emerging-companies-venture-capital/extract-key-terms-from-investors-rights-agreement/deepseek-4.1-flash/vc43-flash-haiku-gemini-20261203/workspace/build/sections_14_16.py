# Sections 14-16: Correspondence analysis, Recommendations, Document index
from helpers import *
from docx.enum.text import WD_ALIGN_PARAGRAPH

def build(doc):
    # ============ 14. CORRESPONDENCE ============
    h1(doc, "14. Analysis of Investor-Counsel Correspondence")
    para(doc, "Pineridge's diligence request asked the Company to identify any correspondence bearing on the interpretation of IRA provisions. The materials provided include an email dated October 22, 2024 from Thomas Blackwood, a partner at Aldersgate Legal Group LLP (counsel to Hawksmere), to David Chen-Watkins of Hawksmere, addressing the ROFR overallotment timing under IRA Sections 4.1 and 4.2.")

    h2(doc, "14.1 Summary of the Correspondence")
    para(doc, "In the email, Mr. Blackwood states that the 10-business-day overallotment window under IRA §4.2 should be understood to run from the date the Company actually delivers written notice to the participating Major Investors informing them of the under-subscription, rather than from the expiration of the initial 15-business-day exercise period. He reasons that the Company will not know the full picture of who exercised until it tabulates responses, and that starting the clock before investors know what is available would deprive them of the full overallotment right. He characterizes this as consistent with the commercial intent of the parties and with how similar provisions are administered at other portfolio companies. He also notes that the position is \"informal interpretive guidance, not a formal legal opinion.\"")

    h2(doc, "14.2 Analysis")
    make_table(doc,
        ["Aspect", "IRA Text", "Counsel's Position", "Assessment"],
        [
            ["Start of overallotment period", "\"10 business days following the expiration of the initial exercise period\" (§4.2(b))", "Runs from the date the Company delivers the Overallotment Notice", "Inconsistent with the plain text"],
            ["Trigger for the period", "Expiration of the initial 15-business-day exercise period", "Delivery of under-subscription notice", "Adds an undefined condition"],
            ["Effect on timing", "Fixed 10-business-day period", "Potentially longer, depending on when notice is delivered", "Could delay the Series C closing"],
        ],
        widths=[1.3, 2.0, 1.8, 1.6], font=8.5)
    spacer(doc, 4)

    h2(doc, "14.3 Series C Diligence Flags — Correspondence")
    flagbox(doc, "Flag 14-A: The counsel interpretation is inconsistent with the plain text of IRA §4.2(b).",
        "IRA §4.2(b) states that the overallotment period is \"10 business days following the expiration of the initial exercise period.\" The text ties the period to the expiration of the initial exercise period, not to the date of the Overallotment Notice. The counsel's reading effectively inserts a condition (delivery of notice) that the text does not contain. While the Company may choose to deliver the Overallotment Notice promptly (which would make the two readings converge), the Company is not obligated to do so under the text, and the counsel's reading could be used to extend the period.")
    spacer(doc, 3)
    flagbox(doc, "Flag 14-B: The correspondence is informal and not binding.",
        "Mr. Blackwood expressly states that the email is \"informal interpretive guidance, not a formal legal opinion.\" It is not a binding interpretation and does not amend the IRA. The Company should not treat it as controlling. If the Company wishes to resolve the ambiguity, it should either (i) follow the plain text of §4.2(b) or (ii) obtain a written amendment or waiver signed by the requisite parties.")
    spacer(doc, 3)
    flagbox(doc, "Flag 14-C: The correspondence signals Hawksmere's negotiating posture.",
        "The email indicates that Hawksmere is focused on the ROFR overallotment mechanics in anticipation of a new financing. The Company should expect Hawksmere to assert its ROFR and overallotment rights in the Series C round and to press for prompt delivery of the Overallotment Notice. The Company should build the ROFR process into the Series C timeline and document all notices carefully.")
    spacer(doc, 3)
    flagbox(doc, "Flag 14-D: The correspondence was shared with the Company.",
        "The email was provided to the Company (and produced to Pineridge). The Company should be aware that its handling of the ROFR process in the Series C round may be scrutinized against the positions taken in this correspondence. The Company should document its interpretation and the basis for its ROFR timeline.")
    spacer(doc, 8)

    # ============ 15. RECOMMENDATIONS ============
    h1(doc, "15. Recommended Actions and Further Inquiries")
    para(doc, "The following actions are recommended to resolve the open items and prepare for the Series C round.")

    h2(doc, "15.1 Immediate Actions (Pre-Term Sheet)")
    make_table(doc,
        ["#", "Action", "Owner", "Priority"],
        [
            ["1", "Reconcile the Series B share allocations in IRA Schedule A and the Cap Table to the actual purchase amounts and stock ledger; confirm the correct share counts for Hawksmere, Thornfield, and the angel investors", "Company / Company counsel", "High"],
            ["2", "Confirm the correct legal name of the lead investor and reconcile all documents (IRA, Side Letter, Cap Table)", "Company counsel", "High"],
            ["3", "Confirm whether any ancillary agreements or side letters exist other than the Hawksmere Side Letter; produce any such documents", "Company", "High"],
            ["4", "Produce the Amended and Restated Certificate of Incorporation (and all amendments) to verify anti-dilution formulas and authorized share counts", "Company", "High"],
            ["5", "Model the Series C price per share at the proposed $180,000,000 pre-money valuation and assess whether it falls below $7.00 (Series B) or $2.00 (Series Seed)", "Company / Pineridge", "High"],
            ["6", "Assess the MFN exposure under Side Letter §2 and determine whether a waiver or clarification is needed as a condition to the Series C", "Company counsel / Pineridge", "High"],
        ],
        widths=[0.4, 4.2, 1.4, 0.7], font=8.5)
    spacer(doc, 4)

    h2(doc, "15.2 Series C Structuring Considerations")
    make_table(doc,
        ["#", "Consideration", "Rationale"],
        [
            ["1", "Amend and restate the IRA to add Series C investors as parties and include Series C shares in the Registrable Securities definition", "Series C shares are not currently Registrable Securities (Flag 2-B)"],
            ["2", "Negotiate the Series C board seat and revise IRA §6.3(a) and the Certificate board-size provision", "Board is fixed at five members (Flag 7-A)"],
            ["3", "Address the Series Seed full ratchet, either by negotiating a conversion to broad-based weighted average or by modeling the dilution", "Full ratchet is aggressive and non-market (Flag 8-A)"],
            ["4", "Revise the drag-along conditions to account for the Series C liquidation preference", "Condition (i) may fail in a low-value exit (Flag 9-A)"],
            ["5", "Clarify the ROFR overallotment timing in the Series C documents or via a written amendment", "Counsel interpretation conflicts with the text (Flag 14-A)"],
            ["6", "Consider whether the Qualified IPO thresholds should be revised", "High thresholds may prevent IRA termination post-IPO (Flag 10-C)"],
            ["7", "Confirm the enforceability of the founder non-compete in California", "California law voids non-competes (Flag 11-A)"],
            ["8", "Map the protective-provision consent thresholds against the Series C ownership", "60% preferred threshold is a blocking position (Flag 4-B)"],
        ],
        widths=[0.4, 3.5, 2.8], font=8.5)
    spacer(doc, 4)

    h2(doc, "15.3 Further Inquiries")
    bullet(doc, "Confirm the current Board composition and whether the Independent Director seat is filled (Flag 7-C).")
    bullet(doc, "Confirm the current option pool utilization and whether a pool increase is contemplated (Flag 13-D).")
    bullet(doc, "Confirm the Company's debt schedule against the $500,000 / $1,500,000 indebtedness thresholds (IRA §6.1(f)) and the $2,000,000 equipment-financing carve-out (Flag 5-D).")
    bullet(doc, "Confirm whether the Company has entered into any strategic partnerships that would qualify as Excluded Issuances (IRA §1.9(c)).")
    bullet(doc, "Confirm whether any Key Holder has transferred shares in a transaction that would have triggered co-sale rights (IRA §5).")
    bullet(doc, "Confirm the status of the Prior Agreement (January 15, 2020) and that it has been fully superseded (IRA §8.3).")
    spacer(doc, 8)

    # ============ 16. DOCUMENT INDEX ============
    h1(doc, "16. Document Index")
    make_table(doc,
        ["Document", "Date", "Parties", "Status"],
        [
            ["Investors' Rights Agreement", "August 15, 2022", "Company; Investors (Sch. A); Key Holders (Sch. B)", "Reviewed"],
            ["Side Letter Agreement", "August 15, 2022", "Company; Hawksmere Ventures Kestridge Ventures, L.P.", "Reviewed"],
            ["Capitalization Table", "Current", "Company", "Reviewed"],
            ["Investor-counsel correspondence (ROFR overallotment)", "October 22, 2024", "Aldersgate Legal Group LLP to Hawksmere", "Reviewed"],
            ["Pineridge diligence request", "November 4, 2024", "Pineridge to Linden & Hartwell LLP", "Reviewed"],
            ["Amended and Restated Certificate of Incorporation", "Not provided", "Company", "Requested — not produced"],
            ["Series B Preferred Stock Purchase Agreement", "August 15, 2022", "Company; Series B purchasers", "Referenced — not produced"],
            ["Series Seed Preferred Stock Purchase Agreement", "January 15, 2020", "Company; Series Seed purchasers", "Referenced — not produced"],
            ["Prior Investors' Rights Agreement", "January 15, 2020", "Company; certain Investors", "Referenced — superseded"],
            ["Other ancillary agreements / side letters", "Unknown", "Unknown", "Requested — confirm existence"],
        ],
        widths=[2.1, 1.0, 2.2, 1.4], font=8.5)
    spacer(doc, 8)

    # ============ DISCLAIMER ============
    h1(doc, "17. Qualifications and Limitations")
    para(doc, "This report is based solely on the documents identified in Section 16 that were provided to Linden & Hartwell LLP. It is a summary and analysis of the terms of those documents and does not constitute a legal opinion, a title opinion, or a certification of the accuracy of the underlying documents. The report does not address the Certificate of Incorporation, the Purchase Agreements, or any ancillary agreements not provided, and the anti-dilution mechanics and authorized share counts could not be independently verified. The analysis of the Series C implications is preliminary and based on the proposed terms described in Pineridge's diligence request; actual Series C terms may differ. This report is privileged and confidential and is prepared for Pineridge's internal diligence purposes. It should not be relied upon by any other person or for any other purpose without the prior written consent of Linden & Hartwell LLP.", size=9.5, italic=True)
