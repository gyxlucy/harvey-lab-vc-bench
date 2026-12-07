import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import *

OUT = os.path.join(os.environ['OUTPUT_DIR'], 'cover-memo-grant-issues.docx')
d = new_doc()
footer_text(d, 'Privileged & Confidential — Attorney Work Product — Linden Park LLP')

para(d, '**PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION / ATTORNEY WORK PRODUCT**', align='c', size=9.5, space_after=10)
para(d, '**MEMORANDUM**', align='c', size=14, space_after=10)
table(d, None, [
  ('**To:**', 'Sarah Whitmore-Chen; David Nakata'),
  ('**From:**', '[[Drafting attorney]]'),
  ('**Date:**', '[[●]] May 2025'),
  ('**Client / Matter:**', 'Meridian AI Systems, Inc. — Priya Ramaswamy stock option grant (2023 Equity Incentive Plan)'),
  ('**Re:**', 'Draft Stock Option Grant Notice; cross-document discrepancies and open items'),
], [1.4, 5.1], size=10.5)

heading(d, '1. Bottom Line')
para(d, 'The attached draft grant notice (stock-option-grant-notice-draft.docx) is ready for internal review but **should not be delivered to Dr. Ramaswamy or signed yet**. Marcus Ellison asked for a draft by May 23 so that the paperwork can sit in her onboarding packet for a June 2 start. Three problems must be solved before that can happen:', align='j')
bullet(d, '**Share count.** The offer letter and Marcus\'s May 12 email promise 375,000 shares. The Compensation Committee approved 350,000. The Committee can only grant what it approved, so I drafted 350,000 and bracketed it (Item 1).')
bullet(d, '**Exercise price.** Nobody has fixed it. The Committee consent defers the price to a grant notice that the CEO completes. The $3.85 figure comes from a Pinnacle valuation that is internally inconsistent, is a summary only, and may have been overtaken by the Series B discussions Marcus refers to (Items 2–3).')
bullet(d, '**Execution.** The copies in our file of the Committee consent and the offer letter have blank signature lines. We need the executed versions (Item 5).')
para(d, 'Several further conflicts (post-termination exercise period, forum, restrictive covenants, pool capacity) need client decisions or specialist review before the form is final (Items 4, 6–8). Section 5 lists the client decisions and document requests. I have not verified the Massachusetts, California, or Section 422 conclusions below; they are flagged for employment and tax review.', align='j')

heading(d, '2. Documents Reviewed')
table(d, ['#', 'Document', 'Date', 'Execution status in our file'], [
 ('1', '2023 Equity Incentive Plan (with Exhibits A and B)', 'Adopted 9/15/2023; stockholder approved 9/22/2023', 'Conformed copy; no signature issue'),
 ('2', 'Pinnacle Valuation Group — Summary of 409A Valuation (PVG-2025-0347)', 'Valuation date and report date 2/28/2025', 'Summary only; signature line blank; full report not provided'),
 ('3', 'Compensation Committee Written Consent (Ramaswamy grant)', 'Effective 5/8/2025', '**Signature lines blank**; names and dates typed. CEO says signed'),
 ('4', 'CEO email to Sarah Whitmore-Chen (cc Lena Vasquez, David Nakata)', '5/12/2025', 'N/A'),
 ('5', 'Offer letter — Dr. Priya Ramaswamy', 'Dated 4/22/2025', '**Company and candidate signature lines blank**; CEO says executed; CIIAA enclosure not in file'),
 ('6', 'Stock Option Agreement — standard form (with Exhibit A grant notice)', 'Undated form', 'Form; placeholders [●] unfilled'),
], [0.35, 2.75, 1.7, 1.7], size=9)

