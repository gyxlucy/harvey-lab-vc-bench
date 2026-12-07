# -*- coding: utf-8 -*-
# Content for the issue memorandum. Each issue: id, title, sev, gating, sources, finding (list), action (list)

ISSUES = [
# ---------------- GOVERNANCE ----------------
dict(id="GOV-1", title="Board approval required by Charter and Bylaws has not been obtained", sev="Critical", gate="Yes",
 sources="Charter §9.1, §9.3; Bylaws §§3.9, 7.1, 7.2; STA §§5.1(e), 7.1; Jan. 6 waiver letter",
 finding=[
 "Charter §9.1 prohibits any Transfer of Common Stock without the prior written consent of the Board, which may be granted or withheld in the Board's sole discretion. A non-conforming transfer is void and the Company may not register it. Bylaws §7.2 separately requires an affirmative vote of a majority of the Board before any Transfer of Common Stock is effective.",
 "The file contains no Board resolution, written consent, or minutes approving this transfer. The only Board-level statement is in the January 6 waiver letter, which says the Board \"duly reviewed\" the Transfer Notice. Review is not approval.",
 "The STA does not require approval either. §5.1(e) requires only that the Seller obtain an \"acknowledgment\" from the Board, and §7.1 requires only \"commercially reasonable efforts\" to obtain approval at the January 17, 2025 meeting. Neither satisfies Charter §9.1 or Bylaws §7.2.",
 "The two instruments also differ on form. Charter §9.1 requires \"prior written consent,\" while Bylaws §7.2 requires a \"vote.\" A written consent in lieu of a meeting must be unanimous (Bylaws §3.9; DGCL §141(f)), which would require signatures from both directors who are interested in the transfer (see GOV-3). A duly noticed meeting with a recorded majority vote, followed by a certified resolution, is the cleaner route."],
 action=[
 "Obtain a Board resolution, adopted at a properly noticed meeting or by unanimous written consent, that expressly approves the transfer under Charter §9.1 and Bylaws §7.2. The resolution should identify the transferee, number of shares, price, and closing date, and should match the final transaction terms.",
 "Revise STA §5.1(e) and §7.1 so that Board approval (not acknowledgment or efforts) is a condition to closing, and add a certified copy of the resolution to the Company's closing deliverables."]),

dict(id="GOV-2", title="Preferred Stock majority consent under Bylaws §7.3 is required and not obtained; Verdana cannot supply it alone", sev="Critical", gate="Yes",
 sources="Bylaws §7.3, §13.3; Charter §§4.5, 9.3(iv); cap table (Pro Forma note 2); STA (no condition)",
 finding=[
 "The 425,000 shares equal 5.18% of the 8,200,000 Common Stock outstanding. The Bylaws §7.3 threshold is 5% (410,000 shares), so the transfer is above it. Under §7.3, the transfer also requires the prior written consent of holders of a majority of the outstanding Preferred Stock, voting together on an as-converted basis, in addition to Board approval.",
 "Preferred outstanding is 6,400,000 shares. A majority therefore requires more than 3,200,000 votes. Verdana holds exactly 3,200,000 Series B shares (50%), which is not a majority. Ridgeline (3,200,000 Series A) must consent, or at least one additional Preferred share must be included.",
 "Bylaws §7.3 states that the Company shall not register the transfer and that no transfer is effective until this consent is obtained. The cap table flags the 5% threshold in its pro forma note but does not carry the consent requirement into the transaction documents.",
 "The 5% test is measured on the date of the Transfer Notice (Dec. 20, 2024). The cap table is only as of October 1, 2024, so the Common count must be brought down. The threshold is not triggered only if Common Stock outstanding is at least 8,500,000.",
 "Splitting the block into smaller tranches to avoid the consent would be treated as a series of related transactions (Bylaws §7.3 and the aggregation concept in Charter §10.1(c)). That approach should not be pursued."],
 action=[
 "Obtain a written consent of holders of more than 3,200,000 Preferred shares before closing. Recommended: consents from both Ridgeline and Verdana, to avoid a 50/50 result and any later challenge.",
 "Add the consent as a Buyer and Seller closing condition and as a Company closing deliverable. Certify the Common count as of December 20, 2024 and again at closing."]),

dict(id="GOV-3", title="Two of five directors are interested; disinterested-director approval mechanics are not satisfied", sev="High", gate="Yes",
 sources="Charter §§4.5(e), 5.2(a)-(d); Bylaws §§3.7, 3.8, 3.13, 7.2; DGCL §144; STA recitals and §4.5; Verdana email (Jan. 10)",
 finding=[
 "Marcus Hale (the Seller and a Common Director under Charter §5.2(c)) is interested in the transfer. Priya Chandrasekaran (Series B Director under §5.2(b) and Managing Director of Verdana Capital Management, the Buyer's general partner) is also interested. Disinterested directors on the current record are David Nakamura, Julia Fong, and Rachel Dominguez. Nakamura is a partner of Ridgeline, so he should disclose Ridgeline's position if Ridgeline's rights are engaged.",
 "Bylaws §3.13 protects an interested-director transaction only if it is approved by a majority of the disinterested directors, after disclosure. Bylaws §7.2 requires an affirmative vote of a majority of the Board, which is three of five. If both interested directors abstain, all three disinterested directors must vote in favor.",
 "Charter §4.5(e) bars the Company from entering into an Affiliate Transaction (any transaction with a director, officer, or holder of more than 5% of capital stock) unless a majority of the disinterested Board members approves it. Section 4.5 is a Preferred-protective provision. Hale is an officer and director, and Verdana holds about 21.9% of the Company's capital stock. The Company is not a party to the STA, but it acknowledges the STA and is a third-party beneficiary of §§6, 7.1 and 10.3. This should be treated as an Affiliate Transaction for approval purposes.",
 "DGCL §144 was substantially amended in 2025. The current safe-harbor requirements must be confirmed before anyone relies on them."],
 action=[
 "Require written disclosure of interests from Hale, Chandrasekaran, and Nakamura. Both interested directors should recuse from deliberation and voting, and the minutes should record the recusals.",
 "Given the premium over the 409A value and the information asymmetry (STA-8), consider referring the approval to a committee of disinterested directors."]),

dict(id="GOV-4", title="January 6 Company waiver was signed without documented Board authority and is limited in scope", sev="High", gate="Yes",
 sources="Company ROFR waiver (Jan. 6, 2025); ROFR §2.1; Charter §5.4; Bylaws §3.1",
 finding=[
 "The waiver is signed by the CEO (the signature line is blank in the file copy) and states that the Board \"has duly reviewed\" the transfer and acted \"after due consideration.\" There is no resolution or minute to support that statement. A waiver of a Company right of first refusal that is linked to a transfer the Board must approve under Charter §9.1 should be authorized by the Board.",
 "The waiver expressly remains \"subject to the satisfaction or completion of all other conditions, consents, and approvals\" under the Charter and Bylaws. It therefore does not cure GOV-1 or GOV-2.",
 "The waiver applies only to 425,000 shares at $6.25 (aggregate $2,656,250) and to the January 24, 2025 closing. It does not cover the STA's $2,653,125 aggregate (STA-1), any other closing date, or any change in terms."],
 action=[
 "Have the Board ratify the waiver at the January 17 meeting (or adopt a new resolution), and obtain a signed copy.",
 "Re-issue the waiver after the Transfer Notice is corrected (ROFR-3). The waiver must cite the corrected terms and the STA by its actual execution date."]),

dict(id="GOV-5", title="January 17, 2025 Board meeting: notice, agenda, and status not documented", sev="Medium", gate="No",
 sources="STA §§5.1(e), 7.1; Verdana email (Jan. 10); Bylaws §§3.6-3.8, 12.2",
 finding=[
 "The STA and the Verdana email both refer to a January 17 Board meeting. The file contains no call, notice, agenda, or indication whether it is a regular or special meeting. Special meetings require 48 hours' notice if delivered electronically or in person, and five days' notice by mail (Bylaws §3.7). Attendance waives notice (Bylaws §12.2), but that does not cure an improperly called meeting when the purpose is a conflicted vote.",
 "A quorum is a majority of directors in office, or three of five (Bylaws §3.8). The timing also matters for the exercise windows (ROFR-6)."],
 action=["Confirm the call and notice. The agenda should specifically list the transfer, ratification of the waiver (GOV-4), Ridgeline's status (ROFR-1), the 409A update (CAP-3), and a freeze on option grants at the $4.82 price. Prepare minutes that record recusals."]),

dict(id="GOV-6", title="Charter and Bylaws conflict on the stockholder threshold for calling a special meeting", sev="Low", gate="No",
 sources="Charter §6.1; Bylaws §2.3",
 finding=["Charter §6.1 requires the Secretary to call a special meeting on the written request of holders of at least 25% of outstanding voting shares. Bylaws §2.3 sets the threshold at 10%. The Charter controls, so the Bylaws provision is ineffective to the extent it conflicts. This is relevant if a holder seeks stockholder action in connection with the transfer."],
 action=["Note the conflict for the next Bylaws amendment. No action is needed for the transfer itself."]),

dict(id="GOV-7", title="Corporate records are unsigned, uncertified, or incomplete; Secretary is unidentified", sev="Medium", gate="No",
 sources="Charter (signature block; Art. THIRD); Bylaws (certification; §§2.8, 4.5); ROFR and STA (signature blocks)",
 finding=[
 "The Charter recites that it was adopted by written consent of stockholders under DGCL §228, but the file contains no such consent and no evidence of the prompt notice to non-consenting stockholders required by DGCL §228(e) and Bylaws §2.8. The Charter signature line is blank.",
 "The Bylaws certification is unsigned, and the Secretary's name is blank. The Secretary keeps the stock ledger and receives transfer requests under Bylaws §§4.5 and 7.2, and the Transfer Notice was addressed to \"Secretary.\" The file does not identify who holds that office.",
 "There is no evidence of a Delaware filing receipt, certified copy, or good-standing certificate."],
 action=["Obtain: certified Charter and all amendments from the Delaware Secretary of State; the A&R Charter stockholder consent and §228(e) notice; a certified copy of the Bylaws; a good-standing certificate; and an incumbency certificate for the CEO and the Secretary."]),

dict(id="GOV-8", title="\"Qualified IPO\" is defined twice in the Charter with different thresholds, but other documents use the term without a series reference", sev="Low", gate="No",
 sources="Charter §§4.3.2(b)(i) ($7.50), 4.4.2(b)(i) ($11.25); ROFR §§6.2, 9.1(a)",
 finding=["The Charter defines a \"Qualified IPO\" separately for Series A and Series B, with per-share minimums of $7.50 and $11.25. ROFR §6.2 (lock-up termination) and §9.1(a) (agreement termination) refer to a \"Qualified IPO (as such term is defined in the Restated Certificate)\" without specifying which definition applies. The ambiguity could matter if an IPO is contemplated."],
 action=["Clarify the reference in the ROFR Agreement by amendment or waiver at the next opportunity."]),

# ---------------- ROFR / CO-SALE ----------------
dict(id="ROFR-1", title="Ridgeline Ventures (Series A Investor) has neither waived nor been served with the Transfer Notice", sev="Critical", gate="Yes",
 sources="ROFR Exh. B; ROFR §§2.1(b), 2.2(a)-(b), 3.1, 3.3, 9.9; STA §§3.5, 5.1(c), 6.2(d); Verdana email",
 finding=[
 "Ridgeline Ventures, L.P. is an Investor under ROFR Exhibit B, holding 3,200,000 Series A shares. Under ROFR §2.1(b), the Company must forward the Transfer Notice to each Investor within two business days after the Company Notice Period. Each Investor then has 15 days to exercise its Secondary ROFR (§2.2(a)) and co-sale right (§3.1).",
 "The file contains no forwarding notice to Ridgeline, no Ridgeline waiver, and no Ridgeline election. The only Investor waiver is Verdana's email, which covers only Verdana's own Secondary ROFR. STA §3.5 nonetheless states that \"all waivers and consents required under the ROFR Agreement\" have been obtained, and §5.1(c) requires that \"all applicable secondary rights of first refusal ... shall have been waived by the holders thereof.\" Neither statement is accurate on this record.",
 "Ridgeline's rights are substantial. Its pro rata Secondary ROFR is 50% of the Available Shares (212,500 shares). If Verdana's waiver is effective, Verdana's share is unsubscribed, and the unsubscribed portion can be taken by Ridgeline under the over-allotment right in §2.2(b). That would allow Ridgeline to acquire the entire 425,000 shares (about $2.66 million) at $6.25.",
 "Ridgeline's co-sale right could also reduce the number of shares Verdana buys from Hale. Depending on whether Verdana's shares count in the denominator, Ridgeline's pro rata co-sale entitlement is about 164,848 to 269,307 shares (Appendix A). See ROFR-7 on the ambiguity.",
 "Under §3.3, an Investor denied its co-sale right may require the Key Holder to buy its shares on the same terms, or seek injunctive relief or unwinding without a bond. That remedy survives closing (§3.3, §9.9)."],
 action=[
 "Deliver the corrected Transfer Notice and the final STA to Ridgeline immediately, using a method permitted by ROFR §9.2 and to the Exhibit B address, and document the receipt date.",
 "Obtain Ridgeline's written waiver of its Secondary ROFR, its over-allotment right, and its co-sale right for the corrected transaction. Alternatively, obtain a §4(c) approval (ROFR-8).",
 "Do not close until Ridgeline's exercise period, and any over-allotment period, has expired or been waived in writing (ROFR-6)."]),

dict(id="ROFR-2", title="The December 1 STA is a binding sale agreement that predates the Transfer Notice", sev="Critical", gate="Yes",
 sources="ROFR §§1.12, 2.1(a), 5.1; STA (date and recitals); Transfer Notice §6",
 finding=[
 "\"Proposed Transfer\" in ROFR §1.12 includes any \"offer to sell\" and any \"disposition.\" The STA is a sale agreement with Verdana dated as of December 1, 2024. The Transfer Notice is dated December 20, 2024. ROFR §2.1(a) makes the Transfer Notice a binding and irrevocable offer to the Company and Investors, and §5.1 voids any Proposed Transfer not made in compliance with the ROFR process.",
 "Transfer Notice §6 states that the Seller is \"not aware of any other pending or proposed transfers.\" It does not attach or describe the STA, although §2.1(a)(vii) requires \"a true, correct, and complete copy of any written agreement ... relating to the Proposed Transfer.\"",
 "The Company or Ridgeline could argue that the Seller breached ROFR §§2.1 and 5.1 by entering a binding sale before offering the shares. That argument supports the §3.3 remedies and a challenge to the transfer. Verdana, as a party to the STA and an Investor whose Board designee knew of the process, is poorly placed to dispute that argument."],
 action=[
 "Obtain a written waiver from the Company and each Investor that expressly covers the STA, its execution date, and any pre-notice conduct, and that ratifies the corrected Transfer Notice.",
 "Establish the actual execution history of the STA (see STA-2). Consider a new STA executed after the corrected notice."]),

dict(id="ROFR-3", title="Transfer Notice does not satisfy ROFR §2.1(a) and contains incorrect section references", sev="High", gate="Yes",
 sources="Transfer Notice (Dec. 20, 2024); ROFR §§2.1(a)(i)-(vii), 2.2, 2.3, 9.2",
 finding=[
 "(i) Missing document: §2.1(a)(vii) requires a complete copy of any written agreement relating to the transfer. The STA is not attached.",
 "(ii) Incomplete summary: §2.1(a)(vi) requires a summary of material non-price terms. The notice omits the Seller's indemnity (cap of $2,653,125, 24-month survival, $5,000 de minimis, $25,000 tipping basket), the February 28, 2025 outside date, New York law and AAA arbitration, the Buyer's closing deliverables, and the Buyer's access through its Board designee.",
 "(iii) Addressee and delivery: the notice is addressed to \"Secretary\" rather than to the CEO, as §9.2 requires. It does not state a delivery method or receipt date. Measured from December 20, the notice gives 35 days before the January 24 closing, satisfying the 30-day minimum in §2.1(a). If the notice was received after December 25, the 30-day requirement is not met.",
 "(iv) Incorrect section references: the notice cites §2.2 for the Company's right of first refusal (it is §2.1) and §§2.3 and 3 for Investor rights (it is §§2.2 and 3).",
 "(v) Incomplete statement of encumbrances: the Seller describes the shares as \"free and clear\" other than under the ROFR Agreement and securities laws. It omits the Charter Article IX and Bylaws Article VII restrictions, and the Preferred consent requirement."],
 action=[
 "Serve an amended and restated Transfer Notice that complies with §2.1(a)(i)-(vii), attaches the final STA, and is addressed to the CEO under §9.2. Use a delivery method that produces proof of receipt, and record the receipt date.",
 "Because any material change restarts the periods, the Company and Investors should acknowledge receipt in writing. The timeline in ROFR-6 and Section 8 should be recalculated from the new receipt date."]),

dict(id="ROFR-4", title="Company waiver: timing relative to the Company Notice Period, scope, and form", sev="High", gate="Yes",
 sources="Company waiver (Jan. 6, 2025); ROFR §§2.1(b), 2.3(i)-(ii); STA §5.1(c)",
 finding=[
 "Timing: if the Transfer Notice was received December 20, the 15-day Company Notice Period ended January 4, 2025 (a Saturday). The Company was then deemed to have declined (§2.1(b)) and was required to forward the notice to each Investor within two business days, that is, by January 7. The file contains no forwarding notice. The January 6 waiver is consistent with a deemed declination, but it does not cure a missed forwarding obligation.",
 "Scope: the waiver covers only 425,000 shares at $6.25 for an aggregate of $2,656,250, with closing on January 24. Under §2.3(i)-(ii), the transfer must be at a price no lower than, and on terms no more favorable to the transferee than, the notice. The STA's $2,653,125 price (STA-1) therefore falls outside the waiver.",
 "Form: the file copy is unsigned, and the waiver is signed by the CEO without documented Board authority (GOV-4)."],
 action=["Re-issue the Company waiver, signed after Board action, covering the corrected notice and the final STA terms. Confirm the Company's forwarding of the notice to all Investors and the date on which it was made."]),

dict(id="ROFR-5", title="Verdana's email waiver of its Secondary ROFR is not a reliable waiver", sev="High", gate="Yes",
 sources="Verdana email (sent Jan. 9, 2025 PT / Jan. 10, 2025 UTC); ROFR §§2.2, 3.1, 9.2, 9.5, 9.8; STA recitals, §§3.5, 6.2(d)",
 finding=[
 "Form: ROFR §9.5 requires a waiver to be \"in writing and signed by the Party against whom enforcement ... is sought,\" and effective only for the specific instance. The email has a typed signature block and may satisfy §9.8 and e-signature law, but the signatory is Ms. Chandrasekaran, not the general partner. Verdana's own email offers to \"turn around quickly\" a formal signed waiver.",
 "Addressee: the email is addressed to Catherine Brennan, who is Company counsel, not to the Key Holder or the Company as §9.2 contemplates. The file does not show the §9.2 formalities (for example, written confirmation within one business day of an email notice).",
 "Accuracy: the email cites \"Section 3.2\" for the secondary ROFR, which is §2.2 (§3.2 governs co-sale mechanics). It also describes the parties as \"the Company, the Founders, and the Investors,\" but the ROFR defines Key Holders.",
 "Scope: the email waives only the Secondary ROFR. It is silent on the co-sale right (§3), the over-allotment right (§2.2(b)), and the pre-notice STA (ROFR-2).",
 "Description in the STA: STA §3.5 says the email was sent \"to the Seller,\" and recital and §6.2(d) describe it as Verdana's waiver. The email is addressed to Company counsel.",
 "Timing: the email header reads 03:47 UTC on January 10, 2025, which is 7:47 p.m. Pacific time on January 9. The STA dates it January 10.",
 "Conflict: Ms. Chandrasekaran is a Board member and a Verdana principal. Her role in giving Verdana's waiver overlaps with her Board role (GOV-3)."],
 action=["Obtain a formal waiver letter signed by Verdana Growth Partners III, L.P., by its general partner. It should be addressed to the Company and the Key Holder, cite §§2.2, 2.2(b), and 3.1, identify the STA by its actual execution date, acknowledge the corrected notice and final terms, and expressly waive any claim arising from the pre-notice STA."]),

dict(id="ROFR-6", title="The January 24 closing date falls inside the Investor exercise and over-allotment windows", sev="High", gate="Yes",
 sources="ROFR §§2.1(b), 2.2(a)-(b), 2.3; Transfer Notice §4; STA §§1 (\"Business Day\"), 6.1, 9.1(b)",
 finding=[
 "The Investor Notice Period is 15 days from each Investor's receipt of the forwarded notice. The over-allotment period is five business days after that. Business days exclude MLK Day (January 20, 2025), which is a bank holiday.",
 "If the notice was forwarded January 6, the Investor period ends January 21 and the over-allotment period runs to January 28. If it was forwarded January 7, the periods end January 22 and January 29. In either case, a January 24 closing falls within the over-allotment period.",
 "§2.3 requires consummation within 90 days after expiration of all exercise periods, including over-allotment. The Transfer Notice (§4) also states that the transfer will not close before the exercise periods expire unless waived in writing. The Outside Date (February 28, 2025) will be too close if the Transfer Notice is re-served."],
 action=["Either obtain written waivers of the Investor periods from Ridgeline and Verdana, or move the closing to a date after all periods have expired. Extend the Outside Date (see Section 8)."]),

dict(id="ROFR-7", title="Co-sale mechanics are ambiguous and create a potential funding obligation for the Seller", sev="Medium", gate="No",
 sources="ROFR §§2.2 (pro rata definition), 3.1, 3.2",
 finding=[
 "§2.2 expressly counts Preferred Stock on an as-converted basis when computing an Investor's pro rata share. §3.1 refers to \"shares of Common Stock held by such Investor (on an as-converted basis),\" without saying whether Preferred counts. If it does not, Ridgeline holds no Common Stock and has no co-sale right. If it does, see ROFR-1.",
 "§3.2 requires a participating Investor to deliver its certificates at least five business days before closing. It also provides that if the Proposed Transferee refuses to buy from a participating Investor, the Key Holder may not close unless the Key Holder buys that Investor's shares itself. That could require the Seller to fund a purchase from Ridgeline."],
 action=["Resolve the ambiguity in the Ridgeline waiver or in an amendment. Confirm that the Seller has no obligation to fund a purchase from Ridgeline, or price that exposure into the transaction."]),

dict(id="ROFR-8", title="The §4(c) exemption route (Board plus Investor majority approval) has not been considered", sev="Medium", gate="No",
 sources="ROFR §4(c); Charter §5.2(b)-(c); Bylaws §3.13",
 finding=["ROFR §4(c) exempts a transfer approved by the Board, including a majority of the Investor-designated directors, and by holders of a majority of the Investor shares (as-converted). Verdana alone holds exactly 50% of the Investor shares, so it cannot provide that majority without Ridgeline. If Ridgeline approves, the transfer would be exempt from the ROFR and co-sale rights, but not from the Charter and Bylaws. The §4(c) route requires Board approval by the Investor-designated directors, one of whom (Chandrasekaran) is conflicted."],
 action=["Evaluate this route with Ridgeline. It may be the most efficient way to clear the Investor-side rights, but it does not replace the Charter and Bylaws approvals in GOV-1 and GOV-2."]),

dict(id="ROFR-9", title="Investors' Rights Agreement, Voting Agreement, and lock-up terms have not been verified", sev="Medium", gate="Yes",
 sources="Charter §9.3(ii)-(iii); ROFR §§6.1-6.2, 9.4; STA §3.6; Transfer Notice §6; 409A §5(c)",
 finding=[
 "The ROFR §6 lock-up (24 months, expiring August 22, 2024) is consistent across the ROFR Agreement, the Transfer Notice, and the STA. However, the 409A report (§5(c)) states that the Investors' Rights Agreement contains market standoff provisions applicable to all common holders. Those terms are not in the file and may not depend on an IPO.",
 "Charter §9.3 makes compliance with the IRA and the Voting Agreement a condition to any transfer. Neither agreement is in the file, so compliance cannot be confirmed. The Voting Agreement may also contain transfer, drag-along, or proxy provisions relevant to the shares."],
 action=["Obtain the IRA, the Voting Agreement, and the Series A and Series B purchase agreements. Confirm the market standoff terms and any transfer conditions, and update the Seller's representations (STA §3.6) if required."]),

dict(id="ROFR-10", title="STA confidentiality clause conflicts with the mandatory disclosures required by the ROFR process", sev="Medium", gate="No",
 sources="STA §7.3; ROFR §§2.1(a)(vii), 2.1(b), 2.2(a); Charter §9.3; Bylaws §7.2",
 finding=["STA §7.3 prohibits disclosing the STA or its terms to third parties except as required by law, with consent, or to enforce rights. The ROFR process requires delivery of the Transfer Notice and a copy of the STA to the Company and each Investor. As drafted, complying with the ROFR would breach §7.3."],
 action=["Add an express carve-out to STA §7.3 for disclosure to the Company, its Board, and each Investor as required by the Charter, Bylaws, and ROFR Agreement."]),

# ---------------- STA ----------------
dict(id="STA-1", title="Purchase price arithmetic: STA aggregate ($2,653,125) does not equal 425,000 × $6.25 ($2,656,250)", sev="Critical", gate="Yes",
 sources="STA §§2.1, 6.3(a), 8.1, 8.3(c); Transfer Notice §3; Company waiver; Verdana email; cap table (Pro Forma note 3)",
 finding=[
 "The Transfer Notice, the Company waiver, the Verdana email, and the cap table all state an aggregate price of $2,656,250, which is correct (425,000 × $6.25). The STA states $2,653,125 in §2.1, §6.3(a), and as the indemnity cap in §§8.1 and 8.3(c).",
 "$2,653,125 divided by $6.25 equals 424,500 shares, so the STA figure does not correspond to the share count or the per-share price. The difference is $3,125.",
 "The discrepancy matters under ROFR §2.3(i), which requires that any transfer be at a price no lower than the Transfer Notice price. A payment of $2,653,125 would be below the noticed price and outside the Company's waiver."],
 action=["Correct the STA to $2,656,250, including the indemnity cap, or, if the parties intend a different price, serve a new Transfer Notice and obtain new waivers, because the current waivers are limited to $6.25 per share and $2,656,250."]),

dict(id="STA-2", title="STA is dated December 1, 2024, but its recitals describe events through January 10, 2025; signature blocks are blank", sev="Critical", gate="Yes",
 sources="STA cover and preamble (\"dated as of December 1, 2024\"); recitals; §§3.5, 5.1(c), 6.2(b)-(d); signature page",
 finding=[
 "A document dated December 1, 2024 recites that the Transfer Notice was delivered on December 20, 2024, that the Company waived on January 6, 2025, and that Verdana waived by email on January 10, 2025. §§5.1(c) and 6.2(c) refer to the January 6 letter as a closing deliverable.",
 "The signature blocks and dates are blank in the file copy, so the STA may have been executed after January 10, 2025 and dated \"as of\" an earlier date. \"As of\" dating is permitted, but recitals describing later events in an earlier-dated document are misleading. A court or the Company may treat the sequence as misrepresented, and the dating affects the ROFR analysis in ROFR-2.",
 "This is a serious integrity point. Any reliance on the December 1 date (for example, to argue that the sale was agreed before the Company was notified) must be reconciled with the actual execution history."],
 action=["Establish the execution history from signature pages, transmittal emails, and drafts. Re-date or restate the STA with the actual execution date, remove future-dated recitals, and disclose the amendment history to the Company and the Investors."]),

dict(id="STA-3", title="Seller representations are inaccurate on the current record", sev="High", gate="Yes",
 sources="STA §§2.1, 3.1, 3.3, 3.5, 3.6; ROFR §§2.2, 3.1, 4; Charter Art. IX; Bylaws Art. VII; Transfer Notice §1",
 finding=[
 "§2.1 and §3.1 represent that the shares are free of rights of first refusal and restrictions on transfer (other than securities laws), and that no other Person holds any right to acquire an interest in the shares. Those representations are untrue. The ROFR Agreement grants Investors rights of first refusal and co-sale over these shares, and Charter Art. IX and Bylaws Art. VII restrict transfer. The STA's own definition of \"Encumbrance\" includes a right of first refusal.",
 "§3.3 represents that no consent of any other Person is required except as obtained. The Board approval (GOV-1), the Preferred consent (GOV-2), and Ridgeline's waiver (ROFR-1) are not obtained.",
 "§3.5 represents that the Seller has complied with the notice requirements and obtained all waivers and consents. That is inaccurate for the reasons in ROFR-1 through ROFR-3.",
 "§3.1 describes the shares as fully vested \"as of October 1, 2024,\" which conflicts with the cap table (STA-13).",
 "§3.6 refers only to the ROFR lock-up, without reference to the IRA standoff (ROFR-9)."],
 action=["Revise the representations to schedule the ROFR Agreement, Charter, Bylaws, and each required consent or waiver, and to make accurate statements as of signing and as of closing. Require a Seller disclosure schedule. Under §5.1(a), the Buyer's closing condition would otherwise fail, and inaccurate representations expose the Seller to indemnity claims and, if knowing, to fraud claims that are uncapped under §8.1."]),

dict(id="STA-4", title="Closing conditions are mismatched to the approvals actually required", sev="High", gate="Yes",
 sources="STA §§5.1(a)-(e), 5.2, 6.2(e), 6.3(b), 7.1; Charter §9.1; Bylaws §§7.2, 7.3",
 finding=[
 "§5.1(c) requires waiver of the Company ROFR and of all secondary rights. The secondary rights are not waived (ROFR-1), and the waiver letter is unsigned (GOV-4).",
 "§5.1(e) requires only that the Board \"acknowledge\" the transfer. That does not satisfy Charter §9.1 or Bylaws §7.2 (GOV-1).",
 "There is no condition for the Preferred majority consent under Bylaws §7.3 (GOV-2), the co-sale resolution (ROFR-7), or the spousal consent (STA-6).",
 "The Buyer can waive conditions in writing. A private waiver by the Buyer does not satisfy a Charter or Bylaws requirement, which the Company must observe regardless. The Company's own obligations are not conditions, and there is no Company-side deliverable such as a Secretary's certificate or resolution.",
 "§6.2(e) requires the Seller to certify only §§5.1(a) and (b), not the ROFR or approval conditions."],
 action=["Add conditions for: Board approval (certified resolution); Preferred consent (Bylaws §7.3); Ridgeline and Verdana formal waivers, with the over-allotment period expired or waived; the corrected Transfer Notice and Company acknowledgment; spousal consent; and a Secretary's certificate. Extend the Seller's certificate to cover all conditions."]),

dict(id="STA-5", title="Required closing deliverables are missing or incomplete", sev="High", gate="Yes",
 sources="STA §§2.3, 6.2, 6.3, Exh. A (stock power), Exh. B (wire); Bylaws §§5.1, 5.3",
 finding=[
 "Exhibit A (stock power) has blanks for the certificate number and the attorney-in-fact. The file does not show whether the shares are certificated or uncertificated. If certificated, the certificate must bear the legends required by Charter §9.4, Bylaws §7.5, and ROFR §8.1, and a new certificate must be signed by two authorized officers under Bylaws §5.1. If uncertificated, a notice under DGCL §151(f) is required.",
 "No W-9 (or equivalent) is listed for either party. No Buyer incumbency or authority certificate for Verdana Capital Management LLC is listed.",
 "The Company's transfer mechanics (ledger entry, cancellation, and registration) are not expressly tied to the Company's approvals (STA §2.3, §7.2).",
 "§6.3(b) requires only the Buyer's certificate on §§5.2(a)-(b)."],
 action=["Add a closing checklist covering each item above. The Company should deliver a certified ledger entry and new certificate (or book-entry statement) only after all approvals are in hand."]),

dict(id="STA-6", title="Texas community property: spousal consent is not addressed", sev="High", gate="Yes",
 sources="STA preamble and §3.1 (Seller resides in Austin, Texas); Transfer Notice §1; no spousal consent in file",
 finding=[
 "The Seller resides in Texas, which is a community property state. Shares acquired during marriage are presumptively community property under Texas Family Code Chapter 3. Unless the spouse joins or consents, the sale may be challenged by the spouse, and the Buyer's title may be exposed.",
 "The file does not disclose the Seller's marital status or the date of marriage relative to the April 1, 2020 grant. No spousal consent or joinder is included in the STA or the closing deliverables."],
 action=["Confirm marital status and property characterization. If the Seller is or was married, obtain a spousal consent and joinder in form acceptable to the Buyer, and add it to the closing deliverables."]),

dict(id="STA-7", title="STA states that $6.25 is fair market value based on the 409A report; the 409A concludes $4.82", sev="High", gate="Yes",
 sources="STA §2.1; 409A executive summary (§§2, 4, 5); cap table (409A tab)",
 finding=[
 "STA §2.1 states that the $6.25 price \"represents the fair market value of the Shares\" as determined \"based upon ... the Company's most recent 409A valuation report and the terms of recent arm's-length secondary transactions.\" The only 409A in the file, dated June 15, 2024, concludes that FMV is $4.82 per share. The 409A states that no secondary transaction data was used.",
 "$6.25 is about 29.7% above $4.82. The 409A itself identifies secondary transactions at materially different prices as a material event that can undermine its validity (§§2 and 6, item 3). The STA recital therefore both misstates the 409A and creates evidence that the Company's valuation is stale.",
 "The premium also raises questions that the Board should address: whether the price reflects information about pending transactions or business developments; whether it is a recognized premium for a Board seat or information access; and whether it is consistent with the Company's obligations under the Charter Affiliate Transaction provision (GOV-3)."],
 action=["Correct the recital, or delete it. Require the Board to consider the 409A impact (CAP-3) and to document the basis for the price before approving the transfer."]),

dict(id="STA-8", title="Information asymmetry: insider Seller, Buyer with Board designee, and no non-reliance or disclosure protections", sev="High", gate="Yes",
 sources="STA §§3.4, 4.5, 7.3; Charter §§5.2(b), 10.1(c); Bylaws §§3.13, 9.2",
 finding=[
 "The Seller is a co-founder, CTO, and Common Director. The Buyer is a Series B holder whose managing director sits on the Board. §4.5 records that the Buyer had access to Company information through its Board designee and management, and there is no representation by the Seller that he has disclosed material non-public information.",
 "Rule 10b-5 applies to private transactions. An insider selling to a counterparty with better information must address any material non-public information before the sale. The Buyer's Board designee owes fiduciary duties to the Company and all stockholders, and any use of confidential information to the Buyer's advantage raises claims by other stockholders. The STA contains no non-reliance clause in favor of either party.",
 "If the Company is considering a financing, sale, or other transaction that would constitute a Deemed Liquidation Event (Charter §10.1), that information would be material and must be assessed before closing."],
 action=["Obtain a written disclosure letter from the Seller on Company developments, and an express non-reliance and information acknowledgment from the Buyer. Require the Buyer's Board designee to recuse. Confirm in writing that no financing, sale, or Deemed Liquidation Event is under negotiation."]),

dict(id="STA-9", title="Governing law, arbitration, and exclusive remedy are inconsistent with the ROFR and corporate documents", sev="Medium", gate="No",
 sources="STA §§8.3(d), 10.4, 10.5, 10.10; ROFR §§9.3, 9.9; Charter §13.3; Bylaws §14.1",
 finding=[
 "The STA is governed by New York law with AAA arbitration in New York. The ROFR Agreement, Charter, and Bylaws are governed by Delaware law, and the ROFR Agreement permits court proceedings and specific performance (§9.9). The Company is a third-party beneficiary of §§6, 7.1, and 10.3 but is not bound to arbitrate. Disputes could therefore be split across three forums.",
 "Neither party has an evident New York nexus. Both the Seller and the Buyer are located in Texas or California.",
 "§8.3(d) makes the indemnity the exclusive remedy for losses arising from any breach. It is unclear whether this limits the Buyer's pre-closing remedies, including specific performance of the Seller's obligation to close."],
 action=["Consider aligning governing law and forum with the ROFR Agreement (Delaware), or carve out equitable relief and Company claims. Clarify that §8.3(d) applies only to post-closing losses."]),

dict(id="STA-10", title="Indemnity structure: one-way, undefined interaction with ROFR claims, and no special indemnities", sev="Medium", gate="No",
 sources="STA §§8.1-8.3",
 finding=[
 "The indemnity is one-way (Seller to Buyer). The Buyer gives no indemnity and no representations about the Company.",
 "The cap is the purchase price, with fraud excluded. The 24-month survival period, the $5,000 de minimis, and the $25,000 tipping basket are standard but should be confirmed against the Buyer's expectations.",
 "The indemnity does not expressly cover losses from ROFR or co-sale claims by Ridgeline, failure to obtain Board or Preferred approval, or any unwinding order. Those are the most likely losses."],
 action=["Add special indemnities for ROFR, co-sale, Charter and Bylaws consent, and spousal claims, and confirm whether those are subject to the cap."]),

dict(id="STA-11", title="Notice details and contact information are inconsistent across the documents", sev="Medium", gate="No",
 sources="ROFR §9.2; STA §10.3; Verdana email signature block; Transfer Notice addressee",
 finding=[
 "The Company CEO's email is jfong@meridianbolt.com in ROFR §9.2 and julia.fong@meridianbolt.com in STA §10.3.",
 "The Buyer's notice email is priya@verdanacapital.com in STA §10.3, but pchandrasekaran@verdanacapital.com in the Verdana email signature block.",
 "The Seller's notice email is marcus.hale@meridianbolt.com (a Company domain), which may not be accessible to the Seller after a change in status.",
 "The Transfer Notice is addressed to \"Secretary\" rather than the CEO (ROFR-3)."],
 action=["Confirm each party's notice address in writing, and send all corrected notices to the confirmed addresses by a method that provides proof of delivery."]),

dict(id="STA-12", title="Payment and wire-transfer controls are not defined; Seller's bank is the Company's depository", sev="Medium", gate="No",
 sources="STA §2.2, Exh. B; Bylaws §4.6",
 finding=[
 "Exhibit B wire instructions are blank. §2.2 allows the Seller to change the account by notice three business days before closing, without any verification procedure.",
 "Lone Star National Bank is both the Seller's designated bank (STA §2.2) and the Company's banking relationship under Bylaws §4.6. That is not itself a defect, but it increases the need for verification."],
 action=["Require wire instructions on bank letterhead, verified by telephone call-back to a known number, and confirmed in writing before the Buyer funds. Add a fraud-prevention acknowledgment to Exhibit B."]),

dict(id="STA-13", title="Vesting date inconsistency: October 1, 2024 (STA) versus April 1, 2024 (cap table)", sev="Low", gate="No",
 sources="STA recitals and §3.1; cap table (Summary tab, Hale and Fong notes); RSPA (not in file)",
 finding=["The STA says the Seller's 1,850,000 shares became fully vested as of October 1, 2024. The cap table states \"fully vested as of April 1, 2024,\" which is consistent with a four-year schedule from the April 1, 2020 grant. Both dates are before the December 2024 signing, so the transfer is not affected, but the representation should match the restricted stock purchase agreement (RSPA), which is not in the file."],
 action=["Obtain the RSPA and conform STA §3.1 and the recitals to it. Confirm that no repurchase right survives."]),

dict(id="STA-14", title="Buyer may assign to an Affiliate without Seller consent", sev="Low", gate="No",
 sources="STA §10.7; ROFR §4(b), §9.6",
 finding=["The Buyer may assign its rights, though not its obligations, to any Affiliate without Seller consent. An Affiliate assignee would need to satisfy the ROFR and securities requirements, including accreditation and the joinder requirements that apply to permitted transferees (Charter §9.2(b))."],
 action=["Require any permitted assignee to deliver a joinder to the ROFR Agreement and a written accreditation representation."]),

# ---------------- CAP TABLE / 409A ----------------
dict(id="CAP-1", title="Cap table option ledger does not reconcile to its own totals or to the vesting schedules", sev="High", gate="Yes",
 sources="cap table (Option Grants Detail; Summary Cap Table; Pro Forma); 409A §3",
 finding=[
 "Grant count: the individual grants (OPT-001 through OPT-020) sum to 2,025,000 options. The summary states 1,800,000 granted and 700,000 available. If the grant rows are correct, only 475,000 shares remain available under the 2,500,000-share pool, not 700,000.",
 "Vested and unvested totals: the row-level figures sum to 1,028,542 vested and 996,458 unvested. The totals row shows 978,542 and 821,458. The Summary tab shows 1,200,000 vested and 600,000 unvested. The note that the differences are due to \"rounding\" cannot explain variances of this size.",
 "Vesting status: recalculating each grant on a four-year monthly schedule with a one-year cliff, as of October 1, 2024, yields materially fewer vested options for several 2021-2022 grants marked \"Fully Vested.\" Examples: OPT-001 (granted June 15, 2021) should be about 203,125 vested, not 250,000; OPT-003 (granted March 1, 2022) about 96,875, not 150,000; OPT-013 about 54,688, not 75,000; OPT-017 about 33,333, not 50,000. OPT-019 shows 46,875 vested where the schedule gives about 31,250.",
 "The 409A (§3) reports 1,800,000 options granted as of June 15, 2024. The grant detail shows 550,000 options granted after that date (OPT-008 through OPT-012). Either the 409A relied on data after its valuation date, or the grant count is wrong."],
 action=["Reconcile the option ledger to the plan records, board grant approvals, and option agreements. Correct the vesting schedules, pool availability, and totals before any Company representation to the Buyer or the valuation firm relies on them."]),

dict(id="CAP-2", title="The 409A report is internally inconsistent on methodology, identity of the valuer, and business description", sev="High", gate="Yes",
 sources="409A executive summary §§2-5, 7 and signature block; cap table (Header tab); STA recitals",
 finding=[
 "Common value exceeds the preferred price. The report calibrates to the Series B price of $3.75 per share (OPM backsolve), but it allocates about $6.43 per share of pre-DLOM value to common stock. A 1:1 convertible 1x non-participating preferred cannot be worth less than its as-converted common value, and a backsolve to $3.75 implies a common value at or below $3.75 before any DLOM. Either the common allocation or the anchor is wrong.",
 "DLOM. A 25% DLOM is applied after an OPM allocation that already uses 55% volatility. Depending on how the Finnerty model is used, this may double-count marketability. The full report is needed to assess it.",
 "Stale anchor. The calibration uses the August 2022 round, 22 months before the valuation date, with no discussion of intervening developments.",
 "Identity of the valuer. The report is headed Winterhaven Colton & Associates (defined as \"BCA\"), but its signature block reads \"BRACEWELL COLTON & ASSOCIATES.\" The signature line is blank. The cap table identifies Winterhaven Colton & Associates.",
 "Business description. The 409A describes the Company as developing \"industrial automation and predictive-maintenance software-as-a-service\" products. STA recital 2 describes it as developing \"electric vehicle charging infrastructure and related software technologies.\" Both cannot be correct (DOC-1).",
 "Early grants priced at the Series A price. The $1.50 options granted in June, September, and November 2021 rely on a 409A dated January 10, 2021, which is the Series A closing date. A common valuation dated the same day as a preferred financing is generally not a safe basis for common grants."],
 action=["Obtain the full report and the valuer's engagement letter. Ask the valuer to confirm the identity of the signing firm, the business description, the option count, and the common allocation. Consider a new or bring-down valuation (CAP-3)."]),

dict(id="CAP-3", title="Option grants and the 409A safe harbor after the December 2024 secondary price", sev="High", gate="Yes",
 sources="409A §§2, 6 (item 3), 7; cap table (grants OPT-008 to OPT-012); STA §2.1",
 finding=[
 "The 409A safe harbor depends on no material change. A secondary transaction at a materially different price is identified in the 409A as a material event. The $6.25 price is about 30% above $4.82.",
 "550,000 options were granted at $4.82 between July 1 and October 15, 2024 (OPT-008 to OPT-012). The Board should confirm whether any of those grants was made while the secondary price was under discussion.",
 "The Board is expected to meet on January 17, 2025, and may consider grants. Any grant at $4.82 after December 2024 would rely on a valuation that the Company's own transaction calls into question."],
 action=["Freeze option grants at $4.82 pending an updated valuation. Obtain a bring-down or new 409A that takes the secondary price into account. Document the Board's analysis of the July-October 2024 grants."]),

dict(id="CAP-4", title="Cap table is stale and the Bylaws §7.3 test requires a bring-down", sev="Medium", gate="Yes",
 sources="cap table (as of Oct. 1, 2024); Bylaws §7.3",
 finding=["The cap table is as of October 1, 2024. Bylaws §7.3 measures the 5% test as of the Transfer Notice date (December 20, 2024) and the Preferred consent threshold depends on the same figures. Option exercises, early exercises, repurchases, or grants after October 1 could change the Common count."],
 action=["Obtain a certified stock ledger and option ledger as of December 20, 2024 and as of closing."]),

dict(id="CAP-5", title="Percentages in the cap table use different bases, which could be misread", sev="Low", gate="No",
 sources="cap table (Summary and Pro Forma tabs)",
 finding=["Ownership percentages are calculated on Common plus Preferred (14,600,000 shares), not on Common alone. Hale's 1,850,000 shares are 12.67% of the 14.6 million base but 22.56% of Common Stock. The 5% test in Bylaws §7.3 uses Common Stock only."],
 action=["Label the bases in the cap table and state the Common-only percentage wherever the Bylaws §7.3 test is discussed."]),

# ---------------- DOCUMENT INTEGRITY ----------------
dict(id="DOC-1", title="Business description conflict: industrial SaaS (409A) versus EV charging infrastructure (STA)", sev="High", gate="Yes",
 sources="409A §1; STA recital 2",
 finding=["The 409A states the Company develops industrial automation and predictive-maintenance SaaS products. The STA states the Company develops and commercializes electric vehicle charging infrastructure and related software. The two descriptions are different businesses. Either the 409A describes the wrong company or business, or the STA recital is wrong. The valuation, the Buyer's diligence, and the Company's representations all depend on which is correct."],
 action=["Confirm the Company's business description from its corporate filings and management, correct the inaccurate document, and ask the valuer to confirm its analysis."]),

dict(id="DOC-2", title="Key documents referenced in the transaction are not in the file", sev="High", gate="Yes",
 sources="Charter §9.3; ROFR recitals and §9.4; STA recitals, §§3.1, 3.6, 3.7",
 finding=[
 "Not in the file: the Investors' Rights Agreement (dated August 22, 2022); the Voting Agreement; the Series A and Series B Stock Purchase Agreements; the Restricted Stock Purchase Agreement dated April 1, 2020; the Section 83(b) election (filed April 28, 2020); the 2021 Equity Incentive Plan and its approvals; the Board and stockholder approvals of the Charter and Bylaws; the Company's minutes; the Transfer Notice receipt record; any Company forwarding notice to Investors; Ridgeline correspondence; Verdana's limited partnership agreement and authority; and the Seller's marital status."],
 action=["Issue a supplemental diligence request (see Section 9). Do not finalize the representations until these documents have been reviewed."]),

dict(id="DOC-3", title="Execution status: every signature block in the file is blank or undated", sev="Medium", gate="Yes",
 sources="Charter; Bylaws; ROFR Agreement; Transfer Notice; Company waiver; STA; 409A",
 finding=["The file copies of the Charter, Bylaws, ROFR Agreement, Transfer Notice, Company waiver, STA (including Exhibit A and the acknowledgment), and 409A are unsigned, with blank signature lines and, in some cases, blank dates. The status of each document (executed, draft, or superseded) is unknown. The STA's execution status is critical to STA-2."],
 action=["Obtain fully executed copies, or confirm in writing that a document is a draft, and identify the operative versions."]),

dict(id="DOC-4", title="Counsel roles and direct communications with Company counsel", sev="Medium", gate="No",
 sources="STA cover (prepared by Linford Hayes PLLC); STA §10.3 and ROFR §9.2 (Darnell & Whitaker copies); Verdana email (addressed to Catherine Brennan)",
 finding=[
 "Seller's counsel (Linford Hayes) prepared the STA. Company counsel (Darnell & Whitaker, Catherine Brennan) is copied on notices and received the Verdana waiver email directly. The file does not identify Verdana's counsel or confirm whom Darnell & Whitaker represents.",
 "Company counsel receiving buyer-side communications about a transaction that the Company must approve raises conflict and privilege questions, particularly if the Company's counsel also advises a director or stockholder on the transfer."],
 action=["Confirm in writing the engagement scope of each firm, whether any firm represents more than one party, and the need for conflict waivers. Route Company-side approvals through counsel acting for the Company only."]),

dict(id="DOC-5", title="Securities exemption basis is mis-stated and state securities compliance is not addressed", sev="Medium", gate="Yes",
 sources="STA recitals (§4(a)(2)), §§4.2, 4.3; Transfer Notice §6; Rule 144 references",
 finding=[
 "The STA recites that the transfer is exempt under Securities Act §4(a)(2) as \"a transaction by an issuer not involving any public offering.\" This is a secondary sale by a stockholder, not an issuer transaction. The Seller is an officer and director and is likely an affiliate of the Company. The relevant exemption, and the Seller's Rule 144 position, must be analyzed as a resale, for example under §4(a)(1), §4(a)(1½), or §4(a)(7) (resales to accredited investors, with information requirements for non-reporting issuers).",
 "The Buyer's accredited investor status is represented (§4.2) but not supported. Investment representations, legends, and state securities (blue sky) compliance in Texas and California have not been addressed."],
 action=["Obtain a securities memorandum identifying the applicable exemption, the information the Company must provide under the chosen exemption, the required legends, and any state notice filings. Correct STA recitals and §3.1 accordingly."]),

dict(id="DOC-6", title="Tax and regulatory checkpoints: 83(b) timing, HSR, and withholding", sev="Low", gate="No",
 sources="STA recitals and §§3.7, 7.4; cap table; HSR Act",
 finding=[
 "The Section 83(b) election was filed April 28, 2020, 27 days after the April 1, 2020 grant, within the 30-day limit. This point is satisfied, subject to confirmation of the filing receipt.",
 "The transaction value (about $2.66 million) is well below the HSR size-of-transaction threshold, which should be confirmed against the current threshold. The transaction does not appear to require an HSR filing.",
 "No withholding applies on a domestic private sale, subject to confirmation of the parties' tax status (Forms W-9). Tax advice for the Seller should come from the Seller's own advisers, as STA §§3.7 and 7.4 contemplate."],
 action=["Obtain the 83(b) filing receipt and the Forms W-9. Confirm HSR status at signing."]),

]

