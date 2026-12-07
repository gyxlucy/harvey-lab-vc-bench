# Sell-Side Issues Memorandum — Ridgeline/Vertex Merger

**Deliverable:** `issue-memorandum.docx`

## What I did

I reviewed the Blackthorn Keating draft Agreement and Plan of Merger against all four supporting deal documents (LOI, cap table, UCSD license summary, Pacific Horizon loan summary) and the partner's instructions, then prepared a comprehensive sell-side issues memorandum addressed to Catherine Huang.

## Structure

The memo is organized by topic area per the partner's instructions — consideration/adjustments, indemnification, covenants, conditions to closing, termination/remedies, reps and warranties, and miscellaneous — with each issue stating what the draft says, why it is a problem (including cross-document inconsistencies), and a specific recommended revision. Every issue is prioritized into three tiers (Critical / Significant / Minor), and a consolidated 34-issue table appears at the end.

## Key findings

**Tier 1 — Critical (must resolve pre-signing):**
1. **Net Debt defect** — the draft's $8.2M figure is irreconcilable with the actual $15.4M Pacific Horizon principal (~$15.63M payoff); no funds-flow mechanism to retire the debt, which triggers an automatic, uncurable change-of-control event of default and a foreclosure risk over the entire IP portfolio.
2. **Per-share math error** — the draft states "~$6.5320" but its own formula yields $6.1835; the error propagates through the option spread and preferred waterfall.
3. **Contradictory preferred conversion analysis** — the draft concludes all series convert, but its own Series C analysis shows the 2x cap ($9.00) exceeds the conversion value.
4. **Escrow 10% / 18 months** — the outer bound of both LOI ranges simultaneously.
5. **Expense fund underfunded** at $500K.
6. **No funds-flow statement.**
7. **Unvested options cancelled for $0** — directly contradicts LOI §6 and destroys ~$6.84M of value held by the 12 retention-agreement key employees.
8. **UCSD consent** — obligation sits solely on Ridgeline with no Vertex cooperation, giving Vertex a free walk-away right.
9. **Reverse termination fee** at 2.5% is below market and its triggers are too narrow.
10. **Specific performance** is one-sided (Parent only).
11. **MAE definition** omits biotech/clinical-stage carve-outs.
12. **Interim covenants** ($250K/$750K capex cap) are incompatible with the $1.8M/month Phase 2b clinical burn.

**Tier 2 — Significant:** true deductible vs. LOI tipping basket, narrow Fraud definition, escrow-sole-source tension, survival periods, no Parent indemnity, Independent Accountant fee allocation, matching period, HSR remedy allocation, consent-cost allocation, retention agreements, D&O tail (3 vs. 6 years), closing conditions, Outside Date extension gap, reverse-fee inversion, cap-table conformance, IP disclosure.

**Tier 3 — Minor:** undefined "willful and intentional breach," date discrepancies (loan date, UCSD license date), amendment authority, third-party beneficiaries, governing law, LOI termination.

## Validation

The .docx was generated via Pandoc and passed the docx skill's `validate.py` (ECMA-376 schema, ZIP integrity, content-type and relationship consistency). The consolidated issues table rendered correctly (35 rows × 5 columns).