heading(d, '3. Summary of Issues')
para(d, 'Severity: **Blocking** = do not sign or deliver until resolved. **High** = resolve before grant is final. **Medium** = resolve in the grant or before the form is reused. **Low** = clean-up.', size=10)
table(d, ['No.', 'Issue', 'Severity', 'Treatment in draft'], [
 ('1', 'Share count: 375,000 (offer letter, CEO email) vs. 350,000 (Committee consent)', 'Blocking', '350,000, bracketed'),
 ('2', 'Exercise price not fixed by Administrator; delegated to CEO', 'Blocking', '$3.85, bracketed'),
 ('3', '409A valuation: internal math does not reconcile; summary only; possible material event (Series B)', 'Blocking', '$3.85, bracketed; bring-down required'),
 ('4', 'Post-termination exercise period: 6 months (offer letter) vs. 90-day Plan default; ISO 3-month rule; Cause carve-out', 'High', '6 months, bracketed'),
 ('5', 'Committee consent and offer letter unsigned in file; CIIAA missing', 'Blocking', 'Not reflected; obtain executed copies'),
 ('6', 'Pool / evergreen: available shares may be misstated; ISO limit does not track evergreen', 'High', 'Not in notice; reconcile'),
 ('7', 'Governing law and forum conflict (Plan vs. Agreement vs. offer letter)', 'High', 'Bracketed'),
 ('8', 'Restrictive covenants (Agreement §7): Massachusetts and California exposure; Day-1 delivery', 'High', 'Flagged; §7 unchanged'),
 ('9', 'Prior-employer (Nexagen) restrictive covenants and confidentiality', 'Medium', 'Open request'),
 ('10', 'Grant date tied to start date; ISO eligibility depends on employee status on grant date', 'Medium', 'June 2, 2025, bracketed'),
 ('11', 'Plan §6.6(a) orders ISO $100,000 test "most recent first," contrary to Agreement §2(b) and Treas. Reg. §1.422-4', 'Medium', 'ISO illustration uses earliest-first'),
 ('12', 'Change-of-control treatment: offer letter silent; Consent defers to Plan', 'Medium', '"None," bracketed'),
 ('13', 'Whether grant notice supersedes offer-letter equity terms', 'Medium', 'Two alternatives, bracketed'),
 ('14', 'Clean-up: addresses, names, cross-references, undefined terms', 'Low', 'Listed in §5'),
], [0.45, 3.45, 0.85, 1.75], size=9)

heading(d, '4. Detailed Discussion')

heading(d, 'Item 1 — Share count: 375,000 vs. 350,000 (Blocking)', size=11)
bullet(d, '**Sources.** Offer letter §2.3 (option "to purchase 375,000 shares," granted "subject to approval by the Board (or a committee thereof)"). CEO email: "We promised her 375,000 shares … please make sure the grant paperwork reflects that." Committee consent §1 and §1(c): 350,000 shares. Consent §3: 962,500 shares remain after a 350,000-share grant.')
bullet(d, '**Why it matters.** The Administrator determines the number of shares in an Award (Plan §3.2(b)), and the Grant Date is the date of the Administrator\'s corporate action (Plan §2.21). A notice for 375,000 shares would not be supported by any Committee action, and the consent approves 350,000 shares in §1, §1(c), and §3. A 25,000-share gap also creates a contract argument for Dr. Ramaswamy, because the offer letter states the 375,000 figure without qualifying it.')
bullet(d, '**Consent §4 complicates this.** It ratifies "any discussions, negotiations, or communications with Dr. Ramaswamy regarding the terms of the Option." Read literally, that could ratify the 375,000 promise. Any re-approval should delete or narrow that language.')
bullet(d, '**Options.** (A) If the 375,000 figure is the negotiated deal: the Committee should amend its consent to 375,000 before the grant. The pool can absorb it (1,312,500 available per the consent; 937,500 would remain). Rerun the vesting table (cliff 93,750; monthly 7,812; final 7,830). (B) If 350,000 is correct: the Company should resolve the 25,000-share difference with Dr. Ramaswamy in writing before she signs. Do not rely on a supersession clause alone to cut back a figure she accepted in the offer letter (see Item 13).')
bullet(d, '**Draft treatment.** 350,000, bracketed, with a note not to change without Committee action.')

