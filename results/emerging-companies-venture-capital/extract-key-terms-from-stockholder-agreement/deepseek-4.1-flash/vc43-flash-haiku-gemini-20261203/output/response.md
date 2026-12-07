# Term Sheet Summary — Arcturus Therapeutics Series C

## Deliverable
- `term-sheet-summary.docx` — a 15-section memorandum summarizing all material terms of the Stockholder Agreement and cross-checking them against the Term Sheet, Cap Table, Side Letter, and Closing Email.

## What the document contains
1. **Purpose and scope** — identifies the four source documents and the omnibus nature of the SHA.
2. **Transaction overview** — issuer, security, price, shares, proceeds, valuations, placement agent (all reconcile).
3. **Capitalization** — post-closing share counts and OIP, reconciled to the Cap Table.
4. **Governance** — board composition, removal/vacancies, meetings/quorum/committees, observer rights.
5. **Protective provisions** — general preferred and Series C specific, plus duration.
6. **Transfer restrictions** — ROFR, co-sale, founder lock-up, permitted transfers, market standoff.
7. **Drag-along** — triggering approval, Series C consent exemption, conditions.
8. **Registration rights** — demand, piggyback, S-3, expenses, lock-up, termination.
9. **Preemptive rights / ROFO** — eligibility, notice, over-allotment, exclusions.
10. **Information rights** — deliverables and deadlines.
11. **Voting agreement** — covenant, irrevocable proxy, termination.
12. **Brightfield Side Letter** — enhanced rights and their interaction with the SHA.
13. **Deviation Register** — 18-row consolidated table of every material deviation.
14. **Open issues and recommendations** — eight flagged items.
15. **Key dates and thresholds.**

## Key deviations and issues identified
- **Board size:** Term Sheet = 5 members; SHA = 7 members (adds a CEO Director seat and a second Independent Director). The Closing Email compounds the confusion by describing the Term Sheet as a 6-member board.
- **Series C consent threshold:** Term Sheet = 50%; SHA = 60%. Because Brightfield holds 60.71% of the Series C class, the 60% threshold gives it a unilateral blocking right that Aldersgate + Helios (39.29%) cannot overcome.
- **Drag-along Series C exemption:** SHA § 5.1(b)–(c) adds a 3.0x carve-out that exempts qualifying deals from the Series C consent requirement — not present in the Term Sheet.
- **Budget deviation test:** Term Sheet used a 10%-line-item / 5%-aggregate test; SHA uses a single 110%-of-total-expenditures test (narrower).
- **Preemptive notice period:** 15 days (Term Sheet) vs. 20 days (SHA).
- **Registrable Securities:** SHA adds Founder shares (Term Sheet limited to Preferred-conversion shares).
- **Side Letter overrides:** monthly financials/narrative, committee observer, personal amendment-consent right, and an MFN clause — none in the SHA or Term Sheet. The amendment-consent right survives termination and outlasts the SHA's own protective provisions.
- **Cross-reference errors:** the Side Letter and Closing Email cite SHA sections that do not exist (e.g., "Sections 5.2–5.5", "Section 7.1", "Section 11.5", "Section 11.8", "Section 3.1(e)", "Section 4.7", "Section 5.3"). A correction table is included.
- **Dual board seats:** Dr. Ramanathan holds both a Common Director seat and the CEO Director seat; the SHA does not address whether she keeps the Common seat if she ceases to be CEO.
- **Indemnification count mismatch:** the Closing Email says seven agreements but lists six names.
- **MFN representation:** Side Letter § 5.4 reps that no undisclosed side letters exist — flagged for confirmation.

## Verification
- All share counts, prices, and valuations were independently recomputed and reconcile across the SHA, Term Sheet, and Cap Table.
- The document was validated with the docx skill's `validate.py` (ECMA-376 schema, ZIP integrity, content-type and relationship checks) — result: **valid**.
