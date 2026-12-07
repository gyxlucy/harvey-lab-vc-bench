import sys
sys.path.insert(0, "/workspace/build")
from helpers import *
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sections_2_5, sections_6_9, sections_10_13, sections_14_16

doc = new_doc()

# ============ TITLE BLOCK ============
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("SERIES C DILIGENCE"); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = GREY
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Term Extraction Report"); r.bold = True; r.font.size = Pt(22); r.font.color.rgb = ACCENT
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Cobalt Biosciences, Inc. — Investors' Rights Agreement and Ancillary Agreements")
r.font.size = Pt(12); r.font.color.rgb = GREY
spacer(doc, 6)

make_table(doc,
    ["Field", "Detail"],
    [
        ["Prepared for", "Pineridge Ventures Fund IV, L.P. (\"Pineridge\")"],
        ["Prepared by", "Linden & Hartwell LLP, counsel to Cobalt Biosciences, Inc."],
        ["Subject company", "Cobalt Biosciences, Inc., a Delaware corporation (incorporated March 12, 2019)"],
        ["Transaction", "Proposed $45,000,000 Series C Preferred Stock financing at a $180,000,000 pre-money valuation"],
        ["Primary documents reviewed", "Investors' Rights Agreement dated August 15, 2022 (\"IRA\"); Side Letter Agreement dated August 15, 2022 (\"Side Letter\"); Capitalization Table (\"Cap Table\"); investor-counsel correspondence dated October 22, 2024; Pineridge diligence request dated November 4, 2024"],
        ["Report date", "November 15, 2024"],
        ["Status", "Privileged and confidential — prepared for diligence purposes"],
    ],
    widths=[1.7, 5.0], font=9.5)
spacer(doc, 8)

# ============ 1. EXECUTIVE SUMMARY ============
h1(doc, "1. Executive Summary")
para(doc, "This report extracts and analyzes the material terms of the Investors' Rights Agreement dated August 15, 2022 (the \"IRA\") among Cobalt Biosciences, Inc. (the \"Company\"), the Investors listed on Schedule A, and the Key Holders listed on Schedule B, together with the Side Letter Agreement dated August 15, 2022 between the Company and Hawksmere Ventures Kestridge Ventures, L.P. (the \"Side Letter\"), the current capitalization table (the \"Cap Table\"), and related investor-counsel correspondence. It is organized to track the eleven categories requested in Pineridge's diligence request of November 4, 2024, and it affirmatively flags provisions that may create complications, friction, or negotiation points in connection with the proposed Series C round.")
para(doc, "The IRA was entered into in connection with the Company's $22,000,000 Series B Preferred Stock financing. It amended and restated a prior investors' rights agreement dated January 15, 2020. The IRA grants registration rights, information rights, a right of first refusal on new issuances, co-sale rights, protective provisions, board designation rights, drag-along rights, and anti-dilution protection. The Side Letter grants the Series B lead investor additional observer, most-favored-nation (\"MFN\"), and special-committee rights that are not reflected in the IRA itself.")

h2(doc, "1.1 Key Findings")
bullet(doc, "The Side Letter contains a broad MFN provision (Section 2) that is expressly drafted to capture the Series C round. Any right, preference, or protection granted to Series C investors that is more favorable than what Hawksmere Ventures Kestridge Ventures, L.P. (\"Hawksmere\") holds will, at Hawksmere's election, automatically flow to Hawksmere. This is the single most significant structural issue for the Series C round.", bold_lead="MFN overhang on the Series C round. ")
bullet(doc, "The Cap Table does not reconcile to the IRA Schedule A share counts. Hawksmere and Thornfield are each allocated more shares than their stated investment amounts support at the $7.00 Series B price, while the three angel investors are allocated materially fewer. The variances net to zero, which suggests a reallocation rather than a simple arithmetic error. See Section 13.", bold_lead="Cap table / IRA share-count discrepancies. ")
bullet(doc, "The Series Seed Preferred Stock carries full-ratchet anti-dilution protection (IRA Section 6.6(b)), while the Series B Preferred Stock carries only broad-based weighted average protection (Section 6.6(a)). A down-round Series C would disproportionately and severely dilute the Common Stock (including the founders) because of the Seed full ratchet.", bold_lead="Full-ratchet anti-dilution on the Series Seed. ")
bullet(doc, "The IRA recitals reference \"ancillary agreements of even date herewith\" but the IRA does not identify them. The Side Letter is one such agreement; the Company should confirm whether any others exist. See Section 12.", bold_lead="Undisclosed ancillary agreements. ")
bullet(doc, "The Company's outside counsel (Aldersgate Legal Group LLP) has provided an informal interpretation of the Section 4.2 overallotment timing that is inconsistent with the plain text of the IRA. See Section 5.5 and Section 14.", bold_lead="Informal counsel interpretation of ROFR overallotment timing. ")
bullet(doc, "The IRA and the Side Letter use inconsistent names for the lead investor (\"Hawksmere Ventures Kestridge Ventures, L.P.\" in the IRA body and Schedule A versus \"Sequoia Ridge Ventures, L.P.\" in the IRA signature block and the Side Letter signature block). This should be reconciled. See Section 13.5.", bold_lead="Entity-name inconsistencies. ")

h2(doc, "1.2 Summary of Series C Implications")
make_table(doc,
    ["Issue", "IRA / Side Letter Source", "Series C Impact", "Priority"],
    [
        ["MFN provision", "Side Letter §2", "Series C terms may auto-flow to Hawksmere; constrains Series C negotiation", "High"],
        ["Full-ratchet anti-dilution (Seed)", "IRA §6.6(b)", "Down-round Series C triggers severe founder/common dilution", "High"],
        ["Cap table vs. Schedule A mismatch", "Cap Table; IRA Sch. A", "Uncertain share counts; must be reconciled before pricing", "High"],
        ["ROFR / overallotment timing", "IRA §§4.1–4.2; Oct. 22 email", "Series C issuance triggers ROFR; timing dispute risk", "High"],
        ["Protective provisions (60% preferred)", "IRA §§6.1–6.2", "Series C consent thresholds must be layered onto existing vetoes", "Medium"],
        ["Drag-along conditions", "IRA §6.4", "Series C liquidation preference may fail the drag-along condition", "Medium"],
        ["Board composition (5 seats)", "IRA §6.3", "Series C board seat requires amendment; observer stack already crowded", "Medium"],
        ["Undisclosed ancillary agreements", "IRA recitals", "Unknown rights may exist; confirm completeness", "Medium"],
        ["Entity-name inconsistencies", "IRA; Side Letter", "Clean-up item; confirm correct contracting entity", "Low"],
    ],
    widths=[1.5, 1.4, 3.0, 0.8], font=8.5)
spacer(doc, 8)

# ============ SECTIONS 2-16 ============
sections_2_5.build(doc)
sections_6_9.build(doc)
sections_10_13.build(doc)
sections_14_16.build(doc)

doc.save("/workspace/output/term-extraction-report.docx")
print("SAVED")
