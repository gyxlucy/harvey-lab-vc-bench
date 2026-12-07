# Sections 6-9: Co-Sale, Board, Anti-Dilution, Drag-Along
from helpers import *
from docx.enum.text import WD_ALIGN_PARAGRAPH

def build(doc):
    # ============ 6. CO-SALE ============
    h1(doc, "6. Co-Sale / Tag-Along Rights (IRA Section 5)")
    para(doc, "The IRA grants Major Investors co-sale (tag-along) rights in connection with Transfers by Key Holders.")

    h2(doc, "6.1 Co-Sale Mechanics")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Trigger", "A Key Holder proposes to Transfer Common Stock (or convertible securities) to a third party (other than the Company) in a transaction or series of related transactions within any 12-month period involving more than 50,000 shares"],
            ["Transfer Notice", "Key Holder must give written notice to each Major Investor at least 20 business days before closing, specifying transferee identity, number/class of shares, price per share (or good-faith estimate of non-cash consideration), and other material terms"],
            ["Exercise period", "15 business days from receipt of the Transfer Notice"],
            ["Participation formula", "Shares the Major Investor may sell = (total shares proposed to be transferred) × (Major Investor's as-converted shares ÷ aggregate as-converted shares of all participating Major Investors and the transferring Key Holder)"],
            ["Reduction", "The Key Holder must reduce its sale to accommodate participating Major Investors"],
        ],
        widths=[1.7, 5.0], font=9.0)
    spacer(doc, 4)

    h2(doc, "6.2 Exempt Transfers (IRA §5.3)")
    make_table(doc,
        ["#", "Exempt Transfer"],
        [
            ["(a)", "Transfers for bona fide estate-planning purposes (revocable trust or vehicle for the sole benefit of the Key Holder or Immediate Family Members)"],
            ["(b)", "Transfers to an Affiliate of the Key Holder"],
            ["(c)", "Pledges or hypothecations to a lending institution in connection with bona fide indebtedness"],
        ],
        widths=[0.5, 6.2], font=9.0)
    para(doc, "In each case, the transferee must agree in writing to be bound by the IRA via a joinder agreement.", italic=True, size=9.5)
    spacer(doc, 4)

    h2(doc, "6.3 Prohibited Transfers; Remedy (IRA §5.4)")
    para(doc, "A Transfer in violation of Section 5 is void, and the Company may not register it. Each Major Investor that would have been entitled to participate may require the Key Holder to purchase the shares the Major Investor would have been entitled to sell, at the price per share paid by the transferee.")

    h2(doc, "6.4 Co-Sale Termination (IRA §5.5)")
    para(doc, "Co-sale rights terminate upon the earlier of (a) the closing of a Qualified IPO or (b) the consummation of a Deemed Liquidation Event.")

    h2(doc, "6.5 Series C Diligence Flags — Co-Sale")
    flagbox(doc, "Flag 6-A: Co-sale rights run only against Key Holders, not against Investors.",
        "The co-sale right is triggered only by Transfers by Key Holders (the founders). It does not apply to Transfers by Investors. Series C investors should note that they will not have tag-along protection against a sale by Hawksmere or other existing investors unless the Series C documents add it.")
    spacer(doc, 3)
    flagbox(doc, "Flag 6-B: The 50,000-share trigger and 20-business-day notice are standard.",
        "These terms are market-standard for a venture-stage IRA. No material negotiation friction is expected on the co-sale mechanics themselves.")
    spacer(doc, 8)

    # ============ 7. BOARD COMPOSITION ============
    h1(doc, "7. Board Composition and Observer Rights (IRA Section 6.3)")
    para(doc, "The IRA fixes the Board at five (5) members with class-based designation rights, and grants a board observer right to GreenSpark Seed Fund II, L.P.")

    h2(doc, "7.1 Board Designation Rights (IRA §6.3(a))")
    make_table(doc,
        ["Seat", "Designating Party", "Initial Designee"],
        [
            ["Series B Director (1)", "Holders of a majority of the Series B Preferred Stock", "David Chen-Watkins"],
            ["Series Seed Director (1)", "Holders of a majority of the Series Seed Preferred Stock", "James Okonkwo"],
            ["Common Directors (2)", "Holders of a majority of the Common Stock", "Dr. Annika Rao and Marcus Delgado"],
            ["Independent Director (1)", "Mutual consent of (A) a majority of the Preferred Stock (single class, as-converted) and (B) a majority of the Common Stock", "Not specified"],
        ],
        widths=[1.5, 3.4, 1.8], font=9.0)
    para(doc, "The Independent Director may not be an employee, officer, consultant, or Affiliate of the Company or of any Investor or Key Holder. Each Investor and Key Holder agrees to vote its shares to effectuate these provisions (IRA §6.3(c)).", size=9.5)
    spacer(doc, 4)

    h2(doc, "7.2 Board Observer Rights (IRA §6.3(b))")
    make_table(doc,
        ["Term", "Provision"],
        [
            ["Holder", "GreenSpark Seed Fund II, L.P."],
            ["Right", "One (1) non-voting observer to attend all Board and committee meetings"],
            ["Initial observer", "James Okonkwo"],
            ["Information", "Entitled to all notices and materials provided to directors, at the same time"],
            ["Exclusion", "Company may exclude the observer to preserve attorney-client privilege or address a conflict of interest"],
            ["Voting/quorum", "No voting rights; not counted for quorum"],
        ],
        widths=[1.7, 5.0], font=9.0)
    spacer(doc, 4)

    h2(doc, "7.3 Series C Diligence Flags — Board Composition")
    flagbox(doc, "Flag 7-A: A Series C board seat requires amendment of the IRA and the Certificate.",
        "The Board is fixed at five members (IRA §6.3(a)), and increasing the authorized size beyond five requires 60% Preferred Stock consent (IRA §6.1(j)). Adding a Series C director seat will require (i) an amendment to §6.3(a), (ii) an amendment to the Certificate's board-size provision, and (iii) the §6.1(j) consent. Series C investors should expect to negotiate a board seat and should confirm the consent mechanics.")
    spacer(doc, 3)
    flagbox(doc, "Flag 7-B: The observer stack is already crowded.",
        "GreenSpark holds a contractual observer right under IRA §6.3(b), and Hawksmere holds an additional observer right under Side Letter §1.1. Adding a Series C observer would create three observers. The Company may wish to consolidate or limit observer rights to manage information flow and privilege risk.")
    spacer(doc, 3)
    flagbox(doc, "Flag 7-C: The Independent Director seat appears unfilled.",
        "The IRA does not name the Independent Director. The Company should confirm whether the seat is currently filled and, if not, whether the vacancy affects the validity of Board actions. This is a governance clean-up item.")
    spacer(doc, 3)
    flagbox(doc, "Flag 7-D: The Series B Director is the lead investor's designee.",
        "David Chen-Watkins is both the Series B Director and the Managing Partner of Hawksmere. Combined with the Side Letter observer and special-committee rights, Hawksmere has substantial governance influence. Series C investors should assess whether this concentration is acceptable.")
    spacer(doc, 8)

    # ============ 8. ANTI-DILUTION ============
    h1(doc, "8. Anti-Dilution Provisions (IRA Section 6.6)")
    para(doc, "The IRA describes the anti-dilution protection applicable to each series of Preferred Stock, cross-referencing Article IV of the Certificate.")

    h2(doc, "8.1 Series-by-Series Anti-Dilution Summary")
    make_table(doc,
        ["Series", "Anti-Dilution Type", "IRA Reference", "Certificate Reference"],
        [
            ["Series B Preferred Stock", "Broad-Based Weighted Average", "IRA §6.6(a)", "Article IV, Section 4.4"],
            ["Series Seed Preferred Stock", "Full Ratchet", "IRA §6.6(b)", "Article IV, Section 4.5"],
        ],
        widths=[1.6, 2.0, 1.3, 1.8], font=9.0)
    spacer(doc, 4)

    h2(doc, "8.2 Mechanics")
    para(doc, "Series B (Broad-Based Weighted Average). If the Company issues Equity Securities (other than Excluded Issuances) below the Series B Original Issue Price ($7.00) or the then-effective conversion price, the Series B conversion price is adjusted using a broad-based weighted average formula that accounts for the issuance price and the number of shares outstanding before and after the dilutive issuance, on a fully diluted basis.", size=10)
    para(doc, "Series Seed (Full Ratchet). If the Company issues Equity Securities (other than Excluded Issuances) below the Series Seed Original Issue Price ($2.00) or the then-effective conversion price, the Series Seed conversion price is adjusted to equal the lower issuance price. The IRA expressly states that the full ratchet applies \"regardless of the number of additional shares issued\" and \"without regard to any weighted average calculation.\"", size=10)
    para(doc, "Excluded Issuances. Neither adjustment is triggered by Excluded Issuances (IRA §6.6(c), cross-referencing §1.9).", size=10)
    spacer(doc, 4)

    h2(doc, "8.3 Series C Diligence Flags — Anti-Dilution")
    flagbox(doc, "Flag 8-A: The Series Seed full ratchet is the most significant dilution risk in a down round.",
        "Full-ratchet anti-dilution is aggressive and increasingly non-market. If the Series C is priced below $2.00 per share (the Series Seed Original Issue Price), the Series Seed conversion price resets to the Series C price, regardless of the number of shares issued. This can cause severe dilution to the Common Stock (including the founders) and to the Series B. Series C investors should model the fully diluted impact and consider whether the full ratchet should be renegotiated as a condition to the round.")
    spacer(doc, 3)
    flagbox(doc, "Flag 8-B: The Series B broad-based weighted average is market-standard.",
        "Broad-based weighted average is the market-standard formulation for a priced preferred round. The Series B protection is not, by itself, a material friction point, though the Series C investors will want to confirm the formula in the Certificate (Article IV, Section 4.4), which was not provided for this review.")
    spacer(doc, 3)
    flagbox(doc, "Flag 8-C: The Certificate was not provided; anti-dilution mechanics cannot be fully verified.",
        "The IRA cross-references Article IV of the Certificate for the operative anti-dilution formulas. Pineridge's diligence request asked for the Certificate \"to the extent necessary to confirm anti-dilution mechanics and authorized share counts.\" The Certificate was not included in the materials provided. The Company should produce the Amended and Restated Certificate of Incorporation, including all amendments, so the formulas and authorized share counts can be verified.")
    spacer(doc, 3)
    flagbox(doc, "Flag 8-D: The Series C price relative to $7.00 and $2.00 must be modeled.",
        "At the proposed $180,000,000 pre-money valuation, the Series C price per share depends on the fully diluted share count. If the price falls below $7.00, the Series B anti-dilution adjustment and the §6.2(b) veto are triggered. If it falls below $2.00, the Series Seed full ratchet is triggered. The Company should prepare a dilution model before the Series C price is set.")
    spacer(doc, 8)

    # ============ 9. DRAG-ALONG ============
    h1(doc, "9. Drag-Along Rights (IRA Section 6.4)")
    para(doc, "The IRA grants drag-along rights requiring all parties to support a Deemed Liquidation Event approved by the specified approval group.")

    h2(doc, "9.1 Drag-Along Approval (IRA §6.4(a))")
    para(doc, "The \"Drag-Along Approval\" requires all three of the following:")
    bullet(doc, "the holders of a majority of the then-outstanding Common Stock;")
    bullet(doc, "the holders of at least 60% of the then-outstanding Preferred Stock (voting together as a single class on an as-converted basis); and")
    bullet(doc, "the Board of Directors.")
    spacer(doc, 3)

    h2(doc, "9.2 Obligations of Dragged Stockholders (IRA §6.4(a)(A)–(D))")
    bullet(doc, "Vote all shares in favor of the Deemed Liquidation Event and related matters;")
    bullet(doc, "Refrain from exercising dissenters' or appraisal rights;")
    bullet(doc, "Execute and deliver all agreements and documents reasonably required to consummate the transaction; and")
    bullet(doc, "Deliver share certificates and transfer documents at or prior to closing.")
    spacer(doc, 3)

    h2(doc, "9.3 Conditions to Drag-Along (IRA §6.4(b))")
    make_table(doc,
        ["#", "Condition"],
        [
            ["(i)", "The aggregate consideration, allocated per the Certificate's liquidation preference and distribution provisions (including declared but unpaid dividends), must result in each Preferred holder receiving at least the applicable Original Issue Price per share (plus declared but unpaid dividends)"],
            ["(ii)", "All stockholders receive the same form and amount of consideration per share (on an as-converted basis), or the Preferred holders are allocated consideration per the Article IV liquidation preference (preference paid before any Common distribution)"],
        ],
        widths=[0.5, 6.2], font=9.0)
    spacer(doc, 4)

    h2(doc, "9.4 Limitations on Representations and Liability (IRA §6.4(c)–(d))")
    para(doc, "No stockholder is required to make representations other than as to (i) authority, (ii) ownership and clear title, (iii) enforceability, and (iv) absence of conflicts. No stockholder may be required to agree to non-competition or non-solicitation covenants in connection with a Deemed Liquidation Event. The aggregate liability of any stockholder under any indemnification or escrow arrangement is capped at the net proceeds actually received, and no stockholder is liable for another stockholder's breach.")
    spacer(doc, 4)

    h2(doc, "9.5 Deemed Liquidation Event Definition (IRA §1.6)")
    make_table(doc,
        ["#", "Trigger"],
        [
            ["(a)", "Merger, consolidation, or reorganization in which pre-transaction stockholders hold less than 50% of the voting power of the surviving entity"],
            ["(b)", "Sale, lease, transfer, exclusive license, or other disposition of all or substantially all assets in a single transaction or series of related transactions"],
            ["(c)", "Exclusive license of all or substantially all of the Company's intellectual property to a third party that is not an Affiliate"],
        ],
        widths=[0.5, 6.2], font=9.0)
    para(doc, "A transaction qualifying under more than one clause is treated as a single Deemed Liquidation Event.", size=9.5, italic=True)
    spacer(doc, 4)

    h2(doc, "9.6 Series C Diligence Flags — Drag-Along")
    flagbox(doc, "Flag 9-A: The drag-along condition (i) may fail in a low-value sale once a Series C preference is layered on.",
        "Condition (i) requires that each Preferred holder receive at least its Original Issue Price per share. Adding a Series C liquidation preference (likely 1x, and possibly with a multiple or participation) increases the aggregate preference stack. In a modest-value exit, the Series C preference could consume proceeds such that the Series B or Series Seed holders do not receive their full Original Issue Price, causing condition (i) to fail and the drag-along to be unavailable. Series C investors should model exit waterfalls and consider whether the drag-along conditions need to be revised.")
    spacer(doc, 3)
    flagbox(doc, "Flag 9-B: The 60% preferred drag threshold interacts with the Series C preference.",
        "The drag-along requires 60% of the Preferred Stock (single class, as-converted). If the Series C is large relative to the existing preferred, the Series C investors may hold a blocking position over the drag-along. This should be considered in structuring the Series C consent rights.")
    spacer(doc, 3)
    flagbox(doc, "Flag 9-C: The Deemed Liquidation Event definition is broad.",
        "The definition captures exclusive IP licenses and asset dispositions, which is broader than some market formulations. Series C investors should confirm the definition aligns with their expected exit scenarios.")
    spacer(doc, 8)
