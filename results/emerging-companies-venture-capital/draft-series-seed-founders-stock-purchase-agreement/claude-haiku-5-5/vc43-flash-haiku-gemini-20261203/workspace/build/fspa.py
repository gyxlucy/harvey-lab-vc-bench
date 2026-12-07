import sys, datetime
sys.path.insert(0, "/tmp/build")
from lib import *

d = new_doc("LH Draft – Privileged & Confidential – Subject to Open Items in Issues Memo – Not for Execution")

# ---------- COVER ----------
center(d, "**DRAFT — FOR PARTNER REVIEW**", size=9)
title(d, "FOUNDERS STOCK PURCHASE AGREEMENT", size=16, space_after=2)
center(d, "by and between", size=11)
center(d, "**GREENFIELD ROBOTICS, INC.**", size=12)
center(d, "and", size=11)
center(d, "**NAVEEN R. CHAKRABARTI**", size=12)
center(d, "Dated as of March 1, 2025", size=11, italic=True)
d.add_paragraph()
table(d, [
    ["Item", "Terms"],
    ["Company", "Greenfield Robotics, Inc., a Delaware corporation, 4712 Prairie Wind Drive, Suite 200, Ames, Iowa 50010 (EIN 93-4821057)"],
    ["Founder", "Naveen R. Chakrabarti, Chief Executive Officer and Co-Founder, 1188 Hayward Lane, Ames, Iowa 50014"],
    ["Shares purchased", "4,000,000 shares of Common Stock, par value $0.0001 per share"],
    ["Purchase price", "$0.0001 per share; aggregate Purchase Price $400.00"],
    ["Vesting Commencement Date", "March 1, 2025"],
    ["Cliff Date / Full Vesting Date", "March 1, 2026 (1,000,000 shares) / March 1, 2029"],
    ["Section 83(b) filing deadline", "March 31, 2025 (30 days after the Closing Date)"],
], widths=[2.0, 4.5])
boxed_note(d, [
    "**DRAFTING NOTES — DELETE THIS BOX AND ALL BRACKETED NOTES BEFORE EXECUTION.** Bracketed text marks open items. Each is cross-referenced to the companion Issues Memo (“Memo”):",
    "• **[Memo 1]** Authorized Common Stock is insufficient for the Shares plus the 1,500,000-share Plan reserve (10,000,000 authorized vs. 11,500,000 needed). Authorized Share Condition, §2.5(f), and §3.4 assume a pre-Closing charter amendment.",
    "• **[Memo 2]** Purchase price corrected from the term sheet and Board Consent figure of “$0.40” to $400.00 (4,000,000 × $0.0001). The Board Consent must be corrected to match.",
    "• **[Memo 3]** Deshpande Cerulean release is a Company closing condition (§2.5(g)) and drives the IP provisions in §11.",
    "• **[Memo 4]** Marsh $75,000 contribution is not addressed in this Agreement except by disclosure and no-claim provisions (§4.8). It must be resolved in a separate instrument.",
    "• **[Memo 5]** Repurchase Period is 90 days (partner recommendation) rather than the 180 days in the term sheet and Board Consent §4. Bracketed 180-day alternative retained. Board re-approval needed.",
    "• **[Memo 6]** Non-compete is 12 months and territory-limited (partner recommendation) rather than 24 months nationwide. Bracketed alternatives retained. Board re-approval needed.",
    "• **[Memo 4, 9, 15]** Confirm Founder’s pre-incorporation advances (§4.8; Schedule 4), accredited status (§4.2), and the indemnity/cap in §11.4 (Founder acceptance).",
    "• Company signatory for this Agreement should be an officer other than the Founder (see signature page).",
], fill="FFF2CC", size=8.5)
page_break(d)

# ---------- TABLE OF CONTENTS (static) ----------
title(d, "TABLE OF CONTENTS", size=11)
toc = ["1. Definitions", "2. Purchase and Sale; Closing", "3. Representations and Warranties of the Company",
       "4. Representations and Warranties of the Founder", "5. Vesting", "6. Company Repurchase Right",
       "7. Change of Control; No Acceleration", "8. Transfer Restrictions; Lock-Up; Market Standoff",
       "9. Restrictive Covenants", "10. Section 83(b) Election", "11. Intellectual Property Matters",
       "12. Spousal Consent", "13. Tax Matters; Qualified Small Business Stock", "14. Governing Law; Dispute Resolution",
       "15. Miscellaneous", "Signature Page",
       "Exhibit A — Vesting Schedule", "Exhibit B — Form of Section 83(b) Election",
       "Exhibit C — Spousal Consent", "Exhibit D — Stock Assignment Separate from Certificate and Escrow Instructions",
       "Schedule 4 — Founder Disclosure Schedule"]
for t_ in toc:
    para(d, t_, indent=0.3, justify=False, space_after=1)
page_break(d)

# ---------- PREAMBLE ----------
title(d, "FOUNDERS STOCK PURCHASE AGREEMENT", size=12)
para(d, "This Founders Stock Purchase Agreement (this “**Agreement**”) is entered into as of March 1, 2025 (the “**Effective Date**”) by and between **Greenfield Robotics, Inc.**, a Delaware corporation (the “**Company**”), and **Naveen R. Chakrabarti**, an individual resident of the State of Iowa (the “**Founder**”).")
heading(d, "RECITALS")
para(d, "A.  The Company was incorporated in the State of Delaware on January 8, 2025, and its Amended and Restated Certificate of Incorporation was filed with the Secretary of State of the State of Delaware on [February 3, 2025] (as amended, the “**Certificate of Incorporation**”).")
para(d, "B.  The Board of Directors of the Company (the “**Board**”), by written consent adopted as of [February 28, 2025] (the “**Board Consent**”), authorized the issuance of 4,000,000 shares of Common Stock to the Founder on the terms of this Agreement.")
para(d, "C.  The Founder is a co-founder of the Company, serves as its Chief Executive Officer and as a director, and has executed a Proprietary Information and Inventions Assignment Agreement with the Company dated January 15, 2025.")
para(d, "D.  The Company wishes to sell to the Founder, and the Founder wishes to purchase from the Company, the Shares on the terms and subject to the vesting, repurchase, transfer, and other conditions set forth in this Agreement.")
para(d, "NOW, THEREFORE, in consideration of the mutual covenants herein and other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the parties agree as follows:")

