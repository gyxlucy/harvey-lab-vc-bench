from helpers import *

d = new_doc(size=11)
header_text(d, 'DRAFT — PRIVILEGED & CONFIDENTIAL — NOT FOR DELIVERY UNTIL BRACKETED ITEMS ARE CLEARED')
page_number_footer(d, 'Ashford, Merritt & Cole LLP — Helios BioSciences Series B Opinion')

para(d, '**ASHFORD, MERRITT & COLE LLP**', align='c', after=0, size=13)
para(d, 'One Federal Street, 30th Floor  |  Boston, Massachusetts 02110', align='c', after=12, size=9.5)

para(d, '[[Draft of June __, 2025. Bracketed, highlighted items are open. Cross-references ("Memo C-x", "Memo H-x") are to the companion Opinion Issues Memo and must be cleared or removed before this letter is signed.]]', size=9.5, after=10)

para(d, '[June 13, 2025]', after=10)
para(d, '__VIA EMAIL AND OVERNIGHT COURIER__', after=8, size=10)

addr = [
 ['Whitecliff Ventures Fund III, L.P.', '200 Sand Hill Road, Suite 310', 'Menlo Park, CA 94025', 'Attention: David Sorensten, Managing Partner'],
 ['Ridgeline Health Innovation Fund, LP', '75 State Street, Suite 2200', 'Boston, MA 02109', 'Attention: Ellen Fujimoto, Managing Director'],
 ['Apex Catalyst Partners, LLC', '1200 NW Couch Street, Suite 800', 'Portland, OR 97209', 'Attention: Thomas Richter, Managing Member'],
]
for a in addr:
    for i, line in enumerate(a):
        para(d, line, after=0 if i < 3 else 8)

para(d, '**Re:\tSeries B Preferred Stock Financing of Helios BioSciences, Inc. — Opinion of Company Counsel**', indent=0, after=10)
para(d, 'Ladies and Gentlemen:')

para(d, 'We have acted as counsel to Helios BioSciences, Inc., a Delaware corporation (the "**Company**"), in connection with the issuance and sale by the Company of 7,000,000 shares of its Series B Preferred Stock, par value $0.0001 per share (the "**Series B Preferred Stock**"), at a purchase price of $6.00 per share pursuant to the Series B Preferred Stock Purchase Agreement dated as of June 6, 2025 (the "**SPA**") among the Company and the purchasers named therein (the "**Purchasers**"). This letter is delivered pursuant to Section 5.1(e) of the SPA and responds to the opinion request letter of Graves & Pendleton LLP, counsel to Whitecliff Ventures Fund III, L.P., dated May 15, 2025 (the "**Opinion Request**"). Capitalized terms used but not defined in this letter have the meanings given in the SPA or the Opinion Request.', align='j')
para(d, '[[NTD: Section 5.1(e) of the SPA is the operative closing condition. The Opinion Request refers to "Section 5.3(c)," which does not exist in the SPA. Conform in the Opinion Request response. Memo M-7.]]', size=9.5)

heading(d, '1.  Transaction Documents and Defined Terms')
para(d, 'We adopt the definitions in Section 3 of the Opinion Request, with the following conforming changes to exhibit references, which follow the SPA as executed: the Restated Charter is SPA Exhibit B; the Investors\' Rights Agreement is SPA Exhibit C; the ROFR/Co-Sale Agreement is SPA Exhibit D; the Voting Agreement is SPA Exhibit E; the Management Rights Letter is SPA Exhibit G; and the Indemnification Agreements are SPA Exhibit F. "**Transaction Documents**" has the meaning given in the SPA. "**Shares**" means the 7,000,000 shares of Series B Preferred Stock to be issued at the Closing, and "**Conversion Shares**" means the shares of Common Stock issuable upon conversion of the Shares.', align='j')
para(d, '[[NTD: Memo M-7 (exhibit letters differ between the Opinion Request and the SPA).]]', size=9.5)

heading(d, '2.  Documents Reviewed')
para(d, 'In preparing the opinions in Section 5, we have reviewed the following (Opinion Request §6(a)):', align='j')
docs = [
 '(a) the SPA, including Exhibit A (Schedule of Purchasers) [[NTD: the copy in our file is unsigned. We need the executed counterpart. Memo H-14]];',
 '(b) the Disclosure Schedules [[NTD: two inconsistent sets exist. The operative set must be designated and reconciled before release. Memo C-4]];',
 '(c) the Second Amended and Restated Certificate of Incorporation of the Company (the Restated Charter), in the form to be filed, and [a copy certified by the Secretary of State of the State of Delaware on [June 13, 2025]] [[NTD: not yet filed and unsigned in our file. Memo C-7]];',
 '(d) the Certificate of Incorporation of the Company in effect immediately before the Closing, being the Restated Certificate of Incorporation filed November 12, 2021 (the "**Prior Charter**") [[NTD: NOT RECEIVED. Opinions 7(c) and 10 cannot be given until we review it. Memo C-5]];',
 '(e) the Amended and Restated Bylaws of the Company effective November 12, 2021 (the "**Bylaws**") [[NTD: certificate of Secretary is unsigned. Memo H-4]];',
 '(f) the minutes of the special meeting of the Board of Directors held May 28, 2025, including Resolutions 5.1 through 5.5, 6, and 7 (the "**May 28 Resolutions**") [[NTD: minutes unsigned]], and [the unanimous written consent of the Board dated [●], 2025 (the "**Supplemental Board Consent**")] [[NTD: Memo H-1]];',
 '(g) [the written consent of the holders of the outstanding capital stock of the Company dated [●], 2025 (the "**Stockholder Consent**")] [[NTD: NOT IN FILE. Memo C-1]];',
 '(h) certificates of good standing or status issued by the Secretary of State of the State of Delaware (dated June 4, 2025), the Secretary of the Commonwealth of Massachusetts (dated June 3, 2025), and the Secretary of State of the State of California (dated June 5, 2025), together with bring-down confirmations dated [●] [[NTD: Memo C-8]];',
 '(i) the Officer\'s Certificate of the Company dated June 13, 2025 signed by Dr. Priya Nandakumar, Chief Executive Officer (the "**Officer\'s Certificate**") [[NTD: requires revision before signing. Memo H-13]];',
 '(j) the Consent and Limited Waiver letter of Pinnacle Growth Capital, LLC ("**Pinnacle**") dated June 8, 2025 (the "**Pinnacle Consent**") [[NTD: our copy is unsigned by Pinnacle and by the Company. Memo C-2]];',
 '(k) the forms of the Second Amended and Restated Investors\' Rights Agreement (the "**IRA**"), the ROFR/Co-Sale Agreement, the Voting Agreement, the Management Rights Letter, and the Indemnification Agreement [[NTD: we have only the IRA in form. The other four are not in our file. Memo H-14]];',
 '(l) the 2019 Equity Incentive Plan (the "**Plan**") and the amendment increasing the share reserve [[NTD: NOT RECEIVED. Memo H-5]]; and',
 '(m) the Opinion Request.',
]
for x in docs:
    para(d, x, indent=0.3, first=-0.3, align='j', after=3)
