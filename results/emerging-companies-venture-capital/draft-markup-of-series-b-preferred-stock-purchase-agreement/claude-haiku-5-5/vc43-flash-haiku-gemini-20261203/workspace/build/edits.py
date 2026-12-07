# Company-side markup of Breckenridge Sloane investor draft (Jan 6, 2025).
# Keys are paragraph indices in the ORIGINAL draft body. Text "**x**" marks bold (inserted text only).
from collections import defaultdict
import docx as _docx
ORIG = [p.text for p in _docx.Document('/workspace/documents/series-b-spa-investor-draft.docx').paragraphs]
EDIT, DEL = {}, set()
INS = defaultdict(list)   # idx -> [(kind, text, ref_idx)] inserted after paragraph idx
COM = defaultdict(list)   # idx -> [comment text]
ICOM = {}                 # (idx, n) -> comment for inserted paragraph n after idx
TBL = {}                  # (tbl, r, c) -> (new text)

def cur(i):
    return EDIT.get(i, ORIG[i])

def S(i, *pairs):
    t = cur(i)
    for old, new in pairs:
        n = t.count(old)
        assert n == 1, (i, old[:70], n)
        t = t.replace(old, new)
    EDIT[i] = t

def R(i, text):
    EDIT[i] = text

def D(i):
    DEL.add(i)

def C(i, text):
    COM[i].append(text)

def IN(after, text, kind="body", ref=None, comment=None):
    INS[after].append((kind, text, ref if ref is not None else after))
    if comment:
        ICOM[(after, len(INS[after]) - 1)] = comment

# ---------------------------------------------------------------- legends / cover
IN(7, "COMPANY COMMENTS — Thornwall & Keene LLP, [●], 2025. Subject to further review and comment by the Company and its Board of Directors. Not an offer; no agreement shall exist until executed and delivered by all Parties.", kind="body", ref=7)

# ---------------------------------------------------------------- preamble / recitals
C(16, "Issue 24. Key Holders are individual parties with personal covenants (non-compete, exclusivity, indemnity). Founders should consider separate counsel for their personal obligations; T&K represents the Company.")
S(20, ("the Company and the Purchasers will enter into", "the Company, the Purchasers, and the holders of Series A Preferred Stock will enter into"))
C(20, "Issue 30. Series A holders (Helix Seed, sole holder of Series A) must join the IRA, Voting Agreement and ROFR/Co-Sale Agreement, because the Series A SPA (§§7.1–7.2, 5.1) already governs those subjects.")

# ---------------------------------------------------------------- Article I definitions
C(28, "Issue 2. Deleted with the cumulative compounding dividend (memo IV.B primary: no preferred dividend). Fallback only: 6% non-cumulative, payable only if declared (identical to Series A SPA §3.2).")
D(28)
S(34, ("February 28, 2025", "[March 31], 2025"))
C(34, "Issue 20. Outside date moved to [March 31], 2025 with Company/Lead Investor extension right (not addressed in memo; confirm). Draft's hard Feb 28 date leaves no cushion if technical diligence or the Series A consent slips.")
IN(37, '"**Disclosure Schedule**" means the disclosure schedule delivered by the Company to the Lead Investor on or prior to the Agreement Date, which may be updated by the Company prior to the Closing with respect to matters first arising after the Agreement Date.', kind="body", ref=35)
ICOM[(37, 0)] = "Issue 28. The Company's representations are made subject to a Disclosure Schedule. The draft refers to 'disclosure schedules' (§3.22) but none is attached; the Company must prepare one before signing."
S(41, ("plus (d) all shares of Common Stock issuable upon exercise or conversion of all outstanding warrants, options, convertible notes, or other convertible securities.",
       "plus (d) all shares of Common Stock issuable upon exercise or conversion of all outstanding warrants, options, convertible notes, or other convertible securities (other than options counted under clause (c)); provided that no share shall be counted more than once."),
   ("is 14,687,500 shares.", "is [14,687,500] [16,187,500] shares [NTD: see Section 2.1 and Issue 16 — must be resolved before circulation]."))
C(41, "Issue 16 / 27. The 14,687,500 figure excludes the 1,500,000-share pool increase, but §2.1 says the increase is 'included within' this pre-money count. Both cannot be true. Also clarifies no double counting of allocated plan shares (cap table counts them in 'outstanding' and in the plan pool).")
S(42, ("twenty-one million dollars ($21,000,000)", "six million three hundred thousand dollars ($6,300,000)"))
C(42, "Issue 9. Cap reduced from $21.0M (50% of the round) to $6.3M (15%), per memo IV.H.")
S(44, (", and shall also include any holder of more than two percent (2%) of the outstanding shares of Common Stock of the Company, calculated on a fully diluted basis", ""))
C(44, "Issue 24. Deleted 2% holder sweep. As drafted, any holder of more than 2% of fully diluted Common (including employees and future option-holders) would be bound by Key Holder covenants (ROFR, non-compete, exclusivity, indemnity). Key Holders should be limited to the founders on Schedule B.")
S(46, ("an amount equal to one and one-half times (1.5x) the Original Issue Price per share, plus all Accrued Dividends thereon.", "an amount equal to one times (1x) the Original Issue Price per share, plus any dividends declared but unpaid thereon."))
C(46, "Issue 1 (CRITICAL — firm line, memo IV.A). Draft 1.5x = $63.0M senior preference on $42.0M invested. Series A SPA §3.1 is 1x non-participating; 1x is the market norm for an up-round at a ~2.7x step-up.")
S(49, ("acts of war, or terrorism, except, in the case of clauses (i) through (iv),",
       "acts of war, or terrorism, (v) the announcement or pendency of the transactions contemplated hereby, (vi) any failure, in and of itself, of the Company to meet internal projections or forecasts (it being understood that the underlying causes of such failure may be taken into account), or (vii) any action taken at the written request of, or consented to in writing by, the Lead Investor, or required by this Agreement, except, in the case of clauses (i) through (iv),"))
C(49, "Issue 19. Company-side MAE exclusions added (announcement, missed projections, Lead-requested actions). Not in memo; standard ask given that the Lead Investor has received projections from management (transmittal email).")
R(50, '"**Most Favored Nation Securities**" means shares of Preferred Stock (and securities convertible into or exercisable for shares of Preferred Stock) issued by the Company for cash in a bona fide equity financing, other than Excluded Issuances.')
C(50, "Issue 23. Draft defined MFN Securities as 'any equity securities of the Company' — which would capture option grants, plan shares and strategic issuances. Narrowed.")
S(60, ("thirty-six (36) months", "eighteen (18) months"))
C(60, "Issue 9. Survival period 18 months for general reps (memo IV.H). Fundamental reps survive to the statute of limitations (see §3.34).")
IN(57, '"**Series A Consent**" means the written consent and waiver of the holders of a majority of the outstanding shares of Series A Preferred Stock, given under Section 8.1 of the Series A Preferred Stock Purchase Agreement dated as of January 18, 2022 (the "**Series A SPA**"), approving the issuance of the Shares, the Restated Certificate, and the related amendments to the Series A SPA (including Section 5.1 thereof) required to implement Section 5.2.', kind="body", ref=57,
   comment="Issue 15 (GATING). Helix Seed holds 100% of the Series A. Series A SPA §8.1(c) (senior/parity securities), (a)/(b) (charter changes, authorized shares), (d) (redemption) and (l) (charter amendments) all require Series A majority consent; §11.5 requires Company + Series A majority to amend the Series A board provisions in §5.1. The draft's §5.1 (last para.) disclaims any Series A consent — that is inconsistent with the Series A SPA.")

