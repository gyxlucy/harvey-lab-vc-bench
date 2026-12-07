from docxlib import *
from docxlib import _runs
from docx.enum.text import WD_BREAK

d = new_doc()
import os
OUT = os.environ["WORKSPACE_DIR"] + "/output"
os.makedirs(OUT, exist_ok=True)
header_footer(d,
  "DRAFT OF JULY 17, 2025 — PRIVILEGED & CONFIDENTIAL — NOT FOR EXECUTION OR DELIVERY UNTIL ANNEX A, PART 1 IS RESOLVED",
  "Meridian Bioworks, Inc. — Officer's Closing Certificate (SPA § 6.1(d))")

# Drafting note box
t = d.add_table(rows=1, cols=1); t.style = "Table Grid"
c = t.rows[0].cells[0]; shade(c, "F2F2F2"); fix_widths(t, [6.5])
p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(2)
_runs(p, "**Drafting note (delete before delivery):** This certificate is drafted to track SPA § 6.1(d), which requires the President to certify that the § 6.1(a) and § 6.1(b) conditions are satisfied. On the current record they are not satisfied as written. Annex A lists the known exceptions. Part 1 of Annex A contains blocking items that must be cured, not disclosed. Part 2 contains exceptions to be disclosed and covered by an express Investor waiver. The certifying officer should not sign until she has reviewed each Annex A item and has backup confirmation from the responsible person. See the Closing Issues Memorandum dated July 17, 2025.", size=8.5)
d.add_paragraph().paragraph_format.space_after = Pt(4)

para(d, "OFFICER'S CLOSING CERTIFICATE", bold=True, align="center", size=13, space_after=2)
para(d, "MERIDIAN BIOWORKS, INC.", bold=True, align="center", space_after=0)
para(d, "(a Delaware corporation)", align="center", space_after=8)
para(d, "Pursuant to Section 6.1(d) of the Series B Preferred Stock Purchase Agreement dated as of July 11, 2025", italic=True, align="center", space_after=2)
para(d, "Closing Date: July 18, 2025", align="center", space_after=12)

para(d, "The undersigned, Dr. Priya Nagarajan, hereby certifies that she is the duly appointed President and Chief Executive Officer of Meridian Bioworks, Inc., a Delaware corporation (the \"**Company**\"), and that she is authorized to deliver this certificate on behalf of the Company pursuant to Section 6.1(d) and Section 2.2(b)(iii) of the Series B Preferred Stock Purchase Agreement dated as of July 11, 2025, by and among the Company and the Investors named therein (the \"**Agreement**\"). Capitalized terms used but not defined in this certificate have the meanings given to them in the Agreement. The undersigned certifies, solely in her capacity as an officer of the Company, as follows:", align="justify")

para(d, "1.  **Representations and Warranties (Section 6.1(a)).**", keep=True)
para(d, "(a) The representations and warranties of the Company contained in Article 3 of the Agreement were true and correct in all respects as of the Signing Date, except as set forth in Part 2 of Annex A.", indent=0.4, align="justify")
para(d, "(b) The representations and warranties of the Company contained in Article 3 of the Agreement are true and correct in all respects as of the Closing Date as though made on and as of the Closing Date (except for representations and warranties that speak as of a specific date, which are true and correct in all respects as of such specific date), except (i) as set forth in Part 2 of Annex A, and (ii) for any failure of such representations and warranties to be true and correct that, individually or in the aggregate, would not reasonably be expected to have a Material Adverse Effect, disregarding all qualifications and exceptions contained therein relating to materiality or Material Adverse Effect for purposes of determining such accuracy, as contemplated by Section 6.1(a) of the Agreement.", indent=0.4, align="justify")

para(d, "2.  **Covenants (Section 6.1(b)).** The Company has performed and complied in all material respects with all covenants, agreements, and conditions contained in the Agreement that are required to be performed or complied with by the Company on or before the Closing Date, except as set forth in Part 3 of Annex A.", align="justify")

para(d, "3.  **Schedule Updates (Section 5.5).** [No Schedule Update Notice has been delivered under Section 5.5 of the Agreement as of the date of this certificate.] [If a Schedule Update Notice is delivered, identify it here and conform Annex A, Part 2.]", align="justify")

