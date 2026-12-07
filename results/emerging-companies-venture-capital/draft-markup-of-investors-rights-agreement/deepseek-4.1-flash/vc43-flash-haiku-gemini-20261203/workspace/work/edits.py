# -*- coding: utf-8 -*-
"""Map paragraph index -> list of (old, new) replacements for the Company markup."""

EDITS = {}

# ---- Section 1: Definitions ----
# 1.13 Key Employee: narrow to C-suite (playbook VIII.D)
EDITS[45] = [(
    "means any officer, director, co-founder, or employee of the Company holding the title of Vice President or above, in each case, whether now serving or hereafter appointed to such position during the term of this Agreement.",
    "means Marcus Ellison (Chief Executive Officer) and Dr. Lena Voss (Chief Technology Officer), and any other individual holding the title of Chief Executive Officer, Chief Technology Officer, Chief Operating Officer, or Chief Financial Officer of the Company, in each case, whether now serving or hereafter appointed to such position during the term of this Agreement. For the avoidance of doubt, employees holding the title of Vice President or below shall not constitute Key Employees for purposes of this Agreement."
)]

# 1.16 Major Investor: 250,000 -> 500,000 (playbook III.B)
EDITS[48] = [(
    "holds at least 250,000 shares of Preferred Stock",
    "holds at least 500,000 shares of Preferred Stock"
)]

# 1.17 New Securities: remove "any other debt instruments" (playbook V.B)
EDITS[49] = [(
    "means any shares of capital stock, convertible debt, simple agreements for future equity (\"SAFEs\"), warrants, options, or any other debt instruments of the Company, whether now or hereafter authorized, and rights, options, or warrants to purchase any of the foregoing, and securities of any type convertible into or exchangeable for any of the foregoing.",
    "means any equity securities of the Company, whether now or hereafter authorized, including shares of capital stock, convertible debt, simple agreements for future equity (\"SAFEs\"), warrants, options, and securities of any type convertible into or exchangeable for any of the foregoing, and rights, options, or warrants to purchase any of the foregoing; provided, however, that \"New Securities\" shall not include any Excluded Securities set forth in Section 4.4. For the avoidance of doubt, \"New Securities\" shall not include any indebtedness for borrowed money, bank credit facilities, equipment loans or leases, or other commercial debt instruments that are not convertible into or exchangeable for equity securities of the Company."
)]

# 1.21 Registration Expenses: remove underwriting discounts/selling commissions/stock transfer taxes (playbook II.A)
EDITS[53] = [(
    "the expenses of the Company's independent auditor, Hargrove Accounting Group, underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities, and the costs and expenses of the Company in connection with any road show or investor presentations.",
    "the expenses of the Company's independent auditor, Hargrove Accounting Group, and the costs and expenses of the Company in connection with any road show or investor presentations. \"Registration Expenses\" shall exclude Selling Expenses, which means all underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities by a Holder, all of which shall be borne by the selling Holders."
)]

# ---- Section 2: Information Rights ----
# 2.2 Additional Information Rights: narrow scope, remove "technical" (playbook III.A)
EDITS[65] = [(
    "Each Major Investor shall be entitled to receive, upon five (5) business days' written notice to the Company, access to all financial, operating, strategic, and technical information of the Company as such Major Investor may reasonably request. The Company shall make its officers and key employees available at reasonable times and upon reasonable notice to discuss such information with any Major Investor. The Company shall not unreasonably withhold, delay, or condition any such access or availability.",
    "Each Major Investor shall be entitled to receive, upon ten (10) business days' written notice to the Company, access to such financial and operating information of the Company as is reasonably necessary for such Major Investor to monitor and manage its investment in the Company, in each case subject to the confidentiality obligations set forth in Section 2.8 and the competitive-information limitations set forth in Section 2.9. The Company shall make its officers available at reasonable times and upon reasonable notice to discuss such information with any Major Investor. The Company shall not unreasonably withhold, delay, or condition any such access or availability; provided, however, that the Company shall not be required to provide any Major Investor with access to technical information, trade secrets, source code, algorithms, field-trial data, hardware specifications, manufacturing processes, or other competitively sensitive information."
)]