heading(d, 'Item 2 — Exercise price not fixed by the Administrator (Blocking)', size=11)
bullet(d, '**Sources.** Consent §1(b): the price equals FMV "on the Date of Grant, as determined in accordance with Section 2(l) of the Plan," and "shall be set forth in the Grant Notice … at the time of execution." Consent §2 authorizes the CEO to "prepare, execute, and deliver" the Grant Notice. Plan §6.2 requires that the Administrator determine the price. Plan §2.20 gives the Administrator the FMV determination. Offer letter §2.3: the price will be "determined by the Board of Directors based on the most recent independent valuation."')
bullet(d, '**Why it matters.** The price is an Administrator determination. A figure inserted by an officer at signing is not one, and it weakens the ISO and Section 409A position (Code §§422(b)(4), 409A; Treas. Reg. §1.409A-1(b)(5)(iv)(B)). The Plan\'s delegation authority (Plan §3.3) covers only ministerial acts and grants to non-Section 16 employees. It does not cover fixing FMV. Also, "Section 2(l)" does not exist; the Plan\'s FMV definition is §2.20.')
bullet(d, '**Action.** A short supplemental Committee consent should (i) fix the Exercise Price at FMV on June 2, 2025 by reference to the bring-down of the 409A valuation (Item 3); (ii) confirm the Date of Grant; and (iii) correct the cross-reference.')

heading(d, 'Item 3 — 409A valuation: reliance is not yet supportable (Blocking)', size=11)
para(d, 'Pinnacle is the only support for the $3.85 figure, and I see four problems with it.', align='j')
bullet(d, '**(a) The per-share and total-equity figures do not reconcile.** Pinnacle selects total equity of $70,000,000 (§§6.1, 6.3). It also states pre-DLOM common value of $5.50 (§6.2). With 16,250,000 shares of common and Series A outstanding (§4; App. A), $5.50 implies about $89.4 million of equity, and the Series A price of $5.60 (§6.5) implies a post-money of about $91 million. The OPM backsolve is supposed to calibrate to the Series A price, so it should yield a figure near that post-money value. At $70 million, the Series A\'s 1.0x non-participating preference ($21.0 million) leaves about $49 million for the 12.5 million common shares, or roughly $3.92 per share before option dilution. That cannot support $5.50. Either the equity value or the per-share value is wrong, and the direction of the error matters. If $70 million is right, $3.85 overstates FMV. That is safe for Section 409A, but unfavorable to the employee. If $5.50 is right, the equity figure and the backsolve are wrong, and the answer could move either way. Pinnacle must reconcile this in writing before the price is fixed.')
bullet(d, '**(b) Summary only.** Pinnacle says the document "is not intended to be a stand-alone document" and that the full report is in its files (§1). The safe harbor needs the valuation itself. We should have the full report in the file.')
bullet(d, '**(c) Possible material event.** Pinnacle\'s validity provisions say the report is "no longer valid" after a significant financing, and that the Company should not rely on it after a material event without an update (§8). Pinnacle says Series B discussions were under way at the valuation date (§4). Marcus\'s email refers to Dr. Ramaswamy as "critical to our product roadmap post-Series B" and says the 409A "should still be current." We need a written confirmation from an officer that no term sheet, financing, or other material event has occurred since February 28, 2025, and a Pinnacle bring-down letter as of the Date of Grant. If there has been a term sheet or closing, the Company should obtain a new 409A before the grant.')
bullet(d, '**(d) Series B inconsistency.** Pinnacle §4 says no Series B shares had been "authorized." Appendix A shows 7,500,000 Series B shares authorized under the charter (4.5 million Series A and 7.5 million Series B make up the 12 million preferred). This may be a drafting point (authorized under the charter vs. authorized for issuance), but it should be clarified.')
bullet(d, '**Other clean-up in the report.** "National Institute of Certified Public Accountants" should read AICPA (§1). The Pinnacle entity is "Pinnacle Valuation Group" in the report and "Pinnacle Valuation Group, LLC" in the consent. The signatory is "Jonathan R. Whitcroft" in the signature block and §9 header but "Mr. Whitfield" in §9 text. The engagement was "at the direction of Marcus Ellison" (§2); that is not disqualifying, but Pinnacle\'s independence representation in §9 should be confirmed in the bring-down.')
bullet(d, '**Draft treatment.** $3.85, bracketed. Not to be signed until the reconciliation and bring-down are received.')