# ---------- 1. DEFINITIONS ----------
heading(d, "1. DEFINITIONS")
para(d, "Capitalized terms used in this Agreement have the meanings set forth below or in the Section in which they are first defined.")
defs = [
 ("Business", "the research, development, manufacture, and commercialization of autonomous robotic systems, and related navigation, path-planning, multi-agent coordination, and control software, for use in agricultural environments, including unstructured agricultural field environments."),
 ("Cerulean", "Cerulean Automation Systems, and its Affiliates and successors."),
 ("Change of Control", "(a) any merger, consolidation, or reorganization of the Company in which the stockholders of the Company immediately before such transaction own less than fifty percent (50%) of the voting power of the surviving entity immediately after such transaction; (b) the sale, transfer, or other disposition of all or substantially all of the assets of the Company; or (c) the sale or transfer by the stockholders of the Company of more than fifty percent (50%) of the then-outstanding voting stock of the Company."),
 ("Closing” and “Closing Date", "the consummation of the purchase and sale of the Shares under Section 2. The Closing shall occur on March 1, 2025, or on such other date as the Company and the Founder may agree in writing (the date on which the Closing occurs, the “**Closing Date**”)."),
 ("Common Stock", "the Common Stock, par value $0.0001 per share, of the Company."),
 ("Company Patents", "U.S. Patent No. 11,234,567, “Decentralized Multi-Agent Coordination Protocol for Autonomous Navigation in Unstructured Agricultural Environments” (sole inventor: the Founder), and U.S. Patent No. 11,345,678, “Adaptive Swarm Path-Planning System for Multi-Agent Robotic Platforms Operating in Unstructured Field Environments” (co-inventors: the Founder and Priya S. Deshpande), together with all related applications, continuations, divisionals, reissues, foreign counterparts, and technology, to the extent owned by or assigned to the Company."),
 ("Continuous Service", "the Founder’s continuous service as an employee, officer, director, consultant, or advisor to the Company or any of its subsidiaries (“**Service**”). Service is not interrupted by a transfer of the Founder’s Service among the Company and its subsidiaries, or by an approved leave of absence in accordance with Section 5.4."),
 ("Deshpande Cerulean Release", "a written release, in form and substance reasonably satisfactory to the Company, executed by Cerulean in favor of the Company and Priya S. Deshpande, confirming that Cerulean claims no right, title, or interest in the Company Patents or in any invention, technology, or know-how embodied therein, including any contribution of Priya S. Deshpande to U.S. Patent No. 11,345,678, and that such matters are not within the scope of any invention assignment or confidentiality agreement between Cerulean and Priya S. Deshpande."),
 ("Other Founders", "Priya S. Deshpande and Eliot J. Marsh, each of whom is purchasing shares of Common Stock from the Company under a separate Founders Stock Purchase Agreement."),
 ("Permitted Transferee", "as defined in Section 8.4."),
 ("Plan", "the Greenfield Robotics, Inc. 2025 Equity Incentive Plan, as amended from time to time."),
 ("PIIA", "the Proprietary Information and Inventions Assignment Agreement between the Founder and the Company dated January 15, 2025."),
 ("Patent Assignment", "the Patent Assignment Agreement dated January 20, 2025 between the Founder and the Company, relating to the Company Patents (together with any confirmatory assignment delivered under Section 11.2)."),
 ("Purchase Price", "$400.00, being $0.0001 per share multiplied by 4,000,000 Shares."),
 ("Repurchase Price", "$0.0001 per Unvested Share, being the original purchase price per share."),
 ("Repurchase Right", "the Company’s right to repurchase Unvested Shares under Section 6."),
 ("Shares", "the 4,000,000 shares of Common Stock purchased by the Founder under this Agreement, together with any securities issued in respect thereof by stock split, stock dividend, recapitalization, merger, or similar event."),
 ("Spouse", "Dr. Anisha Chakrabarti."),
 ("Transfer", "any direct or indirect sale, assignment, gift, pledge, hypothecation, encumbrance, or other disposition, whether voluntary, involuntary, or by operation of law, and any agreement to do any of the foregoing."),
 ("Unvested Shares / Vested Shares", "as of any date, the Shares that have not vested and the Shares that have vested, respectively, in accordance with Section 5."),
 ("Vesting Commencement Date", "March 1, 2025."),
]
for k, v in defs:
    para(d, f"“**{k}**” means {v}" if not k.startswith("Closing") else f"“**{k}**” means {v}", indent=0.3)

# ---------- 2. PURCHASE AND SALE ----------
heading(d, "2. PURCHASE AND SALE; CLOSING")
para(d, "**2.1  Purchase and Sale.** Subject to the terms and conditions of this Agreement, at the Closing the Company shall issue and sell to the Founder, and the Founder shall purchase from the Company, the Shares for the Purchase Price of $400.00 (being $0.0001 per share). [**Memo 2:** the term sheet and Board Consent state an aggregate price of “$0.40”; that figure is arithmetically incorrect at $0.0001 per share and is below par value. The Board Consent must be corrected to match this Section.]")
para(d, "**2.2  Fair Market Value; Par Value.** The Founder acknowledges that the Board has determined, in good faith, that the fair market value of the Common Stock as of [February 28, 2025] is $0.0001 per share. The Purchase Price per share is not less than the par value of the Common Stock, as required by Section 153 of the Delaware General Corporation Law (the “**DGCL**”).")
para(d, "**2.3  Payment.** At the Closing, the Founder shall pay the Purchase Price by check payable to the Company, by wire transfer of immediately available funds to an account designated by the Company, or by such other method as the Company accepts in writing.")
para(d, "**2.4  Closing.** The Closing shall take place remotely by exchange of documents and signatures, or at the Company’s principal office in Ames, Iowa, on the Closing Date.")
para(d, "**2.5  Conditions to the Company’s Obligations.** The obligation of the Company to issue and sell the Shares is subject to the satisfaction (or written waiver by the Company, acting through the Board or an officer other than the Founder) of the following conditions:")
for t_ in [
 "(a)  the Founder’s execution and delivery of this Agreement, Exhibit B, Exhibit C, and Exhibit D;",
 "(b)  the Founder’s payment of the Purchase Price;",
 "(c)  the PIIA remaining in full force and effect and not having been repudiated or challenged by the Founder;",
 "(d)  delivery of the Spousal Consent in the form of Exhibit C, duly executed by the Spouse;",
 "(e)  the Board Consent (as corrected in accordance with Section 2.1) remaining in full force and effect;",
 "(f)  **[Memo 1]** the filing with, and acceptance by, the Secretary of State of the State of Delaware of a certificate of amendment to the Certificate of Incorporation increasing the authorized shares of Common Stock to not less than [●] shares, so that the Shares, the other Founders’ shares, and the 1,500,000 shares reserved under the Plan may be issued without exceeding the authorized Common Stock (the “**Authorized Share Condition**”). the Company shall deliver to the Founder a file-stamped copy of such certificate of amendment;",
 "(g)  **[Memo 3]** receipt by the Company of the Deshpande Cerulean Release. The Company may waive this condition in writing, acting through the Board or an officer other than the Founder [, and any such waiver shall be conditioned on the Founder’s delivery of the side letter contemplated by Section 11.4]; and",
 "(h)  the representations and warranties of the Founder in Section 4 being true and correct in all material respects as of the Closing Date.",
]:
    para(d, t_, indent=0.3)
para(d, "**2.6  Conditions to the Founder’s Obligations.** The obligation of the Founder to purchase the Shares is subject to the satisfaction (or written waiver by the Founder) of the following conditions: (a) the Company’s execution and delivery of this Agreement; (b) the satisfaction of the conditions in Sections 2.5(e) and 2.5(f); and (c) the representations and warranties of the Company in Section 3 being true and correct in all material respects as of the Closing Date.")
para(d, "**2.7  Company Deliverables.** At the Closing, the Company shall deliver to the Founder (a) a stock certificate, or a written notice of issuance in accordance with Section 151(f) of the DGCL if the Shares are uncertificated, evidencing the Shares and bearing or accompanied by the legends set forth in Section 8.7; and (b) a copy of the Board Consent and the Authorized Share Condition evidence described in Section 2.5(f). The Company shall hold any stock certificate and the Exhibit D stock assignment in escrow in accordance with Section 6.5.")
para(d, "**2.8  Founder Deliverables.** At the Closing, the Founder shall deliver (a) this Agreement, Exhibit B, Exhibit C, and Exhibit D, each duly executed; (b) the Purchase Price; (c) a completed IRS Form W-9; and (d) such other documents as the Company reasonably requests to consummate the transactions contemplated hereby.")