# 2.4 Board Observer Rights: two -> one observer; exclude executive sessions/privileged (playbook IV)
EDITS[67] = [(
    "The Lead Investor shall have the right to designate up to two (2) observers (each, an \"Observer\") to attend all meetings of the Board of Directors. Each Observer shall be entitled to full access to all materials provided to members of the Board of Directors and the right to participate in all discussions at meetings of the Board of Directors, including executive sessions. The Company shall provide each Observer with notice of all regular and special meetings of the Board of Directors and copies of all materials distributed to members of the Board of Directors at the same time and in the same manner as such notice and materials are provided to directors. Observers shall not be entitled to vote on any matter submitted to the Board of Directors for approval, but shall be permitted to attend and speak at all sessions of the Board of Directors, including executive sessions involving personnel matters, compensation discussions, litigation strategy, fundraising plans, or other sensitive topics. Each Observer shall serve at the pleasure of the Lead Investor and may be replaced by the Lead Investor at any time upon written notice to the Company. The Company shall reimburse each Observer for reasonable out-of-pocket travel expenses incurred in connection with attending meetings of the Board of Directors.",
    "The Lead Investor shall have the right to designate one (1) observer (the \"Observer\") to attend meetings of the Board of Directors in a non-voting, observer capacity. The Observer shall be entitled to receive copies of all materials provided to members of the Board of Directors at the same time and in the same manner as such materials are provided to directors. The Observer shall not be entitled to vote on any matter submitted to the Board of Directors for approval. Notwithstanding the foregoing, the Company shall be entitled to exclude the Observer from (i) any executive session of the Board of Directors, (ii) any portion of a meeting or discussion involving matters protected by the attorney-client privilege or the work product doctrine, (iii) any discussion of personnel matters, compensation, litigation strategy, or other sensitive topics where the Board determines in good faith that the Observer's presence would be inappropriate, and (iv) any discussion in which the Observer or the Lead Investor has a conflict of interest, as determined in good faith by the Board of Directors. The Observer shall hold in confidence all information received in such capacity and shall be subject to the confidentiality provisions set forth in Section 2.8. The Observer shall serve at the pleasure of the Lead Investor and may be replaced by the Lead Investor at any time upon written notice to the Company. The Company shall reimburse the Observer for reasonable out-of-pocket travel expenses incurred in connection with attending meetings of the Board of Directors."
)]

# 2.5 Termination of Covenants: add competitor trigger (playbook III.D)
EDITS[68] = [(
    "shall terminate and be of no further force or effect upon the earliest of: (a) the closing of a Qualified IPO; or (b) the date on which the Company first becomes subject to the periodic reporting requirements of Section 13 or Section 15(d) of the Exchange Act.",
    "shall terminate and be of no further force or effect upon the earliest of: (a) the closing of a Qualified IPO; (b) the date on which the Company first becomes subject to the periodic reporting requirements of Section 13 or Section 15(d) of the Exchange Act; or (c) with respect to any Major Investor, the date on which such Major Investor (or any entity controlling, controlled by, or under common control with such Major Investor) becomes a Competitor (as defined in Section 2.9)."
)]

# 2.7 Termination of Information Rights for Individual Holders: revise
EDITS[70] = [(
    "The information rights of any Holder under this Section 2 shall terminate only upon such Holder's sale or other disposition of one hundred percent (100%) of its Registrable Securities. For the avoidance of doubt, so long as a Holder retains any Registrable Securities, such Holder shall continue to be entitled to the full benefit of all information rights set forth in this Section 2, regardless of the number of Registrable Securities retained.",
    "The information rights of any Holder under this Section 2 shall terminate upon the earliest of: (a) such Holder's sale or other disposition of one hundred percent (100%) of its Registrable Securities; (b) such Holder (together with its Affiliates) ceasing to hold at least 500,000 shares of Preferred Stock (or an equivalent number of shares of Common Stock issuable upon conversion thereof, as adjusted for stock splits, stock dividends, combinations, recapitalizations, or similar events); or (c) such Holder becoming a Competitor (as defined in Section 2.9)."
)]