# ---------------------------------------------------------------- Article II
S(67, ("The Parties acknowledge and agree that such increase in the option pool is included within the pre-money valuation and the pre-money Fully Diluted Capitalization of 14,687,500 shares, and the dilutive effect of such increase is borne by the existing stockholders of the Company.",
       "[The Parties acknowledge and agree that such increase in the option pool is included within the pre-money valuation and the pre-money Fully Diluted Capitalization of [14,687,500] [16,187,500] shares, and the Per Share Purchase Price has been determined accordingly.]"))
C(67, "Issue 16 (DECISION REQUIRED). The $8.034 price = $118M ÷ 14,687,500, which EXCLUDES the 1.5M pool increase. If the increase is truly 'in the pre-money', the price is $118M ÷ 16,187,500 = $7.2896 and investors receive ~534K more shares (≈2.5 pts of dilution to existing holders). Confirm the term sheet before circulating. Memo §II says the pool is in the pre-money but its own math does not include it.")
C(66, "Issue 27 / 9. Confirm the Restated Certificate is accepted; authorization of 6,000,000 Series B covers 5,227,778 shares plus headroom.")
S(70, ("set forth on Schedule A.", "set forth on Schedule A; the number of Shares allocated to each Purchaser equals its aggregate purchase price divided by the Per Share Purchase Price, rounded down to the nearest whole share."))
C(70, "Issue 17. Schedule A share counts do not equal $/price as rounded down. Recomputed total: 5,227,778 Shares (see Schedule A and Appendix A). Memo and cap table use 5,228,279, which is itself an arithmetic error (42,000,000 ÷ 8.034 = 5,227,781.9).")
S(71, ("February 28, 2025", "[March 31], 2025"))
R(75, "(e) Valuation. The Per Share Purchase Price has been determined on the basis of a pre-money valuation of the Company of $118,000,000 and the pre-money Fully Diluted Capitalization set forth in Section 3.2(c) [NTD: conform to resolution of Issue 16]. Valuation figures stated in this Agreement are included for reference only.")
C(75, "Issue 16/17. Deleted the $160M post-money and $117,999,375 statements. The $160M post-money is correct only if the pool increase is ignored (14,687,500 + 5,227,782 shares × $8.034 ≈ $160.0M); with the increase it is ≈$172.1M. Stating valuation arithmetic in a contract invites a dispute about which numbers were intended.")
S(78, ("one and one-half times (1.5x) the Original Issue Price per share, plus all Accrued Dividends thereon, whether or not previously declared", "one times (1x) the Original Issue Price per share, plus any dividends declared but unpaid thereon"))
C(78, "Issue 1. 1x non-participating (memo IV.A, firm). Series A SPA §3.1 has the same structure at 1x.")
S(80, (" and excluding Accrued Dividends, shall equal $63,000,000 (based on 1.5x the Aggregate Purchase Price of $42,000,000), plus all Accrued Dividends.",
       ", shall equal $42,000,000 (based on 1x the Aggregate Purchase Price of $42,000,000), plus any declared but unpaid dividends."))
C(81, "Issue 15. Series B senior to Series A is a term the Company can accept, but the Series A SPA §8.1(c) requires Series A majority consent to any senior security. Helix's consent is needed (see Issue 15).")
S(83, ("involuntary; (ii) any Deemed Liquidation Event (as defined below); or (iii) any redemption of shares of Series B Preferred Stock pursuant to Section 2.7.",
       "involuntary; or (ii) any Deemed Liquidation Event (as defined below)."))
C(83, "Issue 22. Redemption deleted as a 'Liquidation Event'. Otherwise a redemption would trigger both the redemption price and a liquidation preference claim (a double payment).")
S(84, ("lease, transfer, exclusive license, or other disposition", "lease, transfer, or other disposition"))
C(84, "Issue 22 (added — not in memo). Deleted 'exclusive license' from the Deemed Liquidation Event. An exclusive license of OncoSight or its core IP to a pharma partner could otherwise be a 'sale of substantially all assets' and trigger the full preference stack. The Series A DLE (Series A SPA §1.1) has no licence limb.")

R(86, "(a) No Preferred Dividend. The Series B Preferred Stock shall not carry any cumulative, accruing, or preferred dividend. Holders of Series B Preferred Stock shall be entitled to participate, on an as-converted basis, in any dividend declared by the Board of Directors on the Common Stock, when, as, and if declared out of funds legally available therefor.")
C(86, "Issue 2 (memo IV.B primary). FALLBACK (Tier 2, authorized by memo): 6% non-cumulative, payable only when and if declared, no compounding, no accumulation — identical to Series A SPA §3.2. Do not offer until Cascade has rejected the primary position.")
D(87); D(88); D(89)
C(89, "Issue 2. Deleted illustrative computation. Draft §2.4(d) contains arithmetic errors: per-share five-year accrual is $3.7706 (not $3.7713); on 5,228,775 shares the aggregate is ≈$19,715,524 (draft: $19,717,936); on $42.0M it is $19,711,779.")
S(92, ("a per share price to the public of at least three times (3x) the Original Issue Price (i.e., at least $24.102 per share)",
       "a per share price to the public of at least [one times (1x)] the Original Issue Price (i.e., at least $8.034 per share)"))
C(92, "Issue 21 (added — not in memo). A 3x hurdle ($24.10/share) would let Series B holders block automatic conversion in a normal IPO, giving the Lead Investor an IPO veto. Bracketed at 1x for client confirmation; the $75M gross-proceeds floor is retained.")
R(101, "(d) [Reserved.]")
C(101, "Issue 7. Full ratchet deleted in full (memo IV.C — firm; Tier 2 'no hybrid, no time-based carve-out'). At a $4.00 down round in the 18-month window, the draft would take conversion from 1:1 to ~2.0085:1 (≈10.5M common shares), a ~5.2M-share windfall to Series B from a bridge round.")
S(102, ("(iii) shares of Common Stock issued in connection with a Qualified IPO; or (iv) shares of Common Stock or warrants issued in connection with bona fide equipment leasing or bank lending transactions approved by the Board of Directors.",
        "(iii) shares of Common Stock issued in connection with a Qualified IPO; (iv) shares of Common Stock or warrants issued in connection with bona fide equipment leasing or bank lending transactions approved by the Board of Directors; (v) shares of Common Stock, options, or other securities issued in connection with strategic collaboration, licensing, co-development, or similar commercial transactions, or in connection with the acquisition of businesses or assets, in each case approved by the Board of Directors; or (vi) shares issued in a stock split, stock dividend, or recapitalization."))
C(102, "Issue 7 / 23. Excluded Issuances expanded to cover strategic/licensing and M&A issuances approved by the Board. Without this, a clinical-collaboration equity kicker could trigger a broad-based adjustment for all Series B holders.")

# ---------------------------------------------------------------- Section 2.7 redemption (deleted)
R(106, "Section 2.7 — [Reserved]")
C(106, "Issue 4 (CRITICAL — memo IV.G, primary: delete). FALLBACK only if required: (i) trigger no earlier than 5th anniversary; (ii) redemption price = 1x OIP + declared-but-unpaid dividends (no 'greater of FMV'); (iii) three equal annual installments; (iv) delete 10% default interest and 'time of the essence'; (v) Series A consent per Series A SPA §8.1(d). Math: 4-year accrual on $42M = $15,140,536 (draft: $15,249,953); total = $99,140,536 (draft: $99,249,953). At 2x the floor alone is $84M, twice the $42M raised.")
for i in range(107, 115):
    D(i)

