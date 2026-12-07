# -*- coding: utf-8 -*-
"""All redline changes for the Meridian bridge loan agreement.

Each entry: (paragraph_index, [(find, replace), ...], comment_text)
comment_text is the marginal comment anchored to the first inserted/deleted text.
"""

CHANGES = []

def C(idx, edits, comment):
    CHANGES.append((idx, edits, comment))

# ============================================================
# RECITALS
# ============================================================
C(17,
  [("which Term Sheet was non-binding except with respect to confidentiality and exclusivity provisions contained therein",
    "which Term Sheet was binding with respect to the provisions set forth in Section 10 thereof (Governing Law, Expenses, Exclusivity, and Confidentiality) and non-binding as to all other provisions")],
  "[Term Sheet Conforming] The Term Sheet (Section 10) provides that the binding provisions are Section 8.3 (Governing Law), Section 8.4 (Expenses), Section 8.5 (Exclusivity), and Section 8.6 (Confidentiality). The draft recital omits Governing Law and Expenses from the list of binding provisions. Corrected to track the executed Term Sheet.")

# ============================================================
# ARTICLE 1 - DEFINITIONS
# ============================================================
# Change of Control definition (para 27)
C(27,
  [("(a) any merger, consolidation, share exchange, or other business combination transaction involving the Company following which the holders of the Company's outstanding voting securities immediately prior to such transaction hold less than forty percent (40%) of the total voting power of all outstanding voting securities of the surviving or resulting entity (or its parent) immediately after such transaction; (b) the sale, transfer, exclusive license, or other disposition of a material portion of the Company's assets (including intellectual property) in a single transaction or series of related transactions; or (c) the granting of an exclusive license to substantially all of the Company's intellectual property to any third party.",
    "(a) any merger, consolidation, share exchange, or other business combination transaction involving the Company following which the holders of the Company's outstanding voting securities immediately prior to such transaction hold less than fifty percent (50%) of the total voting power of all outstanding voting securities of the surviving or resulting entity (or its parent) immediately after such transaction; or (b) the sale, transfer, exclusive license, or other disposition of all or substantially all of the Company's assets in a single transaction or series of related transactions.")],
  "[Term Sheet Conforming] Three corrections to track the Term Sheet (Section 5.3) and the Playbook (Section 5.1): (1) the voting-power threshold is raised from 40% to the market-standard 50% (Term Sheet Section 5.3(a)); (2) 'a material portion' is replaced with the standard 'all or substantially all' formulation (Term Sheet Section 5.3(b)); and (3) the standalone IP-licensing trigger in clause (c) is deleted. The Term Sheet expressly states the definition is limited to the two prongs and does not include licensing of individual IP assets. The IP trigger is especially dangerous for a synthetic biology company that licenses field-of-use rights as a core business strategy.")

# Majority Lenders (para 41)
C(41,
  [("Lenders holding at least sixty-six and two-thirds percent (66.67%) of the aggregate outstanding principal amount of the Notes at the time of determination",
    "holders of more than fifty percent (50%) of the aggregate outstanding principal amount of all Notes issued under this Agreement at the time of determination")],
  "[Term Sheet Conforming] The Term Sheet (Section 3.4) defines 'Majority Lenders' as holders of more than 50% of the aggregate outstanding principal amount. The draft's 66.67% threshold is a material deviation: it would give a minority noteholder blocking power over amendments, waivers, and conversion elections. This is particularly important because Polaris's participation is unconfirmed; if Cascadia is the sole lender, a 50% threshold is the agreed control mechanic. Corrected to match the Term Sheet.")

# Qualified Financing threshold (para 49)
C(49,
  [("of at least Fifteen Million Dollars ($15,000,000)",
    "of at least Ten Million Dollars ($10,000,000)")],
  "[Term Sheet Conforming] The Term Sheet (Section 3.1) sets the Qualified Financing threshold at $10,000,000 of new equity capital. The draft's $15,000,000 threshold is a material deviation that would delay automatic conversion, keep the notes outstanding longer (accruing interest that converts at a discount), and preserve the Lender's repayment optionality. Corrected to match the Term Sheet.")

# Secured Obligations definition (para 51) - delete
C(51,
  [('"Secured Obligations" has the meaning set forth in Section 5.2.',
    '')],
  "[Term Sheet Conforming] Conforming deletion. The Term Sheet (Section 2.6) provides 'Security Interest: None.' The defined term 'Secured Obligations' is used only in the security-interest provision being deleted in its entirety.")