para(d, 'We have **not** reviewed the Loan and Security Agreement dated April 8, 2023 between the Company and Pinnacle (the "**Loan Agreement**"), the Cambridge Sublease, the Cascade CRO agreement, the Prior Investor Agreements (as defined in Annex B), the stock ledger maintained by Keystone Trust Company, the option ledger under the Plan, or the instruments issued in the Company\'s 2020 seed financing [[NTD: each is needed. See Annex B and Memo C-5, C-2, H-14]]. Our description of the Loan Agreement is based solely on the Pinnacle Consent and paragraph 6 of the Officer\'s Certificate.', align='j')

heading(d, '3.  Assumptions')
para(d, 'In rendering the opinions in Section 5, we have assumed, without independent verification and customary for transactions of this type:', align='j')
assum = [
 '3.1  the genuineness of all signatures, the authenticity of all documents submitted as originals, the conformity to original documents of all copies, and the legal capacity of all natural persons;',
 '3.2  that each document reviewed was executed and delivered in the form reviewed, without amendment, and that each party other than the Company is duly organized, validly existing, and has the power and authority to enter into and perform its obligations under each Transaction Document to which it is a party, and has duly authorized, executed, and delivered each such Transaction Document, which is its legal, valid, and binding obligation;',
 '3.3  that the Restated Charter, in the form reviewed, will be (or has been) filed with the Secretary of State of the State of Delaware and will not be amended before it becomes effective;',
 '3.4  that the certificates of public officials were accurate when issued and remain accurate on the Closing Date;',
 '3.5  that the factual certifications in the Officer\'s Certificate and in the other certificates identified in Section 4 are accurate and complete, and that no fact or circumstance has come to our attention that renders any of them inaccurate;',
 '3.6  that the May 28 Resolutions and the Supplemental Board Consent were duly adopted at a meeting duly called and held at which a quorum was present, or by unanimous written consent of all directors then in office, and have not been amended or rescinded; that the Stockholder Consent was executed by holders of the requisite votes and class and series votes, was delivered, and has not been revoked; and that the notice required by Section 228(e) of the Delaware General Corporation Law (the "**DGCL**") has been or will be given;',
 '3.7  that the stock ledger and corporate records of the Company are complete and accurate, and that the Company has not issued any securities, rights, or obligations convertible into or exercisable for its capital stock other than as described in Section 5, Opinion 10;',
 '3.8  that each Purchaser (a) is an "accredited investor" within the meaning of Rule 501(a) of Regulation D under the Securities Act of 1933, as amended (the "**Securities Act**"), (b) is a "U.S. person," (c) is acquiring the Shares for its own account for investment and not with a view to distribution, and (d) did not learn of the offering through any form of general solicitation or general advertising;',
 '3.9  that the Pinnacle Consent has been executed and delivered by Pinnacle and countersigned by the Company, is in full force and effect, and that its conditions have been or will be satisfied in accordance with their terms, including that the Closing occurs on or before July 31, 2025;',
 '3.10  that the Shares will be issued against payment in full in cash in accordance with Section 1.2(b) of the SPA and the Schedule of Purchasers, and that the Company has received or will receive that payment at the Closing; and',
 '3.11  that no fraud has occurred, and that no change in applicable law after the date of this letter affects the opinions expressed.',
]
for x in assum:
    para(d, x, indent=0.3, first=-0.3, align='j', after=3)