# ---------------------------------------------------------------- Section 2.8 pay-to-play
R(117, "(b) Conversion Upon Non-Participation. If any holder of Series B Preferred Stock that is not a Small Holder fails to purchase its full Pro Rata Share of the securities offered in a Qualified Financing and does not cure such failure in accordance with Section 2.8(c), then all shares of Series B Preferred Stock held by such non-participating holder shall automatically and immediately, without any further action on the part of such holder, the Company, or any other person, be converted into shares of Common Stock at the then-applicable Conversion Price.")
R(118, "(c) Cure Period. A holder that fails to purchase its full Pro Rata Share in a Qualified Financing shall have thirty (30) days following its receipt of written notice of such failure from the Company (which notice the Company shall deliver within ten (10) business days after the closing of such Qualified Financing) to purchase the unpurchased portion of its Pro Rata Share. No conversion under Section 2.8(b) shall take effect unless such cure period expires without such purchase.")
R(119, '(d) Small Holder Exception. Any holder of Series B Preferred Stock whose aggregate original purchase price for Series B Preferred Stock is less than [$2,000,000] (a "**Small Holder**") shall not be subject to conversion under Section 2.8(b).')
C(116, "Issue 13 (MODERATE — memo IV.M). Cure period and small-holder carve-out per memo. NOTE: memo proposed a $1,000,000 de minimis, but Dr. Marsh and Emerald Point each invest $1,500,000 and would NOT be protected. Markup brackets $2,000,000 — client to confirm. Draft Qualified Financing is $10M; Series A SPA uses $15M. Not changed here; decide whether to conform.")

# ---------------------------------------------------------------- Article III
S(123, ("as of the Agreement Date and as of the Closing Date as follows:", "as of the Agreement Date and as of the Closing Date as follows, except as set forth in the Disclosure Schedule (which exceptions shall qualify each representation to which the relevant disclosure is reasonably apparent on its face):"))
C(123, "Issue 28. Reps are made subject to the Disclosure Schedule. Thirty-three representations (§§3.1–3.33) plus survival (§3.34) — the memo says 34; the count is 33.")
S(128, ("of which 10,000,000 shares are issued and outstanding as of the Agreement Date. Of the outstanding shares of Common Stock: (A) 4,000,000 shares are held by Dr. Amara Osei; (B) 3,500,000 shares are held by Dr. Raj Venkatesh; and (C) 2,500,000 shares have been issued pursuant to the Equity Incentive Plan to employees and consultants of the Company, of which 1,875,000 shares are fully vested and 625,000 shares remain subject to vesting;",
        "of which [7,500,000] shares are issued and outstanding as of the Agreement Date, held as follows: (A) 4,000,000 shares by Dr. Amara Osei; and (B) 3,500,000 shares by Dr. Raj Venkatesh; and [2,500,000] shares of Common Stock are subject to outstanding awards under the Equity Incentive Plan granted to employees and consultants of the Company (of which 1,875,000 are vested and 625,000 are unvested);"))
C(128, "Issue 27 (reconcile before signing). The draft says 10,000,000 common shares are outstanding including 2,500,000 plan shares 'issued'. The cap table calls the 2,500,000 'Common Stock Options' (not outstanding), and the Series A SPA §1.1 says 10,000,000 outstanding of which 2,500,000 were 'reserved' for the Plan. The rep must match the stock ledger and the option grant register. Confirm grant-level vesting for the 1,875,000 / 625,000 split.")
S(132, ("The pre-money Fully Diluted Capitalization of the Company is 14,687,500 shares, calculated as follows: 10,000,000 shares of outstanding Common Stock, plus 3,187,500 shares of Common Stock issuable upon conversion of the outstanding Series A Preferred Stock (at a 1:1 ratio), plus 1,500,000 unallocated shares reserved under the Equity Incentive Plan (as in effect prior to the amendment described in Section 2.1).",
        "The pre-money Fully Diluted Capitalization of the Company, before giving effect to the amendment to the Equity Incentive Plan described in Section 2.1, is 14,687,500 shares, calculated as follows: [7,500,000] shares of outstanding Common Stock, plus [2,500,000] shares of Common Stock subject to outstanding awards under the Equity Incentive Plan, plus 3,187,500 shares of Common Stock issuable upon conversion of the outstanding Series A Preferred Stock (at a 1:1 ratio), plus 1,500,000 unallocated shares reserved under the Equity Incentive Plan. After giving effect to such amendment, the pre-money Fully Diluted Capitalization is [16,187,500] shares. [NTD: conform to Issue 16.]"))
C(132, "Issue 16 / 27. Rewritten so the rep is arithmetically true under either pricing outcome. The Company cannot give the 14,687,500 rep while §2.1 says the pool increase is included in it.")
S(133, ("Except as set forth in this Section 3.2, there are no", "Except as set forth in this Section 3.2 and the Disclosure Schedule, there are no"))
C(133, "Issue 27. Confirm with CFO (Theresa Linden) that there are no SAFEs, convertible notes, warrants, or side-letter equity promises. The draft rep is flat and broad.")
S(134, ("was conducted by Silverlake Valuation Group as of September 30, 2024, in compliance with Section 409A of the Internal Revenue Code of 1986, as amended.",
        "was conducted by Silverlake Valuation Group as of September 30, 2024, and, to the Company's knowledge, was prepared in a manner intended to satisfy the requirements of Section 409A of the Internal Revenue Code of 1986, as amended. [The Company will obtain an updated independent appraisal before granting any equity awards under the Equity Incentive Plan following the Closing.]"))
C(134, "Issue 26. The Sept. 30, 2024 409A predates the Series B term sheet (Nov. 15 per cap table; Dec. 20 per the transmittal email — see Issue 31). A 409A valuation generally cannot be relied on once a material event (such as a priced term sheet) occurs; the Series B price is ~3.3x the 409A common value ($2.41). Do not grant options from the 1.5M increased pool on the stale valuation. Cap table note '30% discount to Series B PPS' is wrong: $2.41 is ~30% OF $8.034, i.e., a ~70% discount.")
S(136, ("including approval by the Board of Directors and, to the extent required, the stockholders of the Company.", "including approval by the Board of Directors and the stockholders of the Company, and, subject only to receipt of the Series A Consent, no other consent of any holder of capital stock of the Company is required."))
C(136, "Issue 15. Authorization rep is untrue until the Series A Consent is obtained (Series A SPA §8.1). Series A consent is the only additional approval needed.")
S(144, ("owns or has valid and enforceable rights to use all Intellectual Property necessary to conduct its business as currently conducted and as currently proposed to be conducted.",
        "owns or has valid rights to use all Intellectual Property necessary to conduct its business as currently conducted."))
S(144, ("is wholly owned by the Company free and clear of any liens or encumbrances.",
        "is owned by the Company, free and clear of any liens or encumbrances other than non-exclusive licenses granted to customers in the ordinary course of business and except as set forth on the Disclosure Schedule (including with respect to third-party data and licensed components)."))
S(144, ("All current and former employees and consultants of the Company who have contributed to the development of any Company Intellectual Property have executed valid and enforceable invention assignment and confidentiality agreements in favor of the Company.",
        "To the Company's knowledge, all current and former employees and consultants of the Company who have contributed to the development of any material Company Intellectual Property have executed invention assignment and confidentiality agreements in favor of the Company, except as set forth on the Disclosure Schedule."))
C(144, "Issue 28. IP rep qualified: 'wholly owned' is not accurate if OncoSight training data or components are licensed from third parties. Confirm the training-data licences before signing. Invention assignment rep is knowledge-qualified. Diligence confirmation (Ms. Tsai's list) will be needed for the patent chain of title (transmittal email).")
S(146, ("The Company is in compliance in all material respects with all applicable federal, state", "Except as set forth on the Disclosure Schedule, the Company is in compliance in all material respects with all applicable federal, state"))
C(146, "Issue 28. Confirm FDA regulatory status of OncoSight (cleared / exempt / LDT position) and list any deficiency or inquiry on the Disclosure Schedule. Rep §3.26 is flat on the same point.")
S(152, ("the Company has forty-seven (47) full-time employees and no part-time employees.", "the Company has approximately forty-seven (47) full-time employees."))
C(152, "Confirm headcount as of signing with HR; 'approximately' avoids a false-count rep.")
S(158, ("The Company is not in breach of or in default under any Material Contract, and no event has occurred that, with notice or lapse of time or both, would constitute a breach or default by the Company under any Material Contract.",
        "Except as set forth on the Disclosure Schedule, the Company is not in material breach of or in material default under any Material Contract, and, to the Company's knowledge, no event has occurred that, with notice or lapse of time or both, would constitute such a breach or default."))
