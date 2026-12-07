# Series B Board Consent — Deliverables

Two deliverables were produced in `output/`:

1. **`series-b-board-consent.docx`** — Written Consent of the Board of Directors of Meridian Bioworks, Inc. authorizing the Series B Preferred Stock financing, effective as of July 10, 2025.
2. **`drafting-cover-memo.docx`** — Privileged cover memo cataloguing cross-document discrepancies and drafting notes.

## Approach

- Read the GC instructions email, the executed Series B term sheet, the draft Second Amended and Restated Certificate of Incorporation, the cap table summary, and the Series A board consent.
- Drafted the consent in the **style and organization of the Series A consent** (same recital/resolution structure, "RESOLVED FURTHER" chain, counterpart and governing-law language, signature page), using the Series A consent as the Pandoc reference template so styling matches.
- Per the GC's instruction, where the term sheet and draft charter conflict, the **consent follows the term sheet**.
- Covered every action on the GC's list **plus** the additional term-sheet closing conditions (Management Rights Letter, D&O insurance increase, key person insurance, Secretary's/Compliance Certificates, transfer agent engagement).

## Key cross-document discrepancies flagged in the memo

Substantive (draft charter should be conformed to the term sheet before filing):

| # | Item | Term Sheet | Draft Charter |
|---|------|-----------|---------------|
| 3.1 | Series B dividend rate | 6% / $0.48 | 8% / $0.64 |
| 3.2 | Liquidation ranking | pari passu with Series A | Series B senior to Series A |
| 3.3 | Qualified IPO auto-conversion | $24.00 / $75M | $16.00 / $50M |
| 3.4 | Auto-conversion class vote | Series B alone | all Preferred together |
| 3.5 | Series B protective provisions | any shares outstanding; 10 matters | 1,250,000-share sunset; 3 matters |
| 3.6 | Deemed Liquidation electing class | Series B alone | all Preferred together |
| 3.7 | Independent director election | mutual acceptability | Common + Preferred single class |
| 3.8 | Option pool remaining | 450,000 | 800,000 (cap table; 350,000 tie-out error) |
| 3.9 | Fully diluted share count | 18,900,000 / 25,400,000 | 19,250,000 / 25,750,000 |
| 3.10 | Helix pro rata | $8M = "full pro rata" | implies ~$6.2M pro rata |
| 3.11 | Okonkwo title | Chief Scientific Officer | CTO (email/cap table/Series A consent) |
| 3.12 | Series A dividend rate | silent | 6% (needs confirmation) |
| 3.13 | Extra protective provisions | not present | subsidiary/equity acquisition; voluntary liquidation |
| 3.14 | Anti-dilution exclusions | includes sponsored research | omits it |

Also addressed: the **Helix / Diane Chowdhury related-party** consideration (DGCL §144 disclosure and recusal recommendation), and the term-sheet items not on the GC's email list.

Both files were validated with the docx skill's `validate.py` (ECMA-376 schema, ZIP integrity, content-type and relationship consistency) and pass.
