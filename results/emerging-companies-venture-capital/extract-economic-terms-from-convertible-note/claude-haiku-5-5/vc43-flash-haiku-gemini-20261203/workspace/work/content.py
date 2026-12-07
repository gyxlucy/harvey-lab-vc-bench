# ================= TITLE / MEMO BLOCK =================
P('Convertible Note Term Extraction and Series A Readiness Review', bold=True, size=17, color=NAVY, after=0)
P('Ridgeline Biosciences, Inc. — 2024 Bridge Notes ($1,250,000 aggregate principal)', size=11.5, color=NAVY, after=8)

T(['Item', 'Detail'], [
    ['To', 'Dr. Elena Vasquez, Founder & CEO, Ridgeline Biosciences, Inc.'],
    ['From', 'Whitfield & Crane LLP — draft prepared for James Petrov; subject to review by Sarah Whitfield before release'],
    ['Date / status', 'October 2024 — DRAFT. Not for distribution to investors, Brindley Accounting Partners, or investor counsel until reviewed.'],
    ['Documents reviewed', '(1) Cascadia Ventures Fund II, LP note, Aug 15, 2024, $500,000\n(2) Apex Innovation Partners, LLC note, Sept 3, 2024, $250,000\n(3) Northstar Biofund I, LP note (No. RB-2024-003), Sept 18, 2024, $400,000\n(4) David Okafor note, Sept 27, 2024, $100,000\n(5) Ridgeline cap table workbook as of Sept 30, 2024 (sheets: Cap Table Summary; Option Grant Detail)\n(6) Your request email (undated)'],
    ['Not reviewed (not provided)', 'Cascadia Note Purchase Agreement (referenced in Cascadia §1 and §13.6 as part of the agreement); any side letters; the charter and bylaws; board and stockholder consents; 409A valuation reports; Pacific Crest Bank facility documents; Form D and state notice filings; founder stock/vesting agreements; any MFN or pro rata notices already sent. Copies in our file show blank signature lines — executed versions must be confirmed.'],
], [1.45, 5.85], size=8.5)

# ================= 1. BOTTOM LINE =================
H1('1. Bottom line (plain English)')
P('The four notes are **not on the same terms**, and they should not be treated as one instrument in a Series A. They differ on valuation cap ($10M to $15M), discount (15% to 20%), interest (5% to 8%, and two different methods), maturity (March 3, 2026 to September 27, 2026), what counts as a "Qualified Financing," what happens in a sale of the company (cash of 1.0x to 2.0x principal, or conversion), and which holders get most-favored-nation (MFN), pro rata, information, or board observer rights. None of these differences is fatal. Three of them need action before Series A diligence begins:')
N('**MFN exposure.** Cascadia can likely adopt Apex\'s lower cap, higher interest, and other terms. Northstar can likely adopt Okafor\'s higher discount. The notice clocks that would have started these windows appear to have run in September and October 2024. Whether the notices were sent is not clear from the file.')
N('**Documents that disagree with each other.** The notes use three different ways to count the share base for the cap, and the liquidation preference on converted shares is handled inconsistently. Northstar\'s note, read literally, gives its shares a liquidation preference at the full Series A price, which creates a roughly $297,000 overhang at $2.50 per share. A Series A lead\'s counsel will spot this immediately.')
N('**Cash timing.** The $1.25M of bridge money covers only about seven months at $175,000/month. Your July 1, 2025 target close leaves a gap of roughly $0.6M unless the company has existing cash we have not seen.')
P('Several other items are real but manageable: the Apex note is the only note that must be repaid in cash with no equity option (March 3, 2026); the internal cap table has errors in option vesting and percentages; and the strategic co-investment is unlikely to trigger a change of control if it stays a minority investment and avoids an exclusive license of the core platform. Section 3 answers your four questions in detail.')

H2('Key numbers')
T(['Metric', 'Amount / figure', 'Basis'], [
    ['Aggregate principal', '$1,250,000', 'Four notes; $250,000 of the $1.5M authorized in the Northstar and Okafor notes remains unissued'],
    ['Accrued interest at July 1, 2025', '$65,395', 'Actual/365 simple; Okafor 5% accrues simply until its Sept 27, 2025 compounding date'],
    ['Total converting amount at July 1, 2025', '$1,315,395', 'Principal + accrued interest'],
    ['Total owed at each maturity (cash-only worst case)', '$1,398,168', 'Apex $279,918 (Mar 3, 2026); Cascadia $560,000 (Aug 15, 2026); Northstar $448,000 (Sept 18, 2026); Okafor $110,250 (Sept 27, 2026)'],
    ['Cash due if a sale closed on July 1, 2025', 'About $1,520,000', 'Cascadia 2x: $1,026,301; Apex 1.5x: $391,493 (or conversion); Okafor 1x: $103,795. Northstar converts to stock instead.'],
    ['Interest accrual', '$216.44 per day', 'Sum of all four notes\' daily accrual'],
    ['Shares issued on conversion at the caps', '921,088', 'At July 1, 2025 amounts, 8.2M share base, Series A price $2.50 (cap governs for all four notes)'],
    ['Note shares as % of post-money (with $4M round at $2.50)', '8.6%', 'Series A investors: 14.9%; Vasquez falls from 65.9% (pre-note, pre-round) to 50.4%'],
], [2.4, 1.35, 3.55], size=8.5)

H2('What we need from you now')
N('**Confirm MFN and notice history.** Tell us whether any notice of Apex (Sept 3), Northstar (Sept 18), or Okafor (Sept 27) issuance was sent to Cascadia and Northstar, and when. Please send the transmittal emails.')
N('**Hold any new convertible instrument.** Do not sign any further bridge note, SAFE, or convertible line of credit. Under Cascadia §1.12 and §6 and Northstar §6, any new instrument would reopen MFN rights.')
N('**Send us the cash picture.** Current bank balance, the 13-week cash forecast, and any Pacific Crest Bank credit line balance. This is the single biggest open question for timing.')
N('**Send the missing documents.** Cascadia Note Purchase Agreement, side letters, executed (signed) copies of all four notes, Pacific Crest facility papers, the 409A report(s), founder stock agreements (vesting and repurchase terms), and Form D/state filings.')
N('**Authorize us to approach holders.** Our recommendation is one coordinated package to Cascadia, Northstar, and Apex (Section 3.2 and Section 5). We should not approach Okafor directly; see Risk R14.')

# ================= 2. COMPARISON =================
H1('2. Side-by-side comparison of material terms')
P('Section references are to each note. "Cap table" means the Sept 30, 2024 workbook. Where the cap table disagrees with the note, the note controls and the difference is listed in Section 4.', italic=True, size=9)

