# ISSUE CATALOG

## A. CAPITALIZATION / NUMBERS

### A1. Whitfield ownership % — 22.4% vs 17.35% (CRITICAL)
- Term sheet §1.4: "approximately 22.4%"
- Draft recital: "approximately 22.4%"
- Cap table (Meridian, Post-Money): 17.35% (5,000,000/28,825,000)
- Memo: "approximately 22.4%"
- Math: 5,000,000/28,825,000 = 17.35%. 22.4% is WRONG.
- Where does 22.4% come from? 5,000,000/22,325,000 = 22.4% (pre-money FD denominator, no ESOP expansion, no Series C). So 22.4% used pre-money denominator.
- Impact: recital misstates ownership. Also affects "Major Investor" analysis, drag, etc.

### A2. Pre-money fully diluted share count — 23,825,000 vs 22,325,000
- Term sheet §1.4: 23,825,000 (inclusive of ESOP expansion)
- Cap table Pre-Money tab: 22,325,000 (pre-ESOP expansion)
- Cap table Post-Money tab: pre-money valuation uses 23,825,000
- Draft Schedule B: pre-money valuation 23,825,000 x 9.50 = 226,337,500
- So the term sheet/cap table post-money tab treat ESOP expansion as pre-money (dilutive to existing holders, not to Whitfield). This is a real economic point: the 1,500,000 ESOP expansion is included in the pre-money denominator, meaning existing holders bear the dilution. Whitfield's 17.35% reflects this.
- Note: term sheet §1.5 says "Pre-Closing Fully Diluted Shares: 22,325,000" (pre-ESOP). And §1.4 says 23,825,000 (post-ESOP). Both appear in term sheet. The 22.4% is computed off 22,325,000.

### A3. Founder options not reflected in term sheet cap summary
- Term sheet §1.5: "2,100,000 options outstanding" — but cap table shows 1,000,000 of those are Founder options (Ramachandran 600,000, Ellison 400,000) at $1.20.
- Term sheet common breakdown lists Founders' common only, doesn't mention their options.
- Draft Schedule A lists Key Holders with common only; Schedule B lists options as a pool.
- Minor but worth noting for accuracy.

### A4. Series A/B pre-closing ownership % in term sheet wrong
- Term sheet §1.5: Ridgeline ~18.7%, Summit ~16.2%
- Cap table: Ridgeline 24.64%, Summit 21.28% (pre-money FD 22,325,000)
- 5,500,000/22,325,000 = 24.64%; 4,750,000/22,325,000 = 21.28%
- 18.7% and 16.2% don't match any denominator. Possibly computed off a different base. Flag as data integrity issue.

## B. BOARD / GOVERNANCE

### B1. Board composition — Founder seats vs CEO seat (SIGNIFICANT)
- Existing agreement §2.1: 5 directors = Series A Director, Series B Director, CEO Director (Ramachandran, as CEO), Key Holder Director (Ellison), Independent Director (Huang).
- Term sheet §3.1: 7 directors = Ramachandran (Co-Founder/CEO seat), Ellison (Co-Founder/CTO seat), Chen (Series A), Okafor (Series B), Kessler (Series C), Huang (Independent), TBD (Independent).
- Draft §2.1: 7 directors = 2 Founder Directors (designated by holders of majority of Common held by Founders; Ramachandran seat conditioned on holding 1,000,000 shares, Ellison seat conditioned on 1,000,000 shares), Series A, Series B, Series C, 2 Independent.
- ISSUE: Draft converts the CEO seat into a "Founder Director" seat designated by Founders, and adds a second Founder seat. This changes the character: existing agreement had CEO seat (tied to office) + Key Holder seat. Draft has 2 Founder-designated seats tied to share ownership thresholds (1,000,000 each). 
- ISSUE: Draft §2.1(b) says Founder Directors designated by "holders of a majority of the shares of Common Stock then held by the Founders" — but then says each Founder designates one seat if they hold 1,000,000+. Internal tension: collective designation vs individual designation.
- ISSUE: Draft removes the CEO-as-director concept. If Ramachandran ceases to be CEO but holds 1,000,000 shares, she keeps a board seat. Term sheet says "Co-Founder/CEO seat." Ambiguity.
- ISSUE: Draft §2.1(f) Independent Directors: "mutually agreed upon by the Founders and the Investors." Term sheet §3.1: "mutually agreed by the Founders and the Investor Directors." Existing agreement §2.1(e): mutually acceptable to (i) majority Preferred and (ii) majority Common held by Key Holders. Three different formulations. Grafton email flags this as open.
- ISSUE: No fallback mechanism for 7th director deadlock (memo §IV specifically requests "a fallback mechanism if the parties cannot agree within a reasonable timeframe"). Draft has none.

