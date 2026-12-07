# Deliverables

Two Word documents were produced in the output directory:

1. **`amended-restated-certificate-of-incorporation.docx`** — the Amended and Restated Certificate of Incorporation of Meridian Robotics, Inc., drafted to implement the Series A terms as resolved across the source documents.
2. **`drafting-memorandum.docx`** — the accompanying drafting memorandum flagging conflicts and open issues.

## Approach

I read all four source documents (Term Sheet, Board Minutes, Cap Table, and the negotiation email chain) and built a conflict register. Where documents conflicted, I treated the **executed Term Sheet as controlling** over the Minutes and Cap Table, using the emails as evidence of negotiating intent.

## Key conflicts resolved in the Charter

| Issue | Conflict | Resolution |
|---|---|---|
| Liquidation preference | Term Sheet: 1x **non-participating**; Minutes: 1x **participating** capped at 3x | Non-participating (Term Sheet controls; emails confirm) |
| Redemption | Minutes: optional redemption at 5 yrs; Term Sheet: none | **No redemption** (withdrawn by investor Jan 14) |
| Option pool | Term Sheet: 2,000,000; Minutes: 1,500,000 | 2,000,000 (not a charter matter; flagged for Plan/SPA) |
| Registered agent | 1301 Market St vs. 1209 Orange St | 1301 Market Street |
| Protective provisions | Term Sheet precise; Minutes broader | Term Sheet version |

## Open issues flagged (not resolvable from the record)

- **Auto-conversion threshold** — Term Sheet says both "$12.00" and "3x" ($10.80); counsel's question was never answered. Charter uses $12.00, flagged.
- **Westbridge $250k carve-out** — requested by the CEO, never confirmed by the investor. Charter follows the Term Sheet (no carve-out), flagged.
- **Option-pool carve-out vs. price arithmetic** — Term Sheet says the pool is carved from pre-money, but prices the round on 10,000,000 shares ($3.60). A true carve-out would yield $3.00 / 4,000,000 shares. Flagged as material.
- Plus: information-rights cadence, S-3 contradiction, demand-right concentration, anti-dilution carve-out cap, unfilled board seats, and the pending Aldersgate "side letter."

## Structural note

The transaction is a statutory conversion (8 *Del. C.* §§ 265–266), which technically calls for a **Certificate of Incorporation**, not an "Amended and Restated" one. I titled the document as requested to conform to the source documents and flagged the point in the memorandum.

Both files were validated with the docx skill's `validate.py` (schema-valid, ZIP integrity, content-type and relationship consistency).
