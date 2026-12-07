# Sections 10-13: Amendment/Termination, Restrictive Covenants, Side Letters, Cap Table, Correspondence
from helpers import *
from docx.enum.text import WD_ALIGN_PARAGRAPH

def build(doc):
    # ============ 10. AMENDMENT & TERMINATION ============
    h1(doc, "10. Amendment and Termination Provisions (IRA Sections 7 and 8)")
    para(doc, "The IRA may be amended only by a written instrument executed by the Company, the holders of a majority of the Registrable Securities held by all Investors (voting as a single class), and the holders of a majority of the Common Stock held by the Key Holders (IRA §7.1(a)).")

    h2(doc, "10.1 Amendment Carve-Outs (IRA §7.1(b))")
    para(doc, "No amendment, modification, or waiver of Section 3 (Information Rights) or Section 4 (Right of First Refusal) is effective unless it has received the prior written consent of each Major Investor that would be adversely affected. A Major Investor is \"adversely affected\" if the amendment would diminish, restrict, or impair its rights under Section 3 or Section 4.")
    spacer(doc, 4)

    h2(doc, "10.2 Termination of the IRA (IRA §8.13)")
    make_table(doc,
        ["#", "Termination Trigger"],
        [
            ["(i)", "Immediately prior to the closing of a Qualified IPO"],
            ["(ii)", "Consummation of a Deemed Liquidation Event"],
            ["(iii)", "Written consent of (A) the Company, (B) a majority of the Registrable Securities held by all Investors, and (C) a majority of the Common Stock held by the Key Holders"],
        ],
        widths=[0.5, 6.2], font=9.0)
    para(doc, "Surviving provisions: Section 2.5 (Indemnification), Section 6.8 (Non-Solicitation), Section 6.9 (Non-Competition), Section 8.1 (Governing Law), Section 8.5 (Severability), Section 8.10 (Attorneys' Fees), and Section 8.12 (Dispute Resolution).", size=9.5)
    spacer(doc, 4)

    h2(doc, "10.3 Qualified IPO Definition (IRA §1.22)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Form", "Firm commitment underwritten public offering on Form S-1 (or successor)"],
            ["Minimum gross proceeds", "$50,000,000 (before underwriting discounts, commissions, and expenses)"],
            ["Minimum price per share", "$21.00 per share (as adjusted), being 3× the Series B Original Issue Price of $7.00"],
        ],
        widths=[1.7, 5.0], font=9.0)
    spacer(doc, 4)

    h2(doc, "10.4 Other Miscellaneous Provisions")
    make_table(doc,
        ["Provision", "IRA Section", "Summary"],
        [
            ["Governing law", "§8.1", "Delaware (without conflict-of-law rules)"],
            ["Dispute resolution", "§8.12", "Binding JAMS arbitration in San Francisco; single arbitrator; injunctive relief available in court"],
            ["Aggregation of stock", "§8.11", "Affiliated entities' shares aggregated for threshold purposes"],
            ["Attorneys' fees", "§8.10", "Prevailing party recovers reasonable fees"],
            ["Notices", "§8.4", "Personal delivery; email (with PDF); overnight courier (1 business day); certified mail (3 business days)"],
            ["Entire agreement", "§8.3", "Supersedes the Prior Agreement (January 15, 2020)"],
        ],
        widths=[1.4, 0.9, 4.4], font=9.0)
    spacer(doc, 4)

    h2(doc, "10.5 Series C Diligence Flags — Amendment and Termination")
    flagbox(doc, "Flag 10-A: The amendment threshold does not require Series C consent unless the Series C is added as a party.",
        "The IRA may be amended by the Company, a majority of the Registrable Securities held by Investors, and a majority of the Key Holders' Common Stock. Series C investors will not have amendment rights unless they become parties to the IRA (or a new IRA) and the amendment provisions are revised. Series C investors should require that the IRA be amended and restated to include them as parties with appropriate consent rights.")
    spacer(doc, 3)
    flagbox(doc, "Flag 10-B: The §7.1(b) Major Investor carve-out gives Hawksmere, Thornfield, and GreenSpark individual consent rights over Sections 3 and 4.",
        "Any amendment to the information rights or ROFR provisions requires the consent of each adversely affected Major Investor. This means the Company cannot unilaterally modify these provisions even with majority approval. Series C investors should be aware that these three investors hold individual vetoes over Sections 3 and 4.")
    spacer(doc, 3)
    flagbox(doc, "Flag 10-C: The Qualified IPO thresholds are high.",
        "The $50,000,000 gross proceeds and $21.00 per-share (3× Series B price) thresholds are above some market formulations. If the Company pursues an IPO that does not meet these thresholds, the IRA will not terminate, and the registration, information, ROFR, and co-sale provisions will continue to apply post-IPO. Series C investors should consider whether the Qualified IPO definition should be revised.")
    spacer(doc, 8)

    # ============ 11. RESTRICTIVE COVENANTS ============
    h1(doc, "11. Restrictive Covenants (IRA Sections 6.8, 6.9, and 6.10)")

    h2(doc, "11.1 Non-Solicitation (IRA §6.8) — Binding on Major Investors")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Covenantor", "Each Major Investor"],
            ["Duration", "18 months following the date the Major Investor ceases to hold any Preferred Stock (or Common Stock issued on conversion)"],
            ["Restriction", "No solicitation, recruitment, or hiring of any Company employee (or person employed within the 6 months preceding)"],
            ["Carve-outs", "(a) general solicitations not directed at Company employees; (b) employees terminated (other than for cause) more than 6 months prior"],
        ],
        widths=[1.5, 5.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "11.2 Non-Competition (IRA §6.9) — Binding on Key Holders")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Covenantor", "Each Key Holder"],
            ["Duration", "During service and for 12 months following termination for any reason (the \"Restricted Period\")"],
            ["Restriction", "No competing business within a 50-mile radius of the Company's principal place of business (Palo Alto, CA)"],
            ["\"Competes\" definition", "Development, manufacture, or commercialization of engineered microbial platforms for chemical manufacturing or substantially similar technology"],
            ["Passive investment carve-out", "Ownership of less than 2% of a publicly traded company is permitted"],
            ["Survival", "Survives termination of the IRA, subject to enforceability limitations of applicable law"],
        ],
        widths=[1.5, 5.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "11.3 Proprietary Information and Inventions (IRA §6.10)")
    para(doc, "Each Key Holder represents that it has executed the Company's Proprietary Information and Inventions Assignment Agreement (\"PIIA\") and that its obligations remain in full force and effect.")

    h2(doc, "11.4 Series C Diligence Flags — Restrictive Covenants")
    flagbox(doc, "Flag 11-A: The non-competition covenant may be unenforceable in California.",
        "The Company's principal place of business is Palo Alto, California. California Business and Professions Code §16600 voids non-competition covenants, and California courts generally will not enforce them even where the agreement selects Delaware law. The IRA §6.9 covenant is expressly \"subject to the enforceability limitations of applicable law,\" which acknowledges this risk. Series C investors should not assume the founder non-compete is enforceable and should consider whether separate protections (e.g., a non-solicitation or IP assignment) are adequate.")
    spacer(doc, 3)
    flagbox(doc, "Flag 11-B: The non-solicitation covenant binds Major Investors, which is unusual.",
        "Non-solicitation covenants binding on investors (rather than founders) are less common. Series C investors should note that if they become Major Investors, they will be subject to the 18-month non-solicitation restriction. This may be a point of negotiation.")
    spacer(doc, 3)
    flagbox(doc, "Flag 11-C: The non-compete radius and duration are moderate.",
        "A 50-mile radius and 12-month duration are within typical ranges, but the enforceability issue in California (Flag 11-A) is the more significant concern.")
    spacer(doc, 8)

    # ============ 12. SIDE LETTERS ============
    h1(doc, "12. Side Letters and Ancillary Agreements")
    para(doc, "The IRA recitals state that \"certain Investors have entered into ancillary agreements of even date herewith that supplement the rights and obligations set forth in this Agreement, the terms of which are incorporated by reference to the extent specifically provided therein.\" The IRA does not identify these ancillary agreements. The materials provided include one such agreement: the Side Letter Agreement dated August 15, 2022 between the Company and Hawksmere.")

    h2(doc, "12.1 Side Letter Agreement — Overview")
    make_table(doc,
        ["Field", "Detail"],
        [
            ["Parties", "Cobalt Biosciences, Inc. and Hawksmere Ventures Kestridge Ventures, L.P."],
            ["Date", "August 15, 2022"],
            ["Purpose", "Grants the Series B lead investor additional rights not reflected in the IRA"],
            ["Relationship to IRA", "Supplements the IRA; in the event of conflict, the Side Letter controls with respect to Hawksmere (Side Letter §5.1)"],
        ],
        widths=[1.5, 5.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "12.2 Side Letter Section 1 — Additional Board Observer Right")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Right", "Hawksmere may designate one (1) non-voting observer (the \"Investor Observer\")"],
            ["Relationship to board seat", "In addition to Hawksmere's right to designate one (1) Board member under IRA §6.1(a) (currently David Chen-Watkins)"],
            ["Information rights", "Entitled to all materials, notices, and information provided to Board members, at the same time and in the same manner"],
            ["Meeting attendance", "All Board and committee meetings (in person, telephone, or video)"],
            ["Exclusion", "Board may exclude the observer where attendance would waive attorney-client privilege in a matter in which Hawksmere has a direct adverse interest"],
            ["Notice", "Same advance notice as Board members"],
            ["Confidentiality", "Subject to the Company's standard Board confidentiality agreement"],
        ],
        widths=[1.5, 5.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "12.3 Side Letter Section 2 — Most Favored Nation Provision")
    para(doc, "This is the most significant provision for the Series C round. The MFN operates as follows:")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Trigger", "The Company enters into any agreement with any investor or prospective investor (including any future equity financing) providing rights, preferences, privileges, or protections more favorable than those granted to Hawksmere under the IRA, the Side Letter, or the Purchase Agreement (\"Enhanced Terms\")"],
            ["Notice", "Company must promptly (within 5 business days of execution) provide written notice of the Enhanced Terms, with complete and unredacted copies of all relevant agreements"],
            ["Election", "Hawksmere may elect, within 15 business days of receipt, to receive the benefit of any or all Enhanced Terms"],
            ["Effect", "Elected Enhanced Terms automatically amend and supplement the IRA, the Side Letter, and/or the Purchase Agreement as to Hawksmere, as if included as of the date originally granted"],
            ["Scope", "Includes (a) enhanced registration rights; (b) enhanced information/inspection rights; (c) additional board seats, observer rights, or governance rights; (d) broader protective provisions or consent rights; (e) more favorable anti-dilution protections; (f) enhanced ROFR, preemptive, pro rata, or co-sale rights; (g) more favorable liquidation preferences (including participation or multiple preferences); and (h) any other rights not provided to Hawksmere"],
            ["Covered transactions", "Any future equity financing or equity-linked issuance, including any Series C or subsequent round, bridge financing, convertible note, SAFE, warrant, or other equity issuance to any investor"],
            ["Duration", "Survives any amendment to the IRA (whether or not Hawksmere consents); remains in effect until the earliest of (a) a Qualified IPO, (b) a Deemed Liquidation Event, or (c) Hawksmere's express written consent specifically referencing Section 2"],
        ],
        widths=[1.5, 5.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "12.4 Side Letter Section 3 — Special Committee Designation Right")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Right", "If the Board establishes any special committee, Hawksmere may designate one (1) member to serve on it"],
            ["Covered committees", "Committees formed to evaluate (a) a merger, acquisition, or sale of all or substantially all assets; (b) a related-party transaction involving a director, officer, or 5%+ stockholder; (c) a material financing (debt or equity) exceeding $2,000,000; or (d) any other extraordinary corporate transaction"],
            ["Qualifications", "Designee need not be a Board member; subject to fiduciary duties and a confidentiality agreement"],
            ["Notice", "Company must give prompt written notice (within 3 business days) of committee formation; committee may not take binding action before a reasonable period (not less than 5 business days from notice)"],
            ["Conflict limitation", "Right does not apply to a committee formed solely to evaluate a matter in which Hawksmere has a direct and material conflict, as determined in good faith by the independent Board members"],
        ],
        widths=[1.5, 5.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "12.5 Side Letter Section 4 — Confidentiality")
    para(doc, "The existence and terms of the Side Letter are confidential, subject to carve-outs for (a) legal, tax, and financial advisors (including Linden & Hartwell LLP for the Company and Aldersgate Legal Group LLP for Hawksmere); (b) legally required disclosures; (c) potential acquirers (subject to confidentiality agreements); and (d) prospective investors and their counsel in a future financing (subject to confidentiality protections). The Company may also disclose the existence and material terms to its Board, officers, other existing investors, and prospective investors in due diligence, subject to confidentiality obligations.")

    h2(doc, "12.6 Series C Diligence Flags — Side Letters")
    flagbox(doc, "Flag 12-A (CRITICAL): The MFN provision will capture the Series C round.",
        "Side Letter §2.4 expressly states that the MFN applies to \"any Series C or subsequent round of preferred stock financing.\" Any right, preference, or protection granted to Series C investors that is more favorable than what Hawksmere holds will, at Hawksmere's election, automatically flow to Hawksmere. This means the Series C investors cannot negotiate terms in isolation: every concession to the Series C investors is potentially a concession to Hawksmere as well. This is the single most important structural issue for the Series C round and should be addressed at the term-sheet stage.")
    spacer(doc, 3)
    flagbox(doc, "Flag 12-B: The MFN notice and election mechanics create timing risk.",
        "The Company must notify Hawksmere within 5 business days of executing any agreement containing Enhanced Terms, and Hawksmere has 15 business days to elect. If the Series C documents are signed and the MFN is triggered, the Company may face a post-signing obligation to extend terms to Hawksmere. The Company should consider whether to negotiate a waiver or clarification of the MFN as a condition to the Series C.")
    spacer(doc, 3)
    flagbox(doc, "Flag 12-C: The MFN survives amendment of the IRA.",
        "Side Letter §2.5 provides that the MFN survives any amendment to the IRA, whether or not Hawksmere consents. Even if the Series C round amends the IRA, the MFN remains in effect unless Hawksmere expressly consents to its termination in writing. This limits the Company's ability to \"amend away\" the MFN.")
    spacer(doc, 3)
    flagbox(doc, "Flag 12-D: The special committee right is broad and may complicate Series C governance.",
        "The special committee designation right (Side Letter §3) applies to any committee evaluating a material financing exceeding $2,000,000, which would include the Series C round itself. Hawksmere would be entitled to designate a member to any special committee formed to evaluate the Series C. This could create a conflict-of-interest dynamic, since Hawksmere is both an existing investor and a potential participant in the Series C.")
    spacer(doc, 3)
    flagbox(doc, "Flag 12-E: The Side Letter controls over the IRA in the event of conflict.",
        "Side Letter §5.1 provides that in the event of conflict between the Side Letter and the IRA, the Side Letter controls with respect to Hawksmere. This means the Side Letter's additional observer, MFN, and special committee rights override any inconsistent IRA provision as to Hawksmere.")
    spacer(doc, 3)
    flagbox(doc, "Flag 12-F: Confirm whether other ancillary agreements exist.",
        "The IRA recitals reference \"ancillary agreements\" (plural) of even date. Only the Hawksmere Side Letter was provided. The Company should confirm whether Thornfield, GreenSpark, or any other investor entered into a side letter or ancillary agreement, and produce any such documents. Undisclosed side letters could contain additional MFN, observer, or consent rights that affect the Series C.")
    spacer(doc, 8)

    # ============ 13. CAP TABLE CROSS-REFERENCE ============
    h1(doc, "13. Capitalization Table Cross-Reference and Discrepancy Analysis")
    para(doc, "Pineridge requested a cross-reference of the current capitalization table against the IRA schedules to confirm that share counts, investment amounts, and per-share pricing are internally consistent. The analysis below identifies several discrepancies requiring clarification.")

    h2(doc, "13.1 IRA Schedule A — Investors (as stated)")
    make_table(doc,
        ["Investor", "Class", "Shares (IRA Sch. A)", "Investment Amount", "Implied Price"],
        [
            ["Hawksmere Ventures Kestridge Ventures, L.P.", "Series B", "2,200,000", "$14,000,000", "$6.36"],
            ["Thornfield Capital Partners, LLC", "Series B", "785,714", "$5,000,000", "$6.36"],
            ["Priya Nandakumar", "Series B", "60,000", "$1,200,000", "$20.00"],
            ["Robert Castellano", "Series B", "52,143", "$1,000,000", "$19.18"],
            ["Lin Zhao", "Series B", "45,000", "$800,000", "$17.78"],
            ["Series B Subtotal", "Series B", "3,142,857", "$22,000,000", "$7.00"],
            ["GreenSpark Seed Fund II, L.P.", "Series Seed", "1,750,000", "$3,500,000", "$2.00"],
            ["Total", "", "4,892,857", "$25,500,000", ""],
        ],
        widths=[2.0, 0.9, 1.2, 1.2, 0.9], font=8.5)
    para(doc, "Note: The \"Implied Price\" column is calculated as Investment Amount ÷ Shares. The Series B Original Issue Price is stated as $7.00 per share (IRA §1.18).", size=8.5, italic=True)
    spacer(doc, 4)

    h2(doc, "13.2 Reconciliation — Stated Shares vs. Calculated Shares at $7.00")
    make_table(doc,
        ["Investor", "Investment", "Calculated Shares ($ ÷ $7.00)", "Stated Shares", "Variance"],
        [
            ["Hawksmere", "$14,000,000", "2,000,000", "2,200,000", "+200,000"],
            ["Thornfield", "$5,000,000", "714,286", "785,714", "+71,428"],
            ["Angel Investors (combined)", "$3,000,000", "428,571", "157,143", "−271,428"],
            ["Series B Subtotal", "$22,000,000", "3,142,857", "3,142,857", "0"],
        ],
        widths=[1.5, 1.2, 1.7, 1.1, 0.9], font=8.5)
    spacer(doc, 4)

    h2(doc, "13.3 Angel Investor Detail (IRA Schedule A)")
    make_table(doc,
        ["Angel Investor", "Investment", "Calculated Shares ($ ÷ $7.00)", "Stated Shares", "Variance"],
        [
            ["Priya Nandakumar", "$1,200,000", "171,429", "60,000", "−111,429"],
            ["Robert Castellano", "$1,000,000", "142,857", "52,143", "−90,714"],
            ["Lin Zhao", "$800,000", "114,286", "45,000", "−69,286"],
            ["Angel Subtotal", "$3,000,000", "428,571", "157,143", "−271,428"],
        ],
        widths=[1.5, 1.2, 1.7, 1.1, 0.9], font=8.5)
    spacer(doc, 4)

    h2(doc, "13.4 Cap Table vs. IRA Schedule A")
    para(doc, "The Cap Table's Detail sheet includes a \"Variance (Stated − Calculated)\" column that matches the variances identified above. The Cap Table's Summary sheet reports the same stated share counts as IRA Schedule A. The Cap Table therefore reproduces the same internal inconsistency rather than resolving it.")
    make_table(doc,
        ["Item", "IRA Schedule A", "Cap Table", "Consistent?"],
        [
            ["Hawksmere shares", "2,200,000", "2,200,000", "Yes"],
            ["Thornfield shares", "785,714", "785,714", "Yes"],
            ["Angel shares (combined)", "157,143", "157,143", "Yes"],
            ["Series B subtotal", "3,142,857", "3,142,857", "Yes"],
            ["Series Seed shares", "1,750,000", "1,750,000", "Yes"],
            ["Total outstanding", "14,692,857 (implied)", "14,692,857", "Yes"],
            ["Fully diluted total", "Not stated", "16,392,857", "N/A"],
        ],
        widths=[1.7, 1.6, 1.4, 1.0], font=8.5)
    spacer(doc, 4)

    h2(doc, "13.5 Series C Diligence Flags — Cap Table")
    flagbox(doc, "Flag 13-A (CRITICAL): The Series B share allocations do not reconcile to the investment amounts.",
        "At the stated $7.00 Series B Original Issue Price, Hawksmere's $14,000,000 investment supports 2,000,000 shares, not the 2,200,000 stated (a 200,000-share over-allocation). Thornfield's $5,000,000 supports 714,286 shares, not 785,714 (a 71,428-share over-allocation). The three angel investors' $3,000,000 supports 428,571 shares, but only 157,143 are stated (a 271,428-share under-allocation). The variances net to zero, which suggests the shares were reallocated among the Series B investors rather than reflecting a simple arithmetic error. The Company must reconcile the actual share issuances to the purchase amounts and confirm the correct Series B share counts before the Series C price is set.")
    spacer(doc, 3)
    flagbox(doc, "Flag 13-B: The Series B subtotal is internally consistent, which masks the individual variances.",
        "The Series B subtotal of 3,142,857 shares equals $22,000,000 ÷ $7.00, so the subtotal reconciles. However, the individual investor allocations do not sum to the subtotal on a per-investor basis. This means the error is in the allocation among investors, not in the round total. The Company should confirm whether the stated share counts reflect the actual stock certificates and the Company's stock ledger.")
    spacer(doc, 3)
    flagbox(doc, "Flag 13-C: The fully diluted share count affects the Series C price.",
        "The Cap Table reports 16,392,857 fully diluted shares (14,692,857 outstanding plus 1,700,000 unissued option pool). At a $180,000,000 pre-money valuation, the Series C price per share depends on the fully diluted count used. If the Series B share counts are corrected, the fully diluted count changes, which changes the Series C price and the anti-dilution analysis. The Company should finalize the cap table before pricing the round.")
    spacer(doc, 3)
    flagbox(doc, "Flag 13-D: The option pool is split between issued and unissued shares.",
        "The Cap Table shows 2,300,000 issued/exercised option shares and 1,700,000 unissued reserved shares, for a total of 4,000,000 shares under the 2019 Equity Incentive Plan. This matches the IRA §1.31 statement that 4,000,000 shares are authorized under the plan. Series C investors should confirm the current pool utilization and whether a pool increase is contemplated (which would require 60% Preferred consent under IRA §6.1(h)).")
    spacer(doc, 3)
    flagbox(doc, "Flag 13-E: The liquidation preference stack totals approximately $25.5 million.",
        "The Cap Table reports 1x liquidation preferences: Series B $22,000,001 (Hawksmere $15,400,000; Thornfield $5,500,000; angels $1,100,001) and Series Seed $3,500,000. The Series B preference figures are calculated using the stated share counts, so they inherit the same allocation discrepancy. Adding a Series C preference will increase the stack and affect the drag-along condition (see Flag 9-A).")
    spacer(doc, 3)
    flagbox(doc, "Flag 13-F: Entity-name inconsistencies.",
        "The lead investor is named \"Hawksmere Ventures Kestridge Ventures, L.P.\" in the IRA body, Schedule A, and the Side Letter body, but the IRA signature block and the Side Letter signature block refer to \"Sequoia Ridge Ventures, L.P.\" The Cap Table uses \"Hawksmere Ventures Kestridge Ventures, L.P.\" The Company should confirm the correct legal name of the lead investor and reconcile all documents. This is a clean-up item but should be resolved before the Series C documents are drafted.")
    spacer(doc, 8)