heading(d, '4.  Reliance on Certificates and Local Counsel (Opinion Request §§4(7), 4(8), 6(c), 6(d), 7(d))')
rel = [
 '4.1  **Officer\'s Certificate.** We rely on the Officer\'s Certificate, dated June 13, 2025, as to the following factual matters only: the Company\'s foreign qualifications and good standing (¶2); the actions taken by the Board and stockholders (¶3); the capitalization of the Company immediately before and after the Closing, as shown in its Exhibit A (¶4); the absence of conflicting consents and governmental filings (¶6); and the satisfaction of closing deliveries (¶8). We do not rely on the Officer\'s Certificate for any legal conclusion, and we do not rely on its statement that no Material Adverse Effect has occurred (¶5) for any opinion. [[NTD: the Officer\'s Certificate contains statements that our records do not support. Memo H-13.]]',
 '4.2  **Certificates of public officials.** We rely on the certificates of good standing or status of the Secretary of State of the State of Delaware, the Secretary of the Commonwealth of Massachusetts, and the Secretary of State of the State of California identified in Section 2(h), and on the bring-down confirmations dated [●] as to the matters certified in them.',
 '4.3  **Local counsel.** We rely, as to the laws of the States of California and Oregon (including the Oregon matters in Opinions 1(c) and 9), on the opinions of [[Oregon counsel]] and [[California counsel]], copies of which are being delivered simultaneously to each addressee. Each addressee may rely on those opinions to the same extent as on this letter. We express no opinion as to the laws of those states, and our opinions in Opinions 6 and 9 as to those states are subject to those local opinions. [[NTD: Opinion Request §6(d) requires simultaneous delivery. Memo M-5.]]',
 '4.4  **Secretary\'s Certificate.** We rely on the Secretary\'s Certificate of the Company under Section 5.1(k) of the SPA as to the Bylaws, the Restated Charter as filed, and the resolutions referred to in Section 3.6. [[NTD: no Secretary has been appointed. Memo H-4.]]',
]
for x in rel:
    para(d, x, align='j', after=4)

heading(d, '5.  Opinions')
para(d, 'Based on and subject to the foregoing, the qualifications in Section 6, and the Scope limits in Section 8, we are of the opinion that:', align='j')

def op(title):
    heading(d, title, size=10.5, before=8, after=3)

op('Opinion 1 — Due Organization and Good Standing')
para(d, '(a) The Company is a corporation duly incorporated, validly existing, and in good standing under the laws of the State of Delaware.', indent=0.3, align='j', after=3)
para(d, '(b) The Company is duly qualified to transact business as a foreign corporation and is in good standing in the Commonwealth of Massachusetts and the State of California.', indent=0.3, align='j', after=3)
para(d, '(c) We express no opinion as to whether the Company is required to be qualified to do business as a foreign corporation in the State of Oregon, or as to its qualification or good standing in that state. The Company is not qualified in Oregon. Its only Oregon activity is that Cascade Clinical Research, Inc., an Oregon corporation, performs clinical research services for the Company at its Portland facility through two of its own employees, and the Company has no office or employees in Oregon. [[NTD: Memo C-3. This carve-out departs from Opinion Request Opinion 1 and is specifically identified and explained as Opinion Request §6(b) requires. Delete it only if the Company qualifies in Oregon and an Oregon certificate is delivered before the Closing.]]', indent=0.3, align='j')

op('Opinion 2 — Corporate Power and Authority')
para(d, 'The Company has all requisite corporate power and authority under the DGCL, the Restated Charter, and the Bylaws to (a) execute and deliver each Transaction Document to which it is a party, (b) issue and sell the Shares, (c) perform its obligations under the Transaction Documents, and (d) carry on its business as presently conducted. This opinion does not extend to any license, permit, or approval of a regulatory authority (including the U.S. Food and Drug Administration) required to conduct that business.', align='j')

op('Opinion 3 — Due Authorization')
para(d, 'The execution and delivery by the Company of each Transaction Document to which it is a party, the issuance and sale of the Shares, the filing of the Restated Charter, the amendment of the Plan to increase its share reserve to 3,500,000 shares of Common Stock, and the performance by the Company of its obligations under the Transaction Documents have been duly authorized by all necessary corporate action on the part of the Company, including (a) the approval of the Board of Directors in the May 28 Resolutions[, as supplemented by the Supplemental Board Consent], and (b) the approval of the stockholders of the Company by the Stockholder Consent, including each class and series vote required by Section 242(b) of the DGCL and the Prior Charter [[NTD: Memo C-1]]. The Board\'s declaration of the advisability of the Restated Charter is contained in [[the Supplemental Board Consent]] [[NTD: Memo H-1]].', align='j')
para(d, 'We express no opinion as to (i) the fairness of the Financing to the Company or any stockholder, or (ii) whether any director\'s interest in the transactions satisfies Section 144 of the DGCL, as amended. Dr. Margaret Liang is a designee of Ridgeline Health Innovation Fund, LP, a Purchaser; Dr. Priya Nandakumar and Dr. Julian Marcos are Key Holders and optionholders who benefit from the Plan increase. [[NTD: the disclosure of these interests, and the disinterested approvals, must be documented before this opinion can be given. Memo H-2.]]', align='j')

op('Opinion 4 — Valid Issuance')
para(d, '(a) When issued, sold, and delivered against payment therefor in accordance with the SPA, and when the Restated Charter is effective, the Shares will be validly issued, fully paid, and nonassessable. This opinion assumes that the Board has determined the consideration for the Shares as required by Section 152 of the DGCL, and that the Shares are issued in uncertificated form in accordance with Section 158 of the DGCL and the Board\'s authorization of uncertificated shares [[NTD: Memo H-1(b)]].', indent=0.3, align='j', after=3)
para(d, '(b) The Conversion Shares have been duly authorized and validly reserved for issuance, and when issued upon conversion of the Series B Preferred Stock in accordance with the Restated Charter, will be validly issued, fully paid, and nonassessable. The reservation covers 7,000,000 shares of Common Stock (Board Resolution 5.5; SPA §4.2). This opinion is subject to the effectiveness of the Restated Charter under Opinion 7 and does not address any future failure to maintain the reservation.', indent=0.3, align='j')