# ---- Section 3: Registration Rights ----
# 3.1(b) Number of Demand Registrations: three -> two
EDITS[75] = [(
    "The Company shall be obligated to effect no more than three (3) registrations on Form S-1 pursuant to this Section 3.1. A registration shall not be counted as one of the three (3) demand registrations permitted under this Section 3.1 unless",
    "The Company shall be obligated to effect no more than two (2) registrations on Form S-1 pursuant to this Section 3.1. A registration shall not be counted as one of the two (2) demand registrations permitted under this Section 3.1 unless"
)]

# 3.1(d)(ii): three -> two
EDITS[77] = [(
    "the Company has already effected three (3) registrations pursuant to this Section 3.1 that have been counted as demand registrations hereunder",
    "the Company has already effected two (2) registrations pursuant to this Section 3.1 that have been counted as demand registrations hereunder"
)]

# 3.4 Expenses of Registration: shift selling expenses to holders
EDITS[96] = [(
    "All Registration Expenses (as defined in Section 1.21) incurred in connection with any registration, qualification, or compliance pursuant to this Section 3 shall be borne by the Company. For the avoidance of doubt, the Company shall bear all underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities in any registration effected pursuant to this Agreement. The foregoing obligation of the Company to bear Registration Expenses shall apply regardless of whether the registration statement is declared effective or the offering is consummated.",
    "All Registration Expenses (as defined in Section 1.21) incurred in connection with any registration, qualification, or compliance pursuant to this Section 3 shall be borne by the Company. All Selling Expenses, including all underwriting discounts, selling commissions, and stock transfer taxes applicable to the sale of Registrable Securities, shall be borne by the selling Holders pro rata on the basis of the number of Registrable Securities so registered. The foregoing obligation of the Company to bear Registration Expenses shall apply regardless of whether the registration statement is declared effective or the offering is consummated."
)]

# ---- Section 4: Right of First Refusal ----
# 4.4 Excluded Securities: add bank debt, equipment financing, government grants
EDITS[126] = [(
    "(d) shares of capital stock or other securities issued in connection with any stock split, stock dividend, combination, recapitalization, reclassification, or similar event affecting the capital stock of the Company.",
    "(d) shares of capital stock or other securities issued in connection with any stock split, stock dividend, combination, recapitalization, reclassification, or similar event affecting the capital stock of the Company; (e) shares of capital stock or other securities issued in connection with any bona fide bank lending, equipment leasing or financing, commercial credit facility, or other indebtedness for borrowed money that is not convertible into or exchangeable for equity securities of the Company, in each case approved by the Board of Directors, including any warrant coverage issued to commercial lenders or equipment lessors in connection with such transactions; (f) shares of capital stock or other securities issued in connection with any bona fide strategic partnership, joint venture, technology licensing arrangement, or acquisition, merger, or consolidation approved by the Board of Directors, where the primary purpose of such issuance is not equity-capital raising; and (g) shares of capital stock or other securities issued in connection with any government grant, contract, award, or similar governmental or quasi-governmental arrangement (including any USDA, DOE, NSF, or DARPA program), or any instrument issued in connection therewith."
)]

