# Sections 2-5: Registration, Information, Protective, ROFR
from helpers import *
from docx.enum.text import WD_ALIGN_PARAGRAPH

def build(doc):
    # ============ 2. REGISTRATION RIGHTS ============
    h1(doc, "2. Registration Rights (IRA Section 2)")
    para(doc, "The IRA grants three categories of registration rights: demand registration, piggyback registration, and Form S-3 registration. All are held by \"Holders\" of \"Registrable Securities,\" defined as (a) Common Stock issuable upon conversion of Preferred Stock held by Investors and (b) Common Stock held by Key Holders acquired prior to the Effective Date (IRA §1.23).")

    h2(doc, "2.1 Demand Registration (IRA §2.1)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Who may demand", "Holders of at least 40% of then-outstanding Registrable Securities (\"Initiating Holders\")"],
            ["When exercisable", "Earlier of (i) August 15, 2025 (3 years after Effective Date) or (ii) 180 days after the effective date of the Company's first registered public offering"],
            ["Company notice to other Holders", "Within 10 days after receipt of a valid demand"],
            ["Filing deadline", "Commercially reasonable efforts to file Form S-1 within 90 days after the request"],
            ["Holder inclusion window", "20 days after the Company's notice"],
            ["Maximum number", "Two (2) Demand Registrations"],
            ["Deferral right", "Board may defer up to 90 days if filing would be \"seriously detrimental\"; exercisable no more than once in any 12-month period"],
            ["Counting rule", "A demand counts only if the registration statement is declared effective and maintained for at least 120 days (or all securities sold/withdrawn); does not count if subject to a stop order"],
            ["Underwriting", "Managing underwriter selected by Initiating Holders, subject to Company's reasonable approval"],
        ],
        widths=[1.9, 4.8], font=9.0)
    spacer(doc, 4)

    h2(doc, "2.2 Piggyback Registration (IRA §2.2)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Trigger", "Company proposes to register equity securities for its own account or a stockholder's account (subject to carve-outs)"],
            ["Carve-outs", "Registrations solely for stock/employee benefit plans; forms not usable for Registrable Securities; Demand Registrations; acquisition/merger registrations"],
            ["Company notice", "At least 20 days prior to anticipated filing date"],
            ["Holder election window", "15 days after receipt of the Company's notice"],
            ["Cutback priority", "(1) Company securities; (2) Demand Registration securities; (3) other piggyback Holders pro rata; (4) other stockholders"],
            ["Number limit", "No limit on the number of Piggyback Registrations"],
        ],
        widths=[1.9, 4.8], font=9.0)
    spacer(doc, 4)

    h2(doc, "2.3 Form S-3 Registration (IRA §2.3)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Eligibility", "After the Company becomes eligible to use Form S-3"],
            ["Who may demand", "Holders of at least 20% of then-outstanding Registrable Securities"],
            ["Minimum offering size", "$3,000,000 aggregate anticipated offering amount (net of Selling Expenses)"],
            ["Frequency limit", "No more than two (2) S-3 Registrations in any 12-month period"],
            ["Deferral", "Same 90-day deferral as §2.1(d); aggregated with any §2.1(d) deferral for the 12-month limit"],
            ["Relationship to demand", "An S-3 Registration does not count as a Demand Registration"],
        ],
        widths=[1.9, 4.8], font=9.0)
    spacer(doc, 4)

    h2(doc, "2.4 Expenses (IRA §2.4)")
    para(doc, "The Company bears all Registration Expenses, including SEC/exchange/FINRA fees, blue-sky compliance, printing, and the fees of Company counsel and auditors. The Company also bears the reasonable fees of one counsel to the selling Holders, capped at $75,000 per registration. Each selling Holder bears its own Selling Expenses (underwriting discounts, commissions, transfer taxes).")

    h2(doc, "2.5 Lock-Up / Market Standoff (IRA §2.7)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Trigger", "Company's initial public offering of Common Stock"],
            ["Lock-up period", "From the effective date of the IPO registration statement until the date specified by the managing underwriter, not to exceed 180 days"],
            ["Extension", "Managing underwriter may extend by up to 34 additional days (maximum 214 days) to comply with FINRA Rule 2711"],
            ["Release restriction", "Company may not release any Holder without the managing underwriter's prior written consent"],
            ["Transfer agent", "Atlas Transfer & Trust Co. (stop-transfer orders to be placed)"],
        ],
        widths=[1.9, 4.8], font=9.0)
    spacer(doc, 4)

    h2(doc, "2.6 Termination of Registration Rights (IRA §2.8)")
    para(doc, "Registration rights terminate upon the earliest of: (a) the fifth anniversary of the effective date of a Qualified IPO; (b) with respect to any Holder, when that Holder can sell all Registrable Securities under Rule 144 without volume or manner-of-sale limitations within any 90-day period; or (c) consummation of a Deemed Liquidation Event.")

    h2(doc, "2.7 Transfer of Registration Rights (IRA §2.9)")
    para(doc, "Registration rights may be transferred to a transferee acquiring at least 250,000 shares of Registrable Securities, subject to (i) prior written notice to the Company and (ii) the transferee's execution of a joinder agreement.")

    h2(doc, "2.8 Series C Diligence Flags — Registration Rights")
    flagbox(doc, "Flag 2-A: Demand registration threshold is high and the trigger date has passed.",
        "The 40% demand threshold is measured against all then-outstanding Registrable Securities. As of the Cap Table, the three Major Investors (Hawksmere, Thornfield, GreenSpark) together hold approximately 4,735,714 Registrable Securities (on an as-converted basis), which is well above 40% of the total. The August 15, 2025 trigger date has now passed, so demand rights are live. A Series C investor will want to understand whether it will be included in the \"Registrable Securities\" definition and whether the 40% threshold will be recalculated to include Series C shares.")
    spacer(doc, 3)
    flagbox(doc, "Flag 2-B: Series C shares are not currently \"Registrable Securities.\"",
        "The definition of Registrable Securities (IRA §1.23) covers only Common Stock issuable upon conversion of Preferred Stock held by Investors (i.e., Series Seed and Series B) and pre-Effective-Date Common Stock held by Key Holders. Series C Preferred Stock is not captured. The Series C purchase documents will need to amend the IRA to add Series C shares to the definition, or the Series C investors will have no registration rights.")
    spacer(doc, 3)
    flagbox(doc, "Flag 2-C: Lock-up extension mechanics are unusual.",
        "The 34-day extension tied to FINRA Rule 2711 is a standard formulation, but the IRA does not include a customary carve-out permitting transfers to affiliates or for estate-planning purposes during the lock-up. This is a minor point but may be raised by Series C investors.")
    spacer(doc, 8)

    # ============ 3. INFORMATION RIGHTS ============
    h1(doc, "3. Information Rights (IRA Section 3)")
    para(doc, "The IRA imposes financial reporting obligations on the Company running to \"each Investor\" (for annual, quarterly, and budget reporting) and to \"each Major Investor\" (for monthly management reports and inspection rights).")

    h2(doc, "3.1 Reporting Obligations")
    make_table(doc,
        ["Report", "Recipients", "Deadline", "Content"],
        [
            ["Annual audited financials", "Each Investor", "Within 120 days after fiscal year end", "Audited balance sheet; statements of income, cash flows, and stockholders' equity; GAAP; audited by Ferndale Audit Partners LLP"],
            ["Quarterly financials", "Each Investor", "Within 45 days after each of the first three fiscal quarters", "Unaudited balance sheet; income and cash flow statements (quarter and YTD); GAAP subject to normal year-end adjustments"],
            ["Annual budget & operating plan", "Each Investor", "Within 30 days after fiscal year end (by January 30)", "Board-approved budget: revenues, expenses, capex, cash flow, headcount, milestones"],
            ["Monthly management report", "Each Major Investor only", "Within 30 days after each calendar month", "Cash balance, monthly/YTD burn rate, headcount, key operational metrics, actual vs. budget"],
        ],
        widths=[1.5, 1.1, 1.5, 2.6], font=8.5)
    spacer(doc, 4)

    h2(doc, "3.2 Inspection Rights (IRA §3.2)")
    para(doc, "Each Major Investor may, on not less than 10 business days' prior written notice, inspect and copy the Company's books and records and discuss the Company's affairs with officers, senior employees, and independent auditors, during normal business hours and at the Major Investor's sole expense. Inspection is subject to the confidentiality obligations in §3.3, and the Company may require a reasonable NDA.")

    h2(doc, "3.3 Confidentiality (IRA §3.3)")
    para(doc, "Investors receiving non-public information must keep it confidential and use it only to monitor their investment. Standard carve-outs apply: (a) public information; (b) information already in the recipient's possession; (c) information from a non-confidential third party; and (d) legally required disclosures (with prompt notice to the Company and cooperation in seeking a protective order).")

    h2(doc, "3.4 Termination of Information Rights (IRA §3.4)")
    para(doc, "Information rights terminate upon the closing of a Qualified IPO, at which point the Company becomes subject to Exchange Act reporting.")

    h2(doc, "3.5 Major Investor Identification")
    para(doc, "Under IRA §1.16, a \"Major Investor\" is any Investor who, individually or together with its Affiliates, holds at least 500,000 shares of Registrable Securities (as adjusted). The IRA expressly names the Major Investors as of the Effective Date. Applying the threshold to the Cap Table:")
    make_table(doc,
        ["Investor", "Shares Held", "Class", "Major Investor?", "Basis"],
        [
            ["Hawksmere Ventures Kestridge Ventures, L.P.", "2,200,000", "Series B Preferred", "Yes", "Above 500,000 threshold; named in IRA §1.16"],
            ["Thornfield Capital Partners, LLC", "785,714", "Series B Preferred", "Yes", "Above 500,000 threshold; named in IRA §1.16"],
            ["GreenSpark Seed Fund II, L.P.", "1,750,000", "Series Seed Preferred", "Yes", "Above 500,000 threshold; named in IRA §1.16"],
            ["Angel Investors (3 persons, combined)", "157,143", "Series B Preferred", "No", "Below 500,000 threshold"],
        ],
        widths=[2.2, 1.0, 1.2, 1.0, 1.3], font=8.5)
    spacer(doc, 4)
    flagbox(doc, "Flag 3-A: The IRA §1.16 Major Investor list contains a drafting error.",
        "IRA §1.16 states: \"As of the Effective Date, the Major Investors are Hawksmere Ventures Kestridge Ventures, L.P., Thornfield Capital Partners, LLC, and GreenSpark Seed Fund II, L.P.\" The sentence as drafted in the source document omits a comma between \"Hawksmere Ventures\" and \"Kestridge Ventures,\" which could be read as a single entity name or as two entities. This should be confirmed against the correct legal name of the lead investor (see Section 12.4).")
    spacer(doc, 3)
    flagbox(doc, "Flag 3-B: Aggregation provision may expand the Major Investor class.",
        "IRA §8.11 aggregates all shares held by Affiliated entities for purposes of meeting thresholds. A Series C investor with affiliated funds could qualify as a Major Investor even if no single fund holds 500,000 shares. Series C investors will likely seek to be added to the Major Investor definition expressly.")
    spacer(doc, 8)

    # ============ 4. PROTECTIVE PROVISIONS ============
    h1(doc, "4. Protective Provisions (IRA Section 6.1 and 6.2)")
    para(doc, "The IRA contains two layers of protective provisions: general preferred consent rights (IRA §6.1) requiring approval of holders of at least 60% of the outstanding Preferred Stock voting as a single class on an as-converted basis, and Series B-specific consent rights (IRA §6.2) requiring approval of a majority of the Series B Preferred Stock voting as a separate class.")

    h2(doc, "4.1 General Preferred Protective Provisions (IRA §6.1) — 60% Threshold")
    make_table(doc,
        ["#", "Veto Item"],
        [
            ["(a)", "Amend, alter, or repeal the Certificate or Bylaws in a manner adverse to the Preferred Stock"],
            ["(b)", "Increase or decrease the authorized number of shares of any class or series"],
            ["(c)", "Authorize or create any new class or series senior to or on parity with the Series B Preferred Stock (dividends, liquidation, redemption, or voting)"],
            ["(d)", "Declare or pay any dividend or distribution on Common Stock (other than stock dividends)"],
            ["(e)", "Repurchase, redeem, or acquire any Common or Preferred Stock (subject to carve-outs for unvested share repurchases and Board-approved repurchases)"],
            ["(f)", "Incur, assume, or guarantee indebtedness exceeding $500,000 per transaction or $1,500,000 aggregate outstanding (subject to carve-outs)"],
            ["(g)", "Consummate any Deemed Liquidation Event"],
            ["(h)", "Increase the shares reserved under the 2019 Equity Incentive Plan or adopt any new equity incentive plan"],
            ["(i)", "Materially change the principal line of business or enter a new unrelated line of business"],
            ["(j)", "Increase the authorized size of the Board beyond five (5) members"],
        ],
        widths=[0.5, 6.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "4.2 Series B-Specific Protective Provisions (IRA §6.2) — Majority of Series B")
    make_table(doc,
        ["#", "Veto Item"],
        [
            ["(a)", "Amend, alter, or repeal the Certificate or the IRA in a manner adverse to the Series B Preferred Stock specifically"],
            ["(b)", "Issue any Equity Securities below the Series B Original Issue Price of $7.00 per share (unless anti-dilution adjustments are made under Article IV of the Certificate)"],
            ["(c)", "Enter into, amend, or approve any transaction with a founder, officer, or director (or their Affiliates or Immediate Family Members) involving aggregate annual consideration exceeding $120,000 (subject to carve-outs for Board-approved compensation and ordinary-course indemnification/insurance)"],
        ],
        widths=[0.5, 6.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "4.3 Series C Diligence Flags — Protective Provisions")
    flagbox(doc, "Flag 4-A: Series C issuance will require Preferred Stock consent.",
        "Issuing Series C Preferred Stock will (i) increase the authorized number of shares (IRA §6.1(b)), (ii) create a new series that may be senior to or on parity with the Series B (IRA §6.1(c)), and (iii) require amendment of the Certificate (IRA §6.1(a)). Each requires approval of holders of at least 60% of the outstanding Preferred Stock voting as a single class. The Series B-specific consent under §6.2(a) is also implicated if the amendment adversely affects the Series B specifically.")
    spacer(doc, 3)
    flagbox(doc, "Flag 4-B: The 60% preferred threshold is a meaningful blocking position.",
        "On an as-converted basis, the Series B Preferred Stock (3,142,857 shares) represents approximately 64.2% of the total Preferred Stock (4,892,857 shares), and the Series Seed (1,750,000 shares) represents approximately 35.8%. Hawksmere alone holds 2,200,000 Series B shares, or approximately 45.0% of the total Preferred Stock. Because the 60% threshold is measured across all Preferred Stock voting as a single class, Hawksmere plus any one other significant preferred holder can block or approve a general protective-provision matter. Series C investors should map these thresholds carefully when negotiating consent rights.")
    spacer(doc, 3)
    flagbox(doc, "Flag 4-C: The $7.00 price-based veto in §6.2(b) interacts with the Series C price.",
        "If the Series C round is priced below $7.00 per share, the issuance would trigger the §6.2(b) veto (requiring majority Series B consent) and would also trigger anti-dilution adjustments. At the proposed $180,000,000 pre-money valuation, the Series C price per share will depend on the fully diluted share count; the Company should model whether the Series C price falls below $7.00. See Section 7 and Section 12.")
    spacer(doc, 3)
    flagbox(doc, "Flag 4-D: The related-party threshold ($120,000) is low and may capture ordinary Series C arrangements.",
        "The §6.2(c) related-party veto applies to transactions with founders, officers, or directors (or their Affiliates or Immediate Family Members) exceeding $120,000 in aggregate annual consideration. Series C investors should confirm that any founder compensation, consulting, or side arrangements are within the Board-approved carve-out.")
    spacer(doc, 8)

    # ============ 5. ROFR ============
    h1(doc, "5. Right of First Refusal / Pro Rata Rights (IRA Section 4)")
    para(doc, "The IRA grants each Major Investor a right of first refusal (\"ROFR\") to purchase its pro rata share of new Equity Securities, subject to Excluded Issuances, together with an overallotment right for unsubscribed shares.")

    h2(doc, "5.1 ROFR Mechanics (IRA §4.1)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Holder", "Each Major Investor (500,000+ Registrable Securities)"],
            ["Right", "Pro rata share of any Equity Securities (other than Excluded Issuances) proposed to be issued"],
            ["Pro rata share", "Ratio of (x) Major Investor's Common Stock on an as-converted, fully diluted basis to (y) total Common Stock on the same basis, in each case as of the New Issuance Notice date"],
            ["New Issuance Notice", "Written notice describing the securities, price per share, number of shares, proposed purchaser(s), use of proceeds, and other material terms"],
            ["Exercise period", "15 business days from receipt of the New Issuance Notice"],
            ["Waiver", "Failure to deliver written notice within 15 business days is deemed a waiver of the ROFR for that issuance"],
        ],
        widths=[1.7, 5.0], font=9.0)
    spacer(doc, 4)

    h2(doc, "5.2 Overallotment Right (IRA §4.2)")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Trigger", "One or more Major Investors do not fully exercise their ROFR"],
            ["Overallotment Notice", "Company gives notice to each fully exercising Major Investor specifying unsubscribed shares"],
            ["Exercise period", "10 business days following the expiration of the initial exercise period"],
            ["Allocation", "Pro rata among fully exercising Major Investors based on relative holdings"],
            ["Remaining shares", "Company may issue to any Person at a price not less than, and on terms no more favorable than, the New Issuance Notice, if consummated within 90 days after the overallotment period expires"],
            ["Re-trigger", "If not consummated within 90 days, the Company must re-comply with Section 4"],
        ],
        widths=[1.7, 5.0], font=9.0)
    spacer(doc, 4)

    h2(doc, "5.3 Excluded Issuances (IRA §1.9 and §4.3)")
    make_table(doc,
        ["#", "Excluded Issuance"],
        [
            ["(a)", "Common Stock (or options) issued to employees, officers, directors, or consultants under the 2019 Equity Incentive Plan, up to the reserved amount"],
            ["(b)", "Preferred or Common Stock issued upon conversion/exercise of securities outstanding as of the Effective Date"],
            ["(c)", "Equity Securities issued in connection with a bona fide strategic partnership approved by the Board"],
            ["(d)", "Stock issued in a stock split, stock dividend, combination, recapitalization, reclassification, or similar pro rata transaction"],
            ["(e)", "Equity Securities issued in connection with equipment financing or leasing arrangements, up to $2,000,000 in the aggregate"],
        ],
        widths=[0.5, 6.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "5.4 ROFR Termination (IRA §4.4)")
    para(doc, "The ROFR terminates upon the earlier of (a) the closing of a Qualified IPO or (b) the consummation of a Deemed Liquidation Event.")

    h2(doc, "5.5 Series C Diligence Flags — ROFR")
    flagbox(doc, "Flag 5-A: The Series C round will trigger the ROFR unless waived or structured as an Excluded Issuance.",
        "A Series C Preferred Stock issuance is not an Excluded Issuance. The Company must deliver a New Issuance Notice to each Major Investor (Hawksmere, Thornfield, GreenSpark), who will each have 15 business days to exercise, followed by a 10-business-day overallotment period. This timeline must be built into the Series C closing schedule. Series C investors should also consider whether they will receive pro rata rights going forward.")
    spacer(doc, 3)
    flagbox(doc, "Flag 5-B: The overallotment timing is disputed by investor counsel.",
        "The IRA text states the overallotment period runs \"10 business days following the expiration of the initial exercise period.\" However, in correspondence dated October 22, 2024, Thomas Blackwood of Aldersgate Legal Group LLP (counsel to Hawksmere) took the position that the 10-business-day window should instead run from the date the Company actually delivers notice of the under-subscription to participating Major Investors. This interpretation is inconsistent with the plain text of §4.2(b), which ties the period to the expiration of the initial exercise period, not to the date of the Overallotment Notice. If the Company accepts the investor-counsel reading, the overallotment period could be extended by several days, delaying the Series C closing. See Section 13 for a full analysis.")
    spacer(doc, 3)
    flagbox(doc, "Flag 5-C: The 90-day re-issuance window is a closing-timing constraint.",
        "If the ROFR process is completed but the Series C does not close within 90 days after the overallotment period expires, the Company must re-run the entire Section 4 process. The Series C closing timeline should be coordinated with the ROFR process to avoid a re-trigger.")
    spacer(doc, 3)
    flagbox(doc, "Flag 5-D: The equipment-financing carve-out ($2,000,000) is narrow.",
        "The Excluded Issuance for equipment financing is capped at $2,000,000 in the aggregate. If the Company has used or intends to use equipment financing above that amount, the excess would be subject to the ROFR. This should be confirmed against the Company's debt schedule.")
    spacer(doc, 8)