op('Opinion 5 — No Conflicts')
para(d, 'Subject to the limitations described below:', align='j')
para(d, '(a) **Restated Charter and Bylaws.** The execution and delivery of the Transaction Documents, the issuance and sale of the Shares, and the performance of the Company\'s obligations under them do not violate or conflict with the Restated Charter or the Bylaws. [[NTD: Memo H-9. Section 4.2.6(a)(ix) of the Restated Charter requires Series B majority consent for indebtedness above $500,000, which will apply to the $3,200,000 outstanding under the Pinnacle facility and any further draw. Either carve out the existing Pinnacle facility before filing, or obtain consent at Closing.]] We express no opinion on any future borrowing, guarantee, or refinancing that requires consent under Section 4.2.6(a)(ix).', indent=0.3, align='j', after=3)
para(d, '(b) **Material agreements.** These actions do not violate, conflict with, or constitute a default under the agreements listed in Annex B. This opinion (i) as to the Loan Agreement is based solely on the Pinnacle Consent and paragraph 6 of the Officer\'s Certificate, and (ii) is limited to the agreements listed in Annex B. We express no opinion as to any other agreement, including any credit facility, lease, or contract not listed. [[NTD: the Loan Agreement is not in our file. If it is obtained and reviewed before release, delete clause (i) and restate. Memo C-2.]]', indent=0.3, align='j', after=3)
para(d, '(c) **Liens.** The issuance of the Shares does not itself create any lien, charge, security interest, or encumbrance on the assets of the Company. We express no opinion as to any lien or encumbrance arising under the Loan Agreement or any other agreement, or as to any lien arising from future action.', indent=0.3, align='j', after=3)
para(d, '(d) **Laws and orders.** These actions do not violate any Covered Law or any order, judgment, writ, injunction, or decree of a court or governmental body known to us to be applicable to the Company. "**Covered Laws**" means the DGCL, the federal laws of the United States, and the laws of the Commonwealth of Massachusetts and the State of New York that, in our experience, are normally applicable to transactions of this type. Covered Laws exclude (i) the Federal Food, Drug, and Cosmetic Act and other food, drug, and healthcare regulatory laws, including all matters relating to the FDA\'s Complete Response Letter dated February 14, 2025 and the IND for HBS-401; (ii) securities laws, which are addressed in Opinions 6 and 9; (iii) tax laws; (iv) environmental laws; (v) intellectual property laws, including patent validity and infringement; (vi) the laws of the States of California and Oregon, which are addressed in Section 4.3; and (vii) data privacy laws. Our knowledge of litigation is based solely on the Company\'s representations in SPA Section 2.6 and Schedule 2.6 and on the Officer\'s Certificate; we have not conducted a court or docket search. [[NTD: Memo M-10.]]', indent=0.3, align='j')

op('Opinion 6 — No Governmental Approvals')
para(d, 'No consent, approval, authorization, order, filing, registration, or qualification of or with any court or governmental authority is required for the execution and delivery of the Transaction Documents by the Company, the issuance and sale of the Shares, or the consummation of the transactions contemplated by them, except for: (a) the filing of the Restated Charter with the Secretary of State of the State of Delaware [[, which was made on [●]]]; (b) the filing of a Notice on Form D with the SEC within the period required by Rule 503 of Regulation D and Section 4.4 of the SPA, and the notice filings required by the securities laws of the States of California, Massachusetts, and Oregon [[and Delaware]], as described in Opinion 9; and (c) the consents and approvals listed in Annex C that have been obtained before the Closing. We express no opinion as to the Hart-Scott-Rodino Antitrust Improvements Act of 1976, as amended, which we understand does not apply because the value of voting securities to be held by any Purchaser after the Closing is below the applicable size-of-transaction threshold [[NTD: confirm the 2025 threshold and each Purchaser\'s holdings; Memo M-11]], or any foreign investment review, which assumes that each Purchaser is a U.S. person (Section 3.8).', align='j')

op('Opinion 7 — Filing of Restated Charter')
para(d, 'Based solely on the certified copy of the Restated Charter issued by the Secretary of State of the State of Delaware and dated [June 13, 2025], the Restated Charter has been duly filed with the Secretary of State of the State of Delaware and is in full force and effect as of the Closing Date. [[NTD: cannot be given until the filing is made and certified. The Restated Charter is unsigned and undated in our file. Memo C-7.]]', align='j')

op('Opinion 8 — Enforceability')
para(d, 'Each of the SPA, the IRA, the ROFR/Co-Sale Agreement, the Voting Agreement, the Management Rights Letter, and the Indemnification Agreements to which the Company is a party, when executed and delivered by the Company in the form reviewed, constitutes the valid and binding obligation of the Company, enforceable against the Company in accordance with its terms under the laws of the State of Delaware, which is the governing law of each of them [[NTD: confirm governing law of the ROFR/Co-Sale Agreement, Voting Agreement, Management Rights Letter, and Indemnification Agreement once received. Memo H-14]]. This opinion is subject to the Bankruptcy Exception and the Equitable Principles described in Section 6.1, and to the following specific qualifications:', align='j')
e_items = [
 '(a) **Forum and dispute resolution.** SPA §6.11 requires exclusive litigation in the Court of Chancery. IRA §6.12 requires mediation and then binding arbitration in Boston, Massachusetts, with injunctive relief available in Delaware or Massachusetts courts. We express no opinion as to which forum will hear a particular dispute, or as to the enforceability of any provision that a court or arbitrator would construe in a manner inconsistent with another provision. [[NTD: Memo H-15.]]',
 '(b) **Indemnification and contribution.** The enforceability of indemnification and contribution provisions (including IRA §2.7 and the Indemnification Agreements) is limited by Section 145 of the DGCL and by public policy, including the position of the SEC that indemnification for liabilities under the Securities Act is unenforceable.',
 '(c) **Equitable remedies.** Specific performance and injunctive relief (including IRA §6.8) are discretionary remedies, and we express no opinion on whether a court would grant them.',
 '(d) **Covenants and waivers.** The covenant not to sue in IRA §6.11, the waiver of jury trial in SPA §6.14, and the waiver of bond in IRA §6.8 are enforceable only to the extent permitted by applicable law and public policy.',
 '(e) **Rights dependent on other parties.** We express no opinion on the enforceability of any right of first refusal, preemptive right, or board-designation right against a person that is not a party to the relevant Transaction Document, or on the effect of any such right not waived in accordance with Annex C.',
]
for x in e_items:
    para(d, x, indent=0.3, align='j', after=3)