# ---- Section 5: Additional Covenants ----
# 5.3 Pay-to-Play: replace Shadow Preferred with Common conversion
EDITS[133] = [(
    "If any Investor holding Preferred Stock (an \"Eligible Investor\") fails to purchase such Eligible Investor's full Pro Rata Share (as defined in Section 4.2) in any Qualified Financing (as defined below), all shares of Preferred Stock held by such Eligible Investor shall, without further action by the Company or such Eligible Investor, automatically convert into a new class of preferred stock designated as \"Shadow Preferred Stock,\" with the rights, preferences, and privileges set forth in paragraph (b) below.",
    "If any Investor holding Preferred Stock (an \"Eligible Investor\") fails to purchase such Eligible Investor's full Pro Rata Share (as defined in Section 4.2) in any Qualified Financing (as defined below), all shares of Preferred Stock held by such Eligible Investor shall, without further action by the Company or such Eligible Investor, automatically convert into shares of Common Stock at the then-applicable conversion rate for such series of Preferred Stock, effective upon the closing of such Qualified Financing."
)]

EDITS[134] = [(
    "Shadow Preferred Stock shall have the following rights, preferences, and privileges:",
    "Upon conversion pursuant to paragraph (a) above, the shares of Common Stock issued to such Eligible Investor shall have the rights, preferences, and privileges of Common Stock under the Restated Certificate, and such Eligible Investor shall have no further rights, preferences, or privileges with respect to the converted shares other than those applicable to holders of Common Stock generally, including:"
)]

EDITS[135] = [(
    "(i) a liquidation preference equal to the original issue price per share of the series of Preferred Stock from which such Shadow Preferred Stock was converted (i.e., $2.20 per share for Shadow Preferred Stock converted from Series A Preferred Stock, or $5.50 per share for Shadow Preferred Stock converted from Series B Preferred Stock), payable prior to any distributions to holders of Common Stock but junior to all shares of Preferred Stock that have not been converted into Shadow Preferred Stock;",
    "(i) no liquidation preference, and such shares shall rank pari passu with all other shares of Common Stock in the event of any liquidation, dissolution, or winding up of the Company;"
)]

EDITS[136] = [(
    "(ii) no voting rights, neither on an as-converted basis nor as a separate class, except as required by applicable law;",
    "(ii) voting rights on an as-converted basis, voting together with the Common Stock as a single class, as provided in the Restated Certificate;"
)]

EDITS[137] = [(
    "(iii) no information rights under Section 2 of this Agreement;",
    "(iii) no information rights under Section 2 of this Agreement;"
)]

EDITS[138] = [(
    "(iv) no anti-dilution protection of any kind, including no weighted-average or full-ratchet anti-dilution adjustment;",
    "(iv) no anti-dilution protection of any kind, including no weighted-average or full-ratchet anti-dilution adjustment;"
)]

EDITS[139] = [(
    "(v) no right of first refusal under Section 4 of this Agreement;",
    "(v) no right of first refusal under Section 4 of this Agreement;"
)]

EDITS[140] = [(
    "(vi) no registration rights under Section 3 of this Agreement; and",
    "(vi) no registration rights under Section 3 of this Agreement; and"
)]

EDITS[141] = [(
    "(vii) no protective provisions, consent rights, or approval rights of any kind, except as required by applicable law.",
    "(vii) no protective provisions, consent rights, or approval rights of any kind, except as required by applicable law."
)]

EDITS[143] = [(
    "The Company's Restated Certificate shall authorize such number of shares of Shadow Preferred Stock as may be necessary to effect the conversion described in this Section 5.3, and the Company shall take all corporate actions reasonably necessary to create and authorize such class of Shadow Preferred Stock, including amending the Restated Certificate to the extent required.",
    "The Company shall take all corporate actions reasonably necessary to effect the conversion described in this Section 5.3, including reserving a sufficient number of shares of Common Stock for issuance upon such conversion. For the avoidance of doubt, no new class or series of capital stock shall be created in connection with this Section 5.3, and the Company shall not be required to amend the Restated Certificate to authorize any such new class or series."
)]

