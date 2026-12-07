from lxml import etree
from redlib import *

tree = etree.parse('ira/word/document.xml')
body = tree.getroot().find(W + 'body')
P = body.findall('.//' + W + 'p')

def R(i, old, new):
    return replace(P[i], old, new)

def RA(i, old, new):
    return replace_all(P[i], old, new)

# ---------- Cover legend ----------
insert_before(P[0], "**Birchwood & Sato LLP comments of March 20, 2025 on Ridgeline Pryor draft of March 17, 2025. Company draft; subject to client review and further comment.**", like=P[16])

# ---------- Preamble and recitals ----------
R(21, "a true, correct, and complete copy of which is attached hereto as Exhibit B", "a copy of which is attached hereto as Exhibit B")
R(21, "the replacement thereof by this Agreement.",
  "the replacement thereof by this Agreement. Effective as of the closing under the Purchase Agreement, Sections 6.8 and 6.9 of the Prior Agreement are terminated and of no further force or effect, and the holders of a majority of the outstanding shares of Series A Preferred Stock (including Atlas Innovation Partners, L.P.) have consented to such termination and to the amendment and restatement of the Prior Agreement as set forth herein.")
R(23, "up to 5,090,909 shares", "up to [5,090,910] shares")
R(26, "rights of first refusal", "rights of first offer")

# ---------- Section 1 ----------
R(37, "Section 3.1(l)", "Section 3.7")
R(43, "thirty percent (30%)", "forty percent (40%)")
insert_after(P[45], '**1.13A "Restricted Key Employee"** means Marcus Ellison, Dr. Lena Voss, and any other person serving as Chief Executive Officer, Chief Technology Officer, Chief Operating Officer, or Chief Financial Officer of the Company at any time during the term of this Agreement.', like=P[45])
R(48, "at least 250,000 shares", "at least 500,000 shares")
R(49, "warrants, options, or any other debt instruments of the Company, whether now", "warrants, or options, whether now")
R(53, "underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities, and the costs",
  "and the costs")
R(53, "(selected by Holders holding a majority of the Registrable Securities being registered),",
  "(selected by Holders holding a majority of the Registrable Securities being registered, and not to exceed $[\u25cf] per registration),")
insert_after(P[53], '**1.21A "Selling Expenses"** means all underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities by a Holder, which shall be borne by the selling Holders in accordance with Section 3.4 and not by the Company.', like=P[53])
R(57, "designated by the Lead Investor, initially Derek Yoon",
  "designated by the holders of a majority of the outstanding shares of Series B Preferred Stock, voting as a separate class, initially Derek Yoon")
a = insert_after(P[57], '**1.26 "Competitive Business"** means the development, manufacture, marketing, or sale of autonomous agricultural robotics systems for weed management and crop maintenance in row-crop farming, and any other product or service that is directly competitive with a product or service offered, or under documented development, by the Company as of the applicable date of determination.', like=P[57])
insert_after(a, '**1.27 "Competitor"** means any person (other than the Company and its subsidiaries) that is engaged in a Competitive Business, together with its Affiliates.', like=P[57])

# ---------- Section 2 ----------
R(61, "audited by the Company's independent certified public accounting firm, Hargrove Accounting Group,",
  "audited by the Company's independent certified public accounting firm (currently Hargrove Accounting Group),")
R(61, " and any management letter delivered by such accounting firm in connection with such audit", "")
R(63, "unaudited monthly financial summaries of the Company for such month, including a comparison of actual results to the Company's annual operating plan and budget, and a brief narrative description of material variances.",
  "unaudited summary income statement and balance sheet of the Company for such month, in a form reasonably acceptable to the Board of Directors.")