para(d, "4.  **Scope.** This certificate addresses only the conditions in Sections 6.1(a) and 6.1(b) of the Agreement. Nothing in this certificate is a certification as to the Compliance Certificate required by Section 6.1(g), the Restated Charter under Section 6.1(c), the Secretary's Certificate under Section 6.1(e), the legal opinion under Section 6.1(f), the management rights letters under Section 6.1(h), the Blue Sky matters under Section 6.1(i), the absence of a Material Adverse Effect since the Signing Date under Section 6.1(j), or the Transaction Documents under Section 6.1(k), each of which is addressed by a separate deliverable.", align="justify")

para(d, "5.  **Capacity.** This certificate is delivered by the undersigned solely in her capacity as an officer of the Company and not in any individual capacity, and the undersigned shall have no personal liability in respect hereof.", align="justify")

para(d, "IN WITNESS WHEREOF, the undersigned has executed this certificate as of July 18, 2025.", align="justify", space_after=14)

para(d, "MERIDIAN BIOWORKS, INC.", bold=True, space_after=18)
para(d, "By: _______________________________", space_after=2)
para(d, "Name: Dr. Priya Nagarajan", space_after=2)
para(d, "Title: President and Chief Executive Officer", space_after=2)
para(d, "[Signature not to be applied until Annex A, Part 1 is resolved and the Part 2 waiver is in hand.]", italic=True, size=9)

# ANNEX A
p = d.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
para(d, "ANNEX A", bold=True, align="center", space_after=0)
para(d, "EXCEPTIONS AND MATTERS REQUIRING ACTION", bold=True, align="center", space_after=2)
para(d, "Status as of July 17, 2025 — to be brought down to the Closing Date", italic=True, align="center", size=9.5, space_after=8)

d.add_heading("Part 1 — Blocking Items (INTERNAL — cure before Closing; delete this Part 1 before delivery)", level=2)
para(d, "Each item below must be cured by corrective filing, corrected document, or re-approval. None may be certified as an exception. Document references are to the file copies reviewed.", size=9.5, align="justify")
table(d, ["No.", "Matter", "Required resolution before Closing"], [
 ["B-1", "**Series B authorized shares are fewer than shares to be issued.** Restated Charter Art. IV § 4.1 authorizes 12,246,666 Series B shares. SPA Schedule A and Schedule 3.4 Part B issue 12,250,643. Even on the corrected allocation (see B-2), 12,248,581 shares are needed.", "Revise the Restated Charter to authorize at least the final Series B share count, and conform total Preferred (22,680,000 becomes at least 22,683,977 on current figures) and total authorized shares. Conform SPA Exhibit A, Schedule 3.4, and the cap table. Re-adopt by Board consent and stockholder consent (see B-4)."],
 ["B-2", "**Share allocations do not equal purchase price ÷ $3.878, rounded down.** Cascadia (7,350,696 vs. 7,349,149 computed) and Apex (2,063,434 vs. 2,062,919 computed) are overstated by 1,547 and 515 shares. Redpine (2,836,513) ties.", "Confirm the intended allocation with the Investors. Correct Schedule A, Schedule 3.4 Part B, the cap table, the stock ledger, and the investor share certificates. Dollar amounts ($28.5M / $11.0M / $8.0M) do not change."],
 ["B-3", "**Valuation recitals do not match the Series B price.** Board consent recites $185M pre-money and $232.5M post-money. At $3.878 per share, the pre-money fully diluted share count (21,213,334) implies about $82.3M pre-money. The cap table's $6.94 implied price does not match $3.878.", "Client to confirm the agreed price and valuation from term-sheet records. Correct the Board consent recital and the cap table. The Board must approve on accurate figures."],
 ["B-4", "**No stockholder approval of the Restated Charter is in the file.** Article THIRD of the draft recites approval by written consent under DGCL § 228, but no consent is in the file or on the closing checklist. An increase in authorized Common (40M to 60M) and Preferred may need separate class votes under DGCL § 242(b)(2) and the existing charter. The Board consent does not expressly declare the amendment advisable under § 242(b)(1). Any change under B-1 requires new approvals.", "Board consent re-adopting the corrected Restated Charter, with express § 242(b)(1) advisability and recommendation. Stockholder consent (common majority, preferred majority, and any required series or class votes). Prompt § 228(e) notice to non-consenting holders. Confirm the Series Seed and Series A protective provisions (existing charter not in file) permit the new pari passu series."],
 ["B-5", "**Restated Charter not yet filed and accepted** (SPA § 6.1(c); checklist item 1 'Pending — Final Draft Under Review').", "Expedited Delaware filing and acceptance before Closing. Order certified copy (SPA § 2.2(b)(ii)). Pre-clear the filing with the Secretary of State."],
 ["B-6", "**Signing-date exceptions require written Investor waiver.** The first limb of § 6.1(a) (signing-date accuracy, 'in all respects') is not MAE-qualified. Items in Part 2 are signing-date exceptions.", "Written waiver under SPA § 6.1 and § 8.7, signed by the Company and by Investors holding a majority of Series B purchased. CGV alone holds about 60%, but all three Investors should sign to avoid later dispute."],
], widths=[0.5, 2.9, 3.1])

