# Deliverables — Nextera Biosciences Series A IP Work Product

Two documents were produced from the source materials in `documents/`:

## 1. `ip-assignment-agreement.docx` — Omnibus Intellectual Property Assignment and Confirmatory Agreement

A four-party omnibus assignment agreement (Company + Dr. Priya Narayanan, Marcus Yeh, Dr. Elena Voss, Rajiv Kapoor) designed to cure the chain-of-title defects identified in diligence. Key features:

- **Article 2** effects present, retroactive assignments of (a) Company IP, (b) **Pre-Incorporation IP** (the SynthOS prototype algorithms and Yeh's pre-engagement contributions), (c) VossFold, and (d) Kapoor's Work Product.
- **Section 2.2/2.3** expressly waives and withdraws the Schedule A listing of the pre-incorporation algorithms on Narayanan's CIIAA — the defect that left those algorithms unassigned.
- **Section 2.4** captures Yeh's weekend contributions made while still at Helix Dynamics.
- **Section 2.6** cures the defective "work made for hire" clause in the Kapoor contractor agreement with a present assignment.
- **Section 2.5** separates the MIT-licensed VossFold Baseline from the proprietary VossFold Improvements.
- **Exhibit A** supplies completed/corrected Prior Inventions schedules (including Yeh's blank one).
- **Exhibit B** discloses the Whitfield Institute, Helix Dynamics, MIT-license, and GPL v3 open-source exposures.

## 2. `ip-risk-memorandum.docx` — Partner-Facing Risk Memorandum

A privileged Ridgeline Law Group memorandum to Jonathan Hale (Cascade Ventures) assessing eight IP issues, with severity ratings, legal analysis, and closing recommendations:

| # | Issue | Severity |
|---|---|---|
| 1 | Non-provisional patent deadlines missed (Oct 18, 2024 / Jan 8, 2025) | **Critical** |
| 2 | GPL v3 libraries statically linked into core engine | **High** |
| 3 | Whitfield Institute ownership exposure | **High** |
| 4 | Helix Dynamics exposure over Yeh's contributions | **High** |
| 5 | Narayanan pre-incorporation IP unassigned | Moderate |
| 6 | Yeh Schedule A blank/unexecuted | Moderate |
| 7 | Kapoor work-for-hire clause defective | Moderate |
| 8 | VossFold MIT baseline vs. improvements | Low–Moderate |

The memo recommends not closing on current terms without specific IP reps, a special IP indemnity with a 10–15% holdback, a remediation plan, and a valuation adjustment — and flags that two of the Company's own Term Sheet representations are inaccurate on the Company's produced materials.

## Method

Both files were authored in markdown and rendered to `.docx` via the docx skill's Pandoc pipeline, then passed the skill's `validate.py` gate (ZIP integrity, XML well-formedness, content-type registration, relationship consistency).