R(64, "in form and substance reasonably acceptable to the Board of Directors", "as approved by the Board of Directors")
rewrite_after(P[65], "2.2 Additional Information Rights. ",
  "Each Major Investor shall be entitled, upon five (5) business days' written notice to the Company, to request reasonable access to such financial and operating information regarding the Company as is reasonably necessary for such Major Investor to monitor its investment in the Company; provided, however, that the Company shall not be required to disclose (a) trade secrets, source code, algorithms, engineering or design data, field-trial or performance data, manufacturing processes, or other proprietary technical information, (b) information subject to the attorney-client privilege or work-product protection, (c) information the disclosure of which would violate applicable law, any contractual obligation to a third party, or any obligation under a federal grant, contract, or funding agreement, or (d) information that the Board of Directors reasonably determines in good faith is competitively sensitive, in each case unless such Major Investor has executed a confidentiality agreement in form reasonably satisfactory to the Company and, in the case of clause (a), the Board of Directors has determined that disclosure is necessary to monitor such investment. The Company shall make its officers and key employees reasonably available at reasonable times and upon reasonable notice to discuss such information with any Major Investor, subject to the foregoing limitations.")
R(66, "upon reasonable advance notice to the Company",
  "upon not less than ten (10) business days' prior written notice to the Company, at such Major Investor's expense, and in a manner that does not unreasonably interfere with the Company's business operations (and provided that the Company shall not be required to provide access to any information described in clauses (a) through (d) of Section 2.2 unless such Major Investor has executed a confidentiality agreement reasonably satisfactory to the Company)")
R(66, " The Company shall provide such Major Investor with such additional information regarding the business and financial condition of the Company as such Major Investor may reasonably request.", "")
insert_after(P[66], '**2.3A Confidentiality.** Each Investor and Key Holder receiving information under this Section 2 shall hold such information in strict confidence and shall not disclose it to any third party (including any portfolio company, affiliate, co-investor, limited partner, or prospective transferee) without the Company\'s prior written consent, except (a) to such Investor\'s attorneys, accountants, and other professional advisors who are bound by duties of confidentiality and who need to know such information, (b) to its partners, members, and employees who need to know such information to monitor its investment in the Company and who are bound by confidentiality obligations no less protective than those set forth herein, or (c) as required by law, provided that the Investor gives the Company prompt written notice (to the extent legally permitted) and cooperates with the Company to obtain a protective order or other appropriate remedy. Each Investor shall use such information solely to monitor and manage its investment in the Company and shall, upon the Company\'s written request or upon termination of its rights under this Section 2, return or destroy all such information. Nothing in this Section 2.3A limits Sections 2.2 or 2.8.', like=P[66])
rewrite_after(P[67], "2.4 Board Observer Rights. ",
  "The Lead Investor shall have the right to designate one (1) observer (the \"Observer\") to attend meetings of the Board of Directors in a non-voting capacity, and Atlas Innovation Partners, L.P. shall have the right to designate one (1) observer on the same terms and subject to the same limitations (together with the Observer, each a \"Board Observer\"). Each Board Observer shall be entitled to receive copies of all notices and written materials provided to members of the Board of Directors at the same time and in the same manner as such materials are provided to directors, and to attend meetings of the Board of Directors; provided, however, that no Board Observer shall be entitled to (a) attend or participate in any executive session of the Board of Directors or of the non-investor or independent directors, (b) attend any portion of a meeting, or receive any materials, relating to matters subject to the attorney-client privilege or work-product protection, litigation or regulatory strategy, or any matter as to which the Board of Directors determines in good faith that the Board Observer's presence or receipt of information would create a conflict of interest or a risk of competitive harm, or (c) vote on any matter. Each Board Observer shall be bound by the confidentiality obligations set forth in Section 2.3A and shall execute such confidentiality undertaking as the Company may reasonably request. Each Board Observer shall serve at the pleasure of the designating Investor, which may replace its Board Observer upon written notice to the Company. The Company shall reimburse each Board Observer for reasonable and documented out-of-pocket travel expenses incurred in connection with attending meetings of the Board of Directors.")
rewrite_after(P[70], "2.7 Termination of Information Rights for Individual Holders. ",
  "The information rights of any Holder under this Section 2 shall terminate automatically, without notice, upon the earlier of (a) the date on which such Holder (together with its Affiliates) ceases to be a Major Investor, and (b) the date on which such Holder or any of its Affiliates becomes a Competitive Investor. \"Competitive Investor\" means any Holder (or any Affiliate of a Holder that controls, is controlled by, or is under common control with such Holder) that derives more than twenty-five percent (25%) of its consolidated annual revenue, determined by reference to its most recently completed fiscal year, from a Competitive Business. Following such termination, the Company shall have no obligation to provide any information under this Section 2 to such Holder.")