S(160, ("the Company is in compliance in all material respects with (a) the Health", "except as set forth on the Disclosure Schedule, the Company is in compliance in all material respects with (a) the Health"))
S(166, ("No officer, director, or employee of the Company has made", "To the Company's knowledge, no officer, director, or employee of the Company has made"))
R(169, "Section 3.20 — [Reserved]")
D(170)
C(170, "Issue 28. Deleted the general 10b-5 'full disclosure' rep (memo IV.H: the representation count is out of market). Projections and forward-looking information are addressed in new §3.35. Confirm with the client that no projections were sent that management would not stand behind.")
S(174, ("Except as disclosed on the disclosure schedules delivered to the Purchasers,", "Except as set forth on the Disclosure Schedule,"),
        ("is presently a party to any transaction with the Company.", "is presently a party to any material transaction with the Company, other than employment, compensation, benefit, and equity arrangements approved by the Board of Directors."))
C(174, "Issue 28. Draft refers to 'disclosure schedules' that do not exist. Related-party list to be prepared (Dr. Osei/Dr. Venkatesh arrangements, if any).")
R(178, "The Company has no liabilities or obligations that would be required by GAAP to be reflected on a balance sheet, other than (a) liabilities reflected in the Financial Statements, (b) liabilities incurred in the ordinary course of business since the date of the Interim Financials, (c) executory obligations under contracts (not arising from any breach thereof), and (d) liabilities that are not material to the Company, individually or in the aggregate.")
C(178, "Issue 28. Standard GAAP-based formulation replaces 'any liabilities, accrued, contingent, or otherwise' (which captures everything).")
R(180, "To the Company's knowledge, there are no product liability claims, warranty claims, or similar claims pending or threatened against the Company relating to any of the Company's products or services, including the OncoSight™ platform, except as set forth on the Disclosure Schedule.")
R(182, "The Company has made all filings with and obtained all approvals from the FDA and other governmental and regulatory agencies required for the conduct of its business as currently conducted, except as set forth on the Disclosure Schedule. To the Company's knowledge, all such filings were true and correct in all material respects when made, and the Company has not received any written notice from the FDA asserting an uncured material deficiency.")
C(182, "Issue 28. Flat 'no deficiencies asserted' rep replaced with a knowledge/materiality formulation. Confirm regulatory history with Dr. Venkatesh (CTO).")
R(190, "To the Company's knowledge, all accounts receivable of the Company reflected in the Financial Statements and all accounts receivable arising since the date thereof represent valid obligations arising from bona fide transactions in the ordinary course of business, subject to reserves reflected in the Financial Statements.")
R(196, "To the Company's knowledge, the Company maintains a system of internal accounting controls reasonably designed to provide reasonable assurance that transactions are recorded as necessary to permit preparation of financial statements in accordance with generally accepted accounting principles, except as set forth on the Disclosure Schedule.")
C(196, "Issue 28. Finance function is still being built (memo IV.L: CFO hired Aug. 2023; reporting processes in development). A flat 'sufficient' internal-controls rep is not one the Company can give without qualification. Knowledge-qualified; schedule any known gaps.")
R(198, "The representations and warranties set forth in this Article III shall survive the Closing for a period of eighteen (18) months following the Closing Date (the \"**Survival Period**\"); provided, however, that the representations and warranties set forth in Sections 3.1 (Organization, Good Standing, and Qualification), 3.2 (Capitalization), 3.3 (Authorization), and 3.4 (Valid Issuance of Shares) (the \"**Fundamental Representations**\") shall survive until sixty (60) days following the expiration of the applicable statute of limitations, in each case regardless of any investigation conducted by or on behalf of the Purchasers.")
C(198, "Issue 9. Survival 18 months for general reps (memo IV.H: 'standard venture financings: 12–18 months'); fundamental reps survive to the statute of limitations.")
IN(198, "**Section 3.35 — Projections; No Other Representations**", kind="heading", ref=197)
IN(198, "The Company makes no representation or warranty with respect to any projections, forecasts, budgets, estimates, or other forward-looking information provided to any Purchaser or its representatives (including any such information discussed with the Lead Investor by the Company's officers), except to the extent expressly set forth in Section 3.9. Each Purchaser acknowledges that, in entering into this Agreement, it has not relied on any representation or warranty other than those expressly set forth in Articles II and III, as qualified by the Disclosure Schedule.", kind="body", ref=198,
   comment="Issue 28 (new). Transmittal email: Mr. Johansson has spoken with Dr. Osei and Ms. Linden about financial projections and 'additional follow-up questions may be forthcoming.' A non-reliance / no-projections clause prevents §3.20-style claims based on management projections.")

# ---------------------------------------------------------------- Article V
S(213, ("without first obtaining the prior written consent of the holders of at least a majority of the then-outstanding shares of Series B Preferred Stock, voting as a separate class:",
        "without first obtaining the prior written consent of the holders of at least a majority of the then-outstanding shares of Series B Preferred Stock, voting as a separate class (and, where applicable, the Series A Consent):"))
C(213, "Issue 11. Series B majority = Cascade Frontier alone (66.7% of Series B). Every item below therefore needs only Cascade's consent. Memo IV.K covers the thresholds; the control point should also be addressed in Tier 2 negotiations (consider a 60–66⅔% Series B threshold for items (vi), (vii) and (xi)).")
S(216, ("increase or decrease the authorized number of shares of any class or series of capital stock of the Company;",
        "increase or decrease the authorized number of shares of any class or series of capital stock of the Company (other than increases in authorized Common Stock required to reserve shares for the Equity Incentive Plan or the conversion of outstanding Preferred Stock);"))
S(219, ("in excess of $250,000 in the aggregate, other than trade payables and other current liabilities incurred in the ordinary course of business;",
        "in excess of $500,000 in the aggregate, other than (x) trade payables and other current liabilities incurred in the ordinary course of business and (y) equipment financing in an aggregate principal amount not to exceed $250,000;"))
C(219, "Issue 11 (memo IV.K). $500K matches Series A SPA §8.1(f) (which also carves out $250K equipment financing).")
S(220, ("in excess of $100,000 individually or $250,000 in the aggregate in any fiscal year;", "in excess of $500,000 individually or [$1,000,000] in the aggregate in any fiscal year;"))
C(220, "Issue 11. Memo: $500K (5x). Series A SPA §8.1(g) is $500K for any single capex or commitment (no annual aggregate). The aggregate test is bracketed as a Company proposal beyond the memo — client to confirm.")
R(221, "(viii) hire, terminate (other than for cause), or materially change the compensation or benefits of the Chief Executive Officer, the Chief Financial Officer, the Chief Technology Officer, or any Chief Operating Officer of the Company;")
C(221, "Issue 11 (memo IV.K). VP-level consent is operational micromanagement. Series A SPA §8.1(i) covers CEO, CFO and CTO only; the markup adds COO only if one is appointed.")
S(222, ("other than at-will employment arrangements on customary terms;", "other than at-will employment, compensation, benefit, and equity award arrangements on customary terms approved by the Board of Directors;"))
S(225, ("enter into any joint venture, strategic partnership, or similar arrangement;",
        "enter into any joint venture or strategic partnership involving the formation of an entity or the transfer of material assets, other than collaboration, clinical trial, licensing, supply, or commercial agreements entered into in the ordinary course of business and approved by the Board of Directors;"))
