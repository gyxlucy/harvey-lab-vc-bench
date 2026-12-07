# Merger Agreement — Draft Summary

**Deliverable:** `merger-agreement.docx` — a full draft Agreement and Plan of Merger for the acquisition of Veridia Labs, Inc. by Crestline Health Technologies, Inc. (reverse triangular merger, $310M enterprise value), prepared from the six source documents.

## What was drafted

A complete, execution-ready-form merger agreement with 12 articles, exhibits/schedules list, signature blocks, and **49 bracketed drafting notes** flagging gaps and inconsistencies, plus a consolidated **Schedule of Open Items** (two tables: 10 critical inconsistencies and 22 open negotiation items).

Key substantive provisions incorporated from the source documents:

- **Waterfall (§3.3)** implementing the Series B 1x non-participating liquidation preference ($80,388,750) off the top, with the remaining $229,611,250 allocated pro rata — per the DD Report (Obs. 4) and the investor consent chain.
- **Convertible note conversion (§3.6)** including accrued interest, per Bridge Note Agreement §3.2(b).
- **Section 280G stockholder vote (§7.7)** with disclosure, cutback fallback, and no-gross-up.
- **Open-source (AGPL-3.0) representations (§4.1(i))** and **special indemnities (§8.7)** for the LibSegNet and MedCore matters.
- **VA contract consent (§7.5)**, **landlord consent (§7.6)**, **VeriPath AI 510(k) covenants (§7.11)**, **earnout operational covenants/dispute resolution/acceleration (§§5.3–5.5)**, **D&O tail (§7.10)**, and **escrow-agent conflict disclosure (§8.6)**.

## Key gaps and inconsistencies flagged

1. **Fully diluted share count** — Term Sheet says 48,500,000; Cap Table/DD Report reconcile to 48,470,000 or 49,340,000; neither matches.
2. **Convertible note accrued interest** — Term Sheet shows 640,000 shares (principal only); Bridge Note Agreement requires accrued interest to convert (~44,800 more shares).
3. **Option acceleration** — Term Sheet says all 1,860,000 unvested options single-trigger; DD Report says only founders' 630,000 are single-trigger (rest double-trigger); Cap Table contradicts the DD Report.
4. **Founder option holdings** — DD Report (1,200,000 / 900,000 at $1.50) vs. Cap Table (550,000 / 480,000 at $0.50–$4.25).
5. **Company auditor** — Pinnacle Accounting Group (Term Sheet/DD Report/Bridge Note) vs. Calverley & Whitcroft / Dunlevy Tax (Cap Table).
6. **Certifying officer** — Jonathan Hartley, CFO (Cap Table) vs. Nathan Cho, acting CFO (DD Report).
7. **Authorized capital stock** — three mutually inconsistent figures across the DD Report, Cap Table, and Bridge Note Agreement.
8. **Warrant credit facility** — $25M (Warrant recitals) vs. $5M commitment / $2.1M outstanding (DD Report); and credit agreement date March 1, 2023 vs. September 1, 2022.
9. **Escrow composition, 60/40-within-tranche, and Series B holdback** — unresolved investor positions.
10. **Written-consent timing / no-shop** — structural decision outstanding.

## Validation

`validate.py` reports the .docx as valid (ZIP integrity, XML well-formedness, ECMA-376 schema, content-type and relationship consistency).