insert_after(P[70], '**2.8 Limitation on Disclosure to Competitors.** Notwithstanding anything in this Section 2 to the contrary, the Company shall not be obligated to provide information under Sections 2.1 through 2.3 to any Major Investor (or any Affiliate thereof) if the Board of Directors reasonably determines in good faith that such Major Investor (or any Affiliate thereof) is a Competitor or is an investor in, advisor to, or otherwise affiliated with a Competitor. The Company shall notify such Major Investor in writing of such determination and the reasonable basis therefor within ten (10) business days. Such Major Investor shall have thirty (30) days following receipt of such notice to cure the competitive concern to the reasonable satisfaction of the Board of Directors (including by establishing an information barrier or ethical wall reasonably satisfactory to the Board of Directors), and upon such cure the Company\'s obligations under this Section 2 shall be reinstated.', like=P[70])

# ---------- Section 3 ----------
R(74, "three (3) years after the date of this Agreement", "five (5) years after the date of this Agreement")
R(75, "no more than three (3) registrations", "no more than two (2) registrations")
R(75, "one of the three (3) demand registrations", "one of the two (2) demand registrations")
R(76, "within sixty (60) days of receipt", "within ninety (90) days of receipt")
R(77, "(ii) the Company has already effected three (3) registrations", "(ii) the Company has already effected two (2) registrations")
R(77, "more than two (2) times in any twelve (12)-month period", "more than one (1) time in any twelve (12)-month period")
R(82, "first, the Registrable Securities requested", "first, the securities the Company proposes to sell for its own account; second, the Registrable Securities requested")
R(82, "and second, any other securities", "and third, any other securities")
rewrite_after(P[85], "(l) Indemnification. ", "Indemnification in connection with any registration under this Section 3.1 shall be governed by Section 3.7.")
R(96, "For the avoidance of doubt, the Company shall bear all underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities in any registration effected pursuant to this Agreement.",
  "For the avoidance of doubt, all Selling Expenses (including underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities) shall be borne by the selling Holders, pro rata, and not by the Company.")
R(104, "to exercise their due diligence responsibility; and",
  "to exercise their due diligence responsibility, subject to the execution of a customary confidentiality agreement reasonably satisfactory to the Company and excluding any information subject to the attorney-client privilege; and")
R(108, "from and against any and all Damages caused by any untrue",
  "from and against any and all losses, claims, damages, liabilities, and expenses (including reasonable attorneys' fees) (collectively, \"Damages\") caused by any untrue")

# ---------- Section 4 ----------
R(113, "FIRST REFUSAL", "FIRST OFFER")
R(114, "4.1 Right of First Refusal.", "4.1 Right of First Offer.")
R(114, "the right of first refusal to purchase", "the right of first offer to purchase")
R(114, "its right of first refusal among", "its right of first offer among")
R(117, '"ROFR Notice"', '"ROFO Notice"')
RA(118, "ROFR Notice", "ROFO Notice")
R(119, "its right of first refusal in full", "its right of first offer in full")
R(121, "their rights of first refusal", "their rights of first offer")
R(125, "Purchase Agreement; and", "Purchase Agreement;")
R(126, "capital stock of the Company.", "capital stock of the Company;")
e_ = insert_after(P[126], "(e) shares of Common Stock, Preferred Stock, or other equity securities issued in connection with bona fide acquisitions, mergers, consolidations, strategic partnerships, joint ventures, or technology licensing arrangements approved by the Board of Directors, the primary purpose of which is not equity-capital raising;", like=P[126])
f_ = insert_after(e_, "(f) any non-convertible debt, equipment lease or financing, bank line of credit or term loan, commercial credit facility, or similar debt financing approved by the Board of Directors (including any warrant or other right to acquire equity securities issued to the lender or lessor in connection therewith), in each case the primary purpose of which is not equity-capital raising; and", like=P[126])
insert_after(f_, "(g) any grant, loan, subsidy, cooperative agreement, contract, or other funding from, or arrangement with, any federal, state, local, or foreign governmental or quasi-governmental agency or instrumentality (including the United States Department of Agriculture, the Department of Energy, the Department of Defense (including the Defense Advanced Research Projects Agency), and the National Science Foundation), including any Small Business Innovation Research (SBIR) or Small Business Technology Transfer (STTR) award, whether or not evidenced by an equity security.", like=P[126])
RA(127, "first refusal", "first offer")
R(127, "the earlier of (a) the closing of a Qualified IPO or (b) five (5) years after the date of this Agreement.",
  "the earliest of (a) immediately prior to the closing of a Qualified IPO, (b) five (5) years after the date of this Agreement, or (c) with respect to any Major Investor, the date on which such Major Investor (together with its Affiliates) ceases to hold at least 500,000 shares of Preferred Stock (as adjusted for stock splits, stock dividends, combinations, recapitalizations, or similar events).")