# Security Documents definition (para 52) - delete
C(52,
  [('"Security Documents" has the meaning set forth in Section 5.2.',
    '')],
  "[Term Sheet Conforming] Conforming deletion. The Term Sheet (Section 2.6) provides 'Security Interest: None.' The defined term 'Security Documents' is used only in the security-interest provision being deleted in its entirety.")

# Transaction Documents definition (para 56) - remove Security Documents ref
C(56,
  [("this Agreement, the Notes, the Warrants, the Security Documents (if any), and all other agreements",
    "this Agreement, the Notes, the Warrants, and all other agreements")],
  "[Term Sheet Conforming] Conforming deletion of the reference to 'Security Documents' from the definition of Transaction Documents, consistent with the deletion of the security-interest provision (Term Sheet Section 2.6: 'Security Interest: None').")

# ============================================================
# ARTICLE 2 - THE LOAN
# ============================================================
# Section 2.2 promissory notes - remove security ref (para 64)
C(64,
  [("The obligations of the Company under each Note are subject to the security interest set forth in Section 5.2 and the subordination provisions set forth in Section 5.1.",
    "The obligations of the Company under each Note are subject to the subordination provisions set forth in Section 5.1.")],
  "[Term Sheet Conforming] Conforming deletion of the reference to the security interest in Section 5.2, consistent with the Term Sheet (Section 2.6: 'Security Interest: None').")

# Section 2.3 Interest (para 66) - rate, compounding, day count
C(66,
  [("at a rate of eight percent (8%) per annum. Interest shall be compounded quarterly on the last Business Day of each calendar quarter, with the first compounding date being June 30, 2025. For the avoidance of doubt, on each compounding date, any accrued and unpaid interest as of such date shall be added to the outstanding principal balance of the applicable Note and shall thereafter accrue interest at the same rate. Interest shall be computed on the basis of a 360-day year and the actual number of days elapsed during the applicable period.",
    "at a rate of six percent (6%) per annum, simple interest. Interest shall not be compounded. Interest shall be computed on the basis of a 365-day year and the actual number of days elapsed during the applicable period.")],
  "[Term Sheet Conforming] Three corrections to track the Term Sheet (Section 2.2): (1) the rate is reduced from 8% to the agreed 6% per annum; (2) the compounding mechanic is deleted and replaced with simple interest, as the Term Sheet expressly provides 'Interest shall not be compounded'; and (3) the day-count convention is corrected from 360-day to 365-day. These are economically significant: compound interest at 8% over an 18-month term, converting to equity at a discount, would materially increase dilution relative to the agreed simple 6% terms.")

# Section 2.4 Payment at Maturity (para 69) - 30 days -> 15 days
C(69,
  [("exercised by written notice to the Company delivered at least thirty (30) days prior to the Maturity Date",
    "exercised by written notice to the Company delivered at least fifteen (15) days prior to the Maturity Date")],
  "[Term Sheet Conforming] The Term Sheet (Section 2.3, Maturity Election) requires the Majority Lenders to deliver written notice of the maturity election no later than 15 days prior to the Maturity Date. The draft's 30-day period is a deviation. Corrected to match the Term Sheet.")

# ============================================================
# ARTICLE 3 - CONVERSION
# ============================================================
# Section 3.1 Conversion Price - double dip (paras 77, 79, 80)
C(77,
  [('The "Conversion Price" shall be the lowest of:',
    'The "Conversion Price" shall be the lesser of:')],
  "[Company Protective] The Term Sheet (Section 3.1) provides that the Conversion Price is the 'lesser of' the Discounted Price and the Cap Price. 'Lowest of' is used with three or more alternatives; with two alternatives the correct term is 'lesser of.' Corrected for accuracy and to track the Term Sheet.")