# ---------- 3. COMPANY REPS ----------
heading(d, "3. REPRESENTATIONS AND WARRANTIES OF THE COMPANY")
para(d, "The Company represents and warrants to the Founder, as of the Effective Date and as of the Closing Date, as follows:")
for t_ in [
 "**3.1  Organization and Good Standing.** The Company is a corporation duly incorporated, validly existing, and in good standing under the laws of the State of Delaware, with full corporate power to own its assets and to conduct its business as presently conducted.",
 "**3.2  Authorization.** The Company has all requisite corporate power and authority to execute, deliver, and perform this Agreement. The execution, delivery, and performance of this Agreement and the issuance of the Shares have been duly authorized by all necessary corporate action, including the Board Consent (as corrected in accordance with Section 2.1). This Agreement constitutes the valid and binding obligation of the Company, enforceable in accordance with its terms, subject to applicable bankruptcy, insolvency, and similar laws affecting creditors’ rights generally and to general principles of equity.",
 "**3.3  Valid Issuance.** When issued and paid for in accordance with this Agreement, the Shares will be duly authorized, validly issued, fully paid, and non-assessable, free of liens created by the Company, and subject only to the Repurchase Right, the transfer restrictions in Section 8, and the restrictions on transfer under applicable securities laws.",
 "**3.4  Capitalization.** As of the Effective Date, and immediately prior to the Closing (after giving effect to the Authorized Share Condition): (a) the authorized capital stock of the Company consists of 10,000,000 shares of Common Stock and 5,000,000 shares of Preferred Stock, each par value $0.0001 per share [**Memo 1:** to be increased as provided in Section 2.5(f)]; (b) no shares of capital stock of the Company are issued and outstanding; (c) 1,500,000 shares of Common Stock are reserved for issuance under the Plan, and no options, warrants, or other rights to acquire capital stock of the Company are outstanding; and (d) at the Closing, the Company will issue an aggregate of 10,000,000 shares of Common Stock to the Founder and the Other Founders under their respective Founders Stock Purchase Agreements, and no other shares of capital stock will be issued at the Closing.",
 "**3.5  Securities Law Exemption.** Assuming the accuracy of the representations and warranties of the Founder in Section 4, the offer, issuance, and sale of the Shares are exempt from registration under the Securities Act of 1933, as amended (the “**Securities Act**”), pursuant to Section 4(a)(2) thereof and exempt from registration or qualification under applicable state securities laws. [**Memo 9:** confirm exemption analysis and any notice filing requirements with securities counsel.]",
 "**3.6  No Conflicts.** The execution, delivery, and performance by the Company of this Agreement do not and will not (a) violate the Certificate of Incorporation or the Bylaws of the Company, or (b) violate any law, order, or judgment applicable to the Company, in each case in any manner that would materially impair the Company’s ability to perform this Agreement.",
 "**3.7  Consents.** No consent, approval, or authorization of, or filing with, any governmental authority or other person is required for the Company’s execution, delivery, and performance of this Agreement, other than the Authorized Share Condition, the Board Consent, and any filings required under applicable securities laws.",
 "**3.8  Company Patents.** Except as set forth on Schedule 4, to the Company’s knowledge, the Company has not received written notice of any claim by any third party, including Cerulean, to any right, title, or interest in the Company Patents. The Company acknowledges that the Deshpande Cerulean Release has not been obtained as of the Effective Date.",
]:
    para(d, t_, indent=0.0)

# ---------- 4. FOUNDER REPS ----------
heading(d, "4. REPRESENTATIONS AND WARRANTIES OF THE FOUNDER")
para(d, "The Founder represents and warrants to the Company, as of the Effective Date and as of the Closing Date, as follows:")
for t_ in [
 "**4.1  Investment Intent.** The Founder is acquiring the Shares for the Founder’s own account for investment and not with a view to, or for resale in connection with, any distribution thereof in violation of the Securities Act.",
 "**4.2  Accredited Status or Sophistication.** [The Founder is an “accredited investor” as defined in Rule 501(a) of Regulation D under the Securities Act.] [**Memo 9:** confirm; if the Founder is not an accredited investor, retain the following in place of the bracketed sentence:] The Founder, either alone or together with the Founder’s advisors, has such knowledge and experience in financial and business matters that the Founder is capable of evaluating the merits and risks of an investment in the Shares, and is able to bear the economic risk of the investment, including a complete loss of the investment.",
 "**4.3  Access to Information.** The Founder has had access to all information regarding the Company that the Founder has requested, including the Certificate of Incorporation, the Board Consent, and the Company’s records relating to its formation, its intellectual property, and its capitalization, and has had the opportunity to ask questions of, and receive answers from, the Company’s officers and directors. The Founder’s status as an officer and director of the Company does not limit the foregoing.",
 "**4.4  Restricted Securities.** The Founder understands that (a) the Shares have not been registered under the Securities Act or any state securities law and are “restricted securities” within the meaning of Rule 144 under the Securities Act; (b) the Shares may not be Transferred unless they are registered or an exemption from registration is available and the Company has received any opinion of counsel it reasonably requires; and (c) the certificates or book-entry notations evidencing the Shares will bear the legends in Section 8.7.",
 "**4.5  Residence.** The Founder resides in the State of Iowa at the address set forth in Section 15.1.",
 "**4.6  Prior Employment; Cerulean.** The Founder was employed by Cerulean as a Senior Robotics Engineer from 2018 through 2024. Schedule 4 accurately describes (a) each invention assignment, confidentiality, non-solicitation, non-competition, or similar agreement between the Founder and Cerulean that remains in effect or under which any obligation survives; and (b) the written release from Cerulean dated December 15, 2024[, a true copy of which the Founder has delivered to the Company]. The Founder (i) has not used or disclosed any confidential information or trade secret of Cerulean or any other former employer in connection with the Business or the Company Patents, (ii) is not, to the Founder’s knowledge, in breach of any agreement with any former employer, and (iii) is not subject to any agreement that would prohibit or materially restrict the Founder’s Service to the Company.",
 "**4.7  Intellectual Property.** (a) The Founder has duly executed and delivered the PIIA and the Patent Assignment, each of which is in full force and effect and each of which is valid and enforceable against the Founder. (b) To the Founder’s knowledge, neither Cerulean nor any other person has asserted, in writing or to the Founder’s knowledge orally, any claim of ownership of, or any right, title, or interest in, the Company Patents or any invention or technology claimed therein, other than as disclosed on Schedule 4. (c) The Founder has not granted, and is not aware of any person having been granted, any license, lien, or other encumbrance on the Company Patents that has not been disclosed in writing to the Company. (d) The Founder has disclosed to the Company, on Schedule 4, all inventions, works of authorship, and technology conceived by the Founder before the Effective Date that relate to the Business and that the Founder claims are not assigned to the Company under the PIIA or the Patent Assignment. (e) The Founder is not aware of any fact that would reasonably be expected to render any Company Patent invalid or unenforceable, other than as disclosed on Schedule 4.",
 "**4.8  Pre-Incorporation Matters.** (a) [The Founder did not advance or pay any funds for pre-incorporation expenses of the Company, other than as set forth on Schedule 4.] [**Memo 4:** confirm. Mr. Marsh has stated that certain of his pre-incorporation payments were transferred to the Founder, who handled certain disbursements for the Company’s prototype and contractor work. Any Founder advance, and any amount the Founder received or disbursed on Mr. Marsh’s behalf, must be scheduled.] (b) The Founder acknowledges that Eliot J. Marsh has made a $75,000 pre-incorporation cash contribution to the Company’s development activities, and that the treatment of that contribution is being addressed under a separate written instrument between the Company and Mr. Marsh. The Founder has no right, title, or interest in, and makes no claim to, any equity, reimbursement, or other consideration in respect of that contribution, other than as set forth on Schedule 4. (c) The Founder has no agreement or understanding with the Company, any Other Founder, or any other person regarding the allocation of equity in the Company, other than as set forth in this Agreement and the PIIA.",
 "**4.9  Advice of Counsel.** The Founder acknowledges that Larchmont Hayes LLP represents the Company only and does not represent the Founder individually. The Founder has been advised to consult, and has had the opportunity to consult, independent legal and tax advisors of the Founder’s choosing before executing this Agreement.",
 "**4.10  Marital Status.** The Founder is married to the Spouse. The Founder has no other spouse, and no divorce or separation proceeding is pending.",
 "**4.11  No Brokers.** The Founder has not engaged any broker, finder, or agent who is entitled to any fee in connection with the transactions contemplated hereby for which the Company would be liable.",
]:
    para(d, t_)