# ---------- Section 5 ----------
R(130, "at least Five Million Dollars ($5,000,000) per occurrence", "at least [Two Million Dollars ($2,000,000)] per occurrence")
R(130, "(b) general commercial liability insurance in an amount of at least Three Million Dollars ($3,000,000) per occurrence and in the aggregate.",
  "[(b) general commercial liability insurance in such amounts as the Board of Directors determines are customary for a company of the Company's size and stage.]")
R(131, "without the prior approval of the Board of Directors.",
  "without the prior approval of the Board of Directors. Notwithstanding the foregoing, no such agreement shall require any employee to assign any invention that qualifies for exclusion under California Labor Code Section 2870 (or any analogous law of another jurisdiction), and nothing in this Section 5.2 shall require any person to comply with any non-competition covenant that is void or unenforceable under applicable law.")
rewrite_after(P[133], "(a) ",
  "If any Major Investor (an \"Eligible Investor\") fails to purchase such Eligible Investor's full Pro Rata Share (as defined in Section 4.2) of the New Securities offered to it in any Qualified Financing (as defined below), then all shares of Preferred Stock held by such Eligible Investor shall, without further action by the Company or such Eligible Investor, automatically convert into an equal number of shares of Common Stock, effective upon the closing of such Qualified Financing.")
for i in range(134, 142):
    delete_para(P[i])
rewrite_after(P[143], "(d) ",
  "The conversion described in this Section 5.3 shall be the sole and exclusive remedy of the Company and the Investors for any failure by an Eligible Investor to purchase its full Pro Rata Share, and no Eligible Investor shall be subject to any other penalty, forfeiture, or adverse consequence as a result thereof. The Company and each Eligible Investor shall take all actions reasonably necessary to effect such conversion in accordance with the Restated Certificate.")
R(144, "into Shadow Preferred Stock pursuant", "into Common Stock pursuant")
R(149, "designated by the Lead Investor, initially Derek Yoon",
  "designated by the holders of a majority of the outstanding shares of Series B Preferred Stock, voting as a separate class, initially Derek Yoon")
R(153, '(the "Equity Incentive Plan")', '(the "[2020] Equity Incentive Plan")')
R(153, "Two Million Six Hundred Thousand (2,600,000) shares", "[Two Million Six Hundred Thousand (2,600,000)] shares")
R(153, "Two Million One Hundred Thousand (2,100,000) shares have been granted", "[Two Million One Hundred Thousand (2,100,000)] shares have been granted")
R(153, "Five Hundred Thousand (500,000) shares remain available", "[Five Hundred Thousand (500,000)] shares remain available")
R(153, "above 2,600,000 shares shall require the approval of the Board of Directors, including the affirmative vote of the Series A Director and the Series B Director.",
  "above [2,600,000] shares shall require the approval of the Board of Directors, including the affirmative vote of the Series A Director and the Series B Director. [The Company expects to seek an increase in the share reserve under the Equity Incentive Plan to [\u25cf] shares in connection with the Closing, subject to approval by the Board of Directors and the stockholders of the Company.] **[NTD: Share figures in this Section 5.5 and in Exhibit A to be confirmed against the Company's final capitalization table prior to execution.]**")

# ---------- Section 6 ----------
R(159, "fifty-five percent (55%)", "[sixty-six and two-thirds percent (66\u2154%)]")
R(159, 'approve a Deemed Liquidation Event (a "Drag-Along Sale"), then',
  'and the holders of a majority of the then-outstanding shares of Common Stock, voting as a separate class, approve a Deemed Liquidation Event (a "Drag-Along Sale"), then')