EDITS[144] = [(
    "Each Eligible Investor acknowledges and agrees that the conversion of Preferred Stock into Shadow Preferred Stock pursuant to this Section 5.3 shall occur automatically upon the closing of a Qualified Financing in which such Eligible Investor fails to purchase its full Pro Rata Share, without any further action, notice, or consent of such Eligible Investor, and each Eligible Investor hereby irrevocably consents to such automatic conversion.",
    "Each Eligible Investor acknowledges and agrees that the conversion of Preferred Stock into Common Stock pursuant to this Section 5.3 shall occur automatically upon the closing of a Qualified Financing in which such Eligible Investor fails to purchase its full Pro Rata Share, without any further action, notice, or consent of such Eligible Investor, and each Eligible Investor hereby irrevocably consents to such automatic conversion."
)]

# ---- Section 6: Drag-Along; Lock-Up ----
# 6.2(a): add separate Common vote
EDITS[159] = [(
    "If holders of at least fifty-five percent (55%) of the then-outstanding shares of Preferred Stock (voting together as a single class on an as-converted basis) (the \"Electing Holders\") approve a Deemed Liquidation Event (a \"Drag-Along Sale\"), then all other holders of Preferred Stock and Common Stock (including the Key Holders) shall be required, to the fullest extent permitted by law, to:",
    "If (i) holders of at least sixty percent (60%) of the then-outstanding shares of Preferred Stock (voting together as a single class on an as-converted basis) and (ii) the holders of a majority of the then-outstanding shares of Common Stock (voting as a separate class) (collectively, the \"Electing Holders\") each approve a Deemed Liquidation Event (a \"Drag-Along Sale\"), then all other holders of Preferred Stock and Common Stock (including the Key Holders) shall be required, to the fullest extent permitted by law, to:"
)]

# 6.2(b) Price Floor: 1.0x -> 3.0x / $150M
EDITS[164] = [(
    "The obligations of the stockholders under Section 6.2(a) shall be conditioned upon the Drag-Along Sale providing for per-share consideration payable to holders of Preferred Stock (on an as-converted basis) equal to at least one and zero-tenths times (1.0x) the original issue price per share of the series of Preferred Stock held by the Electing Holders (as adjusted for stock splits, stock dividends, combinations, recapitalizations, or similar events).",
    "The obligations of the stockholders under Section 6.2(a) shall be conditioned upon the Drag-Along Sale providing for per-share consideration payable to holders of Preferred Stock (on an as-converted basis) equal to at least the greater of (i) three and zero-tenths times (3.0x) the original issue price per share of the series of Preferred Stock held by the Electing Holders (as adjusted for stock splits, stock dividends, combinations, recapitalizations, or similar events) and (ii) an amount reflecting an implied aggregate equity valuation of the Company of at least One Hundred Fifty Million Dollars ($150,000,000)."
)]

# 6.5(a) Lock-Up: 360 -> 180 days
EDITS[172] = [(
    "which period shall not exceed three hundred sixty (360) days from the date of the final prospectus",
    "which period shall not exceed one hundred eighty (180) days from the date of the final prospectus"
)]

# 6.5(b): limit to >=1% holders
EDITS[175] = [(
    "This Section 6.5 shall apply to all shareholders of the Company, including the Key Holders, each Investor, each holder of Common Stock, and each holder of options, warrants, or other rights to acquire Common Stock, regardless of the number of shares held by such person.",
    "This Section 6.5 shall apply only to holders of one percent (1%) or more of the Company's outstanding shares of capital stock (on an as-converted basis), including the Key Holders and each Investor that holds such threshold, and shall not apply to any holder of less than one percent (1%) of the Company's outstanding shares of capital stock (on an as-converted basis)."
)]