C(225, "Issue 11 (not in memo). As drafted, a clinical collaboration or non-exclusive license with a pharma partner would need Series B consent. Carve-out added for ordinary-course collaborations.")
S(227, ("create or organize any subsidiary or acquire any equity interest in any other entity;", "create or organize any subsidiary (other than a wholly owned subsidiary of the Company) or acquire any equity interest in any other entity, other than as permitted under clause (xi);"))
D(228)
C(228, "Issue 11. Selection of the independent auditor is a Board matter, not a Series B veto (Pendleton Ross & Co. is the auditor; §5.3(c)).")
S(229, ("beyond seven (7) members;", "beyond five (5) members;"))
C(229, "Issue 6 (HIGH — memo IV.D). Five-member board. A seven-member board gives Cascade three seats (two Series B designees plus the Lead Investor seat) and, with the mutual independent seat, an effective veto over four of seven.")
S(232, ("or any other class or series of capital stock.", "or any other class or series of capital stock; it being acknowledged that the Series A Consent is a separate condition under Section 6.1(n), and that nothing herein waives any right of the holders of Series A Preferred Stock under the Series A SPA or the Restated Certificate."))
C(232, "Issue 15. The draft's statement that Series A consent is not required is inconsistent with Series A SPA §8.1 and cannot be accepted. Revised to preserve the Series A rights and to tie the consent to §6.1(n).")

# Board
S(234, ("shall consist of seven (7) members, as follows:", "shall consist of five (5) members, as follows:"))
C(234, "Issue 6 (HIGH — memo IV.D, Tier 2: 'firmly five'). Mirrors Series A SPA §5.1 (five members, two Common, Series A, CEO and independent seats). Note the Series A SPA §5.1 board change requires Helix consent (Series A SPA §11.5).")
R(235, "(i) one (1) director designated by the holders of a majority of the outstanding shares of Series B Preferred Stock, voting as a separate class (the \"**Series B Director**\");")
R(236, "[Reserved.]")
S(238, ('(the "Common Directors"); and', '(the "Common Directors"), one of whom shall be the then-serving Chief Executive Officer of the Company (for so long as he or she serves in that role); and'))
R(239, "(v) one (1) independent director mutually agreed upon by the holders of a majority of the outstanding shares of Common Stock and the holders of a majority of the outstanding Preferred Stock (voting together as a single class on an as-converted basis) (the \"**Independent Director**\"), who shall qualify as \"independent\" under applicable stock exchange listing standards and shall not be an officer, employee, or Affiliate of any Purchaser or the Company.")
C(239, "Issue 6. Independent director selection follows Series A SPA §5.1(d) (Common + Preferred), not a Series B-controlled process. Memo IV.D: 'mutually agreed by the holders of Common Stock and Preferred Stock'.")
R(240, "(b) Initial Designees. The initial designees for the Board of Directors shall be as follows: the Series B Director shall be Henrik Johansson (or such other individual as is designated by the holders of a majority of the outstanding shares of Series B Preferred Stock); the Series A Director shall be Priya Narayanan (or such other individual as is designated by Helix Seed Partners Fund II, L.P.); the Common Directors shall be Dr. Amara Osei (as Chief Executive Officer) and one other person designated by the holders of a majority of the Common Stock; and the Independent Director shall be mutually agreed in accordance with Section 5.2(a)(v) within sixty (60) days following the Closing.")
S(241, ("Any Purchaser holding at least 500,000 shares of Series B Preferred Stock (or shares of Common Stock issued upon conversion thereof) shall be entitled",
        "The Lead Investor, for so long as it holds at least 500,000 shares of Series B Preferred Stock (or shares of Common Stock issued upon conversion thereof), shall be entitled"),
   ("subject to customary exclusions for matters involving conflicts of interest or attorney-client privilege.",
    "subject to customary exclusions for matters involving conflicts of interest, attorney-client privilege, or protection of trade secrets and patient-level data, and subject to the observer's execution of a confidentiality agreement reasonably acceptable to the Company."))
C(241, "Issue 29. Observer right limited to the Lead Investor (Series A SPA §5.3 gave the observer right to the Lead Investor only). Under the draft, every 500K-share holder (Helix, Ridgeway, and Cascade) could attend with the full board package, including patient-level and IP material.")
S(242, ("in an amount of not less than $5,000,000.", "in an amount of not less than $5,000,000 (or such lesser amount as the Board determines is available on commercially reasonable terms)."))
C(242, "Issue 29. Confirm with the broker that a $5M D&O tower is available at a reasonable premium for a Series B company; the bracketed fallback avoids a covenant default.")

# Information rights
S(244, ("within fifteen (15) days after the end of each calendar month", "within thirty (30) days after the end of each calendar month"))
C(244, "Issue 12 (memo IV.L). Thirty days matches Series A SPA §9.1(a) exactly. Fifteen days is not achievable for a 47-person company whose finance function is still being built.")
C(245, "Issue 32. Accepted per memo (30 days). NOTE: Series A SPA §9.1(b) gave 45 days for quarterly statements; the memo's 'acceptable as drafted' concession is tighter than the Series A precedent. Client to decide whether to hold at 45/90 days as the opening.")
C(246, "Issue 32. Accepted per memo (60 days). Series A SPA §9.1(c) gave 90 days for audited statements. The memo's concession is again tighter than precedent. Client decision.")
D(248)
C(248, "Issue 12 (memo IV.L, Tier 1). Real-time dashboard deleted: it is non-standard, creates a cyber/HIPAA-adjacent exposure, and would publish preliminary data. Offer quarterly investor update calls and reasonable written requests as the replacement.")
S(249, ("upon twenty-four (24) hours' prior written notice to the Company", "upon ten (10) business days' prior written notice to the Company"),
        ("in a manner that does not unreasonably interfere with the Company's operations.", "in a manner that does not unreasonably interfere with the Company's operations, subject to the Company's right to require execution of a reasonable confidentiality agreement prior to any such inspection; provided that (i) no Major Investor shall be entitled to more than two (2) such inspections in any twelve (12)-month period, and (ii) no Major Investor shall be entitled to access protected health information or patient-level data."))
C(249, "Issue 12 (memo IV.L: 10 business days). Two-per-year limit and confidentiality requirement from Series A SPA §9.2. Access to PHI is excluded on HIPAA grounds (Company is a covered-data environment).")
S(250, ("holds at least 250,000 shares of Series B Preferred Stock", "holds at least [500,000] shares of Series B Preferred Stock"))
C(250, "Issue 12. Series A SPA §9.1 uses 500,000 for Major Investor. At 250,000, Dr. Marsh and Emerald (186,706 shares each) are excluded; at 500,000 the Major Investors are Cascade, Helix and Ridgeway. Bracketed for client confirmation.")

# ROFR / co-sale
S(252, ("the Company shall have the right to purchase any remaining shares on the same terms.", "the Company shall have the right, exercisable within ten (10) business days following the expiration of the Purchasers' exercise period, to purchase any remaining shares on the same terms."))
C(252, "Issue 10. Company secondary ROFR given a fixed window (Series A SPA §7.1 gave the Company 10 business days). Draft left the Company's right undated.")
R(254, "(c) Permitted Transfers. Notwithstanding Sections 5.4(a) and 5.4(b), a Key Holder may Transfer shares of Common Stock (i) to a trust, family limited partnership, or other estate-planning vehicle for the benefit of such Key Holder or members of his or her immediate family, or (ii) upon death, in each case where the transferee agrees in writing to be bound by this Agreement, and such Transfer shall not trigger any right of first refusal or co-sale right.")
C(254, "Issue 10 (memo IV.J — FIRM). The Series B 'secondary carve-out' is deleted: 25% of Cascade's stake (≈871,000 shares, ≈$7.0M at $8.034) could be sold to anyone, including competitors, without board approval or ROFR. Series A SPA §§7.1–7.2 contain no investor carve-outs. Replaced with a founder estate-planning permitted-transfer provision (not in memo; standard and necessary).")