rewrite_after(P[164], "(b) Price Floor. ",
  "The obligations of the stockholders under Section 6.2(a) shall be conditioned upon (i) the Drag-Along Sale providing for per-share consideration payable to holders of Series B Preferred Stock (on an as-converted basis) of at least the greater of (A) three times (3.0x) the original issue price per share of the Series B Preferred Stock (i.e., $16.50 per share) and (B) the amount per share that implies an aggregate equity value of the Company of at least One Hundred Fifty Million Dollars ($150,000,000), in each case as adjusted for stock splits, stock dividends, combinations, recapitalizations, or similar events; and (ii) all holders of capital stock of the Company receiving the same form and amount of consideration per share on an as-converted basis, subject only to the liquidation preferences set forth in the Restated Certificate.")
insert_after(P[165], "**(d) Procedural Protections.** Not less than thirty (30) days before the consummation of any Drag-Along Sale, the Electing Holders shall deliver written notice to each other holder of capital stock describing the material terms thereof. No holder of capital stock shall be required in connection with a Drag-Along Sale to (i) make any representation or warranty other than as to such holder's own title to, and authority to transfer, its shares; (ii) bear any indemnification obligation, escrow, holdback, or other contingent consideration except on a pro rata basis and in no event in excess of the consideration actually received by such holder; or (iii) agree to any non-competition, non-solicitation, or other restrictive covenant, except to the extent such covenant applies equally to all holders of the same class of capital stock.", like=P[165])
R(167, ", or such other person as may be designated by the Electing Holders", "")
R(168, "shall not exceed the aggregate proceeds received by such holder in the Drag-Along Sale.",
  "shall not exceed the aggregate proceeds received by such holder in the Drag-Along Sale; and provided further that no holder shall be liable for any breach of representation, warranty, or covenant made by the Company or by any other holder.")
R(172, "the date of the final prospectus relating to such IPO", "the effective date of the registration statement relating to such IPO")
R(172, "three hundred sixty (360) days from the date of the final prospectus", "one hundred eighty (180) days following the effective date of such registration statement")
rewrite_after(P[175], "(b) ",
  "This Section 6.5 shall apply only to the Key Holders, each Investor, and each other holder of capital stock of the Company (including Common Stock issued upon conversion of Preferred Stock or upon exercise of options) who holds one percent (1%) or more of the Company's outstanding capital stock on an as-converted basis. This Section 6.5 shall not apply to any other holder of Common Stock or to any holder of options or other rights to acquire Common Stock, except as provided in the Company's equity incentive plan or applicable award agreements.")

# ---------- Section 7 ----------
rewrite_after(P[184], "7.4 Most Favored Nation. ",
  "Following the closing of the transactions contemplated by the Purchase Agreement and prior to the earliest of (a) the closing of a Qualified IPO, (b) the closing of a Deemed Liquidation Event, and (c) the third (3rd) anniversary of such closing, if the Company issues shares of Preferred Stock for cash in a subsequent equity financing to any investor that is not a party to this Agreement and grants to such investor registration rights or information rights that are more favorable in any material respect than the corresponding rights granted to the Major Investors under Sections 2 and 3 of this Agreement, then the Company shall promptly (and in any event within ten (10) business days after the closing of such financing) notify each Major Investor of the existence and material terms of such more favorable rights. Each Major Investor may elect, by written notice delivered to the Company within thirty (30) days after receipt of such notice, to receive the benefit of such more favorable registration or information rights, in which case the Parties shall promptly amend this Agreement to so provide. This Section 7.4 shall not extend to, and no Major Investor shall be entitled to receive, any board, board observer, voting, protective, consent, or other governance rights, any liquidation, dividend, anti-dilution, redemption, or other economic rights, or any rights granted to employees, consultants, directors, lenders, lessors, strategic partners, or governmental bodies, and shall not apply to the securities described in Section 4.4 (which are not New Securities) or to any agreement entered into in connection with any of the foregoing.")
delete_para(P[185])
insert_after(P[185], "**7.5 [Reserved.]**", like=P[184])