# ---------- 5. VESTING ----------
heading(d, "5. VESTING")
para(d, "**5.1  Vesting Schedule.** Subject to the Founder’s Continuous Service through each applicable date and to the other terms of this Agreement, the Shares shall vest as follows (and as further set forth in Exhibit A):")
for t_ in [
 "(a)  **Cliff.** 1,000,000 Shares (25% of the Shares) shall vest on March 1, 2026 (the “**Cliff Date**”).",
 "(b)  **Monthly Vesting.** The remaining 3,000,000 Shares shall vest in thirty-six (36) substantially equal monthly installments on the first day of each calendar month beginning April 1, 2026, and ending on March 1, 2029, with each installment being 83,333 Shares, except that the thirty-sixth (36th) installment, on March 1, 2029, shall be 83,345 Shares, so that all 4,000,000 Shares are vested on March 1, 2029 (the “**Full Vesting Date**”).",
]:
    para(d, t_, indent=0.3)
para(d, "**5.2  Rounding.** Each monthly installment is rounded down to the nearest whole Share, and any fractional Share remainder accumulated over the monthly installments (12 Shares in total) vests on the final installment date as provided in Section 5.1(b). Exhibit A sets forth the cumulative vested Shares on each vesting date.")
para(d, "**5.3  Cessation of Vesting.** Vesting of the Shares shall cease upon the termination of the Founder’s Continuous Service for any reason, whether voluntary or involuntary, with or without Cause, and whether by reason of death or disability. No Shares shall vest after the date of termination of Continuous Service, and there is no acceleration of vesting under Section 7.1.")
para(d, "**5.4  Leave of Absence.** A bona fide leave of absence approved in writing by the Board shall not be treated as a termination of Continuous Service, provided that vesting shall be suspended during any portion of an approved leave in excess of ninety (90) days, and such suspended vesting shall resume on the Founder’s return to active Service. [Note: this provision is not addressed in the term sheet; confirm with the Company.]")
para(d, "**5.5  Share Records.** The Company shall maintain records of the number of Vested Shares and Unvested Shares and shall provide the Founder, upon written request, with a statement of such numbers.")

# ---------- 6. REPURCHASE ----------
heading(d, "6. COMPANY REPURCHASE RIGHT")
para(d, "**6.1  Grant.** Upon the termination of the Founder’s Continuous Service for any reason, whether voluntary or involuntary, with or without Cause, and whether by reason of death or disability, the Company shall have the right, but not the obligation, to repurchase all or any portion of the Unvested Shares held by the Founder (or the Founder’s transferee) at the Repurchase Price.")
para(d, "**6.2  Exercise Period.** The Company may exercise the Repurchase Right by delivering written notice to the Founder (or the Founder’s legal representative) within [ninety (90)] days following the date of termination of Continuous Service (the “**Repurchase Period**”). [**Memo 5:** the term sheet (Section 6) and Section 4 of the Board Consent specify [one hundred eighty (180)] days, and the Founders have asked for 180 days. Partner recommendation is 90 days. If 180 days is adopted, no Board action is needed; if 90 days is adopted, the Board must amend the Board Consent.]")
para(d, "**6.3  Closing of Repurchase.** The closing of any repurchase under this Section 6 shall occur within thirty (30) days after the Company delivers its exercise notice (or such longer period as is necessary to obtain any required consent under applicable law). At the closing, the Founder (or the Founder’s transferee) shall deliver the stock certificate(s) or book-entry notations for the repurchased Shares, together with the Exhibit D stock assignment duly executed, and the Company shall pay the Repurchase Price.")
para(d, "**6.4  Payment; Lapse.** The Repurchase Price shall be paid, at the Company’s election, in cash or by cancellation of indebtedness owed by the Founder to the Company in an equal amount. The Repurchase Right shall lapse as to each Share on the date such Share becomes a Vested Share in accordance with Section 5. Any Unvested Share not repurchased by the Company within the Repurchase Period shall, upon the expiration of the Repurchase Period, [cease to be subject to the Repurchase Right and shall be deemed a Vested Share] [remain subject to Section 8 but not to Section 6]. [**Memo 5:** the term sheet is silent on the treatment of unvested shares not repurchased within the Repurchase Period. Company counsel to confirm the preferred alternative.]")
para(d, "**6.5  Escrow.** The stock certificate(s) evidencing the Shares, if any, together with an Exhibit D stock assignment executed by the Founder in blank, shall be held in escrow by [the Company’s Secretary] [●] (the “**Escrow Agent**”) until the Shares have vested or been repurchased in accordance with this Agreement. Upon vesting, the Escrow Agent shall deliver to the Founder a certificate for the Vested Shares, or such other evidence as the Company may provide. For uncertificated Shares, the Company shall maintain a book-entry notation to the same effect.")
para(d, "**6.6  Voting and Dividends.** Unless and until repurchased, the Founder shall have all rights of a holder of Common Stock with respect to the Shares, including voting and dividend rights, whether or not vested.")
para(d, "**6.7  Specific Performance.** The Founder agrees that the Company shall be entitled to specific performance of the Founder’s obligations under this Section 6, and that the Company may cause the Founder’s Unvested Shares to be transferred to the Company by any means provided in this Agreement, including by the Exhibit D power of attorney.")

# ---------- 7. CoC ----------
heading(d, "7. CHANGE OF CONTROL; NO ACCELERATION")
para(d, "**7.1  No Acceleration.** The Founder is not entitled to any acceleration of vesting upon a Change of Control or upon any other event. The Shares shall continue to vest in accordance with Section 5, and the Repurchase Right shall continue to apply, in each case as provided in this Agreement, unless otherwise approved by the Board. [**Memo 11:** consistent with the term sheet and the partner recommendation. Only the Marsh FSPA addresses acceleration.]")
para(d, "**7.2  Successor.** In the event of a Change of Control, the Company shall require the successor entity (or its parent) to assume or continue this Agreement, including the Repurchase Right with respect to the Unvested Shares, or to substitute equivalent rights in respect of the Unvested Shares, in each case to the extent permitted by applicable law and the terms of the Change of Control transaction.")