heading(d, 'Item 4 — Post-termination exercise period (High)', size=11)
bullet(d, '**Sources.** Offer letter §2.3: "six (6) months" following termination "for any reason." Plan §10.1 and Agreement §4(a): 90-day default unless the Grant Notice provides otherwise. Plan §10.5 permits a longer period, but warns that an ISO extension beyond 90 days can cause the option to be treated as an NSO. Agreement §4(e): exercise more than three months after employment ends may convert the ISO portion to an NSO. Plan §10.2 and Agreement §4(c): termination for Cause forfeits the option, but the offer letter says "for any reason."')
bullet(d, '**Practical effect.** The ISO portion is only about 103,896 shares on the draft schedule (Item 11). Choosing six months affects only that portion. The NSO portion (about 246,104 shares) is an NSO regardless.')
bullet(d, '**Draft treatment.** "[six (6) months]," bracketed, with a Cause carve-out to match Plan §10.2. Client decision needed. If the offer-letter period is kept, the Company should accept the ISO conversion risk and tell the employee in writing.')

heading(d, 'Item 5 — Unsigned copies; missing enclosure (Blocking)', size=11)
bullet(d, '**Committee consent.** The signature lines for Ms. Osei-Mensah and Mr. Fuentes are blank in our copy; names and dates are typed. Under the Plan, the Committee may act by majority at a meeting or by unanimous written consent (Plan §3.1), and under DGCL §141(f) a written consent of a committee must be signed by all members. We need the fully signed consent, with the signature dates, and confirmation that both members signed before any grant.')
bullet(d, '**Offer letter.** The Company and Dr. Ramaswamy signature lines are blank in our copy. Marcus says the letter was "signed by me and Dr. Ramaswamy" on April 22. We need the executed copy, together with confirmation that acceptance occurred before the May 1 expiration.')
bullet(d, '**CIIAA.** The offer letter (§5) requires the CIIAA to be signed by the start date. It is listed as an enclosure but is not in our file. We should review it for the same restrictive-covenant issues in Item 8.')
bullet(d, '**Standard form.** The Agreement form has blank signature-page placeholders (Name, Title, Address). These need to be filled in at signing.')

heading(d, 'Item 6 — Pool capacity and evergreen (High)', size=11)
bullet(d, '**Sources.** Plan §4.1: 4,500,000-share pool. Plan §4.2: the pool increases automatically each January 1 from 2024 through 2033 by the lesser of 5% of fully diluted shares at the prior December 31 and the amount the Board sets, unless the Board acts before January 1 to prevent or reduce the increase. Plan §4.3: the ISO limit is a fixed 4,500,000 shares and does not refer to the evergreen. Consent recitals and §3: 1,312,500 available; 962,500 after the grant. Pinnacle §4 and App. A: 4,500,000 total and the Board "had not taken action to implement the January 1, 2025 annual increase."')
bullet(d, '**Issue.** Under §4.2 the increase is automatic unless the Board acted. On Pinnacle\'s own description, no Board action was taken for 2025, so an automatic increase may have occurred. Using Pinnacle\'s fully diluted count (19,437,500), 5% is about 971,875 shares. The 2024 increase needs to be checked as well. If so, the consent\'s recital of available shares (and Pinnacle\'s 4,500,000 total) is wrong, though the pool is still adequate for this grant. Also, the ISO limit in §4.3 does not grow with the evergreen. Shares added by the evergreen may therefore not be available as ISOs under Code §422(b)(1) and Treas. Reg. §1.422-2(b) (tax to confirm).')
bullet(d, '**Other.** Marcus says "well over a million shares" remain. After this grant, 962,500 would remain on the consent figures (937,500 under Option A in Item 1). Fix the recital in any re-approval.')
bullet(d, '**Action.** Reconcile the stock ledger as of the grant date; confirm whether the Board took any action on the 2024 or 2025 increases; consider whether to amend §4.3 to track evergreen increases, with tax review.')