C(79,
  [("(b) the quotient obtained by dividing the Valuation Cap ($65,000,000) by the Fully Diluted Capitalization immediately prior to the closing of the Qualified Financing, multiplied by 0.80.",
    "(b) the quotient obtained by dividing the Valuation Cap ($65,000,000) by the Fully Diluted Capitalization immediately prior to the closing of the Qualified Financing.")],
  "[Company Protective] This is the 'double-dip' overreach addressed in Playbook Section 2.2. The draft applies the 20% discount to the Cap Price as well as to the Discounted Price, producing a conversion price below either alternative standing alone. The Term Sheet (Section 3.1) expressly provides that 'the 20% discount applies solely to the Discounted Price calculation in clause (a) above and does not apply to or modify the Cap Price in clause (b). The discount and the cap are independent alternatives.' The discount is deleted from the cap prong. Worked example: at a $10.00 QF price and 9.5M fully diluted shares, the correct conversion price is the lesser of $8.00 and $6.84 = $6.84; the draft's double-dip yields $5.47, an unjustified windfall to the Lender.")

C(80,
  [("For the avoidance of doubt, the Conversion Price shall be the lower of clause (a) and clause (b) above, such that the Lenders shall receive the more favorable conversion rate.",
    "For the avoidance of doubt, the Conversion Price shall be the lesser of clause (a) and clause (b) above, and the 20% discount applies solely to the Discounted Price in clause (a) and does not apply to or modify the Cap Price in clause (b). The discount and the cap are independent alternatives, and the Lenders shall receive the more favorable of the two, but not the compounding of both.")],
  "[Company Protective] Clarifying language added to make explicit, consistent with the Term Sheet (Section 3.1), that the discount and the cap are independent alternatives and that the discount is not applied to the cap. This reinforces the correction to clause (b) above and forecloses any argument that the discount compounds with the cap.")

# Section 3.1 conversion share rights (para 81) - liquidation preference baseline
C(81,
  [("except that the Conversion Shares shall be deemed to have been issued at the Conversion Price (rather than the Qualified Financing Price) for purposes of determining the liquidation preference, dividend preference, and anti-dilution adjustment baseline applicable to such Conversion Shares. ",
    "")],
  "[Company Protective] The Term Sheet (Section 3.1) provides that the Conversion Shares 'shall have the same rights, preferences, privileges, and restrictions as the shares of the Qualified Financing Securities.' The draft's carve-out would reduce the liquidation preference and anti-dilution baseline of the Conversion Shares below that of the other investors in the Qualified Financing, which is inconsistent with the Term Sheet and non-standard. Deleted so that Conversion Shares rank pari passu with the Qualified Financing Securities.")

# Section 3.2 Non-Qualified Financing election notice (para 83) - 5 BD -> 15 days
C(83,
  [("delivered at least five (5) Business Days prior to the expected closing date of such Non-Qualified Financing",
    "delivered within fifteen (15) days following written notice from the Company of the proposed Non-Qualified Financing")],
  "[Term Sheet Conforming] The Term Sheet (Section 3.2) provides that the Majority Lenders' election to convert upon a Non-Qualified Financing 'must be made in writing within 15 days following written notice from the Company of the proposed Non-Qualified Financing.' The draft's 5-business-day pre-closing window is a deviation. Corrected to match the Term Sheet.")

# Section 3.3 Conversion at Maturity (para 86) - 30 days -> 15 days
C(86,
  [("by written notice delivered to the Company at least thirty (30) days prior to the Maturity Date",
    "by written notice delivered to the Company at least fifteen (15) days prior to the Maturity Date")],
  "[Term Sheet Conforming] The Term Sheet (Section 2.3, Maturity Election) requires notice of the maturity election no later than 15 days prior to the Maturity Date. The draft's 30-day period is a deviation. Corrected to match the Term Sheet.")

# ============================================================
# ARTICLE 4 - WARRANTS
# ============================================================
# Section 4.1 Warrant share class (para 97)
C(97,
  [("The Warrants shall be exercisable for shares of Common Stock of the Company at an exercise price per share of $3.37 (the Series A OIP). The number of shares of Common Stock issuable to the Lender upon exercise of the Warrant (the \"Warrant Shares\") shall be 155,786 shares",
    "The Warrants shall be exercisable for shares of Series A Preferred Stock of the Company at an exercise price per share of $3.37 (the Series A OIP). The number of shares of Series A Preferred Stock issuable to the Lender upon exercise of the Warrant (the \"Warrant Shares\") shall be 155,786 shares")],
  "[Term Sheet Conforming] The Term Sheet (Section 4, Warrant Terms) provides that the Warrants are for shares of Series A Preferred Stock, having the same rights, preferences, privileges, and restrictions as the existing Series A Preferred Stock. The draft specifies Common Stock, which is a material deviation: Preferred Stock warrants carry greater value (liquidation preference, anti-dilution, dividend rights). Corrected to Series A Preferred Stock. The exercise price ($3.37) and share count (155,786) are confirmed correct.")

