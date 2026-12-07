# Series C Term Extraction Report — Cobalt Biosciences, Inc.

## Deliverable
- **`term-extraction-report.docx`** — 29-page detailed term extraction report (validated against ECMA-376 WordprocessingML).

## Source documents reviewed
- Investors' Rights Agreement dated August 15, 2022 (the "IRA")
- Side Letter Agreement dated August 15, 2022 (Company / Hawksmere Ventures Kestridge Ventures, L.P.)
- Capitalization table (`cobalt-cap-table.xlsx`)
- Investor-counsel correspondence dated October 22, 2024 (Aldersgate Legal Group LLP re: ROFR overallotment timing)
- Pineridge Ventures diligence request dated November 4, 2024

## Report structure
The report tracks the eleven categories requested by Pineridge, plus a cap-table cross-reference, a correspondence analysis, recommendations, and a document index:

1. Executive Summary (key findings + Series C implications matrix)
2. Registration Rights (demand, piggyback, S-3, lock-up, termination, transfer)
3. Information Rights (reporting cadence, inspection, Major Investor identification)
4. Protective Provisions (general 60% preferred + Series B-specific vetoes)
5. Right of First Refusal / Pro Rata Rights (mechanics, overallotment, excluded issuances)
6. Co-Sale / Tag-Along Rights
7. Board Composition and Observer Rights
8. Anti-Dilution Provisions (series-by-series)
9. Drag-Along Rights
10. Amendment and Termination Provisions
11. Restrictive Covenants
12. Side Letters and Ancillary Agreements
13. Capitalization Table Cross-Reference and Discrepancy Analysis
14. Analysis of Investor-Counsel Correspondence
15. Recommended Actions and Further Inquiries
16. Document Index
17. Qualifications and Limitations

## Key issues flagged (48 flag boxes total)
- **MFN overhang (critical):** Side Letter §2 expressly captures the Series C round; any more-favorable Series C term auto-flows to Hawksmere.
- **Cap-table / Schedule A mismatch (critical):** Hawksmere +200,000 and Thornfield +71,428 shares over-allocated; angels −271,428 under-allocated; variances net to zero.
- **Series Seed full-ratchet anti-dilution:** aggressive, non-market; severe founder dilution in a down round.
- **ROFR overallotment timing dispute:** investor counsel's informal reading conflicts with the plain text of IRA §4.2(b).
- **Undisclosed ancillary agreements:** IRA recitals reference "ancillary agreements" (plural); only one produced.
- **Entity-name inconsistencies:** "Hawksmere Ventures Kestridge Ventures, L.P." vs. "Sequoia Ridge Ventures, L.P."
- Plus flags on board-seat amendment mechanics, drag-along condition failure risk, California non-compete enforceability, Qualified IPO thresholds, and the missing Certificate of Incorporation.

## Method
Built programmatically with `python-docx` for precise table control; validated with the docx skill's `validate.py` (exit 0). All 85 tables fit within the page width; the document converts cleanly to a 29-page PDF.