op('Opinion 9 — Securities Law Exemptions')
para(d, 'Assuming (a) the accuracy of the representations and warranties of the Purchasers in Section 3 of the SPA, including Sections 3.2, 3.4, 3.5, and 3.6; (b) the accuracy of the representations and warranties of the Company in Section 2.16 of the SPA; (c) the Company\'s compliance with Section 4.4 of the SPA, including the timely filing of the Form D and the state notice filings; and (d) that neither the Company nor any person acting on its behalf has engaged in any general solicitation or general advertising:', align='j')
para(d, '(a) the offer, sale, and issuance of the Shares are exempt from the registration requirements of the Securities Act, under Section 4(a)(2) thereof and Rule 506(b) of Regulation D; and', indent=0.3, align='j', after=3)
para(d, '(b) the offer, sale, and issuance of the Shares are exempt from the registration or qualification requirements of the securities laws of the Commonwealth of Massachusetts, and, as to the States of California and Oregon and the State of Delaware, as described in the local opinions referred to in Section 4.3 [[NTD: Delaware status to be confirmed by Delaware counsel]].', indent=0.3, align='j', after=3)
para(d, 'This opinion (i) relies on the Purchasers\' accredited-investor status and on bad-actor questionnaires delivered under Rule 506(d) by each covered person listed in Annex C; (ii) does not extend to any subsequent resale or distribution of the Shares or of the Conversion Shares, or to integration with any future offering; and (iii) does not address the Investment Company Act of 1940 or the Exchange Act of 1934. The availability of the state exemptions in clause (b) is conditioned on the timely filing of the state notices.', align='j')

op('Opinion 10 — Capitalization')
cap = [
 '(a) **Authorized capital before the Closing.** Immediately before the Closing and according to the Prior Charter, the authorized capital stock of the Company consists of 20,000,000 shares of Common Stock, par value $0.0001 per share, and 10,000,000 shares of Preferred Stock, par value $0.0001 per share, of which 4,200,000 are designated Series A Preferred Stock and 5,800,000 are undesignated. [[NTD: cannot be confirmed until the Prior Charter is reviewed. Memo C-5.]]',
 '(b) **Authorized capital after the Closing.** Immediately after the Closing and the filing of the Restated Charter, the authorized capital stock of the Company will consist of 30,000,000 shares of Common Stock and 20,000,000 shares of Preferred Stock, of which 4,200,000 are designated Series A Preferred Stock, 8,000,000 are designated Series B Preferred Stock, and 7,800,000 are undesignated.',
 '(c) **Outstanding shares.** Based solely on the stock ledger [[to be delivered by Keystone Trust Company]] and paragraph 4 of the Officer\'s Certificate, the issued and outstanding capital stock of the Company immediately before the Closing consists of 8,500,000 shares of Common Stock and 3,500,000 shares of Series A Preferred Stock, and no other shares of capital stock are outstanding. [[NTD: the Company\'s 2020 seed financing (approximately $9,000,000) is not reflected in the capitalization. Memo C-5.]] All such outstanding shares have been duly authorized and validly issued, and are fully paid and nonassessable. This opinion is limited to the issuances reflected in the records we have reviewed, and we express no opinion as to the validity of any option granted under the Plan beyond its authorization.',
 '(d) **Preemptive and similar rights.** The outstanding shares described in clause (c) and the Shares were not issued in violation of any preemptive right, right of first refusal, or similar right, based solely on the written waivers listed in Annex C. [[NTD: waivers are not yet obtained. Memo C-6.]]',
 '(e) **Reserved shares.** The Company has duly authorized and validly reserved (i) 3,500,000 shares of Common Stock for issuance upon conversion of the Series A Preferred Stock, (ii) 7,000,000 shares of Common Stock for issuance upon conversion of the Shares, and (iii) 3,500,000 shares of Common Stock for issuance under the Plan, as amended to increase its share reserve from 2,500,000 shares, of which 1,950,000 shares are subject to outstanding options and 1,550,000 shares are available for future grant. The reservation under clause (iii) is subject to the stockholder approval described in Opinion 3 [[NTD: Memo H-5. Also reconcile the Plan pool arithmetic, Memo C-5.]].',
]
for x in cap:
    para(d, x, indent=0.3, align='j', after=3)
para(d, 'Clauses (c) and (d) are not an audit or a confirmation of the accuracy of the Company\'s financial or option records, and we have not verified the exercise prices or vesting terms of any option.', align='j')