H2('2A. Economic terms')
T(['Term', 'Cascadia Ventures Fund II, LP', 'Apex Innovation Partners, LLC', 'Northstar Biofund I, LP', 'David Okafor'], [
    ['Holder / counsel', 'Delaware LP, Seattle. Counsel: Hargrove & Sato LLP', 'Delaware LLC, New York. Counsel: Pelton Ross LLP (address "to be provided," §9.5)', 'Delaware LP, Boston. Counsel: Greenvale Law Group, PC', 'Individual, San Francisco, CA. No counsel'],
    ['Date / principal', 'Aug 15, 2024 / $500,000', 'Sept 3, 2024 / $250,000', 'Sept 18, 2024 / $400,000', 'Sept 27, 2024 / $100,000'],
    ['Interest', '6% simple, actual/365, from Aug 15, 2024 (§2.1–2.2)', '8% simple, actual/365 (§1.2)', '6% simple, actual/365 (§2)', '5%, compounding annually on each anniversary; daily accrual on partial years (§2). First compounding Sept 27, 2025'],
    ['Default interest', '12% from default (§10.2)', '12% on past-due amounts (§5.2)', '12% (lesser of 12% or legal max) (§12.2)', 'None: "No separate or default interest rate shall apply" (§2)'],
    ['Maturity', 'Aug 15, 2026 (§1.9, §5.1)', 'Mar 3, 2026 (18 months) (§1.3)', 'Sept 18, 2026 (§4)', 'Sept 27, 2026 (24 months) (§3)'],
    ['Maturity treatment', 'Cash, unless holder elects conversion at cap on 10 BD notice (§3.3)', 'Cash only. No conversion, no extension, no equity payment. Prepayment void without consent (§1.3, §3.2)', 'Cash, unless holder elects conversion at cap during the 30 days before maturity (§3.2)', 'Cash, unless holder elects conversion at Valuation Cap Price on 5 BD notice before maturity (§3, §6)'],
    ['Valuation cap (pre-money)', '$12,000,000', '$10,000,000', '$12,000,000', '$15,000,000'],
    ['Share base for the cap', '"Fully Diluted Capitalization": outstanding + full 1,000,000 pool; excludes notes (§1.4, §1.7). Planning figure: 8,200,000', '"Company Capitalization": "issued and outstanding capital stock" (§2). Does not mention pool. Literal figure: 7,200,000. Cap table uses 8,200,000', '"Fully Diluted Capitalization": outstanding + pool + shares issuable on conversion of all notes at their caps (§1.2(d)). Circular. Cap table uses 8,200,000', '"Fully Diluted Capitalization": outstanding + pool; excludes notes (§4). Planning figure: 8,200,000'],
    ['Cap price (Sept 30 base)', '$1.4634 (8.2M); $1.6667 (7.2M, cap table only)', '$1.2195 (8.2M); $1.3889 (7.2M, literal)', '$1.4634 per cap table. Literal circular reading ≈ $1.30', '$1.8293 (8.2M); $2.0833 (7.2M)'],
    ['Discount', '20%: 80% of QF price (§1.5)', '20%: 80% of QF price (§2)', '15%: 85% of QF price (§1.3, §3.1(b))', '20%: 80% of QF price (§5)'],
    ['Conversion price at QF', 'Lesser of Cap Price and Discounted Price (§1.3, §3.1)', 'Lesser of Cap Price and 80% of QF price (§1.1, §3.1)', 'Lesser of Cap Price and 85% of QF price (§3.1)', 'Lesser of Cap and 80% of QF price (§4, §5)'],
    ['Liquidation preference on converted shares', 'Same as new money, unless Company elects a separate "Series A-1" with original issue price = conversion price (§3.2)', 'Per-share preference = Conversion Price (§3.1)', 'Identical to new money, except "Conversion Price may differ." No express preference carve-out (§3.1)', 'Per-share preference and original issue price = Conversion Price (§5)'],
    ['QF threshold (gross cash)', '$2,000,000, excluding note conversions (§1.11)', '$1,000,000; silent on conversions; must close within 90 days of first closing (§2)', '$2,000,000, including note principal and interest converted (§1.5)', '$2,000,000, excluding note conversions (§4)'],
    ['QF must be', 'Equity Securities (preferred) (§1.6, §1.11)', 'Preferred Stock (§2)', 'Preferred Stock at a fixed pre-money valuation (§1.5, §1.9(f))', 'Preferred Stock (§4)'],
    ['Prepayment', 'Only with holder consent (§5.2)', 'Only with holder consent; otherwise void (§1.4)', 'Only with holder consent (§4)', 'Only with holder consent (§9)'],
], [1.25, 1.6, 1.6, 1.6, 1.25], size=7.5)

H2('2B. Change of control, governance, and legal terms')
T(['Term', 'Cascadia', 'Apex', 'Northstar', 'Okafor'], [
    ['Change of control: triggers', '(a) >50% of voting power transferred to any person or "group of affiliated Persons" acting in concert "whether or not documented"; (b) sale or exclusive license of all or substantially all assets; (c) liquidation, dissolution, or winding up (§1.1)', '(a) merger where pre-deal holders keep <50%; (b) sale, lease, transfer, or exclusive license of all or substantially all assets; (c) >50% of voting securities by a 13(d)(3) group (§2)', '(a) merger where pre-deal holders keep <50%; (b) sale or exclusive license of all or substantially all assets; (c) >50% by a 13(d)/14(d) person or group. Excludes reincorporations, holding companies, and QFs (§1.1)', '(i) merger (other than a domicile change); (ii) sale, lease, or exclusive license of substantially all assets; (iii) >50% beneficial ownership (§4)'],
    ['Change of control: payout', '2x principal + 1x accrued interest, in cash within 5 BD after closing. Ratable with other notes if underfunded. No conversion option. Sole remedy (§4.1–4.3)', 'Holder elects by 5 BD before closing: (a) cash 1.5x principal + interest, as a condition to closing; or (b) convert at cap and share in deal proceeds. Deemed (a) if no election (§4.2)', 'Automatic conversion into Common at cap immediately before closing; pro rata share of deal consideration (including non-cash). No cash (§5)', 'Cash repayment of principal + accrued interest within 5 BD after closing (§7). Also listed as an Event of Default (§12(d))'],
    ['Change of control: notice to holder', 'Notice of proposed CoC within 5 BD (§11.3(b))', '15 BD before closing (§4.1)', '10 BD before closing (§5)', 'None specified'],
    ['MFN', 'Yes (§6). Any later convertible instrument "more favorable in the aggregate." Holder may adopt any or all terms, term by term, on 15 days\' election after notice. Notice due within 5 BD of issuance. Election clock does not start until complete notice (§6.2)', 'None', 'Yes (§6). Any later convertible instrument or SAFE "more favorable taken as a whole." Holder decides in reasonable discretion. 30-day election after notice. Notice due within 10 BD (§6). Excludes instruments issued in a QF', 'None'],
    ['Pro rata (buy in Series A)', 'Yes (§7). Right to buy holder\'s Pro Rata Share of QF equity at QF price. Notice 15 days before closing; election 5 BD before closing (§7.3)', 'None', 'Yes (§9). Notice 20 days before closing; 15-day election; personal, non-transferable without consent (§9)', 'None'],
    ['Information rights', 'None', 'None', 'Yes (§10). Quarterly unaudited financials within 45 days; annual budget within 30 days of fiscal-year start; material-event notice within 5 BD. Survives while holder keeps conversion shares', 'None'],
    ['Board observer', 'None', 'None', 'Yes (§11). One non-voting observer (initially Jonathan Liang). Continues while holder keeps conversion shares, so it can outlast conversion', 'None'],
    ['Senior debt', 'Consent needed for senior debt, except equipment financing ≤$250,000 and a Pacific Crest Bank line ≤$500,000 (§11.1)', 'None', 'Consent needed for senior debt, except equipment and lines ≤$250,000 total (§13(d))', 'Subordinated to all "Senior Indebtedness" (bank and institutional debt) (§8). No consent covenant'],
    ['Other covenants', 'Holder consent for: charter changes materially adverse to holder; change in business from "engineered microbial strains for industrial chemical production"; any distribution to stockholders except repurchase of unvested shares at cost (§11.2). Notice of events within 5 BD (§11.3)', 'Notice of QF (including proposed QF) and CoC; no other covenants (§8.2)', 'Maintain existence, insurance, taxes, and compliance with laws; no senior debt; use of proceeds (§13)', 'None. No operating covenants; notices under §13.3 only'],
    ['Events of default (cure)', 'Payment: 10 BD after notice. Covenant or rep: 30 days after notice. Bankruptcy. Misrepresentation (§10.1)', 'Payment: 5 BD after due. Covenant: 30 days after notice. Bankruptcy (60 days if involuntary). Dissolution (§5.1)', 'Payment: 5 BD after notice. Covenant: 30 days after notice. Bankruptcy. Unstayed judgment >$100,000 for 30 days. Dissolution (§12.1)', 'Payment: 5 BD after notice. Covenant: 30 days after notice. Bankruptcy. A Change of Control (§12(d)), with no remedy language for that event'],
    ['Acceleration', 'On notice after EoD (§10.2)', 'On notice after EoD (§5.2)', 'On notice; automatic on bankruptcy (§12.2)', 'On payment or covenant default by notice; automatic on bankruptcy (§12)'],
    ['Transfer by holder', 'Free to affiliates, LPs, GP, successors (§12.1)', 'Affiliates only (§9.3)', 'Consent needed, except affiliates (§14)', 'Free to affiliates, family, and family trusts (§13.2)'],
    ['Disputes / law', 'Delaware law. King County, WA state courts or W.D. Wash. Jury waiver (§13.1, §13.2, §13.7)', 'Delaware law. King County, WA courts. Jury waiver (§9.1, §9.2, §9.6)', 'Delaware law. JAMS arbitration in Seattle; prevailing-party fees; jury waiver (§15.1, §15.2, §15.9)', 'Delaware law. No forum clause. No jury waiver (§13.1)'],
    ['Company costs', 'Company pays holder counsel fees up to $15,000 (§13.8)', '—', '—', '—'],
    ['Tax treatment', 'Treated as debt (§13.10)', '—', '—', '—'],
    ['Securities reps', 'Accredited investor; investment intent; restricted securities legend', 'Accredited investor under Rule 501(a) (§7)', 'Accredited investor; not formed to buy the note (§8)', 'Accredited investor; "Rule 506" cited in the note (§1, §11)'],
], [1.2, 1.6, 1.55, 1.6, 1.35], size=7.5)