# ============================================================
# ARTICLE 5 - SECURITY AND SUBORDINATION
# ============================================================
# Section 5.2 Security Interest - delete entire section (paras 106-112)
C(106,
  [("Section 5.2 __SQ_MDASH__ Security Interest", "Section 5.2 __SQ_MDASH__ [Reserved]")],
  "[Term Sheet Conforming] The Term Sheet (Section 2.6) provides 'Security Interest: None. The Bridge Loan shall be unsecured. No lien, pledge, or security interest in any assets of the Company, including without limitation any intellectual property... shall be granted.' The entire security-interest provision is deleted, including the grant of a first-priority lien on all assets and IP, the UCC-1 filing authorization, and the power of attorney. This is a hard red line for the Company: encumbering the engineered microbial platform IP would be catastrophic for the Series B process. See Playbook Section 3.1 (blanket security interests - presumptive rejection).")

C(107, [("As security for the prompt and complete payment and performance of all obligations of the Company under this Agreement and the Notes, including without limitation the payment of all principal, interest, fees, and other amounts due hereunder and thereunder (collectively, the \"Secured Obligations\"), the Company hereby grants to the Lender a continuing first priority security interest in and lien upon all of the Company's right, title, and interest in, to, and under all of the following property, whether now owned or hereafter acquired, and wherever located (collectively, the \"Collateral\"):", "")],
  "[Term Sheet Conforming] Deletion of the security-interest grant. Term Sheet Section 2.6: 'Security Interest: None.'")

C(108, [("(a) all accounts, accounts receivable, chattel paper (whether tangible or electronic), deposit accounts, equipment, fixtures, general intangibles (including payment intangibles and software), goods, instruments, inventory, investment property, and letter-of-credit rights;", "")],
  "[Term Sheet Conforming] Deletion of the collateral description (clause (a)). Term Sheet Section 2.6: 'Security Interest: None.'")

C(109, [("(b) all Company Intellectual Property, including without limitation all patents, patent applications, trademarks, trade names, service marks, copyrights, trade secrets, technology, software, licenses, and related rights, and all registrations, applications, renewals, and extensions thereof;", "")],
  "[Term Sheet Conforming] Deletion of the IP collateral description (clause (b)). Term Sheet Section 2.6 expressly prohibits any lien on intellectual property. This is the single most important deletion in the markup.")

C(110, [("(c) all books, records, ledgers, and data (in whatever form) relating to any of the foregoing; and", "")],
  "[Term Sheet Conforming] Deletion of the collateral description (clause (c)). Term Sheet Section 2.6: 'Security Interest: None.'")

C(111, [("(d) all proceeds and products of any and all of the foregoing (including insurance proceeds, cash proceeds, and noncash proceeds), and all accessions to, substitutions for, and replacements of any of the foregoing.", "")],
  "[Term Sheet Conforming] Deletion of the collateral description (clause (d)). Term Sheet Section 2.6: 'Security Interest: None.'")

C(112, [("The Company shall execute and deliver all financing statements (including UCC-1 financing statements), amendments, continuation statements, assignments, and other documents and instruments as the Lender may from time to time reasonably request to perfect, maintain, and evidence such security interest in the Collateral. The Company hereby irrevocably appoints the Lender as its attorney-in-fact, with full power and authority in the name of the Company, for the purpose of executing, delivering, and filing any and all such financing statements and other documents as the Lender may deem necessary or desirable to perfect, protect, or enforce the security interest granted under this Section 5.2. This power of attorney is coupled with an interest and shall be irrevocable until all Secured Obligations have been indefeasibly paid and satisfied in full. The documents, instruments, and agreements relating to the security interest described in this Section 5.2, together with any amendments or supplements thereto, are referred to herein as the \"Security Documents.\"", "")],
  "[Term Sheet Conforming] Deletion of the UCC-1 filing authorization, power of attorney, and Security Documents definition. Term Sheet Section 2.6: 'Security Interest: None.' A publicly filed UCC-1 would also create a public record adverse to the Company's business development and Series B efforts (Playbook Section 3.1).")