heading(d, 'Item 7 — Governing law and forum conflict (High)', size=11)
bullet(d, 'Plan §13.4: Delaware law, with exclusive jurisdiction in Delaware courts. Agreement §16: Delaware law, except §7 (Massachusetts). Agreement §17: exclusive jurisdiction in Massachusetts courts. Offer letter §7: Massachusetts law, Suffolk County courts. The Plan says the Plan governs over the Agreement (Agreement §§1(c), 9(b)), but the Plan does not clearly permit a grant notice to override its forum clause.')
bullet(d, '**Recommendation.** Choose one forum for the equity documents and conform all three. Delaware matches the Plan and avoids a dispute over the Plan\'s exclusive-forum clause. Section 7 covenants can stay under Massachusetts law if employment counsel confirms that is required or advisable (Item 8). Draft treatment: bracketed alternatives.')

heading(d, 'Item 8 — Restrictive covenants: Massachusetts and California exposure; delivery timing (High)', size=11)
para(d, 'Agreement §7(a) is a 12-month post-employment non-compete that applies "whether with or without Cause." It is in the firm\'s standard form. This is more than a drafting point for this grant. Employment counsel should review it before the form is used again. My preliminary observations are as follows; they are not conclusions.', align='j')
bullet(d, '**Massachusetts.** Dr. Ramaswamy will work from the Cambridge headquarters. The Massachusetts Noncompetition Agreement Act (M.G.L. c. 149, §24L) appears to govern. As I read it, the Act requires, among other things: that the agreement be provided by the earlier of the offer or ten business days before employment begins (for covenants tied to commencement); written advice to consult counsel and at least ten business days to review; signature by both parties; garden leave or other mutually agreed consideration; and no enforcement against employees terminated without cause or laid off. Section 7(a) does not contain the counsel notice or the required consideration, applies on termination without cause, and would be presented on Day 1, after the April 22 offer. Non-solicitation and confidentiality covenants (§7(b), (d)) are generally outside the Act, but that should be confirmed.')
bullet(d, '**California.** Marcus says Dr. Ramaswamy will oversee the San Francisco office with periodic travel. If she works from California, Bus. & Prof. Code §§16600 and 16600.5 would likely void the non-compete regardless of where it is signed. The Agreement does not address this.')
bullet(d, '**Draft treatment.** The notice flags §7 and does not change it. Recommended: remove §7(a) from the option agreement for this grant, or restructure it to comply, and handle any non-compete through a separately compliant document. The offer letter does not mention a non-compete, so removing it does not conflict with the offer.')

heading(d, 'Item 9 — Prior-employer covenants (Medium)', size=11)
bullet(d, 'Dr. Ramaswamy is coming from Nexagen Health Technologies. Offer letter §6(a)–(b) contains her representation that she has no restrictive covenant that would restrict her role, and §5 warns against bringing confidential information. Marcus says the search was "months" and that she is a top candidate for the roadmap. Request copies of any Nexagen agreements, and confirm the representation in writing. Also confirm she has not been asked to bring Nexagen materials.')

heading(d, 'Item 10 — Grant date tied to start date; ISO eligibility (Medium)', size=11)
bullet(d, 'Consent §1(a) sets the Date of Grant as the first day of active employment (expected June 2). Offer letter §2.3 says "on your start date … or as soon as reasonably practicable thereafter," which is less precise. Plan §2.21 permits a later grant date specified at the time of the Administrator\'s action. An ISO can be granted only to a person who is an employee on the Grant Date (Plan §5.2). If the start date slips, the grant date and the FMV must be re-tested, and the Section 409A valuation expires February 28, 2026.')
bullet(d, '**Action.** Fix a grant date in the supplemental consent (Item 2). Confirm that the start date remains June 2 and that the candidate is not a 10% holder (Plan §§2.33, 5.2, 6.2(b)); if she is, the price must be 110% of FMV and the term five years.')