# ================= 3. ANSWERS =================
H1('3. Your four questions, answered')

H2('3.1 Does Apex\'s lower cap matter? How do the differing caps affect dilution?')
P('**Plain English.** A valuation cap sets the highest price per share at which a note converts. A lower cap means more shares for each dollar. At a $2.50 Series A price, every note converts at its cap rather than at its discount, because each cap price is below 80% of $2.50 (the discount price is $2.00 for Cascadia, Apex and Okafor; $2.13 for Northstar). So the cap is the operative term. The discount only matters if the Series A price falls below about $1.52 to $2.29, depending on the note (Section 7.5).')
P('**The numbers** (July 1, 2025 converting amounts; $2.50 Series A price; 8.2M share base):')
T(['Note', 'Converting amount 7/1/25', 'Cap price', 'Shares at cap', 'Shares per $100K principal', 'Effective discount to $2.50', 'Shares if the cap were $12M', 'Effect of the actual cap'], [
    ['Cascadia', '$526,301', '$1.4634', '359,639', '68,333', '41.5%', '359,639', 'Base'],
    ['Apex', '$266,493', '$1.2195', '218,524', '82,000', '51.2%', '182,104', '+36,421 shares (lower cap helps Apex)'],
    ['Northstar', '$418,805', '$1.4634', '286,184', '68,333', '41.5%', '286,184', 'Base (circular reading: 322,398; see I-2)'],
    ['Okafor', '$103,795', '$1.8293', '56,741', '54,667', '26.8%', '70,926', '−14,185 shares (higher cap hurts Okafor)'],
    ['Total', '$1,315,395', '', '921,088', '', '', '', ''],
], [0.8, 1.05, 0.7, 0.85, 1.0, 0.95, 1.0, 1.0], size=7.5, align_right_cols=(1, 2, 3, 4, 5, 6))
P('**What it means for existing holders.** The 921,088 conversion shares represent 8.6% of post-money fully diluted shares if the Series A raises $4M at $2.50 (Section 7.4). In the $4M case, the notes take 8.6% of the post-money company and the Series A takes 14.9%. The cap differences mainly move value between the noteholders. Measured against a uniform $12M cap, Apex\'s lower cap adds about 36,400 shares and Okafor\'s $15M cap removes about 14,200, a net of about 22,000 shares (0.2 points of post-money). That spread is small in the base case, but it grows if the MFN is exercised (Section 3.2).')
P('**Two caveats that matter more than the spread itself.** (1) Apex\'s share base is ambiguous. The literal definition ("issued and outstanding") gives 7.2M, which yields $1.3889 and only 191,875 shares. The cap table uses 8.2M, which yields 218,524. If Ridgeline drafted the note, a court may read the ambiguity against Ridgeline. Our planning case uses 8.2M. (2) The Northstar share base is circular (I-2). Each note has its own cap, so resolving the Northstar definition changes the Northstar share count but not the others.')

H2('3.2 Does Apex\'s lower cap trigger the Cascadia MFN? What would that mean in practice?')
P('**Yes, very likely.** Cascadia\'s MFN (§6.1) covers any later "Subsequent Convertible Instrument" with terms "more favorable in the aggregate." Apex (Sept 3) is later than Cascadia (Aug 15). Apex\'s terms that are more favorable to the holder than Cascadia\'s are:')
B('a lower valuation cap ($10M vs. $12M), which §6.1 lists as the first example;')
B('a lower QF threshold ($1M vs. $2M);')
B('a higher interest rate (8% vs. 6%);')
B('a change-of-control election to convert, which §6.1 lists as "a conversion election." Cascadia has no such election.')
P('Northstar (Sept 18) also gives Cascadia an argument. Northstar has board observer rights and quarterly information rights, which Cascadia lacks. §6.1 expressly lists "board observation rights" and "additional information rights." Northstar\'s circular share-base definition (I-2) is also more favorable to its holder. Okafor (Sept 27) does not appear to trigger Cascadia\'s MFN: its cap is higher, its interest compounds, its change-of-control payout is lower, and its subordination runs against the holder.')
P('**What Cascadia could do.** Cascadia may adopt any or all of Apex\'s and Northstar\'s more favorable terms, term by term (§6.1). An adoption is "deemed amended, effective as of the original date of this Note" (§6.1). Using the Apex package (a $10M cap, 8% interest, and a $1M QF threshold), Cascadia\'s conversion shares at $2.50 would rise from 359,639 to about 438,756 (+79,117 shares, about 0.9 points of post-money ownership at a $4M raise). It would also acquire board observer and information rights, which a Series A lead will not accept.')
P('**Why the window may still be open.** The MFN requires Ridgeline to give written notice with a complete, unredacted copy of each later instrument, including side letters (§6.1–6.2). The deadlines were:')
T(['Later instrument', 'Issued', 'Notice to Cascadia due (5 BD, §6.1)', 'Notice to Northstar due (10 BD, §6)', 'Practical status'], [
    ['Apex note', 'Sept 3, 2024', 'Sept 10, 2024', 'n/a (Apex predates Northstar)', 'Unknown. If not sent, Cascadia\'s 15-day clock has not started (§6.2)'],
    ['Northstar note', 'Sept 18, 2024', 'Sept 25, 2024', 'n/a', 'Unknown. Same risk'],
    ['Okafor note', 'Sept 27, 2024', 'Oct 4, 2024', 'Oct 11, 2024 (Northstar MFN)', 'Unknown. Same risk for both holders'],
], [1.2, 0.95, 1.6, 1.6, 1.95], size=7.5)
P('Under §6.2, late notice does not waive Cascadia\'s rights, and the election clock does not start until complete notice is given. Failing to give notice is also a covenant breach (§11.3(d)), which becomes an Event of Default 30 days after Cascadia\'s written notice (§10.1(f)). Cascadia could then accelerate the full $500,000 plus interest and charge 12% default interest.')
P('**Northstar\'s MFN.** Okafor\'s 20% discount is more favorable than Northstar\'s 15% discount, and §6 lists "a higher discount rate" as an example. Northstar may elect the 20% discount. At $2.50 this has no economic effect, because the cap governs. It matters only if the Series A price falls below $1.72 (Section 7.5). Okafor\'s note is also tied to the Northstar notice clock (Oct 11, 2024).')
P('**Practical recommendation.** Do not wait for either holder to raise this. We recommend a single written amendment package to Cascadia and Northstar (both notes require a written instrument signed by both parties: Cascadia §13.4; Northstar §15.4). It would: (a) waive MFN rights already triggered by the Apex, Northstar, and Okafor notes; (b) confirm the Apex share base as 8.2M or 7.2M, and fix the Northstar share base; (c) provide that the note\'s liquidation preference on conversion is handled by a separate series (Section 4, I-4); and (d) terminate the Northstar observer and information rights at the Series A closing. Any concession we offer should be priced to the Series A. Given Apex\'s sensitivity on the cap, we should also raise its share base question in the same negotiation.')