# ---------- 8. TRANSFER ----------
heading(d, "8. TRANSFER RESTRICTIONS; LOCK-UP; MARKET STANDOFF")
para(d, "**8.1  General Restriction.** The Founder shall not Transfer any Shares except in compliance with this Section 8 and applicable securities laws. Any purported Transfer in violation of this Section 8 shall be null and void and shall not be recorded on the books of the Company.")
para(d, "**8.2  Right of First Refusal.** Before any proposed Transfer of Shares, the Founder shall deliver to the Company written notice of the proposed Transfer, including the identity of the proposed transferee, the number of Shares, the price, and all other material terms (the “**Transfer Notice**”). The Company (or its assignee) shall have thirty (30) days after receipt of a complete Transfer Notice (the “**ROFR Period**”) to elect to purchase all or any portion of the offered Shares on the same terms and conditions. If the Company does not elect to purchase all of the offered Shares within the ROFR Period, the Founder may, [within sixty (60) days after the expiration of the ROFR Period,] Transfer the remaining offered Shares to the proposed transferee on terms and conditions no more favorable to the transferee than those stated in the Transfer Notice, subject to Sections 8.3, 8.4, and 8.7.")
para(d, "**8.3  Co-Sale Right.** If the Founder proposes to Transfer Shares and the Company does not exercise its right under Section 8.2 with respect to all such Shares, each Other Founder who is then a party to a Founders Stock Purchase Agreement containing a substantially similar provision (each, a “**Co-Sale Holder**”) shall have the right, exercisable by written notice delivered to the Founder within fifteen (15) days after receipt of the Transfer Notice, to participate in such sale on a pro rata basis (based on the number of Shares held by the Co-Sale Holder relative to the Founder and the Co-Sale Holders), on the same terms and conditions as the Founder. The Founder shall not complete the Transfer unless the proposed transferee agrees to purchase the Co-Sale Holders’ shares on the same terms or the Co-Sale Holders waive their rights in writing.")
para(d, "**8.4  Permitted Transfers.** [Notwithstanding Sections 8.2 and 8.3, the Founder may Transfer Shares, without consideration, (a) to a trust for the bona fide estate-planning benefit of the Founder or the Founder’s Spouse or lineal descendants, of which the Founder is trustee, or (b) upon the Founder’s death, to the Founder’s estate, heirs, or devisees (each, a “**Permitted Transferee**”), provided that (i) the Permitted Transferee executes a joinder to this Agreement in form acceptable to the Company, (ii) the Shares remain subject to the Repurchase Right and this Section 8, and (iii) the Founder notifies the Company in writing before the Transfer.] [**Note:** Permitted Transfers are not in the term sheet; included as a customary provision, subject to Company approval.]")
para(d, "**8.5  Lock-Up Agreement.** The Founder agrees not to Transfer, sell, or otherwise dispose of any Shares (including by hedging or derivative transactions) for a period of one hundred eighty (180) days following the effective date of a registration statement of the Company filed under the Securities Act relating to the Company’s initial public offering of Common Stock (the “**IPO Lock-Up**”), or such shorter period as the managing underwriter may agree.")
para(d, "**8.6  Market Standoff.** In connection with any underwritten public offering of the Company’s securities, the Founder agrees, upon the request of the Company or the managing underwriter, not to Transfer any Shares for such period as the Company or the managing underwriter may require, not to exceed one hundred eighty (180) days following the effective date of the applicable registration statement, and the Founder shall execute such agreements as the managing underwriter reasonably requires to give effect to this Section 8.6. The Company may impose stop-transfer instructions to enforce this Section 8.6.")
para(d, "**8.7  Legends; Notice under DGCL Section 202.** Each certificate or book-entry notation evidencing the Shares shall bear a legend substantially as follows, and the Company shall give written notice to the Founder of such restrictions in accordance with DGCL Section 202 with respect to any uncertificated Shares:")
para(d, "*“THE SHARES REPRESENTED HEREBY HAVE NOT BEEN REGISTERED UNDER THE SECURITIES ACT OF 1933 OR ANY STATE SECURITIES LAW, AND MAY NOT BE SOLD, TRANSFERRED, OR OTHERWISE DISPOSED OF EXCEPT PURSUANT TO AN EFFECTIVE REGISTRATION STATEMENT OR AN AVAILABLE EXEMPTION. THE SHARES ARE SUBJECT TO A COMPANY REPURCHASE RIGHT, A RIGHT OF FIRST REFUSAL, A CO-SALE RIGHT, AN IPO LOCK-UP, A MARKET STANDOFF, AND OTHER RESTRICTIONS SET FORTH IN A FOUNDERS STOCK PURCHASE AGREEMENT DATED AS OF MARCH 1, 2025, A COPY OF WHICH MAY BE OBTAINED FROM THE SECRETARY OF THE COMPANY WITHOUT CHARGE.”*", indent=0.3)
para(d, "**8.8  Termination.** Sections 8.2 and 8.3 shall terminate upon the closing of the Company’s first firm-commitment underwritten public offering of Common Stock under the Securities Act. Sections 8.5 and 8.6 shall survive any such termination. [**Note:** not in term sheet; customary. Confirm.]")
para(d, "**8.9  Spousal Acknowledgment.** The Founder shall cause the Spouse to deliver the Spousal Consent in accordance with Section 12, and the Founder acknowledges that the restrictions in this Section 8 apply to any interest of the Spouse in the Shares.")

# ---------- 9. RESTRICTIVE COVENANTS ----------
heading(d, "9. RESTRICTIVE COVENANTS")
para(d, "**9.1  Non-Competition.** During the Founder’s Continuous Service and for a period of [twelve (12)] months following the termination of Continuous Service for any reason (the “**Restricted Period**”), the Founder shall not, directly or indirectly, within the Territory, engage in, own, manage, operate, control, be employed by, provide services to, or participate in the ownership, management, operation, or control of any business that engages in the Business (a “**Competing Business**”). [**Memo 6:** the term sheet provides 24 months and a nationwide territory. The partner recommendation is 12 months and a territory limited to the States in which the Company actively operates. Alternative for Board approval: [twenty-four (24)] months.]")
para(d, "“**Territory**” means [each State of the United States in which the Company, at the date of termination of Continuous Service or within the twelve (12) months preceding that date, (a) had operations, facilities, or employees, (b) had customers or sales or (c) actively pursued business development, as identified on Schedule 9.1] [the United States of America]. [**Memo 6:** Company to complete Schedule 9.1 from current operations.]")
para(d, "*Exception.* Ownership, solely as a passive investment, of less than two percent (2%) of the outstanding securities of any publicly traded company shall not, by itself, violate Section 9.1.")
para(d, "**9.2  Non-Solicitation of Employees.** During the Founder’s Continuous Service and for a period of twenty-four (24) months following the termination of Continuous Service for any reason, the Founder shall not, directly or indirectly, solicit, recruit, or hire any person who is then an employee of the Company, or who was an employee of the Company during the six (6) months preceding such solicitation, recruitment, or hiring. [The Founder shall not be in breach of this Section 9.2 by reason of any general advertisement not targeted at Company employees.]")
para(d, "**9.3  Non-Solicitation of Customers.** During the Founder’s Continuous Service and for a period of twenty-four (24) months following the termination of Continuous Service for any reason, the Founder shall not, directly or indirectly, solicit or divert, or attempt to solicit or divert, any customer or prospective customer of the Company with whom the Founder had material contact, or about whom the Founder received Confidential Information (as defined in the PIIA), in the twelve (12) months preceding the termination of Continuous Service, for the purpose of providing products or services competitive with the Business.")
para(d, "**9.4  Acknowledgments.** The Founder acknowledges that (a) the Founder’s Service and the Founder’s purchase of the Shares are given in exchange for, and in consideration of, the Founder’s access to the Company’s trade secrets and Confidential Information, the goodwill of the Business, and the Company’s agreement to issue the Shares; (b) the covenants in this Section 9 are reasonable in duration, geographic scope, and scope of activity; (c) the covenants are necessary to protect the Company’s legitimate business interests; and (d) the Founder will be able to earn a livelihood without violating these covenants.")
para(d, "**9.5  Reformation.** If a court of competent jurisdiction determines that any covenant in this Section 9 is unenforceable because of its duration, territory, or scope, the parties intend that the court modify such covenant to the minimum extent necessary to render it enforceable, and enforce it as so modified, and that the remaining covenants be enforced as written.")
para(d, "**9.6  Equitable Relief.** The Founder acknowledges that a breach of this Section 9 would cause the Company irreparable harm for which monetary damages would be inadequate. The Company shall be entitled to seek injunctive relief, without the necessity of posting a bond to the extent permitted by law, in addition to any other remedies.")
para(d, "**9.7  Relationship to PIIA.** The covenants in this Section 9 are in addition to, and do not limit, the Founder’s confidentiality, non-use, and invention assignment obligations under the PIIA.")
para(d, "**9.8  Governing Law.** The enforceability of this Section 9 is governed by the law of the State of Iowa, as provided in Section 14.1.")