heading(d, 'Item 11 — ISO $100,000 test: ordering conflict and illustration (Medium)', size=11)
bullet(d, '**Conflict.** Plan §6.6(a) takes ISOs into account in order of grant, but says the test is applied "so that the ISO limitation is applied to the most recently granted Options first." Agreement §2(b) applies it to the earliest-granted portions, consistent with Treas. Reg. §1.422-4. The Plan governs in a conflict (Agreement §9(b)). The Plan\'s language appears to be wrong and should be corrected in the next plan amendment. It does not affect this grant if she has no other ISOs from the Company, which should be confirmed.')
bullet(d, '**Illustration (not a tax opinion).** Using $3.85 FMV, the $100,000 limit allows 25,974 ISO shares per calendar year. On the draft schedule, the ISO portion is about 103,896 shares (2026–2029) and the NSO portion about 246,104 shares. For 375,000 shares, the ISO portion is the same and the NSO portion is about 271,104.')

table(d, ['Calendar year', 'Shares first exercisable (350,000 draft)', 'ISO shares (cap 25,974)', 'NSO shares', 'Value at $3.85'], [
 ('2026', '131,246', '25,974', '105,272', '$505,297'),
 ('2027', '87,492', '25,974', '61,518', '$336,844'),
 ('2028', '87,492', '25,974', '61,518', '$336,844'),
 ('2029', '43,770', '25,974', '17,796', '$168,514'),
 ('**Total**', '**350,000**', '**103,896**', '**246,104**', ''),
], [1.1, 1.9, 1.4, 1.1, 1.0], size=9)

heading(d, 'Item 12 — Change of control (Medium)', size=11)
bullet(d, 'The offer letter is silent. Consent §1(g) defers to the Plan and the Agreement. Under Plan §12.1 and Agreement §8(b), there is no automatic acceleration. The notice shows "None." Marcus describes this hire as critical, so confirm that no acceleration or double-trigger protection was discussed or promised. Any such term would need to be added to the notice and approved by the Committee (Plan §12.3).')

heading(d, 'Item 13 — Supersession of offer-letter equity terms (Medium)', size=11)
bullet(d, 'The Agreement (§9(a)) and Consent (§2) say the grant documents are the entire agreement on the option and supersede prior understandings. If the notice is signed without addressing the offer letter, the 375,000 share number and the six-month period could be argued either way. The draft gives two bracketed alternatives. The choice should be made deliberately, with the client and after Item 1 is decided.')

heading(d, 'Item 14 — Clean-up (Low)', size=11)
bullet(d, '**Company address.** 225 Binney Street, Suite 400 (offer letter header and §1; Agreement §15 notices) vs. 235 Binney Street, Suite 400 (Pinnacle header and §1; CEO email signature). Confirm the correct address and conform the Agreement.')
bullet(d, '**Marcus\'s email addresses.** Offer letter §9 gives marcus.ellison@meridianai.com; the CEO\'s email and signature use mellison@meridianai.com. Confirm the return address for acceptance.')
bullet(d, '**Consent cross-references.** FMV is cited as "Section 2(l)" (should be §2.20). The consent (§3) and Plan §11.1(d) refer to "per-person Award limits"; the Plan has none. Consent §2 refers to the grant notice as Exhibit A to the Agreement, but the Plan has its own Exhibit A grant form, and the Plan refers to the Agreement as "Attachment 1" in one place and "Exhibit B" in another.')
bullet(d, '**Undefined terms in the Agreement.** "Parent" (§§2(d), 4(e)) is not defined in the Plan, which defines only Affiliates and Subsidiaries. The Consent\'s "Pinnacle Valuation Group, LLC" should match the report.')
bullet(d, '**Offer letter.** Pricing is by "the Board" (§2.3) but the Administrator is the Committee. The Agreement\'s Section 15 notice address should match the confirmed address.')