H2('3.3 What happens if the Series A has not closed by the Apex maturity date? (Worst case)')
P('**Plain English.** Apex\'s note is due in cash on **March 3, 2026**. The note gives no option to convert to stock, extend the date, or pay in shares (§1.3, §3.2). Ridgeline cannot repay early without Apex\'s consent (§1.4). On that date, the company owes $250,000 of principal and $29,918 of interest, for a total of **$279,918**.')
P('**What happens if it is not paid:**')
B('The company has 5 business days after the due date before a payment default occurs (§5.1(a)).')
B('Apex may declare the full balance due immediately and charge 12% on overdue amounts (§5.2). Enforcement is in King County courts (§9.2).')
B('An unstayed judgment over $100,000 against Ridgeline that stays unsatisfied for 30 days would be an Event of Default under the Northstar note (§12.1(d)), which could accelerate Northstar\'s $400,000 as well. The notes have no express cross-default clause, so the link runs through the judgment.')
B('Each note\'s payment default is limited to that note. No note has an express cross-default to the others.')
P('**The bigger picture.** The maturity date is not the first constraint. The company\'s cash runway is (Section 5, R5). But if a Series A slips into 2026, all four maturities fall due in cash between March and September 2026, totaling about $1.4M. Cascadia, Northstar, and Okafor each have an option to convert at cap at maturity; Apex does not. That is the reason to amend Apex now, while the Series A is still ahead.')
P('**Recommendation.** Ask Apex for a written amendment (§9.4) that adds a conversion-at-maturity option at the cap, matching the other three notes, or extends maturity to match them. This is a low-cost ask in return for keeping a $280,000 cash claim off the balance sheet.')

H2('3.4 Can a strategic co-investment trigger a change of control?')
P('**Plain English.** A minority investment by a corporate investor does not trigger a change of control under any of the four notes, provided that (1) no investor or group ends up with more than 50% of the voting power; (2) there is no merger in which pre-deal holders fall below 50%; and (3) the company does not sell, or grant an exclusive license of, all or substantially all of its assets. There are four traps to avoid.')
T(['Trap', 'Where it appears', 'Why it matters', 'How to avoid it'], [
    ['1. Exclusive license of the core platform', 'All four notes list "exclusive license" in the asset-sale prong (Cascadia §1.1(b); Apex §2(b); Northstar §1.1(b); Okafor §4(ii))', 'Strategic investors often pair equity with a commercial or field license. An exclusive license of the core engineered microbial platform could be "substantially all" assets. That would trigger cash payouts of about $1.5M (see paragraph below)', 'Keep any license non-exclusive, or limited to a field or geography that is clearly not substantially all of the business. Get our written analysis before term sheet'],
    ['2. "Group" or "acting in concert"', 'Cascadia §1.1 aggregates "affiliated Persons" acting in concert, "whether or not such affiliation is documented." Others use 13(d) group concepts', 'A voting agreement or side arrangement among the strategic, the Series A lead, and existing holders could be argued to form a group. The group would still need >50% to trigger', 'Confirm the Series A voting agreement is not drafted to make a group of the strategic, the lead, and any other purchaser. Keep the strategic\'s stake well below 50%'],
    ['3. Business-change and consent covenants', 'Cascadia §11.2(b) (no material change in business from microbial strains for industrial chemical production); §11.2(a) (charter amendments materially adverse to holder); §11.1 (senior debt)', 'A strategic partner with a therapeutic or different focus could breach §11.2(b). A breach becomes an Event of Default after 30 days\' notice and cure (§10.1(f))', 'Obtain Cascadia consent or waiver before any pivot. Confirm the Series A charter (new senior preferred) does not violate §11.2(a)'],
    ['4. Liquidation counted as change of control', 'Cascadia §1.1(c) treats any liquidation, dissolution, or winding up as a change of control', 'A voluntary wind-down would trigger the 2x payout ($1.0M+ on July 1, 2025) as an unsecured claim competing with other creditors', 'Note this in any wind-down planning. Cascadia payout is ratable with other notes if underfunded (§4.2)'],
], [1.25, 2.1, 2.25, 1.7], size=7.5)
P('**If a sale closed on July 1, 2025 instead of a Series A,** the notes would require about **$1.52M** in cash, or conversion, as follows: Cascadia 2x principal plus interest ($1,026,301), payable within 5 business days; Apex 1.5x principal plus interest ($391,493), or a conversion at cap at Apex\'s election, and this payment is a condition to closing; Okafor 1x principal plus interest ($103,795), within 5 business days; Northstar converts to stock at cap (286,184 shares) and shares in the deal consideration pro rata. Acquirers will treat these as debt-like items in price negotiations.')
P('**Other items for the Series A.** Northstar\'s observer and information rights survive conversion while the holder keeps its conversion shares (§10, §11). A Series A lead will expect these to terminate at the QF. Cascadia\'s §11.2(c) bars distributions to stockholders, and repurchases are allowed only for unvested shares at cost. So any repurchase of the departed co-founders\' shares (1.8M held) that is not a repurchase of unvested shares at cost needs Cascadia\'s written consent.')