# ---------- 10. 83(b) ----------
heading(d, "10. SECTION 83(b) ELECTION")
para(d, "**10.1  Filing Covenant.** The Founder shall file with the Internal Revenue Service a timely election under Section 83(b) of the Internal Revenue Code of 1986, as amended (the “**Code**”), with respect to the Shares, substantially in the form attached as Exhibit B, within thirty (30) days after the Closing Date. Based on a Closing Date of March 1, 2025, the filing deadline is **March 31, 2025**. The Founder shall send the election by certified mail, return receipt requested, or by such other method as provides evidence of timely delivery.")
para(d, "**10.2  Copy to Company.** The Founder shall deliver to the Company a copy of the executed election, together with evidence of mailing, within five (5) business days after filing and in any event before the filing deadline in Section 10.1 has passed.")
para(d, "**10.3  No Tax Advice; Founder Responsibility.** The Founder acknowledges that (a) the Founder has been advised to consult the Founder’s own tax advisors regarding the Section 83(b) election and the tax consequences of this Agreement; (b) neither the Company nor Larchmont Hayes LLP has made any representation regarding such consequences; (c) the Company and its counsel shall have no responsibility for the Founder’s failure to make a timely election; and (d) absent a timely election, the Founder may recognize ordinary income at each vesting date equal to the excess of the fair market value of the vested Shares over the amount paid for them.")
para(d, "**10.4  Adjustment of Deadline.** If the Closing Date is other than March 1, 2025, the deadline in Section 10.1 shall be the thirtieth (30th) day after the actual Closing Date.")

# ---------- 11. IP ----------
heading(d, "11. INTELLECTUAL PROPERTY MATTERS")
para(d, "**11.1  PIIA and Patent Assignment.** The PIIA and the Patent Assignment remain in full force and effect. In the event of any conflict between this Agreement and the PIIA or the Patent Assignment regarding the assignment or ownership of inventions or intellectual property, the PIIA or the Patent Assignment (as applicable) shall control, and in all other respects this Agreement shall control.")
para(d, "**11.2  Confirmatory Assignment; Recordation.** The Founder shall, at the Company’s request and without further consideration, execute and deliver such confirmatory assignments and other instruments as the Company reasonably requires to vest in the Company all right, title, and interest in the Company Patents and in the Founder’s interest in any invention claimed therein. The Founder shall cooperate with the Company in recording the Patent Assignment with the United States Patent and Trademark Office, and the Company shall record the Patent Assignment as promptly as practicable. [**Memo 3, 10:** the USPTO recordations are shown as pending in the IP summary.]")
para(d, "**11.3  Deshpande Cerulean Release.** The Founder acknowledges that (a) Priya S. Deshpande is a co-inventor of U.S. Patent No. 11,345,678; (b) the Founder’s December 15, 2024 release from Cerulean does not address Ms. Deshpande’s inventive contribution; and (c) the Company has conditioned the Closing on delivery of the Deshpande Cerulean Release under Section 2.5(g). The Founder shall, at the Company’s request, use commercially reasonable efforts to assist Ms. Deshpande in obtaining the Deshpande Cerulean Release, including by providing information regarding the Company Patents that Cerulean reasonably requests, and shall not take any action that would prejudice the Company’s ownership of the Company Patents.")
para(d, "**11.4  [Limited Indemnity.** [Founder accepts / rejects] the following: The Founder shall indemnify and hold harmless the Company from and against any loss, damage, liability, cost, or expense (including reasonable attorneys’ fees) arising from any breach of the representations in Sections 4.6 and 4.7 of this Agreement, including any claim by Cerulean to any right, title, or interest in the Company Patents attributable to the Founder’s contribution to the Company Patents. The Founder’s aggregate liability under this Section 11.4 shall not exceed [the Purchase Price] [$●], except in the case of fraud. This Section 11.4 shall survive the Closing until [the later of three (3) years after the Closing Date or sixty (60) days following the final resolution of any such claim].] [**Memo 15:** new term; not in term sheet. The partner memo contemplates a side letter or indemnity if the Deshpande release is waived. Founder acceptance is open.]")
para(d, "**11.5  No Other Representations.** Except as expressly set forth in this Agreement, the PIIA, and the Patent Assignment, neither party makes any representation regarding the validity, scope, or enforceability of the Company Patents.")

# ---------- 12. SPOUSAL ----------
heading(d, "12. SPOUSAL CONSENT")
para(d, "The Founder shall deliver, at the Closing, a Spousal Consent in the form of Exhibit C, duly executed by the Spouse. The Founder acknowledges that the Company has conditioned the Closing on delivery of the Spousal Consent, and that the Spousal Consent is intended to ensure that any community or marital interest that the Spouse may have in the Shares is subject to this Agreement. Iowa is not a community property State, but the Spousal Consent is required by Section 12 of the term sheet and is expected by institutional investors.")

# ---------- 13. TAX ----------
heading(d, "13. TAX MATTERS; QUALIFIED SMALL BUSINESS STOCK")
para(d, "**13.1  Company Covenants.** The Company shall (a) maintain its status as a domestic C corporation for U.S. federal income tax purposes and shall not make any election to be treated as a partnership or S corporation; (b) use commercially reasonable efforts to maintain the eligibility of the Shares as “qualified small business stock” under Section 1202 of the Code, including by conducting the Business in a manner that satisfies the active business requirement and by maintaining the gross-asset limitation; and (c) provide to the Founder, upon reasonable request, such information regarding the Company’s compliance as the Founder reasonably requires to determine the Founder’s eligibility for any exclusion under Section 1202 of the Code. [**Memo 13:** confirm with Reedpoint Accountancy LLP.]")
para(d, "**13.2  No Representation.** The Company makes no representation or warranty that the Shares will qualify as qualified small business stock or that any exclusion under Section 1202 of the Code will be available. The Founder acknowledges that the qualification of the Shares depends on factors outside the Company’s control, and that the Founder is responsible for the Founder’s own tax reporting.")

# ---------- 14. GOVERNING LAW ----------
heading(d, "14. GOVERNING LAW; DISPUTE RESOLUTION")
para(d, "**14.1  Governing Law.** This Agreement, and all claims arising out of or relating to it, shall be governed by the laws of the State of Delaware, without regard to conflict-of-laws principles that would require the application of the laws of another jurisdiction; provided that (a) Section 9 (Restrictive Covenants) and Section 9.8 shall be governed by the laws of the State of Iowa, consistent with the term sheet; and (b) matters relating to the internal affairs of the Company, including the authorization and issuance of the Shares, shall be governed by the DGCL. [**Memo 6:** Delaware courts have recently declined to blue-pencil overbroad restrictive covenants. Iowa law has been reflected in Section 9 at the term sheet’s direction; confirm choice-of-law treatment with Iowa counsel.]")
para(d, "**14.2  Forum.** Subject to Section 14.3, the Court of Chancery of the State of Delaware (or, if it lacks jurisdiction, the federal or state courts located in the State of Delaware) shall have exclusive jurisdiction over any action arising out of or relating to this Agreement, consistent with Section 10.2 of the Certificate of Incorporation. The Founder consents to the personal jurisdiction of such courts.")
para(d, "**14.3  Equitable Relief in Iowa.** Notwithstanding Section 14.2, the Company may seek temporary, preliminary, or permanent injunctive relief to enforce Section 9 or Section 6 in any court of competent jurisdiction located in the State of Iowa, and the Founder consents to the jurisdiction of such courts for that purpose.")
para(d, "**14.4  Waiver of Jury Trial.** EACH PARTY IRREVOCABLY WAIVES, TO THE FULLEST EXTENT PERMITTED BY LAW, ANY RIGHT TO A TRIAL BY JURY IN ANY ACTION ARISING OUT OF OR RELATING TO THIS AGREEMENT.")