heading(d, 'Additional Matters Requested in Opinion Request §7', before=12)
add = [
 ('7(a) Third-Party Consents.', 'Based solely on the Pinnacle Consent [executed and delivered on [●], 2025] and the documents listed in Annex B, no consent, waiver, or approval of any lender, creditor, or counterparty of the Company is required in connection with the execution and delivery of the Transaction Documents or the issuance and sale of the Shares, other than (i) the Pinnacle Consent, and (ii) the waivers and consents listed in Annex C. Each of those is duly obtained and in full force and effect as of the Closing Date. The Pinnacle Consent is conditioned on (A) the Closing occurring on or before July 31, 2025; (B) delivery to Pinnacle of the executed SPA and the filed Restated Charter within five business days after the Closing; (C) the absence of any Event of Default under the Loan Agreement; and (D) the consistency of the terms of the Series B Preferred Stock with the description furnished to Pinnacle. We express no opinion as to whether an Event of Default exists under the Loan Agreement, which is a factual matter on which we rely on the Officer\'s Certificate. [[NTD: Memo C-2 (Pinnacle is unsigned; par value and section references conflict). Memo C-4 (Schedule 2.5 states that the consent was already obtained).]]'),
 ('7(b) Equity Incentive Plan.', 'Based on the Plan, the amendment, the May 28 Resolutions, [the Supplemental Board Consent], [the Stockholder Consent], and [the consent of the holders of Series B Preferred Stock under Section 4.2.6(a)(xi) of the Restated Charter given after the Restated Charter becomes effective], the 3,500,000 shares of Common Stock reserved under the Plan, as amended, have been duly authorized and validly reserved for issuance, and all corporate approvals required for the amendment and the share increase have been obtained. We express no opinion on whether the shares reserved are adequate for the Company\'s business needs, which is a business judgment. [[NTD: Memo H-5. Do not release this clause before the Plan amendment and approvals are in the file.]]'),
 ('7(c) Anti-Dilution.', 'Based on Section 4.2.5(d)(iv) of the Restated Charter and [Section [●] of the Prior Charter], the issuance of the Shares at $6.00 per share does not trigger any adjustment of the Conversion Price of the Series A Preferred Stock. We express no opinion as to any claim that a holder of Series A Preferred Stock may assert on the basis of the flat valuation, or on the basis of any contractual, fiduciary, or equitable theory other than the Prior Charter and the Restated Charter. [[NTD: Memo H-7, H-8. Cannot be given until the Prior Charter is reviewed.]]'),
 ('7(d) Reliance on Factual Representations.', 'The representations and warranties listed in Annex D are material to the opinions indicated in that annex. Each such opinion is conditioned on, and would be affected by, the inaccuracy of the listed representation. None of the opinions in Section 5 is conditioned on the accuracy of the Company\'s representations about Material Adverse Effect in SPA §2.7 or about FDA matters in SPA §2.9, and we express no view on those matters.'),
]
for title, body in add:
    para(d, f'**{title}** {body}', align='j', after=5)

heading(d, '6.  Qualifications and Limitations (Opinion Request §6(b) and §6(f))')
para(d, '**6.1  General qualifications.** The following apply to each opinion where indicated.', align='j')
gq = [
 '(a) **Bankruptcy Exception.** Our opinions in Opinions 4 and 8 are subject to applicable bankruptcy, insolvency, reorganization, receivership, moratorium, fraudulent conveyance, fraudulent transfer, and similar laws affecting creditors\' rights generally (the "**Bankruptcy Exception**").',
 '(b) **Equitable Principles.** Our opinions in Opinions 4 and 8 are subject to general principles of equity, including the discretion of courts in granting specific performance and other equitable relief, and the implied covenant of good faith and fair dealing, whether considered in a proceeding in equity or at law (the "**Equitable Principles**").',
 '(c) **Knowledge.** Where an opinion is qualified by knowledge, it refers to the actual knowledge of the lawyers in this firm who have worked on the Financing, after the inquiries described in Section 4. We have not undertaken any independent investigation.',
]
for x in gq:
    para(d, x, indent=0.3, align='j', after=3)
para(d, '**6.2  Departures from customary venture financing practice (Opinion Request §6(b)).** The following qualifications depart from customary practice and are identified specifically:', align='j')
dep = [
 '(a) the Oregon carve-out in Opinion 1(c) (Memo C-3);',
 '(b) the limitation of Opinion 5(b) to the agreements listed in Annex B and the reliance on the Pinnacle Consent for the Loan Agreement (Memo C-2);',
 '(c) the limitation of Opinion 10 to the records reviewed and the exclusion of pre-2021 issuances that are not in the file (Memo C-5); and',
 '(d) the exclusion of FDA and other regulatory matters from Opinions 2 and 5(d) (Section 5, Opinion 5(d)).',
]
for x in dep:
    para(d, x, indent=0.3, align='j', after=3)

heading(d, '6.3  Specific qualifications by opinion (Opinion Request §6(f))', size=11)
qrows = [
 ['1', 'Oregon not covered; DE and MA/CA good standing as of certificate dates', 'Company not qualified in Oregon; no Oregon analysis completed (Memo C-3)'],
 ['3', 'No opinion on fairness; no opinion on DGCL §144 effect', 'Interested directors (Memo H-2)'],
 ['4', 'Bankruptcy Exception; Equitable Principles; consideration determined under DGCL §152; reservation not tested for future shortfall', 'Standard, plus Board consideration determination'],
 ['5(a)', 'No opinion on future borrowing above $500,000 requiring Series B consent', 'Restated Charter §4.2.6(a)(ix) (Memo H-9)'],
 ['5(b)', 'Limited to Annex B; Loan Agreement not reviewed', 'Loan Agreement not in file (Memo C-2)'],
 ['5(d)', 'Covered Laws only; excludes FDA, securities (except Opinion 9), tax, environmental, IP, data privacy, CA/OR law', 'Customary scope limit; regulatory matters outside firm scope'],
 ['6', 'Form D and state notices to be filed; HSR and foreign investment not addressed', 'Memo H-12, M-11'],
 ['7', 'Based solely on the certified copy of the Restated Charter', 'Not yet filed (Memo C-7)'],
 ['8', 'Bankruptcy Exception; Equitable Principles; specific forum, indemnification, equitable-remedy, and waiver qualifications', 'Memo H-15'],
 ['9', 'Accredited-investor, bad-actor, and no-general-solicitation reliance; no resale or integration opinion; state exemptions depend on timely notices', 'Memo H-12'],
 ['10', 'Records-based; pre-2021 issuances excluded; preemptive-right opinion depends on waivers; Plan reservation depends on stockholder approval', 'Memo C-5, C-6, H-5'],
]
table(d, ['Opinion', 'Qualification', 'Reason / Memo reference'], qrows, [0.7, 3.4, 2.4], size=8.5)