# ================= 4. INCONSISTENCIES =================
H1('4. Inconsistencies and discrepancies')
P('Priority: **H** = fix or disclose before Series A term sheet; **M** = fix in the Series A documents or the holder amendment; **L** = note for the disclosure schedule.', italic=True, size=9)
T(['#', 'Issue and where it appears', 'Why it matters', 'Recommended action'], [
    ['I-1 (H)', '**Apex share base is ambiguous.** Apex §2 uses "Company Capitalization," defined as "issued and outstanding capital stock." The other notes use a fully diluted base including the pool. The literal reading is 7.2M ($1.3889). The cap table uses 8.2M ($1.2195)', 'Apex\'s shares differ by 26,649 (191,875 vs. 218,524). The cap table note itself says the point is "subject to interpretation." Ambiguities are often construed against the drafter', 'Decide Ridgeline\'s position. Plan on 8.2M until resolved. Resolve by written amendment with Apex'],
    ['I-2 (H)', '**Northstar share base is circular.** Northstar §1.2(d) includes shares issuable on conversion of all notes "calculated using the applicable valuation cap," and §1.8 defines the Cap Price using that base. Under this reading the Northstar cap price drops to about $1.30 and its shares rise to 322,398', 'Adds 36,214 shares to Northstar. Other notes exclude notes from the base, so Northstar is the outlier. Also gives Cascadia a MFN argument (Section 3.2)', 'Confirm Ridgeline\'s reading (8.2M). Fix by amendment. Do not issue a conversion notice until resolved'],
    ['I-3 (M)', '**QF thresholds are defined three ways.** Cascadia and Okafor: $2M excluding conversions. Northstar: $2M including converted principal and interest. Apex: $1M, silent on conversions', 'Under a small round (<$2M new cash), Northstar and possibly Apex could convert while Cascadia and Okafor do not. Cascadia and Okafor would remain as debt, with maturity and MFN consequences. A $3M–$5M round clears all four thresholds', 'Build Series A minimum at $2M new money. Add a conforming QF definition to the amendment'],
    ['I-4 (H)', '**Liquidation preference on converted shares is inconsistent.** Apex and Okafor: preference = Conversion Price. Cascadia: identical to new money, unless the Company elects a separate "Series A-1" at conversion price. Northstar: identical to new money, with no carve-out (§3.1)', 'At $2.50, Northstar\'s shares would carry a preference of about $715,000 against $418,805 converted (overhang $296,654). Cascadia: $372,797 overhang if no A-1. Apex: $279,818. Okafor: $38,058. Series A investors will require uniform treatment in the charter', 'Create a shadow series (A-1, A-2, A-3, A-4) for the note shares, each with original issue price = conversion price and otherwise identical to Series A. Get Northstar\'s and Cascadia\'s written agreement'],
    ['I-5 (M)', '**Maturity conversion differs.** Apex: cash only. Cascadia: holder election, at cap on the maturity-date FD base (§3.3). Northstar: holder election, 30-day window (§3.2). Okafor: holder election at Valuation Cap Price, with no defined FD timing (§6)', 'Apex is the outlier and the hard deadline (Section 3.3). Okafor and Cascadia use different FD timing for maturity conversion', 'Amend Apex to add conversion option. Define FD as of conversion date for all notes'],
    ['I-6 (M)', '**Change-of-control payouts range from 1x cash to conversion.** Cascadia 2x+interest (cash only); Apex 1.5x or conversion; Northstar conversion only; Okafor 1x+interest (cash). Okafor\'s CoC is also an EoD (§12(d)) with no remedy language', 'Acquirer diligence will see about $1.5M of cash claims (Section 3.4). Cascadia MFN could import the Apex conversion election', 'Disclose on schedule. Consider a single CoC form in the amendment'],
    ['I-7 (M)', '**Interest methods differ.** Cascadia 6% simple; Apex 8% simple; Northstar 6% simple; Okafor 5% compounding annually', 'Okafor\'s 5% compounding yields less interest than 6% simple for roughly the first nine years, so it is not the value driver. It is unusual and must be modeled correctly. Cascadia can adopt Apex\'s 8% under MFN (Section 3.2)', 'Use the simple/compound split in the dilution model (Section 7.2). Note Okafor compounds on Sept 27, 2025'],
    ['I-8 (H)', '**MFN notice obligations may not have been performed.** Cascadia §6.1 (5 BD after each later note); §11.3(d). Northstar §6 (10 BD after Okafor)', 'Unperformed notice is a covenant breach. Late notice does not waive the MFN (Cascadia §6.2). Okafor\'s rep that issuance "does not violate any agreement" (§10(e)) is exposed', 'Confirm and document what was sent. If not sent, send a complete notice now, with copies of all later instruments and side letters, and seek waivers'],
    ['I-9 (M)', '**Notice of proposed financing may already be due.** Cascadia §11.3(c) requires notice of any "proposed Qualified Financing" within 5 BD. Apex §8.2(a) requires prompt notice of a proposed QF', 'Your preliminary talks with two Series A leads could be a "proposed" QF. Failure is a covenant breach (Cascadia §10.1(f))', 'Send a short notice to Cascadia and Apex now, under a confidentiality undertaking, describing timing and size range. We will draft'],
    ['I-10 (M)', '**Senior debt covenants conflict.** Cascadia §11.1 permits a Pacific Crest Bank line up to $500,000 plus equipment debt up to $250,000. Northstar §13(d) allows only $250,000 total of equipment and lines', 'If a Pacific Crest line exists and is drawn above $250,000, Northstar has an EoD (§12.1(b)). Series A venture debt would need consent under both', 'Confirm whether a Pacific Crest facility exists or is planned, and its outstanding balance. Obtain Northstar consent if needed'],
    ['I-11 (M)', '**Information and observer rights survive conversion.** Northstar §10 and §11: "so long as ... the Holder holds Conversion Shares representing at least the number of shares initially issuable"', 'Series A lead will not accept an observer and quarterly reporting from a noteholder after conversion. Cascadia MFN would import these rights', 'Terminate at QF in the Northstar amendment'],
    ['I-12 (M)', '**Pro rata rights attach to the Series A.** Cascadia §7 and Northstar §9 require notice 15 and 20 days before closing. Cascadia\'s share is based on post-QF FD; Northstar\'s on pre-QF FD including note shares', 'Creates allocation claims inside the round (Section 7.6). Northstar\'s 20-day notice sets the outside date for the Series A timetable', 'Plan round allocation around pro rata claims. Diary deadlines (Section 7.7)'],
    ['I-13 (L)', '**Cap table errors (vesting).** Option Grant Detail shows OPT-001 vested 91,667, OPT-002 62,500, OPT-003 32,500. On a monthly-anniversary schedule with a 1-year cliff, the figures are about 70,833, 46,875, and 30,000 (Section 6)', 'Overstates vested options by about 39,000 shares. Also affects any option-holder disclosure', 'Fix the vesting schedule from the plan records. Confirm the vesting convention'],
    ['I-14 (L)', '**Cap table Section B split conflicts with detail.** Summary shows 380,000 vested and 240,000 unvested. Detail shows 194,167 vested and 425,833 unvested', 'Internal inconsistency, and the summary is the number an investor will read', 'Correct to the grant-level records'],
    ['I-15 (L)', '**Cap table Section C percentages do not tie to Section D.** Section C shows 3.99%, 2.44%, 3.22%, 0.66%. Section D shows 3.76%, 2.26%, 3.01%, 0.60%. The Apex share count shows 204,998; principal alone gives 205,000 at $1.2195', 'Different denominators in one workbook. Will be found in diligence', 'Recompute from one base. Replace hard-typed values with formulas'],
    ['I-16 (M)', '**Series A price proxy is inconsistent.** $20M ÷ 8.2M = $2.44, not $2.50. If the note shares are counted in pre-money (as is usual), $20M pre-money gives about $2.19 per share', 'A $2.50 price implies $20.5M pre-money on 8.2M, or $22.8M if note shares are counted. Pricing expectations should be set on the same base', 'Settle the pre-money definition with the leads. Section 7.5 shows the sensitivity'],
    ['I-17 (H)', '**Cash runway vs. target close.** Bridge proceeds of $1.25M at $175,000/month last about seven months (to roughly March or April 2025). A July 1, 2025 close needs about 9 more months of burn ($1.575M from Oct 1, 2024)', 'Shortfall of roughly $0.6M before existing cash. Any slip makes the Apex maturity and CoC payouts more important', 'Confirm cash balance. Plan an interim bridge or a financing extension. Do not rely on the July 1 date until confirmed'],
    ['I-18 (M)', '**Authorized shares are tight.** Charter authorizes 10,000,000 common and no preferred (Cascadia §8.3; Northstar §7.4). 8,200,000 common is reserved or issued. Common issuable on note conversion (about 0.9M) plus any pool top-up would consume most of the 1.8M headroom', 'The Series A requires authorized preferred and an enlarged pool. Charter must be restated before note conversions', 'Restate charter at or before Series A. Increase authorized common'],
    ['I-19 (L)', '**Cascadia\'s note refers to a Note Purchase Agreement we have not seen.** §1 and §13.6 incorporate it', 'It may add reps, covenants, or side-letter terms. Entire-agreement clauses make it part of the deal', 'Obtain and review before any amendment'],
    ['I-20 (L)', '**Apex note has incomplete notices.** Holder counsel address "to be provided" (§9.5)', 'Notice may be defective. Low risk but should be fixed in the amendment', 'Get counsel address in writing'],
    ['I-21 (L)', '**Apex capitalization rep is narrower.** §6(d) states only the common count. It does not disclose the pool or the Cascadia note', 'Low risk. Apex may claim incomplete disclosure. Not a Series A issue', 'Cover in the amendment with a bring-down rep'],
    ['I-22 (L)', '**Apex QF window is 90 days from initial closing.** Multiple Series A closings after 90 days would not count', 'Relevant only if closings are staggered', 'Close the Series A in one closing, or re-paper'],
    ['I-23 (L)', '**Dispute resolution differs.** Cascadia and Apex: King County courts. Northstar: JAMS arbitration in Seattle with fee-shifting. Okafor: no forum clause', 'Inconsistent forum for enforcement against the company', 'Conform in the amendment'],
    ['I-24 (L)', '**Signature blocks appear blank.** All four copies show "By: ____" lines. The engagement describes them as executed', 'An unsigned copy is not evidence of an executed note. Okafor\'s acknowledgment line is blank in our copy', 'Obtain fully executed PDFs from the closing set. Confirm delivery date and funds received'],
], [0.6, 2.55, 2.4, 1.75], size=7.3, first_col_bold=True)