# ---- Section 7: Miscellaneous Investor Protections ----
# 7.4 MNFN: narrow to registration/info rights + sunset
EDITS[184] = [(
    "If the Company hereafter enters into any agreement with any holder of equity securities of the Company (including in connection with a future financing round) that provides such holder with rights, preferences, privileges, or protections that are more favorable in any material respect than the rights, preferences, privileges, or protections granted to the Investors hereunder, then the Company shall promptly (and in any event within ten (10) business days of the execution of such agreement) notify each Major Investor of the existence and terms of such more favorable rights, and shall offer to amend this Agreement to provide each Major Investor with such more favorable terms. The foregoing shall apply to any economic rights, governance rights, information rights, registration rights, or other contractual rights granted to any future investor, including but not limited to anti-dilution protections, liquidation preferences, board designation rights, consent rights, and redemption rights. Each Major Investor shall have thirty (30) days after receipt of such notice to elect to receive the benefit of such more favorable terms by written notice to the Company. This Section 7.4 shall survive any amendment to this Agreement and shall remain in full force and effect until the earlier of (a) a Qualified IPO or (b) the written consent of holders of a majority of the Registrable Securities then outstanding.",
    "If the Company hereafter enters into any agreement with any holder of equity securities of the Company (including in connection with a future financing round) that provides such holder with registration rights or information rights that are more favorable in any material respect than the registration rights or information rights granted to the Investors hereunder, then the Company shall promptly (and in any event within ten (10) business days of the execution of such agreement) notify each Major Investor of the existence and terms of such more favorable rights, and shall offer to amend this Agreement to provide each Major Investor with such more favorable registration rights or information rights. For the avoidance of doubt, this Section 7.4 shall not apply to any economic rights, governance rights, board designation rights, board observer rights, protective provisions, consent rights, anti-dilution protections, liquidation preferences, redemption rights, or any other rights other than registration rights and information rights. Each Major Investor shall have thirty (30) days after receipt of such notice to elect to receive the benefit of such more favorable terms by written notice to the Company. This Section 7.4 shall remain in full force and effect until the earlier of (a) a Qualified IPO, (b) a Deemed Liquidation Event, or (c) the third (3rd) anniversary of the date of this Agreement."
)]

# 7.5 Key Person Event: delete entire redemption right
EDITS[185] = [(
    "7.5 Key Person Event. If either Marcus Ellison ceases to serve as Chief Executive Officer of the Company, or Dr. Lena Voss ceases to serve as Chief Technology Officer of the Company, and in either case such individual ceases to devote substantially full-time efforts to the business and affairs of the Company (each, a \"Key Person Event\"), the holders of a majority of the outstanding shares of Preferred Stock (voting together as a single class on an as-converted basis) may, at their sole option, by written notice delivered to the Company within ninety (90) days of such Key Person Event, require the Company to redeem all (but not less than all) of the then-outstanding shares of Preferred Stock at a redemption price per share equal to the original issue price for such series of Preferred Stock ($2.20 per share for the Series A Preferred Stock and $5.50 per share for the Series B Preferred Stock), plus any declared but unpaid dividends thereon as of the date of redemption. Such redemption shall be consummated within one hundred eighty (180) days of the Company's receipt of such written notice, subject to the Company having funds legally available for such redemption under the Delaware General Corporation Law.",
    "7.5 [Reserved]."
)]

# ---- Section 8: Non-Competition; Non-Solicitation ----
# 8.1(a): 24 -> 12 months; narrow scope; add CA carve-out
EDITS[189] = [(
    "Each Key Employee (as defined in Section 1.13) agrees that during the term of such Key Employee's employment with the Company and for a period of twenty-four (24) months following the termination of such Key Employee's employment with the Company for any reason, whether voluntary or involuntary, with or without cause (the \"Restricted Period\"), such Key Employee shall not, directly or indirectly, whether as an employee, consultant, officer, director, partner, stockholder (other than the passive ownership of less than two percent (2%) of the outstanding equity securities of a publicly traded company), agent, member, trustee, or in any other capacity:",
    "Each Key Employee (as defined in Section 1.13) agrees that during the term of such Key Employee's employment with the Company and for a period of twelve (12) months following the termination of such Key Employee's employment with the Company for any reason, whether voluntary or involuntary, with or without cause (the \"Restricted Period\"), such Key Employee shall not, directly or indirectly, whether as an employee, consultant, officer, director, partner, stockholder (other than the passive ownership of less than two percent (2%) of the outstanding equity securities of a publicly traded company), agent, member, trustee, or in any other capacity:"
)]