heading(d, '5. Open Items and Information Requests')
table(d, ['#', 'Item', 'From', 'Needed by'], [
 ('1', 'Decision: 350,000 vs. 375,000 shares; if 375,000, supplemental Committee consent (Item 1)', 'Marcus Ellison; Committee', 'Before draft goes to Dr. Ramaswamy'),
 ('2', 'Decision: post-termination period (6 months vs. 90 days); Cause carve-out (Item 4)', 'Marcus Ellison', 'Same'),
 ('3', 'Decision: forum and governing law (Item 7)', 'Marcus Ellison; L.P. team', 'Same'),
 ('4', 'Decision: whether the notice supersedes offer-letter equity terms (Item 13)', 'Marcus Ellison; L.P. team', 'Same'),
 ('5', 'Executed Committee consent (both members) and executed offer letter; CIIAA', 'Company Secretary', 'Immediately'),
 ('6', 'Full Pinnacle report; written reconciliation of $70M equity vs. $5.50 per share and Series A price; bring-down letter to grant date (Item 3)', 'Pinnacle (via CEO)', 'Before supplemental consent'),
 ('7', 'Officer\'s certificate: no term sheet, financing, or other material event since 2/28/2025, including the Series B status (Item 3)', 'CEO / CFO', 'Before supplemental consent'),
 ('8', 'Stock ledger and fully diluted count at 12/31/2023, 12/31/2024, and grant date; Board records on evergreen (Item 6)', 'Company Secretary; CFO', 'Before supplemental consent'),
 ('9', 'Confirmation of start date (June 2); current home address; confirmation she is not a 10% holder and holds no other Company ISOs (Items 10–11)', 'HR; Dr. Ramaswamy', 'Before grant'),
 ('10', 'Work location: Massachusetts only, or any California work (Item 8)', 'HR; Marcus Ellison', 'Before Agreement §7 is finalized'),
 ('11', 'Any Nexagen restrictive covenants and confirmation of Item 6(a)–(b) of the offer letter (Item 9)', 'Dr. Ramaswamy', 'Before grant'),
 ('12', 'Confirmation of change-of-control terms and no side promises (Item 12)', 'Marcus Ellison', 'Before draft goes out'),
 ('13', 'Confirmed company address and Marcus\'s notice email (Item 14)', 'Company', 'Before draft goes out'),
 ('14', 'Employment-counsel review of Agreement §7 (MA §24L; CA §16600) (Item 8)', 'L.P. employment team', 'Before the form is used again'),
 ('15', 'Tax review: ISO/NSO split, evergreen shares, ordering language (Items 6, 11)', 'L.P. tax team', 'Before grant'),
], [0.35, 3.45, 1.6, 1.1], size=9)

heading(d, '6. Drafting Choices in the Attached Notice')
bullet(d, 'Used the Agreement\'s Exhibit A layout, since the Agreement is the form the CEO and Committee referenced (Consent §2; CEO email). The Plan\'s separate Exhibit A form is not used.')
bullet(d, 'Vesting schedule follows Consent §1(e) and the offer letter. Monthly installments are rounded down to whole shares, with the rounding remainder added to the final installment (Plan §6.4(d); Agreement §3(d)). Schedule 1 shows each date.')
bullet(d, 'Expiration is the tenth anniversary of the Date of Grant (June 2, 2035), as Consent §1(f) provides. Plan §6.3 caps the term at ten years, so this is compliant.')
bullet(d, 'Company signatory is Marcus Ellison, CEO, as Consent §2 authorizes.')
bullet(d, 'Not drafted: the Agreement itself (it is attached as the standard form, with the open conforming changes listed in the notice).')

heading(d, '7. Next Steps')
para(d, '(1) Send the client decisions and document requests in §5 (items 1–8) this week, with the executed-copy requests. (2) Ask Pinnacle for the reconciliation and bring-down. (3) Prepare a supplemental Committee consent covering share number, price, grant date, and the cross-reference and recital corrections. (4) Route Agreement §7 to employment counsel. (5) Do not deliver the grant notice to Dr. Ramaswamy until Blocking items are closed. Given the June 2 start date and the May 23 draft target, the realistic path is to deliver the draft to the client by May 23 with the open items, and to hold the signed notice until the price and share count are settled.', align='j')

d.save(OUT)
print('saved', OUT)
