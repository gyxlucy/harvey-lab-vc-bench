# Content for the issues memorandum, structured as a list of blocks.
# Block types: h1, h2, h3, p, bullet, num, table, sig, pagebreak, center

MEMO = [
    ("center_bold", "PRIVILEGED AND CONFIDENTIAL — ATTORNEY WORK PRODUCT"),
    ("center_bold", "ATTORNEY-CLIENT COMMUNICATION"),
    ("h1", "MEMORANDUM"),

    ("table", [
        ["TO:", "Dr. Anita Sharma, Chief Executive Officer, NovaCrest Therapeutics, Inc."],
        ["FROM:", "Birchwood & Hale LLP"],
        ["DATE:", "March 3, 2025"],
        ["RE:", "Proposed Secondary Sale by Dr. Marcus Yuen to QuantaBridge Partners, LLC — "
                "Issues, Defects, and Recommended Actions"],
    ]),

    ("h2", "I. Executive Summary"),

    ("p", "This memorandum analyzes the proposed secondary sale (the \u201cProposed Transfer\u201d) by Dr. Marcus Yuen, "
          "a former officer, director, and \u201cKey Holder\u201d of NovaCrest Therapeutics, Inc. (the \u201cCompany\u201d), of "
          "850,000 shares of Common Stock to QuantaBridge Partners, LLC (\u201cQuantaBridge\u201d) at $4.75 per share, for an "
          "aggregate purchase price of $4,037,500, with a proposed closing date of March 28, 2025. The Proposed Transfer is "
          "governed by the Amended and Restated Right of First Refusal and Co-Sale Agreement dated August 22, 2023 (the "
          "\u201cROFR/Co-Sale Agreement\u201d)."),

    ("p", "The transaction is not yet clear to close. We have identified a series of documentary inconsistencies, a "
          "substantive legal question raised by a non-consenting Investor, and a timing defect that, if not addressed, "
          "would cause the March 28 closing to occur while an Investor\u2019s co-sale right remains exercisable. The most "
          "significant issues are:"),

    ("bullet", "The Transfer Notice is facially deficient under Section 2.1 because it was not accompanied by a copy of the "
               "Stock Purchase Agreement (the \u201cSPA\u201d), which Section 2.1 requires the Key Holder to provide. Until cured, "
               "the Transfer Notice may not be deemed delivered, and the exercise periods may not have validly commenced."),
    ("bullet", "Heliograph Biosciences Ventures, LLC (\u201cHeliograph\u201d), a Major Investor holding 2,300,000 Registrable "
               "Securities, has refused to waive its rights and has asserted that the Requisite Majority cannot extinguish its "
               "individual co-sale right under Section 3.2. We conclude Heliograph\u2019s position is well founded as to the "
               "co-sale right, and that the co-sale right cannot be waived over its objection."),
    ("bullet", "The proposed March 28 closing date falls within the co-sale exercise window, which does not expire until "
               "approximately April 10, 2025. Closing before that date would breach Section 3 and render the transfer void "
               "under Section 7.2."),
    ("bullet", "The Board minutes of February 20, 2025 contain material factual errors (including an incorrect price of $4.50 "
               "per share in the background section, an incorrect RSPA date, and an incorrect statement that all of Dr. Yuen\u2019s "
               "shares are fully vested). These errors should be corrected by a ratifying resolution before the waiver letter is issued."),
    ("bullet", "The Ridgeline consent is drafted as an unlimited, continuing waiver of all of Ridgeline\u2019s Section 2 and "
               "Section 3 rights with respect to any transfer by Dr. Yuen, which exceeds the scope permitted by Section 6.8(c) "
               "and should be narrowed to the Proposed Transfer."),

    ("p", "We recommend that the Company (i) obtain a corrected Transfer Notice and a copy of the SPA; (ii) correct the Board "
          "record; (iii) issue a waiver letter that is expressly limited to the Company\u2019s right of first refusal and that "
          "does not purport to waive Heliograph\u2019s rights; and (iv) advise the parties that the closing cannot occur until "
          "the co-sale period has expired unexercised or Heliograph has waived in writing."),

    ("h2", "II. Background and Governing Documents"),

    ("p", "The following documents were reviewed in connection with this analysis:"),
    ("bullet", "Amended and Restated Right of First Refusal and Co-Sale Agreement, dated August 22, 2023 (the \u201cROFR/Co-Sale Agreement\u201d)."),
    ("bullet", "Amended and Restated Certificate of Incorporation of the Company, filed August 22, 2023 (the \u201cCharter\u201d)."),
    ("bullet", "Restricted Stock Purchase Agreement, dated March 14, 2019, between the Company and Dr. Yuen (the \u201cRSPA\u201d)."),
    ("bullet", "Separation Agreement and Release, dated January 15, 2025, between the Company and Dr. Yuen (the \u201cSeparation Agreement\u201d)."),
    ("bullet", "Transfer Notice from Dr. Yuen to the Company, dated February 10, 2025 (the \u201cTransfer Notice\u201d)."),
    ("bullet", "Minutes of the Board of Directors meeting held February 20, 2025 (the \u201cBoard Minutes\u201d)."),
    ("bullet", "Written Consent of Ridgeline Ventures Fund II, L.P., dated February 25, 2025 (the \u201cRidgeline Consent\u201d)."),
    ("bullet", "Written Consent of Apex Summit Capital Partners, L.P., dated February 27, 2025 (the \u201cApex Consent\u201d)."),
    ("bullet", "Stock Purchase Agreement, dated March 28, 2025, between Dr. Yuen and QuantaBridge (the \u201cSPA\u201d)."),
    ("bullet", "Email from David Okoro (Heliograph) to Katherine Ng, dated March 1, 2025 (the \u201cHeliograph Email\u201d)."),

    ("p", "Under the ROFR/Co-Sale Agreement, Dr. Yuen is a \u201cKey Holder\u201d (Schedule B) and his shares of Common Stock "
          "constitute \u201cTransfer Stock\u201d (Section 1.20). A transfer of Transfer Stock by a Key Holder is a \u201cKey Holder "
          "Transfer\u201d (Section 1.9) and triggers the Company\u2019s right of first refusal (Section 2.2(a)), the Major "
          "Investors\u2019 secondary right of first refusal (Section 2.3), and the Investors\u2019 co-sale rights (Section 3). "
          "The Charter does not independently create any transfer restriction; Article VII of the Charter is notice-only and "
          "expressly defers to the contractual agreements (Charter Section 7.1)."),

    ("h2", "III. Issues Identified"),

    ("h3", "A. The Transfer Notice Is Facially Deficient Under Section 2.1 (Failure to Deliver the SPA)."),

    ("p", "Section 2.1 requires that the Key Holder \u201cshall also provide a copy of any written offer, letter of intent, term "
          "sheet, or other agreement or instrument relating to the proposed Key Holder Transfer.\u201d The Transfer Notice states "
          "only that the SPA \u201cis in substantially final form, and a complete copy is available to the Company upon request.\u201d "
          "That is not delivery. Section 2.1 further provides that if a Transfer Notice \u201cis not complete or does not contain "
          "all of the information required by this Section 2.1, the Company shall promptly notify the Key Holder of such "
          "deficiency, and the Transfer Notice shall not be deemed to have been delivered until all required information has "
          "been provided.\u201d"),

    ("p", "Consequence: the 15-business-day Company Exercise Period may not have validly commenced on February 10, 2025. If the "
          "Company wishes to preserve the argument that the period has run, it should either (i) treat the notice as deficient "
          "and demand the SPA, restarting the clock, or (ii) waive the deficiency expressly and in writing. We recommend the "
          "former, because the deficiency also affects the validity of the downstream Investor and co-sale periods. Note that "
          "the SPA is dated March 28, 2025 — the same date as the proposed closing — which is itself inconsistent with the "
          "Transfer Notice\u2019s representation that the agreement was in substantially final form as of February 10."),

    ("h3", "B. The Requisite Majority Cannot Extinguish Heliograph\u2019s Individual Co-Sale Right."),

    ("p", "This is the central legal question raised in the Heliograph Email, and it is dispositive of whether the transaction "
          "can close on the current record. Heliograph holds 1,800,000 shares of Series Seed Preferred Stock and 500,000 shares "
          "of Common Stock, for a total of 2,300,000 Registrable Securities. It is a \u201cMajor Investor\u201d under Section 1.10 "
          "(it holds more than 500,000 shares of Preferred Stock) and therefore holds both a secondary right of first refusal "
          "under Section 2.3 and a co-sale right under Section 3."),

    ("p", "Section 6.8(a) permits amendment or waiver only with the written consent of (i) the Company, (ii) the Requisite "
          "Majority, and (iii) with respect to any provision that affects the rights of a Key Holder, the affected Key Holder. "
          "Section 6.8(b) then provides the critical limitation: \u201cno amendment or waiver shall increase the obligations of any "
          "individual Investor or Key Holder or reduce the rights of any individual Investor under Sections 2 or 3 without the "
          "prior written consent of such affected Investor or Key Holder.\u201d"),

    ("p", "The co-sale right under Section 3 is an individual Investor protection. Section 3.1 confers the right on \u201ceach "
          "Investor\u201d (expressly including non-Major Investors). Section 3.2(b) computes each Investor\u2019s pro rata share by "
          "reference to that Investor\u2019s own holdings, and provides that unexercised allocations are \u201cnot redistributable to "
          "other Investors.\u201d Section 3.6 gives each Investor a personal remedy — the right to compel the Key Holder to purchase "
          "the shares the Investor would have been entitled to sell. These features confirm that the co-sale right is held "
          "individually and is not subject to majority control."),

    ("p", "Accordingly, while the Requisite Majority may waive its own rights, and may waive rights that are exercisable "
          "collectively, it cannot waive Heliograph\u2019s individual co-sale right under Section 3.2 without Heliograph\u2019s prior "
          "written consent. Section 6.8(b) says so directly. Heliograph\u2019s reading of Section 6.8 is correct on this point."),

    ("p", "We note one factual correction to the Heliograph Email. Heliograph states that Ridgeline and Apex together hold "
          "\u201capproximately 75.35% of the total 14,200,000 Registrable Securities.\u201d The correct total of Registrable Securities "
          "held by all Investors is 13,000,000 (Ridgeline 4,500,000 + Apex 6,200,000 + Heliograph 2,300,000). Ridgeline and Apex "
          "together hold 10,700,000, or approximately 82.31%. The Requisite Majority threshold (60%, or 7,800,000) is satisfied "
          "either way, so the error does not change the outcome of the analysis, but the Company should use the correct figures "
          "in any response."),

    ("h3", "C. The Proposed March 28 Closing Date Falls Within the Co-Sale Exercise Window."),

    ("p", "The exercise periods run sequentially, and the Transfer Notice misstates them. Under Section 2.2(a), the Company has "
          "15 business days from receipt of a compliant Transfer Notice. Under Section 2.2(b), if the Company does not purchase "
          "all Offered Shares, it must deliver a Company Notice to each Major Investor within 3 business days after the Company "
          "Exercise Period expires. Under Section 2.3(a), each Major Investor then has 15 business days after delivery of the "
          "Company Notice. Under Section 3.2(a), the co-sale exercise period is 10 business days after the expiration of the "
          "Investor Exercise Period."),

    ("p", "The Transfer Notice measures the Investor period from the expiration of the Company Exercise Period (giving March 24, "
          "2025), rather than from delivery of the Company Notice as Section 2.2(b) and Section 2.3(a) require. Assuming receipt "
          "on February 10, 2025 and a Company Notice delivered by March 6, 2025, the periods run as follows:"),

    ("table", [
        ["Period", "Governing Provision", "Expiration"],
        ["Company Exercise Period (15 business days)", "Section 2.2(a)", "March 3, 2025"],
        ["Company Notice to Major Investors (3 business days)", "Section 2.2(b)", "March 6, 2025"],
        ["Investor Exercise Period (15 business days)", "Section 2.3(a)", "March 27, 2025"],
        ["Co-Sale Exercise Period (10 business days)", "Section 3.2(a)", "April 10, 2025"],
    ]),

    ("p", "The proposed March 28, 2025 closing date falls inside the co-sale exercise window. If the Company registers the "
          "transfer before the co-sale period expires, the transfer would contravene Section 3 and would be void under Section "
          "7.2, and the Company would be obligated under Section 4.2 to refuse registration. Heliograph has expressly requested "
          "that the Company not close or process the transfer before the co-sale period expires. The Company should honor that "
          "request. The SPA itself acknowledges this risk at Section 6.4(c) and conditions closing on all co-sale rights having "
          "been waived or expired."),

    ("h3", "D. The Board Minutes Contain Material Factual Errors and Should Be Corrected."),

    ("p", "The Board Minutes of February 20, 2025 contain several errors that should be corrected by a ratifying resolution "
          "before the waiver letter is issued, because the waiver letter will recite the Board\u2019s authorization:"),
    ("bullet", "Price. The background section states that the proposed price is \u201c$4.50 per share, for an aggregate purchase "
               "price of $3,825,000.\u201d The Transfer Notice, the SPA, and the resolutions in the same minutes all state $4.75 per "
               "share and $4,037,500. The background section is wrong and is internally inconsistent with the resolutions."),
    ("bullet", "RSPA date. The minutes refer to Dr. Yuen\u2019s \u201cRestricted Stock Purchase Agreement dated March 12, 2021.\u201d The "
               "RSPA is dated March 14, 2019, as confirmed by the RSPA, the Separation Agreement, the Transfer Notice, and the SPA."),
    ("bullet", "Vesting status. The minutes state that all 2,400,000 shares held by Dr. Yuen \u201chave been released from the "
               "Company\u2019s repurchase option.\u201d The Separation Agreement (Sections 3.2 and 3.4) states that only 1,950,000 shares "
               "are vested and that 450,000 shares remain unvested and subject to the Company\u2019s ongoing repurchase option. The "
               "minutes overstate the vested position by 450,000 shares."),
    ("bullet", "Phantom agreement. The minutes reference a \u201cConsulting Transition Agreement dated January 15, 2025.\u201d No such "
               "agreement appears in the transaction record; the Separation Agreement (Section 8.2) provides for transition "
               "assistance but does not create a separate consulting agreement. This reference should be corrected or the "
               "agreement produced."),

    ("p", "These are not merely clerical. The price error and the vesting error go to the accuracy of the record on which the "
          "Board acted, and the vesting error is material because unvested shares remain subject to the Company\u2019s repurchase "
          "option and to the RSPA transfer restrictions. We recommend that the Board adopt a short ratifying resolution "
          "correcting the record and confirming that the waiver applies to the Proposed Transfer at $4.75 per share."),

    ("h3", "E. The Ridgeline Consent Is Overbroad and Should Be Narrowed."),

    ("p", "The Ridgeline Consent waives \u201call rights under Section 2 and Section 3 of the ROFR Agreement with respect to the "
          "transfer of shares of Common Stock by Dr. Marcus Yuen.\u201d That is not limited to the Proposed Transfer. It purports to "
          "be a continuing waiver of Ridgeline\u2019s rights with respect to any future transfer by Dr. Yuen, which is inconsistent "
          "with Section 6.8(c) (\u201cany waiver \u2026 shall apply solely to the specific instance and for the specific purpose for "
          "which it was given and shall not constitute a continuing waiver\u201d). The Apex Consent is correctly drafted: it is "
          "limited \u201csolely\u201d to the Proposed Transfer and expressly lapses if the terms change or the closing does not occur "
          "by March 28, 2025. We recommend that Ridgeline execute a conformed, narrowed consent, or that the Company confirm in "
          "the waiver letter that it is treating the Ridgeline Consent as limited to the Proposed Transfer."),

    ("h3", "F. QuantaBridge Must Execute a Joinder as a Condition to the Transfer."),

    ("p", "Section 2.4(b) provides that, as a condition to a permitted transfer following non-exercise of the rights of first "
          "refusal, \u201cthe Proposed Transferee agrees in writing to be bound by the terms of this Agreement to the extent "
          "applicable.\u201d This is mandatory, not optional. The SPA treats the joinder as merely permissive — Section 3.4(d) says "
          "the Buyer \u201cmay be required\u201d to execute a joinder, and Section 5.2(b)(iii) makes it conditional (\u201cif required by "
          "the Company\u201d). The Company should require QuantaBridge to execute the Exhibit A joinder as a Key Holder (or such "
          "other form as the Company and the Requisite Majority reasonably approve) as an express condition to registering the "
          "transfer. The waiver letter should condition the waiver on receipt of the executed joinder."),

    ("h3", "G. Additional Observations and Inconsistencies."),

    ("bullet", "Notice addresses. Dr. Yuen\u2019s email address is given as m.yuen@protonmail.com in the Transfer Notice, "
               "myuen@novacresttx.com on the ROFR/Co-Sale Agreement signature page, and myuen@novacrestfounders.com in the SPA. "
               "The Company should confirm the correct notice address under Section 6.3 before relying on any notice."),
    ("bullet", "Non-competition representation. Section 6(c) of the Transfer Notice states that the Separation Agreement\u2019s "
               "non-competition covenant \u201cdoes not restrict the sale or transfer of equity securities.\u201d That is a legal "
               "conclusion, not a fact. The covenant (Separation Agreement Section 5.1) restricts Dr. Yuen from being \u201cconnected "
               "in any manner with\u201d a competing business. A sale to a passive family office is unlikely to implicate it, but the "
               "Company should not rely on Dr. Yuen\u2019s characterization."),
    ("bullet", "Section 83(b) election. The Transfer Notice states the election was filed April 10, 2019, \u201cwithin 30 days of the "
               "date of the RSPA.\u201d The RSPA is dated March 14, 2019, so the 30-day deadline was April 13, 2019. The filing was "
               "timely. No issue, but the Company should retain a copy of the election for its records."),
    ("bullet", "Transfer Notice timing. Section 2.1 requires delivery not less than 45 days before closing. February 10 to "
               "March 28 is 46 days, so the notice is timely on its face — but only if the notice is deemed delivered on "
               "February 10, which Issue A calls into question."),
    ("bullet", "Outside date. Section 2.4(a) requires the transfer to be consummated within 90 days of the Transfer Notice "
               "(i.e., by May 11, 2025). The SPA\u2019s Outside Date of April 30, 2025 is within that window, so no extension of the "
               "Section 2.4 deadline is required if the parties close by April 30."),
    ("bullet", "Competitor status. The Transfer Notice represents that QuantaBridge is not a competitor and is not affiliated "
               "with a competitor. Section 7.3 prohibits transfers to direct competitors. The Company should confirm this "
               "representation through its own diligence, as the Board\u2019s determination under Section 7.3 is final and binding."),
    ("bullet", "Securities law compliance. Section 7.4 permits the Company to require an opinion of counsel that the transfer "
               "is exempt from registration. The SPA relies on Section 4(a)(1) of the Securities Act and represents that Dr. Yuen "
               "has not been an affiliate within the preceding 90 days. The Company may wish to request a Rule 144 or Section "
               "4(a)(1) opinion as a condition to registering the transfer."),

    ("h2", "IV. Recommendations"),

    ("num", "Do not close on March 28, 2025. The co-sale exercise period does not expire until approximately April 10, 2025. "
            "Closing before then would breach Section 3 and render the transfer void under Section 7.2."),
    ("num", "Demand a corrected Transfer Notice and a copy of the SPA. Treat the February 10 notice as deficient under Section "
            "2.1 and require delivery of the SPA and any other instruments relating to the Proposed Transfer."),
    ("num", "Correct the Board record. Adopt a ratifying resolution correcting the price, the RSPA date, the vesting status, "
            "and the reference to the Consulting Transition Agreement."),
    ("num", "Issue a narrowly scoped waiver letter. The letter should waive only the Company\u2019s right of first refusal under "
            "Section 2.2(a) with respect to the Proposed Transfer, should not purport to waive any Investor\u2019s rights, and "
            "should expressly preserve Heliograph\u2019s rights pending its election."),
    ("num", "Obtain a conformed Ridgeline consent. Narrow the Ridgeline Consent to the Proposed Transfer, consistent with "
            "Section 6.8(c)."),
    ("num", "Require a QuantaBridge joinder. Condition the waiver and the registration of the transfer on QuantaBridge\u2019s "
            "execution of a joinder to the ROFR/Co-Sale Agreement under Section 2.4(b)."),
    ("num", "Respond to Heliograph in writing. Confirm that the Company will not close or process the transfer before the "
            "co-sale period expires, and provide the Section 6.8 analysis set out in Part III.B above."),

    ("h2", "V. Conclusion"),

    ("p", "The Proposed Transfer can be completed, but not on the current timeline and not on the current record. The Company "
          "should decline to close before the co-sale period expires, cure the Transfer Notice deficiency, correct the Board "
          "record, and issue a waiver letter that is limited to the Company\u2019s own right of first refusal. The Company cannot "
          "waive Heliograph\u2019s individual co-sale right over Heliograph\u2019s objection, and it should not attempt to do so."),

    ("p", "This memorandum is based on the documents listed in Part II and on the facts as presented. It is privileged and "
          "confidential and is prepared for the internal use of the Company and its counsel. We are available to discuss."),
]