# Drag-along
R(257, "(a) Drag-Along. If (i) the holders of at least a majority of the then-outstanding shares of Preferred Stock, voting together as a single class on an as-converted basis, and (ii) the holders of at least a majority of the then-outstanding shares of Common Stock (together, the \"**Initiating Holders**\") approve a Deemed Liquidation Event or other sale of the Company to a third party (a \"**Drag-Along Sale**\"), then each stockholder of the Company, including all holders of Common Stock, Series A Preferred Stock, and Series B Preferred Stock, shall be required to:")
C(257, "Issue 5 (CRITICAL — memo IV.I, firm: all Preferred together AND majority of Common). Series A SPA §7.4.1 uses exactly this test. As drafted, Cascade alone (66.7% of Series B) could force a sale. NOTE: the memo's example (a forced sale at $50M) is not how §5.5(a) works — the floor is per-share (Series B preference ÷ as-converted shares): $12.05/share at 1.5x (≈$222M on the 18.4M as-converted shares outstanding) or $8.03/share at 1x (≈$148M). The real exposure is a single-fund drag at about the Series B price.")
D(261)
C(261, "Issue 5. Cascade's 66.67% 'controlling interest' acknowledgment is deleted: it documents single-fund control of a forced sale and has no drafting purpose.")
R(262, "(c) Conditions and Limitations. No stockholder shall be required to participate in a Drag-Along Sale unless (i) each holder of Series A Preferred Stock receives, for each share, at least the Original Issue Price of such share (plus any dividends declared but unpaid thereon), (ii) the acquiror is not an Affiliate of any Purchaser, Key Holder, director, or officer of the Company, (iii) each stockholder receives the same form and amount of consideration per share as other holders of the same class or series (or, at its election, the cash equivalent thereof), and (iv) each stockholder makes only several (and not joint) representations as to its own ownership and authority, and its indemnification and other contingent liabilities are pro rata and limited to the net proceeds actually received by it, other than with respect to its own representations regarding title and authority.")
C(262, "Issue 5. Series A SPA §7.4.2 conditions added (Series A OIP floor, non-affiliate buyer, same-form consideration, several liability capped at proceeds). These are Helix's protections and the Company's reason to support a Helix-aligned Series A/B coalition.")
R(263, "(d) Termination. The obligations of stockholders under this Section 5.5 shall terminate upon the earlier of (i) the closing of a Qualified IPO and (ii) the fifth (5th) anniversary of the Closing Date, unless extended by written agreement of the Initiating Holders and the Company.")
C(263, "Issue 5. Five-year sunset mirrors Series A SPA §7.4.3. The draft has no sunset.")

# MFN
R(265, "(a) MFN Right. If at any time during the twelve (12) month period following the Closing Date, the Company issues any Most Favored Nation Securities in a bona fide equity financing at a price per share lower than the Per Share Purchase Price (a \"**Subsequent Financing**\"), then, upon the written request of the holders of a majority of the then-outstanding shares of Series B Preferred Stock delivered within thirty (30) days after receipt of written notice of such Subsequent Financing from the Company, the Company shall use commercially reasonable efforts to provide such holders with the same economic terms (but not any governance, voting, or information rights) granted to the purchasers in such Subsequent Financing, subject to approval of the Board of Directors and any required stockholder consent.")
R(266, "(b) Determination of Favorability. Whether the economic terms of any Subsequent Financing are more favorable than the terms of the Series B Preferred Stock shall be determined by the Board of Directors in good faith, by reference to economic terms only.")
R(267, "(c) Exclusions. This Section 5.6 shall not apply to any Excluded Issuance, to any issuance of Common Stock or options under the Equity Incentive Plan, or to any issuance to a strategic partner in a transaction approved by the Board of Directors.")
C(265, "Issue 23 (memo flagged MFN as 'overbroad'). Draft: any equity issuance, 18 months, no exclusions, favorability judged by a Series B majority (Cascade) on 'totality of economic and governance terms'. Markup: Preferred issued for cash, 12 months, economics only, Board determination, Excluded Issuances carved out. Client confirm the 12-month window.")

# Founder vesting
R(269, "(a) No Revesting. Each Key Holder's Founder Shares are fully vested as of the Closing Date, and no new vesting schedule, repurchase right, or forfeiture condition shall be imposed on the Founder Shares by reason of this Agreement. [To the extent any Founder Shares remain subject to vesting under a restricted stock agreement in effect prior to the Closing Date, such shares shall continue to vest in accordance with such existing agreement and all service with the Company since March 14, 2020 shall be credited.]")
C(269, "Issue 3 (CRITICAL — memo IV.E; Tier 1 'walk-away'). Revesting of 100% with no credit for ~5 years of service is deleted. Confirm the existing founder restricted stock agreements: the cap table shows the founder shares 'Fully Vested' but adds 'subject to existing vesting schedule from incorporation' — the bracketed language depends on which is correct.")
D(270); D(271); D(272)
R(273, "(b) Double-Trigger Acceleration. If, within twelve (12) months following the consummation of a Change of Control, a Key Holder's employment is terminated by the Company without Cause or by such Key Holder for Good Reason (each as defined in such Key Holder's employment agreement with the Company), then one hundred percent (100%) of the then-unvested Founder Shares held by such Key Holder shall immediately vest.")
C(273, "Issue 3. Double-trigger 100% acceleration (memo IV.E). The draft's single-trigger 25% and its 'no double-trigger' language are deleted. Single-trigger leaves 75% of founder equity at the acquirer's mercy.")
R(274, "(c) No Single-Trigger Acceleration. No vesting acceleration shall occur solely by reason of the consummation of a Change of Control.")
R(276, "(e) Repurchase Option. Any Founder Shares that are unvested as of the termination of a Key Holder's service with the Company (and only to the extent so unvested) shall be subject to a repurchase option in favor of the Company, exercisable within ninety (90) days after such termination, at a repurchase price equal to the lower of (i) the original cost basis of such shares or (ii) the then-current fair market value of such shares.")
R(277, "(f) Acknowledgment. The Parties acknowledge that Dr. Amara Osei holds 4,000,000 shares of Common Stock and Dr. Raj Venkatesh holds 3,500,000 shares of Common Stock, and that each Key Holder has served the Company continuously since the Company's incorporation on March 14, 2020 (approximately four (4) years and eleven (11) months as of the anticipated Closing Date), and that all such service is credited for all purposes of this Agreement.")
C(277, "Issue 3. Draft says 'four years and ten months'. From March 14, 2020 to Feb. 28, 2025 is four years and eleven months. Corrected; the 'no credit' concept is the issue, not the arithmetic.")

# Non-compete
R(279, "(a) Non-Competition. Each Key Holder agrees that, during such Key Holder's period of service with the Company and for a period of twelve (12) months following the termination of such service for any reason, whether voluntary or involuntary, and whether with or without cause (the \"**Restricted Period**\"), such Key Holder shall not, directly or indirectly, whether as an owner, partner, stockholder, member, director, officer, employee, agent, consultant, advisor, independent contractor, or in any other capacity, own, manage, operate, control, be employed by, consult for, render services to, participate in, or be connected in any manner with the ownership, management, operation, or control of any business, entity, or enterprise that develops, markets, or sells AI-driven oncology diagnostics (a \"**Competing Business**\") in the United States. This Section 5.8(a) shall be applied, to the extent applicable, in compliance with M.G.L. c. 149, § 24L (including any required garden leave payment or other mutually agreed consideration).")
C(279, "Issue 8 (HIGH — memo IV.F). Scope narrowed from 'any AI in any healthcare or life-sciences application, anywhere in the world' to AI-driven oncology diagnostics (memo primary). 24 → 12 months (M.G.L. c.149 §24L caps non-competes at 12 months and requires garden leave or other agreed consideration). Under §24L the covenant is also unenforceable against employees terminated without cause or laid off; employment counsel to confirm how the §24L notice and consideration rules apply to a covenant given in an investment agreement. Fallback (memo): 12 months, 'AI-driven diagnostic tools for oncology detection'.")
S(280, ("During the Restricted Period, each Key Holder", "During the twelve (12) months following the termination of such Key Holder's service with the Company, each Key Holder"))
C(280, "Issue 8. Non-solicit of employees and customers for 12 months is acceptable (memo IV.F: 'we do not propose changing'). Period conformed to the 12-month period.")
R(281, '(c) Scope of "Key Holder." For purposes of this Section 5.8, "Key Holder" means only the persons listed on Schedule B.')
C(281, "Issue 24. Conforming change to the definition deletion; the 2% common-holder sweep is removed everywhere.")