# ================= 5. RISK FLAGS =================
H1('5. Series A risk flags')
P('Ranked by how likely each is to come up in investor diligence and how much it affects the round. Tier 1 items should be resolved or disclosed before a term sheet is signed.', italic=True, size=9)
H2('Tier 1 — resolve before term sheet')
T(['#', 'Risk', 'What investor counsel will ask', 'Action and timing'], [
    ['R1', '**Cascadia MFN** (I-8, Section 3.2). Open election right on Apex, Northstar and Okafor terms', 'Have all MFN notices been given? Is there any side letter? What is the cost if Cascadia elects the Apex cap?', 'Confirm notice history this week. Negotiate a waiver/amendment before the term sheet. Cost at $2.50 is about 79,000 shares if Cascadia takes the Apex package'],
    ['R2', '**Northstar MFN** (Section 3.2). Election for 20% discount; possibly observer and information rights', 'Same questions as R1', 'Include in the same amendment. Economic exposure is nil at $2.50; material below $1.72'],
    ['R3', '**Liquidation-preference overhang and inconsistent conversion mechanics** (I-4). Northstar overhang $297K; Cascadia $373K; Apex $280K; Okafor $38K at $2.50', 'Why do four notes have four different preference bases? Will the note shares rank with Series A pari passu?', 'Shadow-series charter provisions. Consent from each holder is needed to conform Northstar, Cascadia and Apex. Budget two weeks'],
    ['R4', '**Apex cash-only maturity** on March 3, 2026 (I-5, Section 3.3). $279,918 cash claim', 'What if the round slips past early 2026? Is there a payment plan?', 'Amend Apex to add conversion at cap or extend. Start now; Apex has leverage only if the Series A slips'],
    ['R5', '**Cash runway vs. July 1, 2025 target** (I-17). Shortfall about $0.6M before existing cash', 'What is the runway in months? Is there a bridge-to-A plan? Does the cash forecast assume the notes?', 'Send us the cash balance and 13-week forecast. Plan a second bridge only after MFN and senior-debt clearance (R1, R2, R8)'],
    ['R6', '**Share-base disputes** (I-1 Apex, I-2 Northstar). Price per share and note count depend on which base controls', 'What is the fully diluted pre-money? Which denominator did the company use when it issued the notes?', 'Fix both in amendments. Model both (Section 7.3). Give investors one number'],
    ['R7', '**Missing documents and unsigned copies** (I-19, I-24). Cascadia NPA; side letters; signed notes; Pacific Crest papers', 'Full set of closing documents. Reps and warranties in NPA. Any other promises', 'Produce complete closing binder. We cannot give a clean disclosure schedule without it'],
    ['R8', '**Senior debt** (I-10). Pacific Crest line vs. Northstar $250K cap. Cascadia consent required', 'Existing debt schedule; any lien or guarantee; venture debt plans', 'Confirm facility; obtain Northstar consent if above $250K'],
    ['R9', '**Notice of proposed QF** (I-9). Cascadia §11.3(c) and Apex §8.2(a)', 'When did the company first discuss a Series A with a lead? Was notice given?', 'Send short notice now (see I-9). Keep records'],
], [0.4, 2.2, 2.4, 2.3], size=7.5)

H2('Tier 2 — disclose and negotiate in the Series A')
T(['#', 'Risk', 'What investor counsel will ask', 'Action and timing'], [
    ['R10', '**Holder rights that survive the QF.** Northstar observer, quarterly information rights (I-11); Cascadia and Northstar pro rata rights (I-12)', 'Who sits on the board? Who gets financials? How is the round allocated?', 'Terminate observer and information rights at QF in the Northstar amendment. Allocate pro rata within the round (Section 7.6)'],
    ['R11', '**Holder consent rights** that touch Series A actions. Cascadia §11.2(a) (charter amendments materially adverse); §11.2(c) (distributions and buybacks); §11.2(b) (business change)', 'Will the Series A charter or a founder buyback need consent?', 'Obtain consent or waiver from Cascadia at the same time as the MFN amendment'],
    ['R12', '**Departed co-founders hold 1.8M common shares** (25% of outstanding). Cap table shows no vesting or repurchase terms', 'Are the co-founder shares fully vested? Any repurchase right? Any continuing role or consultancy?', 'Locate stock purchase agreements and any repurchase rights. A buyback would need Cascadia consent (R11)'],
    ['R13', '**Stale 409A.** Options granted in 2024 at $0.25 under a Dec 31, 2023 valuation (OPT-005, -006, -007). The notes priced the company at $10M–$15M caps (about $1.22–$1.83 per FD share)', 'Was the 409A current when the July 1, 2024 and March 20, 2024 grants were made? Did the bridge notes trigger a material event?', 'Commission an updated 409A now. Consider corrective steps for 2024 grants with a tax advisor. Do not make new grants until updated'],
    ['R14', '**Unrepresented counterparty and firm role.** David Okafor has no counsel. Whitfield & Crane acts for the company and is named as Company counsel in notices', 'Did Okafor receive advice? Is he a related party or insider? Was the note approved by the board with disclosure?', 'Firm to: (1) confirm in writing that we represent only the company; (2) not advise Okafor; (3) recommend independent counsel for any amendment he is asked to sign; (4) run conflicts on all four holders before negotiation; (5) confirm board approval and any related-party disclosure'],
    ['R15', '**Securities filings.** Rule 506 offering with notes sold in WA, NY, MA and CA. Form D due within 15 days of first sale (first sale Aug 15, 2024). State notice filings', 'Copies of Form D and state notices. Any issues with the Okafor California filing', 'Confirm filings. If not made, correct promptly with securities counsel'],
    ['R16', '**Strategic co-investment** (Section 3.4). Exclusive license, group, and business-change traps', 'Does the strategic get a license, board seat, or ROFR? Any change of control analysis?', 'Obtain our written CoC analysis before any term sheet with a strategic'],
    ['R17', '**Authorized share headroom and preferred** (I-18). Preferred not authorized; 1.8M common headroom', 'Is the charter restated for Series A? Enough shares for the pool top-up?', 'Include charter restatement and a pool top-up in the Series A plan'],
    ['R18', '**Further bridge notes would reopen MFN and senior-debt issues.** $250,000 of the $1.5M authorization remains unissued (Northstar recitals; Okafor §1)', 'Any plan for more notes before Series A?', 'Hold; see Section 1 action 2'],
    ['R19', '**Cascadia expense reimbursement** of up to $15,000 (§13.8). Payable by Ridgeline to Cascadia counsel', 'Is it paid? Any dispute?', 'Confirm payment and documentation'],
], [0.45, 2.3, 2.3, 2.25], size=7.5)

H2('Tier 3 — housekeeping for the disclosure schedule')
B('Northstar §7.4 and Okafor §10(d) represent 620,000 options granted. Confirm no grants after Sept 30, 2024 (the Okafor note was signed Sept 27).')
B('The Apex, Cascadia and Northstar notes contain Company capitalization representations as of their dates. The notes are part of the disclosure set for Series A.')
B('Okafor\'s 5% compounding interest and subordination clause are unusual for a non-institutional noteholder and should be disclosed as such.')
B('The Okafor note\'s change-of-control default (§12(d)) should be described accurately in the schedule.')