d.add_heading("Part 2 — Exceptions to Sections 6.1(a) and 3 Representations (to be disclosed, subject to waiver under B-6)", level=2)
table(d, ["No.", "Agreement reference", "Exception", "Action / open point"], [
 ["2-1", "§ 3.4(a)", "States pre-closing authorized capital as 60,000,000 Common and 22,680,000 Preferred 'immediately prior to the Closing.' The Second A&R Charter in effect at signing authorizes 40,000,000 Common and 10,433,334 Preferred (Schedule 3.4 Part A).", "Correct the representation in the waiver letter. The 60M / 22.68M figures become accurate only upon filing of the Restated Charter."],
 ["2-2", "§ 3.4(a)(ii); Sch. 3.4 Part A § 3", "Schedule states Series Seed OIP $0.50 and Series A OIP $1.50. The Restated Charter (§ 4.3.1) and cap table state $2.00 and $3.00 (consistent with $6.2M / 3.1M and $22.0M / 7.33M).", "Correct the Schedule. Confirm that the existing charter, not the schedule, states the operative OIPs."],
 ["2-3", "§ 3.4(c); Sch. 3.4 Part A § 4", "Weighted-average exercise price stated as $0.82. The option detail (2,310,000 gross options) computes to approximately $0.75.", "Reconcile to the plan administrator's ledger before the Officer certifies. Correct the representation or the detail."],
 ["2-4", "§ 3.4(c)–(e)", "Karen Mitsuhara's termination (July 15, 2025) forfeited 31,875 unvested options. Options outstanding are now approximately 2,278,125 (not 2,310,000), and available for grant approximately 1,671,875 (not 1,640,000). Her 53,125 vested options remain outstanding subject to the Plan's post-termination exercise window.", "Confirm against the plan ledger. Disclose by Schedule Update Notice. Confirm the Plan's for-cause exercise window (the 90-day figure is an assumption)."],
 ["2-5", "§ 3.15(a); Sch. 3.18 ¶ 1", "Represents 68 employees (full- and part-time) as of July 11, 2025. The closing checklist (item 46) states headcount fell from 69 to 68 on July 15 due to Ms. Mitsuhara's termination, which would mean 69 at signing.", "Confirm July 11 headcount from payroll. Correct the representation if 69 is right. Schedule 3.18 also says no part-time employees; conform."],
 ["2-6", "§ 3.10; Sch. 3.10", "Potential wrongful-termination claim by Karen Mitsuhara (Director-level, terminated for cause on July 15). HR reports she retained counsel before departure. No written demand, charge, or suit as of July 17.", "Confirm whether any written or oral threat has been made. If threatened in writing, add to Schedule 3.10. Notify EPL/D&O carrier as a precaution. Check whether the claim could exceed the $100,000 threshold."],
 ["2-7", "§ 3.12(c); Sch. 3.12 Part B", "July 14, 2025 non-final Office Action rejecting all claims of U.S. App. No. 17/891,204 (Methods for Enhanced Terpene Biosynthesis) under 35 U.S.C. § 103.", "CTO to confirm whether the technology is critical to a current or near-term product. Disclose by Schedule Update Notice. Barnwell Pryor to confirm response strategy and deadline."],
 ["2-8", "§§ 3.8, 3.9, 3.21", "Q2 2025 revenue (quarter ended June 30, 2025) was $890,000, down $535,000 (37.5%) from Q1 2025 ($1,425,000). Sch. 3.9 states 'Disclosed items: None.'", "Confirm when Q2 results were first available to management and whether they were shared with any Investor before signing. Deliver written Q2 results to Investors. MAE analysis is in the memo. The Officer does not certify the MAE question here."],
 ["2-9", "§ 3.12(b); Sch. 3.12 Part D", "Schedule states the MERIDIAN BIOWORKS® Section 8 declaration 'has been timely made.' The registration dates to August 12, 2021, so the Section 8 filing window opens August 12, 2026. The SYNTHEZYME™ status ('Published for opposition') is stale.", "Correct the Schedule. Confirm the SYNTHEZYME™ status with trademark counsel."],
 ["2-10", "§ 3.12(a), (d); Sch. 3.10; Sch. 3.12 Part A", "Xenolix Corporation claim (April 22, 2025) concerns enzyme-stabilization technology. U.S. Patent No. 11,789,012 ('Enzyme Stabilization Methods for Industrial Applications', issued June 11, 2024) names Dr. Tomás Herrera as co-inventor. Dr. Herrera joined the Company in January 2024.", "Confirm no change in the Xenolix matter on the morning of Closing. Obtain inventorship and conception records for '012. Consider cross-referencing Sch. 3.10 in Sch. 3.12. Barnwell Pryor to confirm disclosure."],
 ["2-11", "§ 3.1; § 6.1(i); Sch. 3.1", "California certificate of good standing is dated July 10, 2025, outside the five-business-day window. Delaware (July 15) and Massachusetts (July 14) are within the window.", "Order California bring-down dated July 11 or later. Delaware and Massachusetts certificates must be refreshed if Closing moves past July 22."],
 ["2-12", "Schedules generally", "Disclosure Schedule numbering does not track the SPA: the Material Contracts list is labeled 3.14 (SPA § 3.13 refers to 3.13); no Schedule 3.14 (Related Party Transactions) is delivered; Employee and Insurance are labeled 3.18 and 3.19 (SPA §§ 3.15 and 3.17).", "Conform numbering. Confirm in writing that there are no related-party transactions under § 3.14. Deliver the corrected Schedules as a Schedule Update Notice."],
], widths=[0.45, 1.25, 2.6, 2.2], size=8)