# ============================================================
# ARTICLE 6 - EVENTS OF DEFAULT
# ============================================================
# Section 6.1(i) Financial Covenant Breach - delete (para 125)
C(125,
  [("(i) Financial Covenant Breach. The Company fails to maintain the minimum cash balance required by Section 7.3 and does not cure such deficiency within the cure period specified therein.",
    "")],
  "[Term Sheet Conforming] Conforming deletion. The Term Sheet (Section 5.1) provides 'Financial Covenants: None. No minimum cash balance, revenue, profitability, or other financial maintenance covenants shall apply.' The related minimum cash covenant in Section 7.3 is deleted below, so this Event of Default is deleted as well.")

# Section 6.2 remedies - remove Security Documents / Collateral ref (para 129)
C(129,
  [("the Lender may exercise all rights and remedies available under this Agreement, the Notes, the Security Documents, and applicable law, including without limitation the right to foreclose upon the Collateral in accordance with the Uniform Commercial Code as in effect in the relevant jurisdiction.",
    "the Lender may exercise all rights and remedies available under this Agreement, the Notes, and applicable law.")],
  "[Term Sheet Conforming] Conforming deletion of the reference to the Security Documents, foreclosure, and the Collateral, consistent with the deletion of the security-interest provision (Term Sheet Section 2.6: 'Security Interest: None').")

# ============================================================
# ARTICLE 7 - COVENANTS
# ============================================================
# Section 7.1(a) Indebtedness - add carve-outs (para 134)
C(134,
  [("(a) Indebtedness. Incur, create, assume, guarantee, or otherwise become liable for any indebtedness for borrowed money of any kind, whether direct or contingent.",
    "(a) Indebtedness. Incur, create, assume, guarantee, or otherwise become liable for any indebtedness for borrowed money of any kind, whether direct or contingent, other than (i) the Notes and the Bridge Loan, (ii) equipment financing and/or venture debt approved by the Company's Board of Directors in an aggregate principal amount not to exceed $2,000,000 at any time outstanding (the Permitted Senior Indebtedness referenced in Section 5.1), (iii) trade payables and credit card obligations incurred in the ordinary course of business consistent with past practice, (iv) capital leases not exceeding $250,000 in the aggregate at any time outstanding, (v) intercompany indebtedness among the Company and its Subsidiaries, and (vi) other indebtedness of the Company existing as of the Closing Date as disclosed in the schedules to this Agreement.")],
  "[Term Sheet Conforming / Company Protective] The Term Sheet (Section 5.2(a)) permits indebtedness up to $2,000,000 inclusive of the Permitted Senior Indebtedness, with carve-outs for the Bridge Loan, Board-approved equipment financing/venture debt, trade payables and credit cards, and existing indebtedness. The draft's absolute prohibition on any indebtedness is unworkable for an operating company and inconsistent with the Term Sheet. The equipment financing/venture debt carve-out is [Term Sheet Conforming] (Term Sheet Sections 2.5 and 5.2(a)); the trade payable, credit card, capital lease, and intercompany carve-outs are [Company Protective] market-standard carve-outs (Playbook Section 4.1). Without these carve-outs the Company could be in technical default upon receiving a routine net-30 vendor invoice.")

# Section 7.1(b) Liens - fix carve-out (para 135)
C(135,
  [("(b) Liens. Create, incur, assume, or permit to exist any lien, pledge, security interest, mortgage, charge, or encumbrance of any kind on any of its assets or properties, except for liens securing the Secured Obligations under Section 5.2 of this Agreement.",
    "(b) Liens. Create, incur, assume, or permit to exist any lien, pledge, security interest, mortgage, charge, or encumbrance of any kind on any of its assets or properties, other than (i) liens securing the Permitted Senior Indebtedness described in Section 5.1, which liens shall be limited to the specific equipment or assets financed thereby, and (ii) statutory liens for taxes not yet due and payable and other liens arising by operation of law in the ordinary course of business.")],
  "[Term Sheet Conforming] The draft's lien covenant carves out only liens securing the (now-deleted) Secured Obligations, which would leave the Company unable to grant the first-priority lien required by the equipment financing/venture debt permitted under Term Sheet Section 2.5. The carve-out is corrected to permit liens securing the Permitted Senior Indebtedness, limited to the specific assets financed, consistent with the Term Sheet and the Series A IRA (Section 5.1(d)).")