MINOR = [
 ("Notice address", "Company CEO email: jfong@ (ROFR §9.2) vs julia.fong@ (STA §10.3)", "STA-11"),
 ("Addressee of Transfer Notice", "\"Secretary\" (Transfer Notice) vs Attention: CEO (ROFR §9.2)", "ROFR-3"),
 ("Section references", "Transfer Notice §5 cites §2.2 for Company ROFR (is §2.1), §§2.3 and 3 for Investors (are §§2.2 and 3); Verdana email cites §3.2 (is §2.2)", "ROFR-3, ROFR-5"),
 ("Parties described", "Verdana email: \"the Company, the Founders, and the Investors\" (ROFR parties are Key Holders)", "ROFR-5"),
 ("Email date", "Verdana email header Jan. 10, 2025 03:47 UTC (= Jan. 9 Pacific); STA recital dates it Jan. 10", "ROFR-5"),
 ("Recipient of Verdana email", "STA §3.5 says \"to the Seller\"; email is addressed to Catherine Brennan", "ROFR-5"),
 ("Aggregate price", "$2,656,250 (Notice, waiver, email, cap table) vs $2,653,125 (STA)", "STA-1"),
 ("Vesting date", "Oct. 1, 2024 (STA) vs Apr. 1, 2024 (cap table)", "STA-13"),
 ("409A firm name", "Winterhaven Colton & Associates (header) vs Bracewell Colton & Associates (signature block)", "CAP-2"),
 ("Business description", "Industrial SaaS (409A) vs EV charging (STA)", "DOC-1"),
 ("Special meeting threshold", "Charter 25% vs Bylaws 10%", "GOV-6"),
 ("Option counts", "Grants 2,025,000 (rows) vs 1,800,000 (summary); pool available 475,000 vs 700,000", "CAP-1"),
 ("Option vesting totals", "Vested: 1,028,542 (rows) / 978,542 (total) / 1,200,000 (summary)", "CAP-1"),
 ("Options granted as of 409A date", "409A: 1,800,000 as of June 15, 2024; grant detail: 550,000 granted after that date", "CAP-3"),
 ("Qualified IPO", "Two definitions with different per-share minimums; ROFR refers to one without specifying", "GOV-8"),
 ("Fong share count", "ROFR Exh. A says \"as reflected on the Company's stock ledger\" (no number); cap table shows 1,850,000", "DOC-2"),
 ("Bylaws certification", "Secretary's name and signature blank", "GOV-7"),
 ("Lock-up source", "STA §3.6 and Transfer Notice refer to a \"lock-up agreement\"; the lock-up is in ROFR §6 (IRA standoff unverified)", "ROFR-9"),
 ("Seller email domain", "STA §10.3 uses a Company domain address for the Seller", "STA-11"),
]