d.add_heading("Part 3 — Covenant Matters (§ 6.1(b))", level=2)
table(d, ["No.", "Agreement reference", "Matter", "Status"], [
 ["3-1", "§ 5.1", "File Restated Charter on or before the Closing Date.", "Open — see B-1, B-4, B-5."],
 ["3-2", "§ 5.3", "Board composition effective at Closing (six directors, including the CGV designee).", "Open — CGV designee not yet named in writing (Board consent names Helen Zhao 'or such other person'). Indemnification agreement for CGV designee pending. Board size increase may need preferred consent under Restated Charter § 4.3.5(a)(vi)."],
 ["3-3", "§ 5.5", "Schedule Update Notice for post-signing events.", "Open — none delivered. Required before Closing for items in Part 2 that arose after signing (2-4, 2-6, 2-7, 2-8 as applicable)."],
 ["3-4", "§ 5.6 / § 6.1(h)", "Management rights letters for each venture capital operating company Investor.", "Open — drafts in progress (checklist items 14–16). Confirm VCOC status of each Investor."],
 ["3-5", "§ 5.7", "Conduct of business; no equity issuance, indebtedness over $250,000, affiliate transactions, or accounting changes after signing.", "Confirm none. Confirm no new option grants after July 11. Confirm Northfield collaboration status (expires July 31, 2025)."],
 ["3-6", "§ 5.2 / § 6.2(e)", "Blue Sky compliance.", "Open — checklist items 24–27 'In progress.' Confirm Rule 506 covered-securities position and state notice filings (CA, MA, WA)."],
], widths=[0.45, 1.2, 2.5, 2.35], size=8)

d.save(os.path.join(OUT, "officers-closing-certificate.docx"))
print("saved")