# Section 7.1(g) Asset Dispositions - 'material portion' -> 'all or substantially all' (para 140)
C(140,
  [("(g) Asset Dispositions. Sell, lease, license, transfer, or otherwise dispose of all or any material portion of its assets (including intellectual property), whether in a single transaction or a series of related transactions, outside the ordinary course of business.",
    "(g) Asset Dispositions. Sell, lease, transfer, or otherwise dispose of all or substantially all of its assets, whether in a single transaction or a series of related transactions, outside the ordinary course of business, other than (i) non-exclusive licenses of intellectual property in the ordinary course of business and (ii) exclusive field-of-use licenses of intellectual property approved by the Board of Directors that do not constitute all or substantially all of the Company's assets.")],
  "[Company Protective] Two corrections consistent with the Playbook (Section 5.1) and the Term Sheet (Section 5.3): (1) 'a material portion' is replaced with the standard 'all or substantially all' formulation; and (2) an express carve-out is added for non-exclusive licenses and Board-approved exclusive field-of-use licenses. As a synthetic biology company, Meridian routinely grants field-of-use licenses as part of its business development strategy; without this carve-out, an ordinary licensing transaction could trip the covenant and the Change of Control Event of Default.")

# Section 7.3 Financial Covenants - delete entire section (paras 151-154)
C(151,
  [("Section 7.3 __SQ_MDASH__ Financial Covenants", "Section 7.3 __SQ_MDASH__ [Reserved]")],
  "[Term Sheet Conforming] The Term Sheet (Section 5.1) provides 'Financial Covenants: None.' The entire minimum cash balance covenant is deleted. A $750,000 minimum cash covenant is especially problematic for a company burning ~$420K/month: it would effectively reduce the usable bridge proceeds and could trigger a default precisely when cash is lowest, in the weeks before a Qualified Financing closes (Playbook Section 4.2).")

C(152, [("Minimum Cash Balance. The Company shall maintain, at all times, a minimum of Seven Hundred Fifty Thousand Dollars ($750,000) in unrestricted cash and cash equivalents on deposit in accounts maintained at Pacific Commerce Bank or such other financial institution as may be approved in writing by the Lender in its sole discretion.", "")],
  "[Term Sheet Conforming] Deletion of the minimum cash balance covenant. Term Sheet Section 5.1: 'Financial Covenants: None.'")

C(153, [("In the event that the Company's unrestricted cash balance falls below such minimum, the Company shall have ten (10) Business Days from the date it first becomes aware of such deficiency (or the date on which it should have become aware of such deficiency, in the exercise of reasonable diligence) to cure such deficiency by restoring the unrestricted cash balance to at least the minimum amount required hereunder. If the Company fails to cure within such period, it shall constitute an Event of Default under Section 6.1(i) of this Agreement.", "")],
  "[Term Sheet Conforming] Conforming deletion of the cure mechanic for the minimum cash covenant. Term Sheet Section 5.1: 'Financial Covenants: None.'")

C(154, [("The Company shall deliver to the Lender, within five (5) Business Days of the end of each calendar month, a certificate of the Company's Chief Financial Officer (or, if the Company does not have a Chief Financial Officer, its Chief Executive Officer) in form and substance reasonably satisfactory to the Lender, certifying the Company's unrestricted cash and cash equivalents balance as of the last Business Day of such calendar month and confirming the Company's compliance with the minimum cash balance covenant set forth in this Section 7.3.", "")],
  "[Term Sheet Conforming] Conforming deletion of the monthly compliance certificate tied to the minimum cash covenant. Term Sheet Section 5.1: 'Financial Covenants: None.'")

# ============================================================
# ARTICLE 8 - INFORMATION RIGHTS AND ADDITIONAL RIGHTS
# ============================================================
# Section 8.4 Board Observer Right - delete (paras 163-165)
C(163,
  [("Section 8.4 __SQ_MDASH__ Board Observer Right", "Section 8.4 __SQ_MDASH__ [Reserved]")],
  "[Term Sheet Conforming] The Term Sheet (Section 6.2) provides 'Board Observer Right: None. No board observer rights are granted in connection with the Bridge Loan.' The entire board observer provision is deleted. Cascadia already holds a board seat through Rachel Morin under the Series A IRA (Section 2.1(a)), and the IRA already provides robust board meeting notice and information rights (IRA Section 2.2). An additional observer right is duplicative and inappropriate (Playbook Section 7.1).")