CONSISTENT = [
 ("Incorporation date", "March 14, 2019 in Charter, Bylaws, STA recital, 409A, and cap table"),
 ("Authorized shares", "25,000,000 Common / 10,000,000 Preferred (Charter §4.1; 409A §3; cap table) - the 35,000,000 total is consistent"),
 ("Preferred series and prices", "Series A: 3,200,000 at $1.50 ($4.8M); Series B: 3,200,000 at $3.75 ($12.0M) - consistent across Charter, 409A, and cap table; arithmetic verified"),
 ("Hale holdings and Transfer Shares", "1,850,000 Common held; 425,000 to be transferred (ROFR Exh. A, Transfer Notice, STA, cap table)"),
 ("Closing date", "January 24, 2025 in Transfer Notice, Company waiver, Verdana email, and STA"),
 ("Board size and composition", "Five directors in Charter §5.1-5.2 and Bylaws §3.2; named directors consistent"),
 ("Auditor", "Thornfield Accounting Group LLP in Bylaws §9.1, 409A §§1 and 6, and cap table"),
 ("Principal office", "2200 Castlegate Blvd., Suite 400, Austin, TX in Bylaws, ROFR, STA, Transfer Notice, 409A"),
 ("Lock-up dates", "August 22, 2022 to August 22, 2024 (ROFR §6.1; Transfer Notice §6; STA §3.6)"),
 ("409A conclusion", "$4.82 in 409A and cap table; $6.43 × 0.75 = $4.8225 (arithmetic verified)"),
 ("Pro forma percentages", "5.18%; 9.76%; 24.83%; 21.20% - arithmetic verified"),
 ("83(b) timing", "Grant April 1, 2020; filed April 28, 2020 (within 30 days)"),
 ("Investor identity", "Verdana (Series B) and Ridgeline (Series A) in ROFR Exh. B, cap table, and 409A"),
]