# Exclusivity
S(285, ("ending on the date that is ninety (90) days thereafter", "ending on the date that is thirty (30) days thereafter"))
C(285, "Issue 14 (MODERATE — memo IV.N, Tier 3 trading card). Ninety days runs to ~May 4, 2025, two months past the Feb. 28 target closing, and would bar a bridge or venture-debt facility after the Company is funded. Diligence is a closing condition (§6.1(g)); it does not justify a 90-day lock-out. Thirty days from a Feb. 3 signing ends Mar. 5, 2025.")
S(290, ("within twenty-four (24) hours", "within two (2) business days"))
IN(289, "Notwithstanding the foregoing, nothing in this Section 5.9 shall restrict the Company from (A) entering into or performing commercial, licensing, collaboration, clinical trial, or supply agreements in the ordinary course of business, (B) incurring indebtedness permitted under Section 5.1(vi), or (C) [responding to any unsolicited proposal to the extent the Board of Directors determines in good faith, after consultation with outside counsel, that failure to do so would be inconsistent with its fiduciary duties].", kind="body", ref=289,
   comment="Issue 14. Ordinary-course carve-outs added (not in memo). Bracketed clause (C) is a fiduciary out — client to confirm.")
R(291, "(c) Termination of Exclusivity Period. The Exclusivity Period shall terminate automatically upon the earliest of (i) the Closing, (ii) the thirtieth (30th) day following the Agreement Date, and (iii) the termination of this Agreement in accordance with Article VIII.")
C(291, "Issue 14 (memo IV.N: 'automatically terminate upon the earlier of closing or 30 days'). Memo Tier 3 concession: 30 days is acceptable.")

# Article VI conditions
R(296, "(a) Representations and Warranties. The representations and warranties of the Company set forth in Article III shall be true and correct (disregarding all qualifications as to materiality and Material Adverse Effect) as of the Agreement Date and as of the Closing Date as though made on and as of such date, except where the failure to be so true and correct would not, individually or in the aggregate, reasonably be expected to have a Material Adverse Effect; provided that the Fundamental Representations shall be true and correct in all material respects (except to the extent such representations and warranties speak as of a specific date, in which case they shall be true and correct as of such date).")
C(296, "Issue 19 (added — not in memo). Customary bring-down standard for non-fundamental reps: MAE qualifier. The draft's 'true in all material respects (or all respects for MAE-qualified reps)' is a walk right on any material breach; with an 18-month survival, the bring-down should match the indemnity structure.")
S(299, ("in form and substance satisfactory to the Lead Investor.", "in substantially the forms attached hereto as Exhibits A through D (with such changes as are approved by the Company and the Lead Investor)."))
C(299, "Issue 30. Closing deliverables must be agreed in form before signing. The Lead Investor's satisfaction is not a standard; forms should be fixed. Exhibits A–D are currently summaries marked 'to be attached'.")
R(301, "(f) Key Holder Covenants. Each Key Holder shall have executed and delivered the restrictive covenant agreement contemplated by Section 5.8, in the form attached as an exhibit hereto or otherwise in a form reasonably acceptable to the Company and such Key Holder.")
C(301, "Issue 3 / 8 / 19. Original condition required new employment agreements with founder revesting, 'satisfactory to the Lead Investor in its discretion'. Revesting deleted; founders' employment terms are a matter between the Company and the founders, not an investor condition.")
S(302, ("the results of which shall be satisfactory to the Lead Investor in its sole discretion.", "the results of which shall be reasonably satisfactory to the Lead Investor, and the Lead Investor shall have confirmed such completion to the Company in writing no later than ten (10) business days prior to the Closing Date."))
C(302, "Issue 19. Memo §V accepts this condition on a 'reasonable satisfaction' standard. The draft says 'sole discretion' — a materially different walk right. Restored to the memo's standard, with a completion deadline.")
D(303)
C(303, "Issue 18 (added — not in memo). Fairness-opinion condition deleted. A fairness opinion is an M&A device; it is not a customary condition to a primary financing; it is at the Company's expense; and its only effect is to give the Lead Investor a free walk right based on a banker's view it can reject. The transmittal email justifies it on 'volatility in life sciences valuations' — that is a reason to price the round, not a closing condition. Fallback: none; if pressed, the Lead Investor may obtain its own opinion at its cost, not as a condition.")
S(305, ("in customary form and substance satisfactory to the Lead Investor's counsel.", "in customary form, limited to the due organization of the Company and the due authorization, valid issuance, and non-assessability of the Shares, and reasonably satisfactory to the Lead Investor's counsel."))
C(305, "Issue 19. Opinion scope narrowed to the customary NVCA corporate matters; a general 'satisfactory to investor counsel' opinion gives the Lead Investor a further discretionary walk right.")
IN(308, "(n) **Series A Consent.** The Series A Consent shall have been obtained and shall be in full force and effect, and the Company shall have executed such amendments to the Series A SPA (including Section 5.1 thereof) as are necessary to implement Section 5.2.", kind="body", ref=308,
   comment="Issue 15 (GATING). Added as a condition for the Purchasers and mirrored in §6.2(d) for the Company. Without this, the Company cannot satisfy §3.3 and the Series B would be issued senior to Series A in breach of Series A SPA §8.1(c).")
IN(308, "(o) **Stockholder Joinders.** Each holder of Series A Preferred Stock shall have executed and delivered a joinder to the Investors' Rights Agreement, the Voting Agreement, and the Right of First Refusal and Co-Sale Agreement, as applicable.", kind="body", ref=308,
   comment="Issue 30. Helix (Series A holder) must sign the IRA, Voting Agreement and ROFR/Co-Sale.")
S(337, ("not cured within fifteen (15) business days following written notice", "not cured within thirty (30) days following written notice"))
C(337, "Issue 19. Cure period extended from 15 business days to 30 days (not in memo; customary).")
IN(313, "(d) **Series A Consent.** The Series A Consent shall have been obtained in accordance with Section 6.1(n).", kind="body", ref=313)