### B2. Board observer rights — Major Investor definition mismatch
- Term sheet §3.1: "Each Major Investor ... entitled to designate one (1) non-voting board observer."
- Draft §2.4(a): "Each Major Investor that does not have a representative serving on the Board."
- Draft §2.4 gives observers committee access too; term sheet says board meetings only. Minor expansion.
- ISSUE: With Major Investor threshold at 500,000 Preferred (or 250,000 Series C), and only 3 preferred holders, all 3 have board seats, so observer right is largely moot now but matters for future holders.

### B3. Board approval matters — Investor Director consent (SIGNIFICANT)
- Term sheet §3.2: Board matters requiring approval of full Board INCLUDING affirmative vote of at least one Investor Director: (a) annual budget; (b) hiring/termination/comp of CEO or other C-suite; (c) related-party transactions >5% holder; (d) acquisitions/dispositions >$5,000,000.
- Draft §2.5: CEO and CFO hiring/termination/comp require Board + at least one Investor Director. Other executive officers: Board oversight only.
- ISSUE: Term sheet §3.2(b) covers "CEO or any other C-suite executive officer" — draft §2.5(a) only covers CEO and CFO. Narrower than term sheet. CTO, COO, etc. not covered.
- ISSUE: Term sheet §3.2(a) annual budget requires Investor Director approval — draft §2.5 does NOT include budget approval as a Board matter requiring Investor Director vote. (Budget appears only as information right §6.1(c).) GAP.
- ISSUE: Term sheet §3.2(c) related-party transactions with >5% holder — draft §2.5 omits; appears only as protective provision §3.1(i) with $120,000 threshold. Different mechanism.
- ISSUE: Term sheet §3.2(d) acquisitions/dispositions >$5,000,000 — draft §2.5 omits entirely. GAP.
- ISSUE: Draft §2.5(a) adds CFO (not in term sheet's board-matters list, though term sheet §3.2(b) says "C-suite").
- ISSUE: Draft §2.2(a) general board voting = majority of directors present at quorum. No quorum definition. Memo §IV requests "adequate quorum and deadlock provisions." Draft has no quorum number and no deadlock provision. GAP.

### B4. Chair
- Draft §2.2(d): Ramachandran Chair "for so long as she serves as a director." Existing agreement: CEO serves as Chair. Term sheet: Ramachandran Board Chair. Consistent enough.

### B5. Committees
- Draft §2.3 creates Audit and Compensation Committees (3+ members, 1 Independent, 1 Investor Director). Not in term sheet or existing agreement. New addition — favorable to investors. Note: with 7 directors and 2 Independent + 3 Investor Directors, composition feasible. But "at least one Investor Director" on comp committee could conflict with CEO comp approval. Minor.

## C. PROTECTIVE PROVISIONS

### C1. Series C protective provisions — threshold (SIGNIFICANT)
- Term sheet §4.1: "So long as ANY shares of Series C remain outstanding" — Series C consent rights.
- Draft §3.2: "So long as at least 2,500,000 shares of Series C remain outstanding" (50% of 5,000,000).
- ISSUE: Draft's 50% threshold is materially narrower than term sheet's "any shares." Whitfield loses protective rights if it sells down below 50%. Term sheet says any shares. DISCREPANCY.
- Note: existing agreement used 50% thresholds for Series A and B. So draft is consistent with existing agreement style but NOT with term sheet for Series C.

### C2. Series C protective provisions — scope
- Term sheet §4.1 list: (a) charter/bylaws adverse amendment; (b) senior/pari passu issuance; (c) Deemed Liquidation Event; (d) indebtedness >$3,000,000; (e) capex >$2,000,000; (f) redemptions/repurchases; (g) dividends; (h) board size; (i) hire/terminate CEO.
- Draft §3.2 list: (a) charter/bylaws adverse to Series C specifically; (b) senior/pari passu; (c) Deemed Liquidation Event; (d) board size; (e) indebtedness >$3,000,000; (f) capex >$2,000,000; (g) dividends; (h) redemptions; (i) hire/terminate CEO.
- Substantively aligned. Good.
- ISSUE: Term sheet §4.1(a) "adversely affects the rights... of the Series C" — draft §3.2(a) adds "specifically." Minor narrowing.

### C3. All-Preferred protective provisions (SIGNIFICANT)
- Term sheet §4.2: All-Preferred consent (majority of all Preferred as-converted) for: (a) create new class/series; (b) increase/decrease authorized shares of any class; (c) amend/modify/terminate the existing Stockholder Agreement; (d) increase ESOP shares beyond the expansion.
- Draft §3.1: All-Preferred consent for: (a) charter/bylaws adverse amendment; (b) senior/pari passu issuance; (c) Deemed Liquidation Event; (d) dividends; (e) redemptions; (f) board size; (g) indebtedness >$3,000,000; (h) capex >$2,000,000; (i) related-party transactions >$120,000.
- ISSUE: Draft §3.1 does NOT include term sheet §4.2(a) "create any new class or series of equity securities." GAP.
- ISSUE: Draft §3.1 does NOT include term sheet §4.2(b) "increase or decrease authorized shares of any class." GAP.
- ISSUE: Draft §3.1 does NOT include term sheet §4.2(c) "amend/modify/terminate the Stockholder Agreement." GAP — important.
- ISSUE: Draft §3.1 does NOT include term sheet §4.2(d) "increase ESOP beyond expansion." GAP.
- ISSUE: Draft §3.1 adds items not in term sheet §4.2 (dividends, redemptions, board size, indebtedness, capex, related-party) — these duplicate Series C §3.2 items but at all-Preferred level. This actually gives Series A/B holders consent rights over things term sheet reserved to Series C. Could create inter-series friction (memo §V flags this risk).
- ISSUE: Draft §3.1(i) related-party threshold $120,000 — term sheet §3.2(c) used ">5% holder" with no dollar threshold. Inconsistent.

### C4. Series A/B protective provisions dropped
- Existing agreement §3.1 (Series B) and §3.2 (Series A) had separate protective provisions.
- Draft collapses into §3.1 (all-Preferred) and §3.2 (Series C only). Series A and Series B lose their separate class protective provisions.
- ISSUE: This is a material change to existing investors' rights. Series A/B holders previously had separate class vetoes (e.g., Series B on indebtedness >$2,000,000, capex >$1,500,000). Now they only have all-Preferred rights. Need to confirm Ridgeline/Summit Ridge consent. Also §8.2(b) disproportionate-effect protection.
- Note: term sheet §4.2 says all-Preferred provisions apply "to the extent not already covered by the Series C-specific protective provisions." Draft doesn't have that carve-out language.

## D. TRANSFER RESTRICTIONS

### D1. ROFR — exercise periods missing (SIGNIFICANT)
- Term sheet §6.1: "Specific exercise periods, pricing mechanics, notice requirements, and over-allotment procedures shall be set forth in the definitive ... Agreement."
- Existing agreement §4.1: Company ROFR 15 business days; Investor secondary 10 business days; over-allotment 5 business days; completion within 60 days.
- Draft §4.2: Transfer Notice 30 days prior; Company ROFR — NO exercise period stated; Investor secondary ROFR — NO exercise period; NO over-allotment provision; completion — no time limit.
- ISSUE: Draft §4.2(b) "The Company may exercise such right by delivering written notice" — no deadline. §4.2(c) no deadline. §4.2(d) no completion window. These are unenforceable/ambiguous. MAJOR DRAFTING GAP.
- ISSUE: Draft §4.2 applies ROFR to "any Key Holder" transferring "any shares of capital stock" — existing agreement limited to Common Stock. Draft expands to all capital stock (including preferred). Term sheet §6.1 says "any proposed transfer of shares by any stockholder." Broader. Note.

### D2. Co-sale rights — trigger and mechanics
- Term sheet §6.2: co-sale on Founder transfer of >50,000 shares of Common; pro rata based on fully diluted ownership %.
- Draft §4.3(a): trigger = Founder transfer >50,000 shares of Common. OK.
- Draft §4.3(c): pro rata = Investor's as-converted Common / (all electing Investors' as-converted Common + transferring Founder's shares). 
- ISSUE: Term sheet says "based on each participating holder's fully diluted ownership percentage." Draft uses a different formula (relative to electing investors + founder). Existing agreement §4.2(a) used same formula as draft. So draft follows existing agreement, not term sheet. Note discrepancy.
- ISSUE: Draft §4.3(b) "within the time period specified in the applicable Transfer Notice" — but Transfer Notice is defined in §4.2(a) as 30 days prior; no specific co-sale exercise period. Ambiguous.
- ISSUE: Draft §4.3 only gives co-sale to "each Investor" — term sheet §6.2 says "Holders of Preferred Stock." Consistent.
- ISSUE: Draft §4.3(f) provides a remedy (founder must buy back) — good, not in term sheet.

### D3. Lock-up — consent threshold (SIGNIFICANT)
- Term sheet §6.3: General lock-up 180 days; consent of Board "including at least one Investor Director." Founder lock-up additional 365 days.
- Draft §4.4(a): General lock-up 180 days; consent of Board "including the affirmative vote of at least two (2) Investor Directors."
- Draft §4.4(b): Founder lock-up 365 days; consent of Board including at least TWO Investor Directors.
- ISSUE: Draft requires TWO Investor Directors; term sheet requires ONE. DISCREPANCY. Harder to get consent.
- ISSUE: Grafton email says "the Founders specifically requested the enhanced lock-up structure." But term sheet §6.3 says 180 + 365. Draft matches durations. The consent threshold is the discrepancy.
- ISSUE: Draft §4.4(a) applies lock-up to "no Stockholder" — term sheet §6.3 "All stockholders." Consistent. But note: lock-up applies to Investors too, which is unusual (investors locked up 180 days from closing). Term sheet says "All stockholders." OK per term sheet.

### D4. Drag-along — consideration floor and trigger
- Term sheet §6.4: Qualified Sale = approval of (i) majority of all Preferred as single class + (ii) Board incl. at least one Investor Director. Consideration floor $150,000,000.
- Draft §4.5(a): Qualified Sale = Change of Control with aggregate consideration >$150,000,000. OK.
- Draft §4.5(b): trigger = (i) majority of Preferred + (ii) Board incl. at least one Investor Director. OK.
- ISSUE: Term sheet §6.4 says "aggregate consideration payable to all stockholders ... equals or exceeds $150,000,000." Draft §4.5(a) says "exceeds $150,000,000" (strictly greater). Minor: "equals or exceeds" vs "exceeds." At exactly $150M, term sheet triggers, draft doesn't.
- ISSUE: Draft §4.5(a) defines Qualified Sale as "Change of Control transaction" — Change of Control defined in §1.1 includes 50% voting threshold, asset sale, IP sale. Term sheet §6.4 says "Qualified Sale." Existing agreement §4.5 tied to Deemed Liquidation Event. Draft uses Change of Control (broader/different). Note.
- ISSUE: Draft §4.5(c)(ii) waives appraisal/dissenters' rights. Term sheet doesn't mention. Existing agreement did. OK.
- ISSUE: Draft §4.5(f) indemnification capped at net proceeds; §4.5(g) escrow capped at 10%. Term sheet silent. Existing agreement capped at total proceeds, no 10% escrow cap. Draft's 10% escrow cap is investor-favorable. Note.
- ISSUE: Memo §III says floor should be no less than 1.5x liq pref = $123,375,000; $150M acceptable. Draft $150M OK.

### D5. Permitted transfers
- Term sheet §6.5: (a) Founder family/trust; (b) institutional investor to affiliate; (c) Board-approved (incl. 1 Investor Director).
- Draft §4.6(a): (i)-(iii) Founder family/trust/wholly-owned entity; (iv)-(vi) Investor to affiliate/same-manager fund/LP or GP member.
- ISSUE: Draft §4.6 omits term sheet §6.5(c) "other transfers approved by the Board (including at least one Investor Director)." GAP — no Board-approved permitted transfer catch-all.
- ISSUE: Draft §4.6(a)(vi) allows Investor transfer to "any limited partner of such Investor or any member or partner of the general partner" — very broad; term sheet §6.5(b) only says "affiliated entity under common control." Draft is broader (could allow transfer to LPs, which is a significant expansion). Note.
- ISSUE: Draft §4.6(b)(ii) requires 10 business days' notice for permitted transfers. Term sheet silent. OK.

### D6. Lock-up vs ROFR/co-sale interaction
- Draft §4.4 lock-up applies to all Stockholders for 180 days from closing. But §4.2 ROFR and §4.3 co-sale also apply. During lock-up, no transfers anyway. Fine.

## E. INFORMATION RIGHTS

### E1. Major Investor definition
- Term sheet §7.1: 500,000 Preferred (as-converted) OR 250,000 Series C.
- Draft §1.1: same. OK.
- ISSUE: "as-converted basis" — term sheet says "on an as-converted basis" for both. Draft says "500,000 shares of Preferred Stock (as adjusted for stock splits...)" — drops "as-converted." Minor.

### E2. Delivery timelines (SIGNIFICANT)
- Term sheet §7.2: annual audited within 120 days; quarterly within 45 days; budget 30 days prior.
- Draft §6.1: annual 120 days; quarterly 45 days; budget 30 days prior. MATCHES term sheet.
- Existing agreement §5.1: annual 90 days; quarterly 30 days; budget 30 days prior.
- ISSUE: Draft RELAXES timelines vs existing agreement (90→120, 30→45). Grafton email says "delivery timelines remain as in the existing agreement" — FALSE. Draft matches term sheet, not existing agreement. Email misstatement. Note.
- ISSUE: Draft §6.1(b) quarterly = "first three fiscal quarters" (excludes Q4). Existing agreement same. Term sheet says "each fiscal quarter." Minor.

### E3. Inspection rights
- Term sheet §7.2(iv): 10 business days' notice.
- Draft §6.2: 10 business days' notice. OK.
- Existing agreement §5.2: limited to twice per calendar year. Draft removes the twice-per-year limit. Expansion. Note.

### E4. Confidentiality
- Draft §6.3 adds confidentiality obligations. Term sheet silent. Existing agreement had confidentiality via inspection rights. OK.

## F. NON-COMPETE / NON-SOLICIT

### F1. Duration (SIGNIFICANT)
- Term sheet §8.1/8.2: 24 months post-termination.
- Draft §7.1/7.2: 24 months. MATCHES term sheet.
- Existing agreement §6.1/6.2: 12 months.
- ISSUE: Draft doubles duration vs existing agreement (12→24 months). Grafton email says provisions "were included at the Founders' request and reflect terms both Founders were comfortable with." But 24 months is a significant expansion from 12. Note.
- ISSUE: California enforceability. Memo §V flags La Jolla, CA office. California Bus. & Prof. Code §16600 voids non-competes; §16600.5 (2024) voids even out-of-state non-competes for CA employees. Both Founders — where do they work? Company HQ Austin, TX; La Jolla office. If Founders are CA-based or the covenant is applied to CA, unenforceable. Also 24-month non-compete likely overbroad. MAJOR RISK.
- ISSUE: Draft §7.1(a) non-compete applies to "any business competitive with the Company's business anywhere in the United States" — nationwide. Term sheet §8.1 same. But enforceability varies by state.
- ISSUE: Draft §7.1(b) defines "competitive" broadly (clinical decision support, healthcare analytics, digital health applications). Broad.
- ISSUE: Draft §7.1(a) carve-out: stockholder of <2% publicly traded company. Existing agreement had same + a "separate division" carve-out (§6.1(ii)). Draft DROPS the separate-division carve-out. Narrower for Founders. Note.
- ISSUE: Draft §7.2 non-solicit: no "material contact" limitation on customer non-solicit (existing agreement §6.2(ii) had "with whom the Key Holder had material contact"). Draft §7.2(b) covers ANY customer. Broader. Note.
- ISSUE: Draft §7.2 employee non-solicit has no 6-month lookback (existing agreement had "or was within the six (6) months immediately preceding"). Draft covers current employees only. Narrower. Note.
- ISSUE: Draft §7.1/7.2 apply to "Founders" only; existing agreement applied to "Key Holders" (which included the 5 Schedule A individuals). Draft §7.1 says "Each Founder." So Key Holders (Delgado, Nakamura, etc.) no longer subject to non-compete. Term sheet §8 says "Each Founder." Consistent with term sheet. Note.
- ISSUE: Draft §7.1(c) remedies: injunctive relief without bond. Existing agreement §6.3(b) same. OK.
- ISSUE: Draft DROPS existing agreement §6.3(c) reformation provision ("court is authorized and directed to reform"). Draft §8.8 severability has a general reform clause but not the specific covenant reformation. Note.

## G. REGISTRATION RIGHTS

### G1. Demand registration timing
- Term sheet §9.1: first demand not until 5 years after Closing.
- Draft §5.2(a): "after the date that is five (5) years following the Closing Date." OK.
- Existing agreement §7.1(a): 4 years after agreement or 6 months after IPO. Draft changes to 5 years after closing. Note.
- ISSUE: Draft §5.2(a) "up to two (2) registrations." Term sheet §9.1 "up to two (2)." OK.
- ISSUE: Draft §5.2(e) minimum offering size $10,000,000 — not in term sheet. New. Note.
- ISSUE: Draft §5.2(d) deferral 90 days, once per 12 months. Existing agreement same. OK.

### G2. S-3
- Term sheet §9.3: unlimited S-3, min $3,000,000.
- Draft §5.4: unlimited, min $3,000,000. OK.
- Existing agreement §7.3: max 2 per 12 months, min $2,000,000. Draft changes to unlimited. Note.

### G3. Piggyback
- Term sheet §9.2: standard piggyback with cutback.
- Draft §5.3: OK. Cutback priority: company first, then Holders pro rata, then others. Existing agreement same. OK.

### G4. Lock-up in IPO
- Term sheet §9.4: 180 days from effective date.
- Draft §5.6(a): 180 days. OK.
- Draft §5.6(c) limitation: applies only if all directors, officers, 1%+ holders subject to same. New. Investor-favorable. Note.

### G5. Registrable Securities definition
- Draft §5.1: includes Common held by Key Holders. Existing agreement §1.1: only conversion shares. Draft EXPANDS to Key Holder common. Note.
- ISSUE: Draft §5.1 "Registrable Securities" includes "all shares of Common Stock held by Key Holders" — this gives Founders registration rights. Term sheet §9 silent on scope. Note.

### G6. Termination of registration rights
- Draft §5.8: 5 years after IPO; Rule 144; Deemed Liquidation Event. Existing agreement §7.7 same. OK.

## H. TERM / TERMINATION / MISC

### H1. Termination
- Draft §8.1(b): IPO, Deemed Liquidation Event, or written consent of Company + majority Preferred + majority Key Holder Common.
- Existing agreement §9.10: same + dissolution/liquidation/winding up. Draft DROPS dissolution/liquidation. Minor.
- ISSUE: Draft §8.1(b)(i) terminates on "closing of the Company's initial public offering" — no Qualified IPO threshold. Existing agreement used "Qualified IPO" ($50M, $15/share). Draft drops the qualified threshold. So agreement terminates on ANY IPO. Note.

### H2. Survival
- Draft §8.1(c): registration rights, indemnification, confidentiality survive. Existing agreement §9.10(b): non-compete survives. Draft DROPS non-compete survival. ISSUE: non-compete/non-solicit should survive termination. GAP.

### H3. Dispute resolution — arbitration dropped
- Existing agreement §9.2: binding arbitration in Wilmington, DE (AAA), with carve-out for injunctive relief.
- Draft §8.4: exclusive jurisdiction Court of Chancery DE; §8.5 jury waiver. NO arbitration.
- ISSUE: Draft replaces arbitration with litigation. Material change. Term sheet §10.5 says governing law Delaware (silent on arbitration). Note — likely intentional but flag.

### H4. Amendments
- Draft §8.2(a): Company + majority Preferred + majority Key Holder Common. Existing agreement §9.4(a) same. OK.
- Draft §8.2(b): disproportionate effect requires affected series consent. Existing agreement §9.4(b) same. OK.

### H5. Spousal consent dropped
- Existing agreement Exhibit D: Form of Spousal Consent. Draft has no spousal consent. ISSUE: Founders are married? Unknown. But dropping spousal consent weakens transfer restrictions (community property). Note.

### H6. Employee agreements / PIIA dropped
- Existing agreement §8.1: PIIA requirement, vesting schedules. Draft DROPS. ISSUE: GAP. Term sheet silent. Note.

### H7. Use of proceeds dropped
- Existing agreement §8.5: use of proceeds. Draft DROPS. Term sheet silent. Minor.

### H8. Further assurances dropped
- Existing agreement §9.11. Draft DROPS. Minor.

### H9. Key person insurance
- Draft §7.5: $3,000,000 each. Existing agreement §8.3: $3,000,000 each. OK. Term sheet silent.

### H10. D&O insurance
- Draft §2.6(b): $5,000,000, 6-year tail. Existing agreement §8.2: $5,000,000. Draft adds 6-year tail. OK.

### H11. ESOP expansion
- Draft §7.3: 3,325,000 → 4,825,000; available 2,725,000. Matches term sheet §5.1(d) and cap table. OK.
- ISSUE: Draft §7.3 says "net of the 2,100,000 options currently outstanding" — 1,225,000 + 1,500,000 = 2,725,000. Correct.

### H12. Dividends
- Draft §7.4: 8% non-cumulative. Term sheet §2.1: 8% non-cumulative. OK.
- ISSUE: Draft §7.4 says "No dividends shall be declared or paid on any shares of Common Stock ... unless and until dividends on all outstanding shares of Preferred Stock have been declared and paid in full." Term sheet §2.1: "No dividends shall be declared, paid, or set aside on any shares of Common Stock unless equivalent dividends (on an as-converted basis) are simultaneously declared." Draft's "paid in full" is stricter than term sheet's "equivalent dividends simultaneously." Note.

### H13. Definitions issues
- Draft §1.1 "Change of Control" — new definition, not in existing agreement. Used in drag-along.
- Draft §1.1 "Deemed Liquidation Event" — "shall have the meaning ascribed in the Certificate of Incorporation." Existing agreement had a full definition. Draft defers to charter. OK but charter not yet available.
- Draft §1.1 "Fully Diluted Capitalization" — includes ESOP available shares. Used in recital (22.4% error).
- Draft §1.1 "Key Holders" — Founders + Schedule A. Existing agreement: Founders + Exhibit B (only Founders listed). Draft adds 5 individuals to Schedule A. Note: these 5 are "Other employees and early advisors" (1,400,000 shares). Draft makes them Key Holders subject to ROFR etc. Term sheet silent. Note.

### H14. Schedule A Key Holders
- Draft Schedule A lists 5 individuals totaling 1,400,000 shares. Matches term sheet "Other employees and early advisors 1,400,000."
- ISSUE: Draft Schedule A names specific individuals (Delgado 425,000; Nakamura 375,000; Kowalski 300,000; Finch 200,000; Chakraborty 100,000). These names don't appear in any other document. Need verification. Note.

### H15. Recital — Whitfield GP
- Draft recital: Whitfield "acting by and through its general partner, Whitfield Capital GP III, LLC." Signature page: "Whitfield Capital GP III, LLC, its General Partner." Consistent with term sheet. OK.

### H16. Summit Ridge GP name inconsistency
- Existing agreement signature: "Summit Ridge Capital Management, LLC, its General Partner."
- Draft signature: "Summit Ridge Capital GP, LLC, its General Partner."
- ISSUE: GP name changed. Need verification. Note.

### H17. Ridgeline GP name
- Existing agreement: "Ridgeline Ventures GP II, LLC, its General Partner."
- Draft: "Ridgeline Ventures GP II, LLC, its General Partner." Consistent. OK.

### H18. Notice provisions
- Draft §8.6: Company copy to Calloway Yates (Grafton). Existing agreement: Ashford & Laine. Updated. OK.
- ISSUE: Draft §8.6 Ridgeline/Summit Ridge notices "at the address set forth on the signature page hereto" — but signature pages have blank addresses. Existing agreement Exhibit A had addresses. GAP.

### H19. Prior Agreement reference
- Draft recital: Prior Agreement dated September 8, 2023. Existing agreement dated September 8, 2023. OK.
- ISSUE: Existing agreement recital says it "amends, restates, and supersedes ... Stockholder Agreement dated March 22, 2021." Draft doesn't mention the 2021 agreement. Minor.

### H20. Term sheet §10.1 says existing agreement "prepared by Ashford & Laine LLP." Draft §8.7 entire agreement. OK.

## I. OTHER

### I1. Term sheet exclusivity/confidentiality binding provisions
- Term sheet §10.3 exclusivity through May 14, 2025. Draft circulated April 22, 2025. Target signing May 15, 2025. Exclusivity expired May 14, one day before signing. Note timing.

### I2. Grafton email misstatements
- "delivery timelines remain as in the existing agreement" — FALSE (90→120, 30→45).
- "non-competition ... included at the Founders' request" — but 24 months vs existing 12 months; and CA enforceability risk.
- "co-sale and ROFR ... largely consistent with the existing agreement" — ROFR exercise periods MISSING; co-sale formula differs.
- "recitals currently reflect ownership percentages from the term sheet" — term sheet's 22.4% is itself wrong (should be 17.35%).
- "registration rights schedule (Exhibit B)" — draft has no Exhibit B registration schedule; draft Exhibit A is Joinder. Term sheet §10.2(d) contemplates Investor Rights Agreement. Draft folds registration rights into Article 5. Note.

### I3. Independent Director fallback
- Memo §IV requests fallback mechanism. Draft has none. GAP.

### I4. Quorum/deadlock
- Memo §IV requests quorum and deadlock provisions. Draft has none. GAP.

### I5. Observer rights if board seat lost
- Memo §IV: "observer rights if the board seat designation right is lost." Draft §2.4 gives observers to Major Investors without board rep. If Whitfield falls below 2,500,000 Series C, loses board seat but if still Major Investor (250,000+), gets observer. Partially addressed. Note.

### I6. CEO hiring/termination — dual mechanism
- Term sheet §3.2(b) board matter + §4.1(i) Series C protective. Draft §2.5(a) board matter (CEO+CFO) + §3.2(i) Series C protective. Consistent-ish. But draft §2.5(a) requires "at least one Investor Director" — term sheet §3.2 requires "at least one Investor Director." OK.

### I7. Series C authorized shares
- Term sheet §1.3: 5,500,000 authorized; 5,000,000 issued; 500,000 unissued.
- Draft Schedule B: "Authorized: 5,500,000. Outstanding: 5,000,000." OK.
- ISSUE: Term sheet §1.3 allows up to 500,000 additional Series C to other investors within 90 days with Lead Investor consent. Draft doesn't address. Note.

### I8. Pre-money valuation in draft Schedule B
- Draft Schedule B: "Pre-Money Valuation (23,825,000 shares x $9.50) = $226,337,500." OK matches term sheet.
- But note: 23,825,000 includes ESOP expansion. So ESOP expansion is pre-money. Whitfield's effective ownership 17.35%.

### I9. Drag-along "Change of Control" vs "Deemed Liquidation Event"
- Draft §4.5(a) uses Change of Control. Term sheet §6.4 "Qualified Sale." Existing agreement §4.5 used Deemed Liquidation Event. Draft's Change of Control includes 50% voting threshold — broader than Deemed Liquidation Event. Note.

### I10. No Investor Rights Agreement
- Term sheet §10.2(d) contemplates separate Amended and Restated Investor Rights Agreement. Draft folds registration rights into Stockholder Agreement Article 5. Structural difference. Note.

### I11. Section 8.10 Additional Parties / Joinder
- Draft §8.10 references Exhibit A Joinder. OK.

### I12. Draft §8.9 Successors and Assigns
- "No Party may assign ... without prior written consent of the other Parties, except to a Permitted Transferee." Existing agreement §9.6 same. OK.

### I13. Draft §8.13 No Third-Party Beneficiaries
- New. Existing agreement silent. OK.

### I14. Draft §8.14 Expenses
- Each party bears own. Existing agreement silent. OK.

### I15. Draft §2.6(c) Indemnification Agreements
- New. OK.

### I16. Draft §2.2(e) Notice 5 business days
- Existing agreement §2.3(c) 5 business days. OK.

### I17. Draft §2.2(b) Written Consent — ALL members
- "consent in writing of all members of the Board." Existing agreement silent. Note: unanimous written consent requirement is unusual; could be a deadlock risk. Note.

### I18. Draft §2.1(g) Termination of Designation Rights
- Seat becomes vacant, filled by majority of remaining directors. Existing agreement §2.2(b): replacement designated by same group. Draft changes: if threshold not met, seat filled by remaining directors. Note.

### I19. Draft §2.1(h) Removal
- Investor Director removed only on request of designating Investor. Existing agreement §2.2(a) same. OK.

### I20. Founder Director thresholds
- Draft §2.1(b): Ramachandran 1,000,000 shares; Ellison 1,000,000 shares. Term sheet silent. Existing agreement: CEO seat + Key Holder seat (no threshold). New thresholds. Note.

### I21. Series A/B/C Director thresholds
- Draft §2.1(c) Ridgeline 2,750,000 (50% of 5,500,000); §2.1(d) Summit 2,375,000 (50% of 4,750,000); §2.1(e) Whitfield 2,500,000 (50% of 5,000,000).
- Existing agreement §2.1: no thresholds for Series A/B directors (just "holders of majority"). Draft adds 50% thresholds. Note.
- Term sheet §3.1: no thresholds. Note.

### I22. Major Investor — "as-converted"
- Draft §1.1 Major Investor: "500,000 shares of Preferred Stock (as adjusted for stock splits...)" — drops "as-converted." Term sheet §7.1 "on an as-converted basis." Minor.

### I23. Draft §3.3 Waiver
- OK.

### I24. Draft §4.1(a) void ab initio
- Existing agreement §4.6(a) "void and of no force or effect." Draft "void ab initio." OK.

### I25. Draft §4.7 Legend
- OK.

### I26. Draft §5.7 Indemnification
- OK.

### I27. Draft §6.4 Termination of Information Rights
- IPO, ceases Major Investor, Deemed Liquidation Event. Existing agreement §5.3: IPO, Deemed Liquidation, Exchange Act reporting. Draft drops Exchange Act reporting trigger. Minor.

### I28. Draft §7.5 Key Person Insurance
- OK.

### I29. Draft §8.1(a) Effective Date = Closing Date
- OK.

### I30. Draft §8.3 Governing Law Delaware
- OK.

### I31. Draft §8.11 Counterparts/Electronic
- OK.

### I32. Draft §8.12 Specific Performance
- OK.

### I33. Draft §8.8 Severability
- OK.

### I34. Draft §8.7 Entire Agreement
- OK.

### I35. Draft §8.6(b) Change of Address
- OK.

### I36. Draft §8.5 Jury Waiver
- OK.

### I37. Draft §8.4 Jurisdiction
- OK.

### I38. Draft §8.2(c) No Implied Waiver
- OK.

### I39. Draft §8.1(c) Survival
- Drops non-compete survival. Note.

### I40. Draft §2.4(c) Observer exclusion
- OK.

### I41. Draft §2.4(d) Observer confidentiality
- OK.

### I42. Draft §2.3(b) Audit Committee
- New. Note.

### I43. Draft §2.3(c) Compensation Committee
- New. Note.

### I44. Draft §2.6(a) Expense Reimbursement
- OK.

### I45. Draft §2.6(b) D&O Insurance
- OK.

### I46. Draft §2.6(c) Indemnification Agreements
- New. OK.

### I47. Draft §3.1(i) Related-party $120,000
- Term sheet §3.2(c) ">5% holder" no threshold. Note.

### I48. Draft §3.2(a) "specifically"
- Minor narrowing.

### I49. Draft §4.2(a) Transfer Notice 30 days
- Existing agreement: no specific days (just "prior to"). Draft 30 days. OK.

### I50. Draft §4.2(c) pro rata based on Preferred held
- Existing agreement §4.1(c) same. OK.

### I51. Draft §4.3(c) co-sale formula
- Existing agreement §4.2(a) same. OK.

### I52. Draft §4.5(d) same consideration
- OK.

### I53. Draft §4.5(e) reps
- OK.

### I54. Draft §4.5(f) indemnification
- OK.

### I55. Draft §4.5(g) escrow 10%
- New. Note.

### I56. Draft §5.2(f) underwriter selection
- OK.

### I57. Draft §5.3(c) cutback
- OK.

### I58. Draft §5.4(d) deferral
- OK.

### I59. Draft §5.5 Registration Expenses
- OK.

### I60. Draft §5.6(b) Company/management lock-up
- OK.

### I61. Draft §5.6(c) limitation
- New. Note.

### I62. Draft §6.1(c) budget
- OK.

### I63. Draft §6.1(d) GAAP
- OK.

### I64. Draft §6.2 Inspection
- OK.

### I65. Draft §6.3 Confidentiality
- OK.

### I66. Draft §7.1(c) Remedies
- OK.

### I67. Draft §7.2 Non-Solicit
- OK.

### I68. Draft §7.3 ESOP
- OK.

### I69. Draft §7.4 Dividends
- OK.

### I70. Draft §7.5 Key Person
- OK.