TIMELINE = [
 ("Mar. 14, 2019", "Company incorporated in Delaware", "Charter; Bylaws; STA; 409A; cap table"),
 ("Apr. 1, 2020", "Restricted Stock Purchase Agreement; Hale's 1,850,000 shares granted", "STA recitals; cap table"),
 ("Apr. 28, 2020", "Section 83(b) election filed", "STA §3.7; cap table"),
 ("Jan. 10, 2021", "Series A closing (Ridgeline); 409A dated same day used for $1.50 options", "Charter; ROFR recitals; 409A; cap table"),
 ("Aug. 22, 2022", "Series B closing (Verdana); A&R Charter; A&R Bylaws; ROFR Agreement; 24-month lock-up begins", "Charter; Bylaws; ROFR Agreement"),
 ("June 15, 2024", "409A valuation date; FMV $4.82 per share", "409A; cap table"),
 ("Aug. 22, 2024", "ROFR lock-up expires", "ROFR §6.1"),
 ("Oct. 1, 2024", "Cap table as-of date", "Cap table"),
 ("Dec. 1, 2024", "STA dated \"as of\" (but see STA-2)", "STA"),
 ("Dec. 20, 2024", "Transfer Notice delivered (receipt date unknown)", "Transfer Notice"),
 ("Dec. 25, 2024", "Latest date for receipt to satisfy the 30-day rule for a Jan. 24 closing", "ROFR §2.1(a) (computed)"),
 ("Jan. 4, 2025 (Sat.)", "Company Notice Period ends (15 days after Dec. 20 receipt); deemed declination", "ROFR §2.1(b) (computed)"),
 ("Jan. 6, 2025", "Company waiver letter (unsigned in file)", "Company waiver"),
 ("Jan. 7, 2025", "Latest date for Company to forward notice to Investors (two business days after Jan. 4)", "ROFR §2.1(b) (computed)"),
 ("Jan. 9-10, 2025", "Verdana email waiver (Jan. 9 Pacific; Jan. 10 UTC)", "Verdana email"),
 ("Jan. 17, 2025 (Fri.)", "Board meeting referenced in STA §7.1 and Verdana email", "STA; Verdana email"),
 ("Jan. 20, 2025", "MLK Day (bank holiday; excluded from business days)", "Calendar"),
 ("Jan. 21-22, 2025", "Investor Notice Period ends (15 days after forwarding on Jan. 6-7)", "ROFR §2.2(a) (computed)"),
 ("Jan. 24, 2025 (Fri.)", "Scheduled closing", "STA §6.1; Transfer Notice §4"),
 ("Jan. 28-29, 2025", "Over-allotment period ends (five business days after Investor period)", "ROFR §2.2(b) (computed)"),
 ("Feb. 28, 2025", "STA Outside Date", "STA §9.1(b)"),
 ("Apr. 28, 2025", "Latest closing if the exercise periods end Jan. 28 (90-day window)", "ROFR §2.3 (computed)"),
 ("June 15, 2025", "409A valuation expires (12 months)", "409A §2"),
]