# Article VII
D(320)
S(319, ("Transaction Agreement; or", "Transaction Agreement."))
C(320, "Issue 9. General indemnity for pre-closing 'claims arising from the Company's business' is not representation-based and would make the Company an insurer of its own pre-closing liabilities. Deleted. (To our understanding the NVCA model Series Preferred SPA has no post-closing company indemnity article; the draft's Article VII goes beyond the model form the transmittal email describes. Confirm against the current NVCA form before citing it to Breckenridge Sloane.)")
R(321, "(b) Survival. The representations and warranties of the Company set forth in Article III shall survive the Closing for the applicable period set forth in Section 3.34. No claim for indemnification with respect to a breach of any representation or warranty may be made after the expiration of the applicable period, except with respect to claims for which a written notice of claim has been delivered to the Company prior to such expiration, which claims shall survive until finally resolved.")
R(322, '(c) Indemnification Cap. The aggregate liability of the Company under this Article VII shall not exceed six million three hundred thousand dollars ($6,300,000) (the "**Indemnification Cap**"), which represents fifteen percent (15%) of the Aggregate Purchase Price. Notwithstanding the foregoing, the Indemnification Cap shall not apply to claims based on Fraud. "**Fraud**" means actual and intentional fraud under Delaware common law by the Company with respect to the making of the representations and warranties in Article III, and does not include equitable fraud, constructive fraud, negligent misrepresentation, or any claim based on recklessness.')
C(322, "Issue 9 (HIGH — memo IV.H). Cap 15% ($6.3M) per memo. Fraud carve-out narrowed (Delaware common-law fraud only; excludes recklessness and equitable fraud). The draft carved out 'willful misconduct' generally, which is broader than fraud.")
R(323, '(d) Basket; De Minimis. The Company shall have no liability under Section 7.1(a)(i) (A) for any individual claim (or series of related claims arising from the same facts) involving Losses of less than fifty thousand dollars ($50,000), which claims shall not count toward the Basket described in clause (B); and (B) unless and until the aggregate Losses for all claims under Section 7.1(a)(i) exceed four hundred twenty thousand dollars ($420,000) (the "**Basket**"), at which point the Company shall be liable for all such Losses from the first dollar (and not only for the excess over the Basket).')
C(323, "Issue 9 (memo IV.H). Tipping basket of $420,000 (1% of the round) with a $50,000 per-claim de minimis, per memo. Draft had no basket and first-dollar recovery for any breach.")
S(324, ("Except for claims based on fraud,", "Except for claims based on Fraud,"))
IN(324, "(f) **No Recovery for Known Breaches.** No Purchaser Indemnitee shall be entitled to indemnification under this Article VII with respect to any breach or inaccuracy of which such Purchaser had actual knowledge prior to the Closing.", kind="body", ref=324,
   comment="Issue 25 (added — not in memo). Anti-sandbagging. Delaware is generally pro-sandbagging, and §3.34 of the draft affirmatively preserves claims 'regardless of any investigation'. Without this clause the Lead Investor can close with knowledge of a problem and claim against the Company later.")
IN(324, "(g) **Limitations on Damages.** In no event shall the Company be liable under this Article VII for punitive or exemplary damages, or for consequential, special, or indirect damages or lost profits, or for any diminution in value or damages calculated by reference to any multiple of earnings, revenue, or other metric, except to the extent actually paid to a third party. Losses shall be net of insurance proceeds and tax benefits actually realized.", kind="body", ref=324,
   comment="Issue 25 (added). Standard limitation; the draft's 'Losses' definition captures every category of damages, including multiples of revenue.")
R(325, "Section 7.2 — [Reserved]")
D(326)
C(325, "Issue 24 (CLIENT DECISION REQUIRED). The draft makes each founder personally liable, severally, for breaches of the founders' reps and covenants, capped at the FMV of their Founder Shares. That is unusual for a preferred financing and falls on the Company's principals personally. Deleted as the markup position; if the client wants to offer a concession, cap at net proceeds actually received by each founder in the Series B and make it several. Founders should consider independent counsel on this point.")

# Article IX
S(376, ("Series B Preferred Stock purchased pursuant hereto. No waiver", "Series B Preferred Stock purchased pursuant hereto; provided that any amendment or waiver that would adversely and disproportionately affect any Purchaser relative to the other Purchasers shall also require such Purchaser's written consent. No waiver"))
C(376, "Issue 34. Cascade alone (66.7% of Series B) can amend or waive this Agreement for all Series B holders, including Helix and the individual investors. Proportionality protection added. Low priority; client may accept without markup.")
S(384, ("payable at the Closing.", "payable at the Closing, and no such amount shall be payable if this Agreement is terminated prior to the Closing."))
C(384, "Issue 34. Accepted per memo (Tier 3 / no markup): Company pays Breckenridge Sloane up to $175,000, payable only at Closing. Confirm the fee engagement letter (transmittal email says it will be sent separately) is capped at this figure.")
S(388, ("(c) in connection with the enforcement of such Party's rights under this Agreement.", "(c) in connection with the enforcement of such Party's rights under this Agreement, or (d) in the case of the Company, to its existing stockholders, prospective acquirers, and financing sources (in each case subject to customary confidentiality obligations) and to its auditors, and in the case of any Purchaser, to its bona fide limited partners and prospective investors subject to customary confidentiality obligations."))
C(388, "Issue 34. Confidentiality carve-outs for Company's existing stockholders and financing sources (Series A holders are a necessary audience for this document).")
C(350, "Issue 34. No markup. Note: Series A SPA §11.2 used binding arbitration in Boston. The Company may prefer arbitration for consistency with the Series A structure; this is a low-priority point, not an issue for the first turn.")
C(341, "Issue 14. Section 8.2(a) (no-shop survives termination for the full period) is deleted. The Company should not remain bound by exclusivity if the Lead Investor walks away.")
D(342)
S(343, ("(b) the provisions of this Article VIII", "(a) the provisions of this Article VIII"))
S(344, ("(c) termination shall not release", "(b) termination shall not release"))

# ---------------------------------------------------------------- Schedule A (table 0) and exhibits
TBL[(0, 1, 2)] = "3,485,187"
TBL[(0, 2, 2)] = "622,354"
TBL[(0, 3, 2)] = "746,825"
TBL[(0, 4, 2)] = "186,706"
TBL[(0, 5, 2)] = "186,706"
TBL[(0, 6, 2)] = "5,227,778"
TBL[(0, 2, 1)] = "[300 Berkeley Street, Suite 3100, Boston, MA 02116] [CONFIRM]"
C(442, "Issue 31. Helix Seed address in Schedule A (Palo Alto) differs from the Series A SPA §11.8 address (Boston); bracketed. Email address in Series A §11.8 (pnarasimhan@) also does not match the name Priya Narayanan — confirm.")
C(442, "Issue 17. Schedule A recomputed. Each Purchaser's shares = commitment ÷ $8.034, rounded down. Draft allocations exceed that by 499 (Cascade), 248 (Helix), 248 (Ridgeway), and 1 each (Marsh, Emerald): total 997. Aggregate is 5,227,778 (not 5,228,775; memo and cap table use 5,228,279, which is also wrong). Cascade's share of Series B becomes 66.67% (still a majority). Cap table must be re-run.")
S(454, ("One and one-half times (1.5x) the Original Issue Price of $8.034 per share, plus all Accrued Dividends, non-participating", "One times (1x) the Original Issue Price of $8.034 per share, plus any declared but unpaid dividends, non-participating"))
R(455, "•  Dividends: Non-cumulative; no accruing or cumulative dividend; dividends payable only when, as, and if declared by the Board of Directors, participating with Common Stock on an as-converted basis.")
S(456, ("Broad-based weighted average, with full ratchet override for Down Rounds occurring within eighteen (18) months of the Closing Date.", "Broad-based weighted average only (no full ratchet)."))
C(454, "Exhibit A (Restated Certificate summary) must be conformed to the final SPA: 1x preference, no dividends, broad-based anti-dilution only. The Restated Certificate also requires Series A consent (Series A SPA §8.1(a), (b), (l)).")
C(463, "Issue 30. Exhibits B–D are one-paragraph summaries of documents not yet circulated. Registration rights terms (2 S-1 demands, unlimited S-3) cannot be assessed without the draft. Request the IRA, Voting and ROFR drafts from Breckenridge Sloane before the call the week of January 20.")
S(479, ("Series B Secondary Sale Carve-Out: As set forth in Section 5.4(c) of the Agreement.", "Permitted Transfers: As set forth in Section 5.4(c) of the Agreement."))
C(479, "Issue 10. Series B secondary carve-out deleted; the Exhibit D summary is conformed.")

# ---------------------------------------------------------------- consistency fixes (stale cross-references)
D(38)
C(38, "Issue 7. Definition deleted with the full-ratchet override (§2.5(d)).")
S(93, ("Subject to Section 2.5(d), if the Company", "If the Company"))
S(120, ("Liquidation Preference, Accrued Dividends, anti-dilution", "Liquidation Preference, anti-dilution"))