C(164, [("The Lender (or a designee of the Lender identified by written notice to the Company) shall have the right to attend all meetings of the Board of Directors of the Company in a non-voting observer capacity. The Company shall provide the Lender (or its designee) with copies of all notices, agendas, board packages, minutes, written consents in lieu of meetings, and all other materials provided to the members of the Board of Directors, at the same time and in the same manner as such materials are provided to the directors. The Lender's observer may attend all meetings (whether in person, by telephone, or by video conference) and may participate in discussions at Board meetings, but shall have no voting rights and shall not be counted for purposes of determining a quorum.", "")],
  "[Term Sheet Conforming] Deletion of the board observer right. Term Sheet Section 6.2: 'Board Observer Right: None.'")

C(165, [("The Company may exclude the Lender's observer from any portion of a meeting or withhold any specific information or materials that the Board of Directors, by resolution adopted by a majority of the disinterested directors, reasonably determines in good faith involves a conflict of interest between the Company and the Lender or its Affiliates. The Lender's observer shall be bound by the same confidentiality obligations as apply to members of the Board of Directors.", "")],
  "[Term Sheet Conforming] Conforming deletion of the observer confidentiality and exclusion mechanics. Term Sheet Section 6.2: 'Board Observer Right: None.'")

# ============================================================
# ARTICLE 10 - GENERAL PROVISIONS
# ============================================================
# Section 10.7 Entire Agreement - Term Sheet controls (para 221)
C(221,
  [("For the avoidance of doubt, this Agreement supersedes the Term Sheet dated February 10, 2025 between the Parties to the extent of any conflict between the provisions of this Agreement and the provisions of the Term Sheet.",
    "For the avoidance of doubt, in the event of any conflict between this Agreement and the Term Sheet dated February 10, 2025 between the Parties, the terms of the Term Sheet shall control until such conflict is resolved by mutual written agreement of the Parties.")],
  "[Term Sheet Conforming] The Term Sheet (Section 8.2) provides that 'In the event of any conflict between this Term Sheet and the definitive documentation, the terms of this Term Sheet shall control until such conflict is resolved by mutual written agreement of the parties.' The draft reverses this and makes the Agreement supersede the Term Sheet. Corrected to track the Term Sheet.")

# Section 10.8 Expenses - $50,000 -> $25,000 (para 223)
C(223,
  [("not to exceed Fifty Thousand Dollars ($50,000) in the aggregate",
    "not to exceed Twenty-Five Thousand Dollars ($25,000) in the aggregate")],
  "[Term Sheet Conforming] The Term Sheet (Section 8.4) caps the Company's reimbursement of the Lender's legal fees and expenses at $25,000 in the aggregate. The draft's $50,000 cap is a deviation. Corrected to match the Term Sheet.")

# ============================================================
# EXHIBIT A - FORM OF PROMISSORY NOTE
# ============================================================
# Note para 1 - interest (para 273)
C(270,
  [("Interest shall accrue on the outstanding principal amount of this Note at a rate of eight percent (8%) per annum, compounded quarterly on the last Business Day of each calendar quarter, commencing June 30, 2025, in accordance with Section 2.3 of the Agreement. Interest shall be computed on the basis of a 360-day year and the actual number of days elapsed.",
    "Interest shall accrue on the outstanding principal amount of this Note at a rate of six percent (6%) per annum, simple interest, in accordance with Section 2.3 of the Agreement. Interest shall not be compounded. Interest shall be computed on the basis of a 365-day year and the actual number of days elapsed.")],
  "[Term Sheet Conforming] Conforming correction of the Note's interest terms to match the Term Sheet (Section 2.2) and the corrected Section 2.3: 6% simple interest, 365-day year, no compounding.")

# Note para 5 - Security (para 274) - delete
C(274,
  [("5. Security. This Note is secured by the security interest granted by the Maker to the Lenders under Section 5.2 of the Agreement. The Holder is entitled to the benefits of the Security Documents (as defined in the Agreement) with respect to the Collateral described therein.",
    "5. Unsecured. This Note is unsecured. No lien, pledge, or security interest in any assets of the Maker, including any intellectual property, has been or shall be granted in connection with this Note.")],
  "[Term Sheet Conforming] Conforming correction of the Note to reflect that the Bridge Loan is unsecured (Term Sheet Section 2.6: 'Security Interest: None').")