REGISTER_ORDER = None  # built from ISSUES

FILES = [
 ("Certificate of Incorporation (A&R)", "Aug. 22, 2022; unsigned copy; no Delaware filing evidence"),
 ("Amended and Restated Bylaws", "Eff. Aug. 22, 2022; certification unsigned; Secretary unnamed"),
 ("Right of First Refusal and Co-Sale Agreement", "Aug. 22, 2022; signature blocks blank; Exhibits A and B"),
 ("Stock Transfer Agreement (Hale to Verdana)", "\"As of\" Dec. 1, 2024; unsigned; Exhibits A (stock power) and B (wire) incomplete"),
 ("Transfer Notice (Hale)", "Dec. 20, 2024; unsigned; receipt date not stated"),
 ("Company ROFR waiver (Fong)", "Jan. 6, 2025; unsigned"),
 ("Verdana ROFR waiver (email)", "Jan. 10, 2025 (UTC); Priya Chandrasekaran to Catherine Brennan"),
 ("Cap table summary (Excel)", "As of Oct. 1, 2024; four tabs (Header, Summary, Option Grants, Pro Forma)"),
 ("409A valuation executive summary", "Valuation date June 15, 2024; conclusion $4.82; signature blank"),
]

MISSING = [
 "Investors' Rights Agreement (referenced in ROFR §9.4, Charter §9.3, STA §1, and 409A §5(c))",
 "Voting Agreement (Charter §9.3(iii))",
 "Series A and Series B Stock Purchase Agreements (ROFR recitals)",
 "Restricted Stock Purchase Agreement dated April 1, 2020, and the Section 83(b) election",
 "2021 Equity Incentive Plan, board and stockholder approvals, and option agreements",
 "Board minutes and consents: Charter and Bylaws adoption, waiver, and any January 2025 action",
 "Stockholder written consent approving the A&R Charter, with DGCL §228(e) notice",
 "Certified Charter, good standing, and incumbency (CEO and Secretary)",
 "Full 409A report and valuer engagement letter; prior 409A reports (Jan. 2021, Dec. 2021, Aug. 2022, June 2023, Oct. 2023)",
 "Transfer Notice delivery record and receipt date; any Company forwarding notice to Investors",
 "Correspondence with Ridgeline Ventures about the transfer",
 "Notice and agenda for the January 17, 2025 Board meeting",
 "Certificate(s) for the 425,000 shares (or confirmation of book-entry) and legend history",
 "Seller marital status and any spousal consent",
 "Verdana limited partnership agreement, GP authority, and accredited investor support",
 "Buyer's counsel identity and engagement",
 "Fully executed copies of all documents (see DOC-3)",
]