heading(d, '7.  Governing Standard (Opinion Request §6(e))')
para(d, 'This letter is governed by, and is to be interpreted in accordance with, the Legal Opinion Principles issued by the Committee on Legal Opinions of the Section of Business Law of the American Bar Association, 53 Bus. Law. 831 (1998) [[NTD: confirm the edition, and identify the "Third-Party Legal Opinion Report" that the Opinion Request cites. We have not confirmed its title or date from the file. Memo M-6.]]. The opinions expressed in this letter are subject to the customary practices described in those Principles.', align='j')

heading(d, '8.  Scope')
para(d, 'We express opinions only as to the matters expressly stated in Section 5. We are members of the bar of the Commonwealth of Massachusetts. The opinions regarding Delaware law are limited to the DGCL and to the reported judicial decisions interpreting it, and the opinions regarding Massachusetts and New York law and the federal laws of the United States are limited to those laws. We do not express any opinion as to the laws of any other jurisdiction, except through the local opinions referred to in Section 4.3. Nothing in this letter is an opinion on the tax consequences of the Financing, on the Company\'s financial statements, or on the validity or infringement of any patent or other intellectual property.', align='j')

heading(d, '9.  Reliance and Distribution')
para(d, 'This letter is rendered solely for the benefit of the addressees named above, in connection with the Financing, and may be relied on only by them and by their respective successors and permitted assigns under Section 6.2 of the SPA who agree in writing to be bound by the SPA and the other Transaction Documents, consistent with Section 8 of the Opinion Request. It may not be relied on by any other person without our prior written consent. This letter speaks only as of its date and as of the Closing Date, and we undertake no obligation to update it. The addressees may disclose it to their legal, financial, and tax advisors on a confidential basis, and in connection with the enforcement of their rights under the Transaction Documents, as provided in Section 8 of the Opinion Request.', align='j')

para(d, 'Very truly yours,', before=10, after=2)
para(d, '**ASHFORD, MERRITT & COLE LLP**', after=20)
para(d, 'By: ________________________________', after=0)
para(d, '[Sarah Chen-Watkins], Partner', after=12)

para(d, 'cc:\tRobert Kazarian, Esq., Graves & Pendleton LLP, [555] [560] California Street, 40th Floor, San Francisco, CA 94104 [[NTD: Memo H-11]]', size=9.5, after=0)
para(d, '\tDr. Priya Nandakumar, Chief Executive Officer, Helios BioSciences, Inc.', size=9.5)

d.add_page_break()
heading(d, 'Annex A — Documents Reviewed and Documents Outstanding', align='c', before=0)
arows = [
 ['SPA (dated as of June 6, 2025), Schedule of Purchasers', 'Reviewed (unsigned copy)', 'Executed counterpart needed'],
 ['Disclosure Schedules (embedded in SPA, and standalone set dated June 6, 2025)', 'Reviewed, two versions', 'Operative set to be designated (Memo C-4)'],
 ['Restated Charter (form)', 'Reviewed (unsigned)', 'Filed and certified copy needed (Memo C-7)'],
 ['Prior Charter (Restated Certificate filed Nov. 12, 2021)', 'NOT RECEIVED', 'Required (Memo C-5)'],
 ['Bylaws (effective Nov. 12, 2021)', 'Reviewed', 'Secretary\'s certification needed (Memo H-4)'],
 ['May 28, 2025 Board minutes', 'Reviewed (unsigned)', 'Signed minutes and Supplemental Board Consent (Memo H-1)'],
 ['Stockholder Consent', 'NOT RECEIVED', 'Required (Memo C-1)'],
 ['Good standing / status certificates (DE 6/4, MA 6/3, CA 6/5)', 'Reviewed', 'Bring-downs dated within 5 business days needed (Memo C-8)'],
 ['Officer\'s Certificate (June 13, 2025)', 'Reviewed (draft)', 'Revision needed (Memo H-13)'],
 ['Pinnacle Consent (June 8, 2025)', 'Reviewed (unsigned)', 'Executed by Pinnacle and Company needed (Memo C-2)'],
 ['IRA (form)', 'Reviewed', 'Executed counterpart; Exhibit A corrections (Memo H-10)'],
 ['ROFR/Co-Sale, Voting Agreement, Management Rights Letter, Indemnification Agreement (forms)', 'NOT RECEIVED', 'Required (Memo H-14)'],
 ['Plan and Plan amendment', 'NOT RECEIVED', 'Required (Memo H-5)'],
 ['Loan Agreement (Pinnacle)', 'NOT RECEIVED', 'Required (Memo C-2)'],
 ['Stock ledger (Keystone Trust Company); option ledger; 2020 seed and 2021 Series A closing sets', 'NOT RECEIVED', 'Required (Memo C-5)'],
 ['Local counsel opinions (Oregon; California)', 'NOT RECEIVED', 'Required (Memo M-5)'],
]
table(d, ['Document', 'Status in our review', 'Outstanding item'], arows, [2.9, 1.6, 2.0], size=8.5)