# ============================================================
# EXHIBIT B - FORM OF WARRANT
# ============================================================
# Warrant title (para 290)
C(290,
  [("up to ____________ shares of the Company's Common Stock, par value $0.0001 per share (the \"Warrant Shares\")",
    "up to ____________ shares of the Company's Series A Preferred Stock, par value $0.0001 per share (the \"Warrant Shares\")")],
  "[Term Sheet Conforming] Conforming correction of the Warrant to provide for shares of Series A Preferred Stock, consistent with the Term Sheet (Section 4, Warrant Terms) and the corrected Section 4.1.")

# ============================================================
# NEW PROVISIONS TO INSERT
# ============================================================
# Prepayment right - insert after Section 2.4 (para 70, end of 2.4)
INSERT_AFTER = []
def I(after_idx, text, comment, style_from=None):
    INSERT_AFTER.append((after_idx, text, comment, style_from))

I(70,
  "Section 2.5 \u2014 Prepayment. The Company may prepay the outstanding principal and accrued and unpaid interest under the Notes, in whole or in part, without premium or penalty, upon not less than fifteen (15) days' prior written notice to the Lender(s). Any partial prepayment shall be applied first to accrued and unpaid interest and then to outstanding principal.",
  "[Term Sheet Conforming] The Term Sheet (Section 2.4) grants the Company the right to prepay the Bridge Loan, in whole or in part, without premium or penalty, upon not less than 15 days' prior written notice. The draft omits any prepayment provision entirely. Inserted to track the Term Sheet. Prepayment flexibility is important so the Company can retire the bridge debt if it secures favorable financing or an unexpected inflow of capital, rather than being locked into conversion (Playbook Section 2.4).",
  style_from=69)

# MFN clause - insert after Section 3.5 (para 92, end of 3.5)
I(92,
  "Section 3.6 \u2014 Most Favored Nation. If, prior to the conversion or repayment in full of the Notes, the Company issues any convertible promissory notes, simple agreements for future equity (SAFEs), or other convertible securities (collectively, \"Subsequent Convertible Securities\") to any third party on terms that are, taken as a whole, more favorable to the holders thereof than the terms of the Notes (including, without limitation, a lower valuation cap, a greater conversion discount, a higher interest rate, or additional rights or protections not provided to the Lender(s) hereunder), then the terms of the Notes shall automatically be amended to incorporate such more favorable terms, effective as of the date of issuance of such Subsequent Convertible Securities. The Company shall provide the Lender(s) with prompt written notice (and in any event within ten (10) Business Days) of any such issuance, together with copies of the relevant documentation evidencing the terms thereof. This Section 3.6 shall not apply to (a) equity securities issued under the Company's Board-approved equity incentive plan, (b) shares issued upon conversion of the Notes or other convertible securities outstanding as of the Closing Date, or (c) equity securities issued in a Qualified Financing.",
  "[Term Sheet Conforming] The Term Sheet (Section 3.5) includes a Most Favored Nation provision, which the draft omits entirely. Inserted to track the Term Sheet, using the model language in Playbook Section 6.2 and including the standard exclusions for equity incentive plan issuances, conversion of existing securities, and Qualified Financing securities. The MFN is important to the Company because it ensures parity of treatment among bridge noteholders and prevents disparate treatment if a later tranche is issued on better terms.",
  style_from=92)

# ============================================================
# COMMENTS (anchored to text in the redlined document)
# ============================================================
# We anchor comments to distinctive text that will exist in the final doc.
COMMENTS = []
def CM(anchor, text):
    COMMENTS.append({"anchor_text": anchor, "author": "Marcus Chen (Fernwood & Hale LLP)", "comment": text})

# Comments are generated from CHANGES + INSERT_AFTER automatically below.

# Renumber "Use of Proceeds" from 2.5 to 2.6 to accommodate the inserted
# Prepayment section (Section 2.5).
C(71,
  [("Section 2.5 __SQ_MDASH__ Use of Proceeds", "Section 2.6 __SQ_MDASH__ Use of Proceeds")],
  "[Term Sheet Conforming] Conforming renumbering. The Prepayment section inserted above (tracking Term Sheet Section 2.4) is designated Section 2.5; the existing Use of Proceeds section is renumbered to Section 2.6 accordingly.")