# ---------- 15. MISC ----------
heading(d, "15. MISCELLANEOUS")
for t_ in [
 "**15.1  Notices.** All notices shall be in writing and delivered personally, by nationally recognized overnight courier, or by email with confirmation of transmission, to: (a) if to the Company: Greenfield Robotics, Inc., 4712 Prairie Wind Drive, Suite 200, Ames, Iowa 50010, Attention: [Secretary], with a copy (which shall not constitute notice) to Larchmont Hayes LLP, 200 Financial Plaza, 44th Floor, Chicago, Illinois 60601, Attention: Margaret Alderton; and (b) if to the Founder: 1188 Hayward Lane, Ames, Iowa 50014, email: [●]. Either party may change its address by notice given in accordance with this Section.",
 "**15.2  Entire Agreement.** This Agreement (including its Exhibits and Schedule), the PIIA, and the Patent Assignment constitute the entire agreement of the parties with respect to the subject matter hereof and supersede the Founders Stock Purchase Term Sheet dated February 15, 2025, and all prior and contemporaneous understandings, whether written or oral, relating to the subject matter hereof. [**Memo 4:** this clause would extinguish any oral understanding regarding the Marsh contribution as it relates to the Founder; see Section 4.8.]",
 "**15.3  Amendment; Waiver.** This Agreement may be amended or waived only by a written instrument signed by the Company (acting pursuant to authorization of the Board or an officer other than the Founder) and the Founder. No failure or delay in exercising any right operates as a waiver of that right.",
 "**15.4  Assignment.** The Founder may not assign this Agreement or any rights under it. The Company may assign its rights under this Agreement, including the Repurchase Right and the right of first refusal, to any successor to all or substantially all of its business or assets, or to any Affiliate, and the Company may designate one or more persons to exercise its rights under Section 6 or Section 8.",
 "**15.5  Severability.** If any provision of this Agreement is held invalid or unenforceable, the remaining provisions shall continue in full force and effect, and such provision shall be enforced to the maximum extent permitted by law.",
 "**15.6  Counterparts; Electronic Signatures.** This Agreement may be executed in counterparts, each of which is an original and all of which constitute one instrument. Signatures delivered by PDF or by a recognized electronic signature platform are effective as originals.",
 "**15.7  Expenses.** Each party shall bear its own costs and expenses incurred in connection with this Agreement, including legal fees; provided that the Company shall bear any filing fees for the Authorized Share Condition.",
 "**15.8  Further Assurances.** Each party shall execute and deliver such further instruments and take such further actions as may reasonably be required to carry out this Agreement.",
 "**15.9  Survival.** Sections 4, 6, 8, 9, 10, 11, 12, 14, and 15 shall survive the Closing in accordance with their terms.",
 "**15.10  Termination Before Closing.** If the Closing has not occurred on or before [April 15, 2025], either party may terminate this Agreement by written notice to the other party, without liability, unless the failure to close is attributable to the terminating party’s breach.",
 "**15.11  Construction.** Headings are for convenience only. The word “including” means “including without limitation.” This Agreement shall be construed as if drafted jointly by the parties, and no presumption shall apply against either party.",
 "**15.12  Stockholder Agreements.** If the Company enters into any voting, stockholders’, or investors’ rights agreement in connection with a future financing, the Founder agrees to become a party to such agreement if requested by the Board as a condition of the financing, on the same terms as other founders.",
]:
    para(d, t_)
center(d, "[Signature Page Follows]", italic=True)
page_break(d)

# ---------- SIGNATURE ----------
title(d, "SIGNATURE PAGE TO FOUNDERS STOCK PURCHASE AGREEMENT", size=11)
para(d, "IN WITNESS WHEREOF, the parties have executed this Founders Stock Purchase Agreement as of the Effective Date.")
para(d, "**COMPANY:**", space_after=2)
para(d, "**GREENFIELD ROBOTICS, INC.**", space_after=10)
para(d, "By: ______________________________", space_after=2)
para(d, "Name: [Priya S. Deshpande]  [**Note:** signatory should be an officer other than the Founder, as the Founder is the counterparty.]", space_after=2)
para(d, "Title: [Chief Technology Officer]", space_after=2)
para(d, "Date: __________________", space_after=18)
para(d, "**FOUNDER:**", space_after=10)
para(d, "____________________________________", space_after=2)
para(d, "Naveen R. Chakrabarti, individually", space_after=2)
para(d, "Date: __________________", space_after=18)
page_break(d)

# ---------- EXHIBIT A ----------
title(d, "EXHIBIT A — VESTING SCHEDULE", size=11)
para(d, "Shares: 4,000,000 shares of Common Stock. Vesting Commencement Date: March 1, 2025. Cliff: 1,000,000 Shares on March 1, 2026. Monthly installments: 35 installments of 83,333 Shares (April 1, 2026 through February 1, 2029) and one installment of 83,345 Shares (March 1, 2029). Totals: 1,000,000 + (35 × 83,333) + 83,345 = 4,000,000.", size=9.5)
rows = [["No.", "Vesting Date", "Shares Vesting on Date", "Cumulative Vested Shares", "Cumulative Vested %"]]
cum = 0
cum += 1000000
rows.append(["Cliff", "March 1, 2026", "1,000,000", f"{cum:,}", f"{cum/4000000*100:.2f}%"])
import calendar
y, m = 2026, 4
for n in range(1, 37):
    amt = 83345 if n == 36 else 83333
    cum += amt
    dt = f"{calendar.month_name[m]} 1, {y}" if n < 36 else "March 1, 2029"
    rows.append([str(n), dt, f"{amt:,}", f"{cum:,}", f"{cum/4000000*100:.2f}%"])
    m += 1
    if m > 12: m = 1; y += 1
assert cum == 4000000, cum
table(d, rows, widths=[0.6, 1.6, 1.6, 1.7, 1.2], size=8.5)
para(d, "Vesting is subject to Continuous Service through each date and the other terms of the Agreement. Vesting ceases on termination of Continuous Service (Section 5.3).", size=9)
page_break(d)

# ---------- EXHIBIT B ----------
title(d, "EXHIBIT B — FORM OF SECTION 83(b) ELECTION", size=11)
center(d, "*Election under Section 83(b) of the Internal Revenue Code — to be filed with the IRS Service Center where the Founder files the Founder’s federal income tax return, within 30 days after the Closing Date. Retain a copy and proof of mailing.*", size=9)
para(d, "The undersigned taxpayer hereby elects, pursuant to Section 83(b) of the Internal Revenue Code of 1986, as amended, to include in gross income for the taxable year in which the property was transferred the excess (if any) of the fair market value of the property over the amount paid for it.")
table(d, [
 ["Item", "Information"],
 ["1. Taxpayer’s name, address, and taxpayer identification number", "Naveen R. Chakrabarti, 1188 Hayward Lane, Ames, Iowa 50014. SSN: [●] (to be completed by Founder)"],
 ["2. Property with respect to which the election is made", "4,000,000 shares of Common Stock, par value $0.0001 per share, of Greenfield Robotics, Inc., a Delaware corporation (EIN 93-4821057)"],
 ["3. Date property was transferred", "March 1, 2025 [or actual Closing Date]"],
 ["4. Taxable year for which election is made", "Calendar year 2025"],
 ["5. Nature of restrictions", "Shares are subject to a Company repurchase right at $0.0001 per share upon termination of service, which lapses as shares vest (25% on March 1, 2026; then monthly through March 1, 2029), and to transfer restrictions, a right of first refusal, and a lock-up under a Founders Stock Purchase Agreement dated as of March 1, 2025."],
 ["6. Fair market value of property at time of transfer (without regard to restrictions)", "$0.0001 per share; $400.00 in the aggregate for 4,000,000 shares"],
 ["7. Amount paid for property", "$400.00 ($0.0001 per share)"],
 ["8. Amount to include in gross income", "$0.00"],
], widths=[2.6, 3.9], size=8.5)
para(d, "A copy of this election has been provided to the Company. The undersigned understands that the election must be filed within 30 days after the date of transfer, and that failure to file a timely election may result in income recognition at each vesting date under Section 83(a) of the Code.", size=9.5)
para(d, "Dated: ____________, 2025                    ______________________________", size=9.5)
para(d, "                                                                  Naveen R. Chakrabarti", size=9.5)
para(d, "[**Note to Draft:** Reedpoint Accountancy LLP to confirm the valuation statement in Item 6 in light of Memo Issue 7 (Board FMV recital) and the Memo Issue 4 (Marsh) matters before the form is sent to the Founder.]", size=8.5)
page_break(d)