# ================= 6. CAP TABLE RECONCILIATION =================
H1('6. Cap table reconciliation')
P('We tied the workbook to the four notes and the option grant detail. Common stock, pool, and note principal, caps, discounts, maturities, and interest rates all match. The following do not.')
T(['Item', 'Cap table', 'Source / recalculation', 'Difference and action'], [
    ['Common outstanding', '7,200,000', 'Matches Cascadia §8.3, Apex §6(d), Northstar §7.4, Okafor §10(d)', 'None'],
    ['Pool reserved / granted / available', '1,000,000 / 620,000 / 380,000', 'Matches notes; grants sum to 620,000 (200,000 + 150,000 + 120,000 + 60,000 + 40,000 + 30,000 + 20,000)', 'None'],
    ['Vested options, plan total', 'Section B: 380,000 vested; 240,000 unvested', 'Option detail: 194,167 vested; 425,833 unvested. Our recalculation: 155,208 vested', 'Three different figures. Correct to grant records (I-14)'],
    ['OPT-001 (Ramaswamy) vested at 9/30/24', '91,667', '17 months from Apr 15, 2023 at 4,167/month after 1-year cliff = 70,833', 'Overstated by 20,834'],
    ['OPT-002 (Matsuda) vested', '62,500', '15 months from June 1, 2023 at 3,125/month = 46,875', 'Overstated by 15,625'],
    ['OPT-003 (Lindgren) vested', '32,500', '12 months from Sept 1, 2023 at 2,500/month = 30,000', 'Overstated by 2,500'],
    ['OPT-004 to -007', 'Matches', 'Cliffs not yet reached or vesting only began; OPT-006 (2-year, no cliff, 6 months) = 7,500', 'None'],
    ['Cap price (Cascadia, Northstar)', '$1.4634', '$12M ÷ 8.2M. Northstar literal circular reading ≈ $1.30', 'See I-2'],
    ['Cap price (Apex)', '$1.2195', '$10M ÷ 8.2M. Literal 7.2M reading: $1.3889', 'See I-1'],
    ['Apex conversion shares (principal only)', '204,998', '$250,000 ÷ $1.2195 = 205,000', 'Keying error of 2 shares; trivial but indicative'],
    ['% of pro forma FD (notes), Section C', '3.99% / 2.44% / 3.22% / 0.66%', 'Section D and recomputed: 3.76% / 2.26% / 3.01% / 0.60% on 9,074,665 (principal basis)', 'Different denominators. Recompute from one base (I-15)'],
    ['Note shares at July 1, 2025 with interest', '874,665 (principal only)', '921,088 (principal + interest at July 1, 2025)', 'Cap table understates by 46,423. Update as of close'],
    ['Pro forma FD incl. notes', '9,074,665', '9,121,088 incl. interest at July 1, 2025 (base case)', 'Update to the closing date'],
    ['Cascadia MFN / Northstar MFN flags', 'Yes / Yes', 'Consistent with the notes', 'None; but the MFN is more serious than the cap table note suggests (Section 3.2)'],
], [1.55, 1.6, 2.5, 1.65], size=7.5)

# ================= 7. DILUTION INPUTS =================
H1('7. Dilution modeling inputs (for Brindley Accounting Partners)')
P('These inputs are for planning. Brindley should verify the arithmetic and re-run the model once the open items in Section 8 are resolved. All share counts are rounded to whole shares, rounding down (per Cascadia §3.5, Northstar §3.3, and Okafor §5).', size=9.5)

H2('7.1 Base-case assumptions')
T(['Input', 'Base case', 'Alternatives tested (Section 7.3)'], [
    ['Series A price per share', '$2.50 (CEO proxy)', '$2.00; $2.19 (pre-money includes notes); $2.44 ($20M ÷ 8.2M); $3.05 ($25M ÷ 8.2M)'],
    ['Assumed closing date', 'July 1, 2025', 'Sept 30, 2025; Dec 31, 2025'],
    ['Series A raise', '$3M, $4M, $5M (Section 7.4)', 'Ask for minimum $2M new cash to satisfy all QF thresholds'],
    ['Pre-money fully diluted share base (for caps)', '8,200,000 (7.2M outstanding + 1.0M pool). Matches Cascadia, Okafor, and Apex planning base', 'Apex 7.2M; Northstar circular; pool top-up of 1,000,000 (FD 9.2M)'],
    ['Pool top-up before closing', 'None', '+1,000,000 pool shares'],
    ['MFN elections', 'None assumed', 'Cascadia takes Apex package (Section 7.3)'],
    ['Pro rata participation', 'None assumed (shown separately in 7.6)', 'Full pro rata by Cascadia and Northstar'],
    ['Interest', 'Actual/365 simple from each issue date. Okafor 5% simple until Sept 27, 2025', 'Close after Sept 27, 2025 adds Okafor compounding'],
    ['Conversion', 'Automatic on QF; all four notes convert at cap (cap governs at $2.50)', 'Discount governs only below the breakpoints in 7.5'],
    ['Rounding', 'Shares rounded down to whole shares; fractional cash ignored', '—'],
], [2.0, 2.6, 2.7], size=7.5)

H2('7.2 Per-note conversion inputs (July 1, 2025 close; base case)')
T(['Input', 'Cascadia', 'Apex', 'Northstar', 'Okafor', 'Total'], [
    ['Issue date', 'Aug 15, 2024', 'Sept 3, 2024', 'Sept 18, 2024', 'Sept 27, 2024', ''],
    ['Principal', '$500,000', '$250,000', '$400,000', '$100,000', '$1,250,000'],
    ['Interest rate / method', '6% simple', '8% simple', '6% simple', '5% annual compounding', ''],
    ['Days accrued to 7/1/25', '320', '301', '286', '277', ''],
    ['Accrued interest at 7/1/25', '$26,301', '$16,493', '$18,805', '$3,795', '$65,395'],
    ['Converting amount at 7/1/25', '$526,301', '$266,493', '$418,805', '$103,795', '$1,315,395'],
    ['Per-diem interest', '$82.19', '$54.79', '$65.75', '$13.70', '$216.44'],
    ['Valuation cap', '$12,000,000', '$10,000,000', '$12,000,000', '$15,000,000', ''],
    ['Cap price (8.2M base; planning)', '$1.4634', '$1.2195', '$1.4634', '$1.8293', ''],
    ['Cap price (7.2M alt.)', '$1.6667', '$1.3889', '$1.6667', '$2.0833', ''],
    ['Discount', '20%', '20%', '15%', '20%', ''],
    ['Discount price at $2.50', '$2.00', '$2.00', '$2.125', '$2.00', ''],
    ['Contract conversion price at $2.50 (lesser)', '$1.4634', '$1.2195', '$1.4634', '$1.8293', ''],
    ['(a) Shares at cap price (8.2M base)', '359,639', '218,524', '286,184', '56,741', '921,088'],
    ['(a-alt) Shares at cap price (7.2M base)', '315,781', '191,875', '251,283', '49,821', '808,760'],
    ['(b) Shares if converted at $2.50 with no cap or discount (reference only)', '210,521', '106,597', '167,522', '41,518', '526,158'],
    ['Effective discount to $2.50', '41.5%', '51.2%', '41.5%', '26.8%', ''],
    ['Liquidation preference at $2.50 on note shares (base)', '$899,098', '$546,311', '$715,459', '$141,853', '$2,302,721'],
    ['Overhang over converting amount', '$372,797', '$279,818', '$296,654', '$38,058', '$987,327'],
], [2.5, 1.0, 1.0, 1.0, 1.1, 0.9], size=7.5, align_right_cols=(1, 2, 3, 4, 5))
P('Row (b) is included because it is the figure the CEO asked for ("shares at a hypothetical Series A price"). It is not the contractual result. Under each note the conversion price is the lesser of the cap price and the discount price, and at $2.50 the cap governs in every case. Use row (a) for the model.', size=8.5, italic=True)

