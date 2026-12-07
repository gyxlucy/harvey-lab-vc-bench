import re
src = open("fspa.py", encoding="utf-8").read()
reps = [
 ("U.S. Patent No. 11,234,567 (“Adaptive Navigation” patent, sole inventor: the Founder) and U.S. Patent No. 11,345,678 (co-inventors: the Founder and Priya S. Deshpande)",
  "U.S. Patent No. 11,234,567, “Decentralized Multi-Agent Coordination Protocol for Autonomous Navigation in Unstructured Agricultural Environments” (sole inventor: the Founder), and U.S. Patent No. 11,345,678, “Adaptive Swarm Path-Planning System for Multi-Agent Robotic Platforms Operating in Unstructured Field Environments” (co-inventors: the Founder and Priya S. Deshpande)"),
 ("is subject to the satisfaction (or written waiver by the Board, acting by a disinterested majority, or by an officer of the Company other than the Founder) of the following conditions:",
  "is subject to the satisfaction (or written waiver by the Company, acting through the Board or an officer other than the Founder) of the following conditions:"),
 ("If the Authorized Share Condition is satisfied by an amendment adopted before any payment is received for Common Stock, the Company shall deliver to the Founder a certified copy evidencing the basis for adoption;",
  "the Company shall deliver to the Founder a file-stamped copy of such certificate of amendment;"),
 ("The Company may waive this condition only with the written consent of the Founder [and the Board, acting on the advice of counsel], and any such waiver shall be conditioned on the Founder’s compliance with Section 11.4; and",
  "The Company may waive this condition in writing, acting through the Board or an officer other than the Founder [, and any such waiver shall be conditioned on the Founder’s delivery of the side letter contemplated by Section 11.4]; and"),
 ("The Founder did not advance or pay any funds for pre-incorporation expenses of the Company, other than as set forth on Schedule 4.] [**Memo 7:** confirm. The Founder has indicated that he transferred funds to Eliot J. Marsh’s pre-incorporation disbursement arrangements and handled certain disbursements; the Founder’s advances, if any, must be scheduled.]",
  "The Founder did not advance or pay any funds for pre-incorporation expenses of the Company, other than as set forth on Schedule 4.] [**Memo 4:** confirm. Mr. Marsh has stated that certain of his pre-incorporation payments were transferred to the Founder, who handled certain disbursements for the Company’s prototype and contractor work. Any Founder advance, and any amount the Founder received or disbursed on Mr. Marsh’s behalf, must be scheduled.]"),
 ("and (b) the written release from Cerulean dated December 15, 2024, a true copy of which the Founder has delivered to the Company.",
  "and (b) the written release from Cerulean dated December 15, 2024[, a true copy of which the Founder has delivered to the Company]."),
 ("Except as set forth on Schedule 4 (which the Company has prepared with reference to the Founder’s disclosures), to the Company’s knowledge,",
  "Except as set forth on Schedule 4, to the Company’s knowledge,"),
 ("(d) other than the Shares and the shares to be issued to the Other Founders under their respective Founders Stock Purchase Agreements, no shares of capital stock are being issued at the Closing.",
  "(d) at the Closing, the Company will issue an aggregate of 10,000,000 shares of Common Stock to the Founder and the Other Founders under their respective Founders Stock Purchase Agreements, and no other shares of capital stock will be issued at the Closing."),
 ("[**Memo 9:** confirm exemption analysis", "[**Memo 9:** confirm exemption analysis"),
 ("No Shares shall vest after the date of termination of Continuous Service, other than as expressly provided in Section 7 [subject to Section 7.1].",
  "No Shares shall vest after the date of termination of Continuous Service, and there is no acceleration of vesting under Section 7.1."),
 ("[**Memo 3:** consistent with the term sheet and the partner recommendation. Only the Marsh FSPA addresses acceleration.]",
  "[**Memo 11:** consistent with the term sheet and the partner recommendation. Only the Marsh FSPA addresses acceleration.]"),
 ("[**Memo 3 / Memo 10:** the USPTO recordations are shown as pending in the IP summary.]",
  "[**Memo 3, 10:** the USPTO recordations are shown as pending in the IP summary.]"),
 ("[**Memo 8:** new term; not in term sheet.", "[**Memo 15:** new term; not in term sheet."),
 ("Iowa is not a community property State; the Spousal Consent is required under the term sheet and the Company’s financing practices.",
  "Iowa is not a community property State, but the Spousal Consent is required by Section 12 of the term sheet and is expected by institutional investors."),
 ("[**Memo 11:** confirm with Reedpoint Accountancy LLP.]", "[**Memo 13:** confirm with Reedpoint Accountancy LLP.]"),
 ("[**Memo 5:** Delaware courts have recently declined", "[**Memo 6:** Delaware courts have recently declined"),
 ("and (b) matters of corporate governance and the internal affairs of the Company, including the Repurchase Right’s effect under the Certificate of Incorporation and the DGCL, shall be governed by the DGCL.",
  "and (b) matters relating to the internal affairs of the Company, including the authorization and issuance of the Shares, shall be governed by the DGCL."),
 ("The Company may exercise the Repurchase Right by delivering written notice to the Founder (or the Founder’s legal representative) within [ninety (90)] days following the date of termination of Continuous Service (the “**Repurchase Period**”). [**Memo 5 — Founder request:** the Founder and the Other Founders have requested [one hundred eighty (180)] days, as stated in the term sheet and in Section 4 of the Board Consent. The partner recommendation is 90 days. If 180 days is adopted, the Board must approve it; the Board Consent presently approves 180 days.]",
  "The Company may exercise the Repurchase Right by delivering written notice to the Founder (or the Founder’s legal representative) within [ninety (90)] days following the date of termination of Continuous Service (the “**Repurchase Period**”). [**Memo 5:** the term sheet (Section 6) and Section 4 of the Board Consent specify [one hundred eighty (180)] days, and the Founders have asked for 180 days. Partner recommendation is 90 days. If 180 days is adopted, no Board action is needed; if 90 days is adopted, the Board must amend the Board Consent.]"),
 ("[**Memo 4:** this clause would extinguish", "[**Memo 4:** this clause would extinguish"),
 ("• **[Memo 7–9]** Confirm Founder’s pre-incorporation advances (Schedule 4.8), accredited status (§4.2), and the indemnity/cap in §11.4 (founder acceptance).",
  "• **[Memo 4, 9, 15]** Confirm Founder’s pre-incorporation advances (§4.8; Schedule 4), accredited status (§4.2), and the indemnity/cap in §11.4 (Founder acceptance)."),
 ("Confirm Founder’s pre-incorporation advances", "Confirm Founder’s pre-incorporation advances"),
 ("The Founder represents and warrants to the Company, as of the Effective Date and as of the Closing Date, as follows:",
  "The Founder represents and warrants to the Company, as of the Effective Date and as of the Closing Date, as follows:"),
]
for old, new in reps:
    n = src.count(old)
    assert n == 1, (n, old[:70])
    src = src.replace(old, new)
open("fspa.py", "w", encoding="utf-8").write(src)
print("applied", len(reps))
