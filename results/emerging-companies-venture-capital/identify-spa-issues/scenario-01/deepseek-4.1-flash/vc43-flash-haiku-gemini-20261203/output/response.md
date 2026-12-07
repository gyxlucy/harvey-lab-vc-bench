# Series B Issue Memo — Summary

**Deliverable:** `series-b-issue-memo.docx`

## What I did

I reviewed the five draft transaction documents circulated by Graystone Mitchell LLP (counsel to Lead Investor Pinnacle Growth Ventures Fund III, L.P.) on October 25, 2024 — the SPA, the Amended and Restated Certificate of Incorporation, the Investors' Rights Agreement, the preliminary Disclosure Schedule, and the capitalization table — against the executed October 10, 2024 term sheet, from the perspective of our client, **Helios Therapeutics, Inc. (the Company)**, and its founders.

## Key findings

The drafts depart from the term sheet in numerous material respects, nearly all adverse to the Company. I prioritized the issues into four tiers:

**Tier 1 — Critical economic (must fix):**
1. Liquidation preference raised from **1x to 1.5x** (~$13M extra senior claim)
2. Dividends changed from **non-cumulative to cumulative and compounding** (~$9.4M over 4 years)
3. Anti-dilution changed from **broad-based weighted average to full ratchet**
4. **Option-pool pricing error** — pool increase excluded from pre-money denominator; correct OIP is $3.00, not $3.27 (~$2.15M value transfer)
5. Pay-to-play: automatic, self-executing conversion to Common on any shortfall

**Tier 2 — Governance/control:** special IP veto held by each Series B Director individually; protective provisions tripled and debt threshold halved; drag-along at $39M that wipes out founders and Series A.

**Tier 3 — Founder personal exposure:** re-vesting of fully vested shares; change-of-control forfeiture of half the unvested shares; 36-month worldwide non-compete; 24-month post-termination invention assignment; **uncapped, joint-and-several founder indemnification** with six-year survival and a sandbagging clause.

**Tier 4 — Secondary:** expanded information rights, no permitted transfers, extended exclusivity, uncapped BioVector expenses, subjective closing conditions, Boston arbitration, overbroad reps, and cap-table inconsistencies.

## Method

- Read all source documents (term sheet, SPA, charter, IRRA, disclosure schedule, cap table, transmittal email).
- Verified the key math (pricing, preference, dividend, value-transfer figures) programmatically.
- Authored the memo in markdown and converted to .docx via the docx skill (Pandoc).
- Ran the skill's `validate.py` — **output is valid** (ECMA-376 schema, ZIP integrity, content types, relationships).

The memo also flags that the **Voting Agreement** and **Right of First Refusal and Co-Sale Agreement** were referenced but not provided, and requests them.