# ---------- Section 8 ----------
R(189, "Each Key Employee (as defined in Section 1.13) agrees", "Each Key Employee (as defined in Section 1.13) agrees")
R(189, "twenty-four (24) months", "twelve (12) months")
RA(189, "such Key Employee", "such Restricted Key Employee")
R(189, "Each Key Employee (as defined in Section 1.13)", "Each Restricted Key Employee (as defined in Section 1.13A)")
R(190, 'any field related to agricultural technology, robotics, or automation (collectively, "Competitive Activities"), anywhere in the world;',
  'a Competitive Business (collectively, "Competitive Activities") in the United States;')
R(195, "eighteen (18) months", "twelve (12) months")
R(196, "the Company and/or any Investor shall be entitled", "the Company shall be entitled")
insert_after(P[196], "**8.4 California and Other Limitations.** Notwithstanding anything to the contrary in this Agreement, this Section 8 shall not apply to any Key Employee to the extent that enforcement of this Section 8 would be prohibited by the laws of the state in which such Key Employee primarily performs services for the Company or resides, including California Business and Professions Code Sections 16600 through 16600.5 and, where applicable, California Labor Code Section 925. The Company shall not enforce, or attempt to enforce, any covenant in Section 8.1 against any Key Employee who primarily resides or performs services in the State of California. The covenants in Section 8.2 shall apply only to the extent enforceable under applicable law.", like=P[196])

# ---------- Section 9 ----------
R(200, "The Company represents and warrants that:",
  "Except as set forth in the Disclosure Schedule (including with respect to the Government Rights, as defined in Section 9.2(f)), the Company represents and warrants that:")
R(202, "all such Intellectual Property is free", "all such Intellectual Property (other than the Government Rights) is free")
R(203, "no Intellectual Property of the Company is subject", "no Intellectual Property of the Company (other than the Government Rights) is subject")
pf = insert_after(P[205], '(f) For purposes of this Section 9.2, "Government Rights" means the rights retained by the United States government with respect to inventions conceived or first actually reduced to practice in the performance of work under federal funding agreements, including the nonexclusive, nontransferable, irrevocable, paid-up license set forth in 35 U.S.C. \u00a7 202(c)(4), the march-in rights set forth in 35 U.S.C. \u00a7 203, and the other rights and obligations under 35 U.S.C. \u00a7\u00a7 200\u2013212 and 37 C.F.R. Part 401, in each case solely with respect to Intellectual Property developed in whole or in part with funding under the USDA Small Business Innovation Research Phase II grant awarded to the Company on June 15, 2023 (in the amount of $1,150,000), or under any other federal grant, contract, cooperative agreement, or funding agreement entered into by the Company, as more particularly described on Schedule 9.2 (which shall identify, by project name, grant or contract number, and description, the subject inventions and the nature of the government\'s retained rights). **[NTD: Company to prepare Schedule 9.2 from the grant file.]**', like=P[205])
insert_after(pf, "(g) Nothing in this Agreement shall require the Company to take, or refrain from taking, any action that would violate the terms of any federal funding agreement, the Bayh-Dole Act (35 U.S.C. \u00a7\u00a7 200\u2013212), or any federal invention-reporting, disclosure, or confidentiality requirement, and the Company's compliance with any such requirement shall not constitute a breach of this Agreement.", like=P[205])
R(207, "The execution, delivery, and performance of this Agreement by the Company do not and will not",
  "Except as set forth in the Disclosure Schedule (including the change-of-control provisions, if any, of the distribution agreement between the Company and Prairieview Equipment Co. dated August 22, 2024), the execution, delivery, and performance of this Agreement by the Company do not and will not")
insert_after(P[208], "**9.6 Disclosure Schedule; Limitations.** The representations and warranties in this Section 9 are made as of the date hereof and as of the closing under the Purchase Agreement, are qualified in their entirety by the disclosure schedule delivered by the Company in connection with the Purchase Agreement (the \"Disclosure Schedule\"), and shall be subject to the survival periods, limitations, and remedies set forth in the Purchase Agreement, which shall be the sole and exclusive remedy of the Investors with respect thereto. Nothing in this Section 9 shall create any obligation of indemnification or any right to damages independent of the Purchase Agreement.", like=P[208])