H2('7.3 Scenario sensitivities (total note conversion shares at July 1, 2025)')
T(['Scenario', 'Note shares', 'Change vs. base', 'Comment'], [
    ['Base case (8.2M base; Northstar at $1.4634; $2.50)', '921,088', '—', 'Planning case'],
    ['Apex on 7.2M literal reading', '894,439', '−26,649', 'Apex $1.3889'],
    ['Northstar on circular reading', '957,302', '+36,214', 'Northstar $1.2990'],
    ['Cascadia takes Apex package (MFN): $10M cap, 8% interest from Aug 15, 2024', '1,000,205', '+79,117', 'Cascadia 438,756 shares; $1.2195'],
    ['Combined downside: Cascadia MFN + Northstar circular', '1,036,419', '+115,331', 'Both items at once'],
    ['Pool top-up +1,000,000 before closing (FD 9.2M)', '1,033,416', '+112,328', 'Every cap price falls ~11%'],
    ['Close Sept 30, 2025 (more interest)', '935,059', '+13,971', 'Additional interest accrual'],
    ['Close Dec 31, 2025 (more interest; Okafor compounds Sept 27)', '949,217', '+28,129', 'Okafor compounding added'],
], [3.2, 1.0, 1.1, 2.0], size=7.5, align_right_cols=(1, 2))

H2('7.4 Series A pro forma at $2.50 (July 1, 2025)')
T(['Metric', '$3M round', '$4M round', '$5M round'], [
    ['New Series A shares (raise ÷ $2.50)', '1,200,000', '1,600,000', '2,000,000'],
    ['Note conversion shares (base)', '921,088', '921,088', '921,088'],
    ['Post-money fully diluted shares', '10,321,088', '10,721,088', '11,121,088'],
    ['Post-money valuation at $2.50', '$25.8M', '$26.8M', '$27.8M'],
    ['Series A investors', '11.63%', '14.92%', '17.98%'],
    ['All note holders (combined)', '8.92%', '8.59%', '8.28%'],
    ['   Cascadia', '3.48%', '3.35%', '3.23%'],
    ['   Apex', '2.12%', '2.04%', '1.96%'],
    ['   Northstar', '2.77%', '2.67%', '2.57%'],
    ['   Okafor', '0.55%', '0.53%', '0.51%'],
    ['Dr. Vasquez (5,400,000 shares)', '52.32%', '50.37%', '48.56%'],
    ['Each departed co-founder (900,000 shares)', '8.72%', '8.39%', '8.09%'],
    ['Option pool (1,000,000; incl. 380,000 unallocated)', '9.69%', '9.33%', '8.99%'],
    ['Check: total', '100.00%', '100.00%', '100.00%'],
], [3.3, 1.35, 1.35, 1.3], size=7.5, align_right_cols=(1, 2, 3))
P('Pre-money at $2.50 is $20.5M on 8.2M shares, or $22.8M if the 921,088 note shares are counted in the pre-money. Each pool or price change moves these figures; re-run for the agreed price.', size=8.5, italic=True)

H2('7.5 Series A price sensitivity and cap-vs-discount breakpoints')
T(['Series A price', 'Basis', 'Note shares (total)', 'Governing term by note (cap or discount)'], [
    ['$2.00', 'Round number', '929,219', 'Cascadia, Apex, Northstar: cap. Okafor: discount ($1.60)'],
    ['$2.19', '$20M pre-money including note shares (solved iteratively)', '923,533', 'Cascadia, Apex, Northstar: cap. Okafor: discount ($1.75)'],
    ['$2.44', '$20M ÷ 8.2M (CEO\'s stated math)', '921,088', 'All four: cap'],
    ['$2.50', 'CEO proxy (base case)', '921,088', 'All four: cap'],
    ['$3.05', '$25M ÷ 8.2M', '921,088', 'All four: cap'],
], [1.0, 2.6, 1.3, 2.4], size=7.5, align_right_cols=(2,))
P('**Breakpoints** (Series A price below which the discount beats the cap): Okafor below $2.29; Cascadia below $1.83; Northstar below $1.72; Apex below $1.52. Above these prices, the cap governs.', size=9)

H2('7.6 Pro rata sizing (rights under Cascadia §7 and Northstar §9)')
T(['Round size', 'Cascadia pro rata ($)', 'Cascadia shares', 'Northstar pro rata ($)', 'Northstar shares'], [
    ['$3M', '$104,535', '41,814', '$83,184', '33,274'],
    ['$4M', '$134,180', '53,672', '$106,774', '42,710'],
    ['$5M', '$161,692', '64,677', '$128,667', '51,467'],
], [1.2, 1.7, 1.4, 1.7, 1.3], size=7.5, align_right_cols=(1, 2, 3, 4))
P('Based on each holder\'s post-money percentage of the round. Northstar\'s pro rata right is personal and non-transferable without consent (§9). Cascadia\'s note allows transfers to affiliates (§12.1). Allocation should be planned around these amounts.', size=8.5, italic=True)

H2('7.7 Series A timetable and notice deadlines (for a July 1, 2025 close)')
T(['Deadline', 'Date (approx.)', 'Obligation', 'Source'], [
    ['Northstar: notice of proposed QF', 'June 11, 2025', 'At least 20 days before closing, with summary of terms', 'Northstar §9'],
    ['Cascadia: notice of anticipated closing', 'June 16, 2025', 'At least 15 days before closing, with price, amount, lead, and terms', 'Cascadia §7.3'],
    ['Northstar: pro rata election', 'Within 15 days of Northstar\'s notice', 'Written election for amount (up to pro rata share)', 'Northstar §9'],
    ['Cascadia: pro rata election', 'June 24, 2025', 'At least 5 BD before closing', 'Cascadia §7.3'],
    ['Cascadia: conversion notice', 'June 24, 2025 (where practicable)', 'At least 5 BD before closing: conversion price components, FD base, shares', 'Cascadia §3.2'],
    ['Apex: notice of QF', 'Promptly, and before closing', 'Material terms and anticipated closing date', 'Apex §8.2(a)'],
    ['Apex: QF window', 'Within 90 days of initial closing', 'Series A closings must fall in one 90-day window', 'Apex §2'],
    ['Okafor', 'None specified', 'Recommend courtesy notice', 'Okafor §5'],
    ['Conversion delivery (all notes)', 'Within 10 BD after conversion', 'Share certificates or book entry', 'Apex §3.3; Northstar §3.3; Okafor §5'],
], [2.0, 1.45, 2.65, 1.2], size=7.5)

# ================= 8. OPEN ITEMS =================
H1('8. Open items and assumptions')
H2('Open items (we need these to finalize)')
N('Confirmation of MFN, QF, and change-of-control notices to each holder (dates and copies).')
N('Cash balance, 13-week forecast, and the basis for "runway into mid-2025" in your email.')
N('Cascadia Note Purchase Agreement; any side letter or Other agreement with any holder.')
N('Executed copies of all four notes and evidence of funding dates and amounts.')
N('Pacific Crest Bank facility documents and balance (if any).')
N('409A valuation reports (2023, 2024) and board approvals for option grants.')
N('Founder stock purchase agreements, vesting, and repurchase terms for the departed co-founders.')
N('Form D and state filings for the bridge notes.')
N('Board consents approving each note and the Okafor note\'s related-party status (if any).')
N('Ridgeline\'s position on the Apex share base (7.2M vs 8.2M) and the Northstar circular definition.')

H2('Assumptions and limitations')
B('Facts are as stated in the four notes and the Sept 30, 2024 cap table. We have not verified capitalization, funding, or signatures.')
B('Interest uses actual/365 from each issue date, through July 1, 2025 (planning date). Actual conversion amounts depend on the closing date and the day count in the final documents.')
B('Series A price of $2.50 is the CEO\'s proxy and is not an agreed price. Share counts will change with the final price and pre-money definition.')
B('Burn of $175,000/month is the CEO\'s figure and assumes no revenue, grant, or other inflow. Remaining bridge proceeds are estimated after burn from mid-August 2024.')
B('MFN, pro rata, and CoC analyses reflect our reading of the note text. Holder interpretation and any dispute are not resolved here. Okafor is unrepresented; we do not advise him.')
B('This is a working draft, not a legal opinion. It is subject to review by the responsible partner before it is shared with the client\'s board, Brindley Accounting Partners, Series A investors, or their counsel. Tax consequences (including the 409A matter) should be confirmed by tax counsel.')