EDITS[190] = [(
    "(i) engage in, own, manage, operate, control, finance, or participate in the ownership, management, operation, control, or financing of, or be connected as an officer, director, employee, partner, principal, agent, representative, consultant, or otherwise with, any business or enterprise engaged in any field related to agricultural technology, robotics, or automation (collectively, \"Competitive Activities\"), anywhere in the world;",
    "(i) engage in, own, manage, operate, control, finance, or participate in the ownership, management, operation, control, or financing of, or be connected as an officer, director, employee, partner, principal, agent, representative, consultant, or otherwise with, any business or enterprise engaged in the development, manufacture, marketing, or sale of autonomous agricultural robotics systems for weed management and crop maintenance in row-crop farming (collectively, \"Competitive Activities\"), anywhere in the world;"
)]

# 8.1(c): add California carve-out after the reformation clause
EDITS[194] = [(
    "and that the court shall be allowed and directed to revise the restrictions contained herein to cover the maximum period, scope, geographic area, and other restrictions permitted by law.",
    "and that the court shall be allowed and directed to revise the restrictions contained herein to cover the maximum period, scope, geographic area, and other restrictions permitted by law. Notwithstanding anything to the contrary in this Section 8.1, this Section 8.1 shall not apply to any Key Employee to the extent that enforcement of this Section 8.1 would be prohibited by the laws of the state in which such Key Employee primarily performs services for the Company, including, without limitation, California Business and Professions Code Section 16600, and this Section 8.1 shall automatically conform to the minimum scope and duration enforceable under the applicable law of such state."
)]

# 8.2 Non-Solicitation: 18 -> 12 months
EDITS[195] = [(
    "for a period of eighteen (18) months following the termination of such Key Employee's employment with the Company for any reason (the \"Non-Solicitation Period\")",
    "for a period of twelve (12) months following the termination of such Key Employee's employment with the Company for any reason (the \"Non-Solicitation Period\")"
)]

# ---- Section 9: Representations and Warranties ----
# 9.2(b): add USDA SBIR/Bayh-Dole carve-out
EDITS[202] = [(
    "(b) all such Intellectual Property is free and clear of all liens, encumbrances, restrictions, and claims of any third party, and is fully assignable by the Company without the consent of any third party;",
    "(b) all such Intellectual Property is free and clear of all liens, encumbrances, restrictions, and claims of any third party, and is fully assignable by the Company without the consent of any third party, except for rights retained by the United States government pursuant to the Bayh-Dole Act (35 U.S.C. Sections 200-212) with respect to inventions developed in whole or in part with funding from the USDA SBIR Phase II grant awarded to the Company on June 15, 2023 (including the government's nonexclusive, nontransferable, irrevocable, paid-up license and march-in rights), and except for any similar rights retained by any governmental or quasi-governmental entity under any other government grant, contract, or award, in each case as more particularly described on Schedule 9.2 hereto;"
)]

# ---- Section 10: General Provisions ----
# 10.3 Amendment and Waiver: series-by-series voting + Company consent
EDITS[213] = [(
    "Any provision of this Agreement may be amended, waived, or modified only upon the written consent of (a) the Company and (b) the holders of a majority of the Registrable Securities then outstanding. Any amendment, waiver, or modification effected in accordance with this Section 10.3 shall be binding upon the Company, each Investor, each Holder, and each Key Holder.",
    "Any provision of this Agreement may be amended, waived, or modified only upon the written consent of (a) the Company, (b) the holders of a majority of the outstanding shares of Series A Preferred Stock, voting as a separate class, and (c) the holders of a majority of the outstanding shares of Series B Preferred Stock, voting as a separate class. Any amendment, waiver, or modification effected in accordance with this Section 10.3 shall be binding upon the Company, each Investor, each Holder, and each Key Holder."
)]