# ---------- Section 10 ----------
R(211, "acquires at least 250,000 shares of Registrable Securities", "acquires at least 500,000 shares of Registrable Securities")
R(211, "provided that such transferee agrees in writing",
  "provided that such transferee (i) is not a Competitor, (ii) is the subject of prior written notice of such assignment delivered to the Company, and (iii) agrees in writing")
R(213, "(a) the Company and (b) the holders of a majority of the Registrable Securities then outstanding.",
  "(a) the Company, (b) the holders of a majority of the outstanding shares of Series A Preferred Stock, voting as a separate class, (c) the holders of a majority of the outstanding shares of Series B Preferred Stock, voting as a separate class, and (d) in the case of any amendment, waiver, or modification of Section 6 or Section 8, each Key Holder adversely affected thereby.")
R(237, "Section 3 (Registration Rights) shall survive the termination of this Agreement and shall remain in full force and effect until the earlier of the date on which all Registrable Securities have been sold or may be sold freely without registration under Rule 144 without volume limitations",
  "the registration rights under Section 3 (Registration Rights) shall terminate with respect to any Holder upon the earliest of (A) the fifth (5th) anniversary of the effective date of the registration statement relating to a Qualified IPO, (B) the date on which such Holder is able to sell all of its Registrable Securities in any ninety (90) day period under Rule 144 without limitation as to volume or manner of sale, and (C) the dissolution, liquidation, or winding up of the Company")

# ---------- Signature pages ----------
R(258, "SERIES A LEAD INVESTOR:", "SERIES A LEAD INVESTOR AND HOLDER OF A MAJORITY OF THE SERIES A PREFERRED STOCK (INCLUDING FOR PURPOSES OF THE CONSENTS SET FORTH IN THE RECITALS AND SECTION 10.3):")
insert_after(P[278], "**[NTD: Holders of Series A Preferred Stock other than Atlas Innovation Partners, L.P. are not parties to this draft. Ridgeline Pryor to confirm the mechanism by which such holders will be bound, including the amendment procedures of Section 6.4 of the Prior Agreement.]**", like=P[278])

# ---------- Exhibit A ----------
insert_after(P[331], "**[NTD: Summary capitalization to be conformed to the Company's final capitalization table prior to execution.]**", like=P[331])
R(303, "1200 Post Oak Boulevard, Suite 1100, Houston, TX 77056", "[525 University Avenue, Suite 400, Palo Alto, CA 94301]")
R(304, "4,318,182 (Series A) + 727,273 (Series B) = 5,045,455 total", "2,175,000 (Series A) + 727,273 (Series B) = 2,902,273 total")
R(337, "1,000,000", "[4,100,000]")
R(345, "2,100,000", "[2,100,000]")
R(347, "500,000", "[500,000]")
R(349, "21,409,092", "[\u25cf]")

# ---------- Exhibit B ----------
R(354, "a true, correct, and complete copy of the Investors' Rights Agreement", "a copy of the Investors' Rights Agreement")
R(357, "500,000 shares of Preferred Stock (compared to 250,000 shares in this Agreement).",
  "500,000 shares of Series A Preferred Stock (or equivalent Common Stock) (compared to 500,000 shares of Preferred Stock in this Agreement).")
R(358, "(compared to three (3) in this Agreement)", "(compared to two (2) in this Agreement)")
rewrite_after(P[359], "Section 6.8): ",
  "Automatic extension to the Series A Investors of any rights more favorable in any material respect granted to any subsequent investor in a subsequent equity financing, until the earlier of a Qualified IPO or the conversion of all Series A Preferred Stock. Sections 6.8 and 6.9 of the Prior Agreement are terminated effective as of the closing, as provided in the Recitals and Section 10.5.")
R(360, "(compared to two (2) observers for the Lead Investor under this Agreement)",
  "(compared to one (1) observer for the Lead Investor and one (1) observer for Atlas Innovation Partners, L.P. under Section 2.4 of this Agreement)")
R(362, "[Full text of Prior Agreement attached]", "[Executed copy of Prior Agreement to be attached prior to execution.]")

# ---------- write back ----------
tree.write('ira/word/document.xml', xml_declaration=True, encoding='UTF-8', standalone=True)
print('edits applied; ins/del count:',
      len(list(tree.getroot().iter(W+'ins'))), len(list(tree.getroot().iter(W+'del'))))