heading(d, 'Annex B — Scheduled Agreements (Opinion 5(b))', before=8)
bl = [
 '1. Loan and Security Agreement dated April 8, 2023, between the Company and Pinnacle Growth Capital, LLC (the Venture Debt Facility). Facility amount $5,000,000; outstanding principal approx. $3,200,000 [[NTD: Memo C-4 for conflicting interest-rate and section references]].',
 '2. Sublease dated [January 15, 2022] between the Company and Meridian Property Holdings, LLC for 88 Kendall Square, Suite 400, Cambridge, Massachusetts [[NTD: Memo M-2]].',
 '3. Clinical Trial Services Agreement [Master Services Agreement dated July 12, 2023] between the Company and Cascade Clinical Research, Inc. [[NTD: name and date conflict. Memo M-3]].',
 '4. The Series A Preferred Stock Purchase Agreement, the Prior Investors\' Rights Agreement, the Prior Voting Agreement, and the Prior Right of First Refusal and Co-Sale Agreement, each as amended and restated by the Transaction Documents [[NTD: dates conflict (Sept. 22 vs. Nov. 12, 2021). Memo M-1]] (together, the "**Prior Investor Agreements**").',
 '5. The Transaction Documents, to the extent they are to be executed by the Company.',
]
for x in bl:
    para(d, x, indent=0.3, first=-0.3, align='j', after=3)

heading(d, 'Annex C — Required Consents and Waivers (Status at Closing)', before=8)
crow = [
 ['Pinnacle consent under Loan Agreement (SPA §§4.7, 5.1(j))', 'Pinnacle Consent dated June 8, 2025', 'OPEN — unsigned (Memo C-2)'],
 ['Stockholder approval of Restated Charter, including class and series votes (DGCL §242)', 'Stockholder Consent', 'OPEN (Memo C-1)'],
 ['Stockholder approval of Plan amendment', 'Stockholder Consent', 'OPEN (Memo H-5)'],
 ['Series B majority consent for Plan increase after filing (Restated Charter §4.2.6(a)(xi))', 'Series B written consent', 'OPEN (Memo H-5)'],
 ['Waivers of preemptive, first-refusal, and first-offer rights (Prior Investor Agreements; IRA §4.1)', 'Written waivers from each Major Investor', 'OPEN (Memo C-6)'],
 ['Election of Series B director (Restated Charter §4.2.4(b), (d))', 'Series B written consent after filing', 'OPEN (Memo H-3)'],
 ['Bad-actor questionnaires (Rule 506(d)) from covered persons', 'Questionnaires from the Company, its directors and officers, and each 20% holder', 'OPEN (Memo H-12)'],
 ['Form D and state notices (CA, MA, OR)', 'Filings', 'Post-Closing; calendar (Memo H-12)'],
]
table(d, ['Consent or waiver', 'Instrument', 'Status'], crow, [3.0, 2.0, 1.5], size=8.5)

heading(d, 'Annex D — Representations Material to Specified Opinions (Opinion Request §7(d))', before=8)
drows = [
 ['SPA §2.2(a)–(e) (capitalization; outstanding, reserved, and no other securities)', '3, 4, 10, 7(b)', 'Opinion 10 and 7(b) would be inaccurate, and the reservation opinion would fail, if the capitalization is wrong. Seed instrument and pool arithmetic unresolved (Memo C-5).'],
 ['SPA §2.2(f) (all holder consents obtained)', '3, 7', 'Inaccurate as of signing if the Stockholder Consent is not obtained (Memo C-1).'],
 ['SPA §2.3 (authorization; enforceability; validly issued shares)', '3, 4, 8', 'Opinion 3 and 4 depend on it.'],
 ['SPA §2.5 (no conflicts; Pinnacle; anti-dilution)', '5, 7(a), 7(c)', 'Opinion 5 and 7(a) would be affected by any inaccuracy in the Pinnacle or anti-dilution statements (Memo C-2, H-8).'],
 ['SPA §2.6 (litigation; threatened claims)', '5(d)', 'Opinion 5(d) relies on it. Series A holders\' concerns may be threatened claims (Memo H-7).'],
 ['SPA §2.14 (material contracts; Pinnacle; sublease)', '5(b), 7(a)', 'Opinion 5(b) is limited to Annex B and relies on the accuracy of §2.14 descriptions (Memo C-4, M-2).'],
 ['SPA §2.1 and §2.15 (qualifications)', '1', 'Opinion 1 would be inaccurate as to Oregon if the Company is required to qualify there (Memo C-3).'],
 ['SPA §2.16 (offering valid; no integration)', '9', 'Opinion 9 would be affected by any general solicitation or integrating offering.'],
 ['SPA §3.2, §3.4, §3.5, §3.6 (Purchaser representations)', '9', 'Opinion 9 is conditioned on these; they are given by each Purchaser severally.'],
 ['SPA §2.12 (employees; Plan authorized shares)', '7(b), 10(e)', 'Opinion 7(b) depends on the Plan share figure.'],
 ['SPA §2.8 (intellectual property schedule)', 'None (excluded from Section 5)', 'Not relied on for any opinion; reconciliation still required (Memo H-16).'],
 ['SPA §2.7 and §2.9 (no MAE; FDA/CRL)', 'None', 'Not relied on for any opinion (see §7(d) above; Memo C-9).'],
]
table(d, ['Representation', 'Opinion(s)', 'Effect of inaccuracy'], drows, [2.4, 1.1, 3.0], size=8.5)

d.save('/workspace/output/series-b-opinion-letter.docx')
print('saved')