# ---------- EXHIBIT C ----------
title(d, "EXHIBIT C — SPOUSAL CONSENT", size=11)
para(d, "I, Dr. Anisha Chakrabarti, am the spouse of Naveen R. Chakrabarti (the “**Founder**”). I acknowledge that I have read the Founders Stock Purchase Agreement between Greenfield Robotics, Inc. (the “**Company**”) and the Founder dated as of March 1, 2025 (the “**Agreement**”), and that I understand its contents. Capitalized terms used but not defined herein have the meanings given in the Agreement.")
for t_ in [
 "1.  I agree that any interest I have or may acquire in the Shares, whether as community, marital, or other property, or by operation of law, is subject to all of the terms of the Agreement, including the vesting schedule, the Company’s Repurchase Right, the transfer restrictions, the right of first refusal, the co-sale right, the IPO lock-up, the market standoff, and the restrictive covenants.",
 "2.  I agree that I will not Transfer, encumber, or claim any interest in the Shares except in accordance with the Agreement, and that any Transfer in violation of the Agreement shall be void.",
 "3.  I acknowledge that the Founder’s Shares may be repurchased by the Company in accordance with the Agreement and that I will, if requested, execute any instrument reasonably required to give effect to a repurchase or a Transfer permitted under the Agreement.",
 "4.  I acknowledge that I have been advised to consult independent legal counsel of my choosing, that Larchmont Hayes LLP represents the Company only, and that I have had the opportunity to do so.",
 "5.  I agree that, in the event of a dissolution of marriage, any award to me of any interest in the Shares shall be subject to the Agreement, and that the Company shall have the right to purchase such interest at the same price and on the same terms as would apply to the Founder under the Agreement.",
 "6.  This Consent is governed by the laws of the State of Delaware, except as provided in Section 14.1 of the Agreement.",
]:
    para(d, t_)
para(d, "Dated: ____________, 2025", space_after=14)
para(d, "____________________________________", space_after=2)
para(d, "Dr. Anisha Chakrabarti", space_after=2)
para(d, "Address: [●]  (Iowa residence to be confirmed)")
page_break(d)

# ---------- EXHIBIT D ----------
title(d, "EXHIBIT D — STOCK ASSIGNMENT SEPARATE FROM CERTIFICATE; ESCROW INSTRUCTIONS", size=11)
para(d, "**STOCK ASSIGNMENT.** For value received, the undersigned, Naveen R. Chakrabarti (“**Assignor**”), hereby sells, assigns, and transfers unto Greenfield Robotics, Inc. (the “**Company**”) ______________ (____) shares of the Common Stock of the Company standing in the Assignor’s name on the books of the Company represented by Certificate No. ________ [or uncertificated shares], and does hereby irrevocably constitute and appoint the Secretary of the Company as attorney-in-fact to transfer such shares on the books of the Company with full power of substitution. This Stock Assignment may be used only to effect a repurchase or other transfer to the Company in accordance with the Founders Stock Purchase Agreement dated as of March 1, 2025 (the “**Agreement**”). The number of shares to be transferred shall be determined in accordance with Section 6 of the Agreement.")
para(d, "Dated: ____________, 2025                 ______________________________", space_after=2)
para(d, "                                                          Naveen R. Chakrabarti (Assignor)", space_after=12)
para(d, "**ESCROW INSTRUCTIONS.** The Escrow Agent named in Section 6.5 of the Agreement is directed to hold the certificate(s) and this Stock Assignment in escrow in accordance with Section 6.5 of the Agreement, to release the Vested Shares to the Founder as they vest, and to deliver the Unvested Shares and this Stock Assignment to the Company upon the Company’s exercise of the Repurchase Right. The Escrow Agent shall have no liability other than for its gross negligence or willful misconduct. [**Note:** escrow agent not yet selected; Company to designate.]")
para(d, "Acknowledged: GREENFIELD ROBOTICS, INC.   By: ____________________  Name/Title: ____________________  Date: __________")
page_break(d)

# ---------- SCHEDULE 4 ----------
title(d, "SCHEDULE 4 — FOUNDER DISCLOSURE SCHEDULE", size=11)
para(d, "[**Note to Draft:** prepared from the Founder’s stated facts in the source documents; must be verified and completed by the Founder before execution. Items in brackets are not yet confirmed.]", size=9)
table(d, [
 ["Section", "Disclosure"],
 ["4.6 — Prior employment and agreements", "Cerulean Automation Systems, Senior Robotics Engineer, 2018–2024. Invention assignment and confidentiality agreement(s) with Cerulean: [copies to be provided and listed by title and date]. Non-solicitation or non-competition obligations: [None] [to be confirmed]. Cerulean release letter dated December 15, 2024, addressed to the Founder, confirming that U.S. Patent Nos. 11,234,567 and 11,345,678 and related technology are not within the scope of Cerulean’s invention assignment agreement applicable to the Founder: [copy delivered]."],
 ["4.7 — Company Patents; third-party claims", "(a) U.S. Patent No. 11,234,567: sole inventor, the Founder; assigned to the Company under the Patent Assignment dated January 20, 2025; USPTO recordation pending. [Confirm issuance status and current record owner.] (b) U.S. Patent No. 11,345,678: co-inventors, the Founder and Priya S. Deshpande; assigned under the Patent Assignment dated January 20, 2025; USPTO recordation pending. [Confirm issuance status and current record owner.] (c) Cerulean release for Ms. Deshpande: NOT OBTAINED as of the Effective Date; status: pending (Company closing condition, Section 2.5(g))."],
 ["4.7(d) — Pre-Effective Date inventions claimed outside PIIA", "[None] [to be confirmed by Founder]."],
 ["4.8(a) — Pre-incorporation advances by the Founder", "[None] [to be confirmed. Founder to disclose any personal funds advanced toward pre-incorporation prototype parts, contractor fees, or other expenses, and any amount disbursed on behalf of Eliot J. Marsh.]"],
 ["4.8(b) — Marsh pre-incorporation contribution", "Eliot J. Marsh contributed approximately $75,000 in cash in or about November 2024 for prototype parts and contract engineering, a portion of which was disbursed through the Founder. The treatment of that contribution is being addressed under a separate instrument between the Company and Mr. Marsh [to be executed]. The Founder claims no interest in that contribution [other than: ●]."],
 ["Other", "Founder’s address for notices and email: [●]. Spouse: Dr. Anisha Chakrabarti (Iowa residence [to be confirmed])."],
], widths=[2.0, 4.5], size=8.5)

d.save("/tmp/build/chakrabarti-fspa-draft.docx")
print("saved")