ACTIONS = [
 ("1", "Stop the January 24 closing. Written notice from Buyer and Seller to move the closing and extend the Outside Date.", "Seller counsel; Buyer counsel", "Immediately"),
 ("2", "Correct the STA: price to $2,656,250; date and recital history; remove future-dated recitals; correct §3.1, §3.3, §3.5 representations; add disclosure schedule; add confidentiality carve-out.", "Seller counsel", "Before re-serving notice"),
 ("3", "Establish the execution history of the STA and the Dec. 1 date (STA-2, ROFR-2).", "Seller counsel; Buyer counsel", "Immediately"),
 ("4", "Serve an amended and restated Transfer Notice that complies with ROFR §2.1(a)(i)-(vii), attaches the final STA, and is addressed to the CEO by a tracked method. Record receipt date.", "Seller (through counsel)", "Upon corrected STA"),
 ("5", "Deliver the notice to Ridgeline and obtain its written waiver of Secondary ROFR, over-allotment, and co-sale (or §4(c) approval), with a confirmed receipt date.", "Company counsel; Ridgeline", "Upon notice"),
 ("6", "Obtain a formal waiver letter from Verdana (signed by the general partner) covering the corrected terms, co-sale, over-allotment, and pre-notice STA.", "Buyer counsel", "Upon notice"),
 ("7", "Company Board: disclosure of interests; recusal of Hale and Chandrasekaran; properly noticed meeting; resolution approving the transfer (Charter §9.1; Bylaws §7.2); Affiliate Transaction approval (Charter §4.5(e)); ratification of Jan. 6 waiver.", "Company counsel; Company Secretary", "Jan. 17 meeting or later"),
 ("8", "Obtain Preferred majority consent (more than 3,200,000 shares; recommended Ridgeline and Verdana) under Bylaws §7.3.", "Company counsel; Ridgeline; Verdana", "Before closing"),
 ("9", "Reconcile cap table and option ledger; certified ledger as of Dec. 20, 2024 and as of closing (CAP-1, CAP-4).", "Company finance; Company counsel", "Before Board action"),
 ("10", "Updated 409A or bring-down reflecting the secondary price; freeze option grants at $4.82 meanwhile (CAP-2, CAP-3).", "Company; valuation firm", "Before any grant"),
 ("11", "Resolve business description conflict and valuer identity (DOC-1, CAP-2).", "Company; valuation firm", "Before Board action"),
 ("12", "Confirm marital status; obtain spousal consent if applicable (STA-6).", "Seller counsel", "Before closing"),
 ("13", "Securities memorandum on exemption, Rule 144 and affiliate position, state filings, and legends (DOC-5).", "Securities counsel", "Before closing"),
 ("14", "Obtain and review IRA, Voting Agreement, SPAs, RSPA, 83(b) receipt, and plan documents (DOC-2, ROFR-9).", "Company counsel", "Before representations are finalized"),
 ("15", "Add closing conditions and deliverables (STA-4, STA-5); add special indemnities (STA-10); align governing law and forum (STA-9).", "Buyer and Seller counsel", "Before re-execution"),
 ("16", "Wire verification and notice address confirmations (STA-11, STA-12).", "Both counsel", "Before closing"),
 ("17", "Confirm the engagement scope of each law firm and any need for conflict waivers (DOC-4).", "Each firm", "Immediately"),
 ("18", "Extend the Outside Date to allow for the amended notice period (see Section 8).", "Both parties", "With item 1"),
]

ASSUMPTIONS = [
 "The Transfer Notice was received by the Company on December 20, 2024. If receipt was later, each ROFR date in this memorandum moves by the same number of days.",
 "Business days exclude weekends and U.S. federal bank holidays (including January 20, 2025, MLK Day).",
 "Calculations use the cap table as of October 1, 2024 and assume no change in share counts between that date and closing.",
 "Option vesting was recalculated on a four-year monthly schedule with a one-year cliff from the vesting commencement date shown in the cap table, as of October 1, 2024.",
 "Documents not in the file (listed in Section 2) were assumed not to contain provisions that would change the conclusions in this memorandum. Where a conclusion depends on one of those documents, the memorandum says so.",
 "No Delaware, Texas, or California public record search was performed. No independent verification of corporate status, filings, or the Seller's title was performed.",
 "The memorandum does not give tax advice. Securities and tax points are flagged for specialist confirmation.",
 "DGCL §144 was amended in 2025, and the current safe-harbor text should be confirmed before it is relied on.",
]
