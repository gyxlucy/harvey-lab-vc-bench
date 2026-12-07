# Stock Option Grant Notice — Draft and Cover Memo

## Deliverables

- **`stock-option-grant-notice-draft.docx`** — a completed Stock Option Grant Notice for Dr. Priya Ramaswamy, built on the Company's standard form (the Grant Notice that is Exhibit A to the Stock Option Agreement), populated from the six source documents. Bracketed annotations flag every open item and unresolved discrepancy in place.
- **`cover-memo-grant-issues.docx`** — a privileged attorney work-product memo from Linden Park LLP to the CEO, with an executive summary of the four critical items, a 20-item issue log, and recommended next steps.

## Source documents reviewed

1. Executed Offer Letter (April 22, 2025)
2. Compensation Committee Written Consent (May 8, 2025)
3. 2023 Equity Incentive Plan
4. Standard form Stock Option Agreement
5. Pinnacle Valuation Group 409A valuation summary (February 28, 2025)
6. CEO email (May 12, 2025)

## Key drafting decisions

- **Share count:** used **375,000** (the number in the executed Offer Letter and the CEO email), not the 350,000 in the Written Consent — flagged as the top critical item.
- **Option type:** followed the Written Consent's ISO-to-max-extent / NSO-as-to-remainder designation rather than the Offer Letter's flat "incentive stock option" statement.
- **Post-termination exercise period:** specified **six (6) months** per the Offer Letter, as permitted by Plan §10.5, with a note on the ISO-disqualification consequence.
- **Exercise price:** $3.85 (the 409A FMV), with a flag on the possible Series B "material event."
- **Vesting:** 25% cliff on June 2, 2026; 36 monthly installments thereafter, with a note on the fractional-share issue.

## Critical discrepancies flagged

1. **Share count** — 375,000 (Offer Letter / CEO email) vs. 350,000 (Written Consent).
2. **Post-termination exercise period** — 6 months (Offer Letter) vs. 90 days (Plan §10.1 / Agreement §4(a)).
3. **ISO characterization** — Offer Letter overstates ISO eligibility; the $100,000 annual limit under §422(d) means most of the Option is an NSO.
4. **409A "material event"** — CEO email references a "post-Series B" roadmap, but the 409A valuation states no Series B had closed as of February 28, 2025.

## Other items captured

Date-of-grant tension (May 8 vs. June 2), company address (225 vs. 235 Binney Street), a bad Plan cross-reference in the Written Consent ("Section 2(l)" vs. §2.20), fractional monthly vesting, unspecified Change of Control acceleration and early exercise, a governing-law/venue conflict between the Plan and the Agreement, the unimplemented evergreen increase, share-pool sufficiency, Ten Percent Stockholder status, committee composition, a bylaws citation, an appraiser-name typo in the 409A report, and the Grant Notice form to use.

Both files were validated with the docx skill's `validate.py` (exit code 0).
