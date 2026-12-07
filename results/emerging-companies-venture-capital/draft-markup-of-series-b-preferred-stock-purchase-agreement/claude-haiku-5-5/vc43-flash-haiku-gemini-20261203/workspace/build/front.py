import copy, math, datetime as dt
from docx.shared import Pt, RGBColor, Inches, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from docx.table import Table

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
FONT = "Calibri"

# ---------- recalculations (used in commentary; all verified in build step) ----------
PPS = 8.034
COMMIT = [("Cascade Frontier Ventures Fund IV, L.P.", 28_000_000, 3_485_686),
          ("Helix Seed Partners Fund II, L.P.", 5_000_000, 622_602),
          ("Ridgeway Health Innovation Fund, LLC", 6_000_000, 747_073),
          ("Dr. Franklin Marsh", 1_500_000, 186_707),
          ("Emerald Point Capital Partners, L.P.", 1_500_000, 186_707)]
REC = [math.floor(c / PPS) for _, c, _ in COMMIT]
REC_TOT = sum(REC)
DRAFT_TOT = sum(d for *_, d in COMMIT)
AGG_EXACT = 42_000_000 / PPS
PPS_B = round(118_000_000 / 16_187_500, 4)
REC_B = [math.floor(c / PPS_B) for _, c, _ in COMMIT]
REC_B_TOT = sum(REC_B)
OUT_ASCONV = 10_000_000 + 3_187_500 + REC_TOT
FD_A = 14_687_500 + 1_500_000 + REC_TOT
FD_B = 16_187_500 + REC_B_TOT
DIV5_PS = PPS * (1.08 ** 5 - 1)
DIV5_AGG = 42_000_000 * (1.08 ** 5 - 1)
RED4 = 42_000_000 * (1.08 ** 4 - 1)
SERIES_A = 9_498_750


def money(x, dec=0):
    return f"${x:,.{dec}f}"


def _runs(p_el_parent_para, text, size, color=None, italic=False, bold_all=False):
    parts = text.split("**")
    for k, part in enumerate(parts):
        if not part:
            continue
        r = p_el_parent_para.add_run(part)
        r.font.name = FONT
        r.font.size = Pt(size)
        r.bold = bold_all or (k % 2 == 1)
        r.italic = italic
        if color is not None:
            r.font.color.rgb = color


class Front:
    def __init__(self, doc):
        self.doc = doc
        self.start_len = len(doc.element.body)
        self.elems = []

    def _grab(self, p):
        self.elems.append(p._p)
        return p

    def P(self, text, size=10, bold=False, italic=False, color=None, after=4, before=0, align=None, indent=None):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_after = Pt(after)
        pf.space_before = Pt(before)
        if indent is not None:
            pf.left_indent = Inches(indent)
        if align == "c":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _runs(p, text, size, color=color, italic=italic, bold_all=bold)
        return self._grab(p)

    def H(self, text, size=12.5):
        p = self.P(text, size=size, bold=True, color=NAVY, before=10, after=4)
        return p

    def B(self, text, size=9.5, level=0):
        ind = 0.25 + 0.25 * level
        p = self.doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(ind)
        p.paragraph_format.first_line_indent = Inches(-0.18)
        p.paragraph_format.space_after = Pt(3)
        _runs(p, "•  " + text, size)
        return self._grab(p)

    def N(self, num, text, size=9.5):
        p = self.doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.3)
        p.paragraph_format.space_after = Pt(3)
        _runs(p, f"{num}.\t" + text, size)
        return self._grab(p)

    def T(self, headers, rows, widths, size=7.8, header_fill="1F3A5F", zebra=True):
        t = self.doc.add_table(rows=1, cols=len(headers))
        t.style = self.doc.styles["Table Grid"]
        t.autofit = False
        tblPr = t._tbl.tblPr
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
        hdr = t.rows[0]
        trPr = hdr._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
        for j, h in enumerate(headers):
            c = hdr.cells[j]
            c.width = Inches(widths[j])
            self._cell(c, h, size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF), fill=header_fill)
        for ri, row in enumerate(rows):
            cells = t.add_row().cells
            fill = "EEF2F7" if (zebra and ri % 2 == 1) else None
            for j, val in enumerate(row):
                cells[j].width = Inches(widths[j])
                self._cell(cells[j], str(val), size, fill=fill)
        for row in t.rows:
            for j, c in enumerate(row.cells):
                c.width = Inches(widths[j])
        grid = t._tbl.tblGrid
        for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
            gc.set(qn("w:w"), str(int(widths[j] * 1440)))
        tblW = tblPr.find(qn("w:tblW"))
        if tblW is None:
            tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
        tblW.set(qn("w:type"), "dxa"); tblW.set(qn("w:w"), str(int(sum(widths) * 1440)))
        self.elems.append(t._tbl)
        self.P("", size=4, after=2)
        return t

    def _cell(self, cell, text, size, bold=False, color=None, fill=None):
        cell.text = ""
        paras = text.split("\n")
        for k, ptxt in enumerate(paras):
            p = cell.paragraphs[0] if k == 0 else cell.add_paragraph()
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(0)
            _runs(p, ptxt, size, color=color, bold_all=bold)
        if fill:
            tcPr = cell._tc.get_or_add_tcPr()
            shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
            tcPr.append(shd)

    def section_break_landscape(self):
        """Paragraph carrying a sectPr that closes this (landscape) front section."""
        body = self.doc.element.body
        final = body[-1]  # original sectPr (portrait) -- kept for the SPA
        sp = copy.deepcopy(final)
        pg = sp.find(qn("w:pgSz"))
        pg.set(qn("w:w"), str(15840)); pg.set(qn("w:h"), str(12240)); pg.set(qn("w:orient"), "landscape")
        mar = sp.find(qn("w:pgMar"))
        for k in ("left", "right"):
            mar.set(qn("w:" + k), "864")
        mar.set(qn("w:top"), "864"); mar.set(qn("w:bottom"), "864")
        p = OxmlElement("w:p")
        ppr = OxmlElement("w:pPr")
        ppr.append(sp)
        p.append(ppr)
        self.elems.append(p)
        return p


def build_front(doc):
    F = Front(doc)
    # ============================ COVER ============================
    F.P("PRIVILEGED & CONFIDENTIAL — ATTORNEY-CLIENT COMMUNICATION — ATTORNEY WORK PRODUCT", size=8.5, bold=True, color=RGBColor(0xA0, 0x1C, 0x1C), after=2)
    F.P("INTERNAL — NOT FOR CIRCULATION TO CASCADE FRONTIER, BRECKENRIDGE SLOANE LLP, OR ANY INVESTOR", size=8.5, bold=True, color=RGBColor(0xA0, 0x1C, 0x1C), after=10)
    F.P("Brightfield Therapeutics, Inc. — Series B Preferred Stock Purchase Agreement", size=17, bold=True, color=NAVY, after=2)
    F.P("Company-side markup and commentary on the Breckenridge Sloane investor draft circulated January 6, 2025", size=11.5, italic=True, color=NAVY, after=8)
    F.T(["Item", "Detail"], [
        ["Prepared for", "Sarah Castellano (Partner) and James Okoro, Thornwall & Keene LLP, for review before the markup is sent. Client distribution after partner review: Dr. Amara Osei (CEO) and Dr. Raj Venkatesh (CTO); Theresa Linden (CFO) for Issues 26–28."],
        ["Document reviewed", "Series B Preferred Stock Purchase Agreement, investor draft of January 6, 2025 (Breckenridge Sloane LLP for Cascade Frontier Ventures Fund IV, L.P.)"],
        ["Cross-referenced", "(1) Company Negotiation Strategy Memorandum, January 10, 2025 (the \"Memo\"); (2) Brightfield cap table workbook (Pre-Series B and Pro Forma tabs); (3) Series A SPA excerpts dated January 18, 2022; (4) Reinhart transmittal email of January 6, 2025"],
        ["Deadline", "Markup due to Breckenridge Sloane January 17, 2025; intro call the week of January 20; target signing February 3, 2025; target closing February 28, 2025"],
        ["How this file is organised", "Part A (this section, landscape): bottom line, decisions required, issues table, source discrepancies, recalculations, and Series A precedent matrix.\nPart B (following section): the Company's redline of the investor draft, with tracked changes against the January 6 text and margin comments keyed to the Issue numbers in Part A."],
        ["Before anything is sent", "Remove Part A and all margin comments. Resolve every bracketed item (brackets mark proposals outside the Memo or points needing client sign-off) and every \"[NTD: …]\" note. Confirm the Issue 15 Helix Seed approach and the Issue 16 pricing position first; both affect what the redline can say."],
    ], [1.7, 8.0], size=8.5)

    # ============================ 1. BOTTOM LINE ============================
    F.H("1. Bottom line")
    F.B("**The markup implements the Memo's positions.** It takes the Memo's Tier 1 and Tier 2 positions as the opening position (liquidation preference, dividends, founder vesting, redemption, drag-along, board, anti-dilution, non-compete, survival/indemnity, ROFR carve-out, protective provisions, information rights, pay-to-play, no-shop). The Memo's Tier 2 fallbacks (6% non-cumulative dividend; five-year redemption trigger; 12-month non-compete for AI diagnostics) are held back and described in Section 3, not offered in the redline.")
    F.B("**Three gating items are not in the Memo and must be resolved before the markup goes out.** (a) **Series A consent (Issue 15).** Helix Seed holds 100% of the Series A. Series A SPA §8.1 requires its consent to a senior security, to charter changes, and to any redemption. The draft expressly disclaims any Series A consent. (b) **Pricing arithmetic (Issue 16).** The $8.034 price equals $118M ÷ 14,687,500, a count that excludes the 1,500,000-share pool increase, yet the draft and the Memo both say the increase is inside the pre-money. (c) **Schedule A (Issue 17).** The allocations total 5,228,775 shares; the $42.0M commitments at $8.034 support 5,227,778 (a 997-share over-allocation). The 5,228,279 figure used in the Memo and cap table is itself wrong.")
    F.B(f"**Exposure if signed as drafted.** Series B senior preference of $63.0M on $42.0M invested; 8% compounding dividend of ≈{money(DIV5_AGG)} after five years; holder redemption at ≈{money(84_000_000 + RED4)} in year four (the draft's own figure is $99,249,953, which is overstated); single-fund control of the drag-along, redemption, protective provisions, board seats and Series B vote. The markup takes the Series B senior claim to $42.0M, removes the dividend overhang and the redemption put, and restores Series A precedent for the drag-along, board and protective provisions.")
    F.B("**Cascade Frontier alone controls the Series B vote.** Cascade holds 66.67% of the corrected Series B share count. Every Series B majority right (protective provisions, drag-along, redemption, waivers, amendments, the MFN determination, forced conversion by vote, and the Series B board seat) can be exercised by Cascade without any other Series B holder. This is why the Memo's drag-along and protective-provision points carry more weight than their individual dollar amounts suggest.")
    F.B("**Founders' personal exposure.** Revesting (Issue 3), the non-compete (Issue 8), the founder indemnity (Issue 24) and the Key Holders' covenants run against Dr. Osei and Dr. Venkatesh personally. Thornwall represents the Company. The founders should be told in writing that they may wish to take separate advice on those personal obligations before they sign.")
    F.B("**Two Memo points should not be carried into the negotiation as written** (Section 4): the drag-along example (a forced sale at $50M is not how §5.5(a) works) and the $1,000,000 pay-to-play de minimis (it does not protect Dr. Marsh or Emerald Point, who each invest $1.5M).")

    # ============================ 2. DECISIONS ============================
    F.H("2. Decisions required before circulation")
    F.T(["#", "Decision", "Options", "Recommendation"], [
        ["D1", "Pricing and pool treatment (Issue 16)", "(A) Keep $8.034, pool increase outside the price. Draft's own price math. Investors' share count is 5,227,778.\n(B) Pool in pre-money, price $7.2896. Investors receive 5,761,630 shares (+533,852); existing holders bear the full pool dilution.", "Pull the signed term sheet first. If it says the pool is in the pre-money, accept (B) and conform Sections 2.1, 2.2(e), 3.2(c). If it is silent, use (A) and say so. Do not give the §3.2(c) rep as drafted under either reading."],
        ["D2", "Which term sheet is the reference (Issue 31)", "Cap table: 'Series B Term Sheet dated November 15, 2024.' Reinhart email: 'executed term sheet dated December 20, 2024.'", "Confirm against the signed document. The date matters for the 409A refresh (Issue 26) and the recitals."],
        ["D3", "Dividend position (Issue 2)", "Primary: no preferred dividend (markup). Fallback: 6% non-cumulative, payable only if declared (Series A §3.2).", "Hold the primary. Offer the fallback only after Cascade rejects the primary and in exchange for the 1x preference (Tier 2)."],
        ["D4", "Redemption (Issue 4)", "Primary: delete (markup). Fallback: fifth anniversary; 1x OIP plus declared dividends; three annual installments; no FMV alternative.", "Confirm the fallback package now so the team can respond on the call without re-approval."],
        ["D5", "Founder vesting facts (Issue 3)", "Cap table says founder shares are 'Fully Vested' but notes 'subject to existing vesting schedule from incorporation'. Pro forma says 'imposes new 4-year revesting'.", "Obtain the founders' restricted stock agreements now. The bracketed language in §5.7(a) depends on the answer."],
        ["D6", "Key Holder personal indemnity §7.2 (Issue 24)", "Delete (markup). Or cap at net proceeds received by each founder, several, not joint.", "Founders to decide. Recommend independent advice on this point."],
        ["D7", "Bracketed proposals outside the Memo", "Protective provisions aggregate cap [$1,000,000] (§5.1(vii)); small-holder threshold [$2,000,000] (§2.8(d)); Major Investor threshold [500,000] (§5.3(g)); Qualified IPO hurdle [1x] (§2.5(b)); Outside Date [March 31, 2025] (§2.2(c)); MFN window 12 months (§5.6); D&O fallback (§5.2(d)); fiduciary out [(C)] (§5.9).", "Confirm each. Each is a reasonable Company-side position; none is in the Memo."],
        ["D8", "Information-rights parity (Issue 32)", "Memo accepts 30 days (quarterly) and 60 days (audit). Series A SPA §9.1 gave 45 and 90 days.", "Consider opening at Series A parity (45/90). The Memo's concessions are tighter than the precedent Helix already accepted."],
        ["D9", "Helix Seed engagement (Issue 15)", "Memo Next Step 5: informal outreach to Priya Narayanan, with authorisation.", "Authorise the call this week. Helix consent gates signing, changes its board right, and makes its Series A seniority concession. Its $5M Series B participation gives an aligned interest, but Helix's interests are not identical to the Company's (see Section 3, Issue 15)."],
        ["D10", "How the redline goes out", "Memo §VI suggests an introductory call before any further drafts. Breckenridge asked for a markup by January 17.", "Send the redline on January 17 with a short cover note; hold Tier 2 concessions for the call."],
    ], [0.45, 2.0, 3.85, 3.4], size=7.8)

    # ============================ 3. ISSUES TABLE ============================
    F.H("3. Issues table")
    F.P("Priority: Critical = Memo Tier 1 (walk-away); High = Memo Tier 2; Moderate = Memo Tier 3 or a secondary point; 'Added' = not addressed in the Memo; 'Gating' = must be resolved before signing. Section references are to the investor draft.", size=8, italic=True, after=3)
    rows = [
        ["1", "§1.1 Liquidation Preference; §2.3(a); Exh. A", "1.5x non-participating senior preference: $63.0M on $42.0M", "1x non-participating; senior to Series A kept", "Memo IV.A (firm). Series A SPA §3.1 (1x non-participating)", "Critical"],
        ["2", "§1.1 Accrued Dividends; §2.3(a)(i); §2.4(a)–(d); Exh. A", "8% cumulative, compounding; payable on liquidation or redemption; ≈$19.7M after 5 years", "No accruing or cumulative dividend; participation in declared dividends only. Fallback 6% non-cumulative", "Memo IV.B. Series A SPA §3.2 (6% non-cumulative, declared only)", "Critical"],
        ["3", "§5.7 Founder Vesting; §6.1(f)", "All 7.5M founder shares revest on a new 4-year schedule with 1-year cliff; no credit for service since 3/14/2020; 25% single-trigger on CoC", "Founder shares fully vested; double-trigger 100% within 12 months after CoC; no single trigger; service credited", "Memo IV.E (firm; walk-away, Tier 1(b)). Cap table: confirm current vesting status (Decision D5)", "Critical"],
        ["4", "§2.7 Redemption; §2.3(d)(iii); §2.4(b)", "Holders may require redemption from year 4 at greater of 2x OIP or FMV; lump sum within 90 days; 10% default interest", "Deleted. Fallback (not offered): fifth anniversary; 1x + declared dividends; three annual installments", "Memo IV.G (primary: delete). Series A SPA §8.1(d) requires Series A consent. Draft's year-4 accrual overstated by $109,417", "Critical"],
        ["5", "§5.5 Drag-Along; §5.5(b),(d)", "Majority of Series B alone (Cascade = 66.7%) forces all holders to sell; floor = per-share Series B preference; no Series A protections; no sunset", "Preferred majority (A and B together) AND Common majority; Series A §7.4.2 protections; five-year sunset; Cascade acknowledgment deleted", "Memo IV.I (firm). Series A SPA §§7.4.1–7.4.3. Corrected floor: ≈$222M (1.5x) / ≈$148M (1x) on 18.4M as-converted shares, not the Memo's $50M example", "Critical"],
        ["6", "§5.2(a),(b); Exh. C", "Seven-member board: two Series B, one Lead Investor, one Series A, two Common, one independent. Cascade controls three seats and effectively a fourth through the independent", "Five members: one Series B, one Series A (Narayanan), two Common (one = CEO), one independent (Common + Preferred). Requires Helix consent (Issue 15)", "Memo IV.D (Tier 2: firmly five). Series A SPA §5.1 (five-member board with CEO seat)", "High"],
        ["7", "§2.5(d) Full Ratchet; §1.1 Down Round; Exh. A", "Full ratchet for any down round in first 18 months. At $4.00: conversion ratio ≈2.0085:1 (≈10.5M common shares for 5.2M Series B)", "Deleted; broad-based weighted average only", "Memo IV.C (Tier 2: no hybrid, no time-limited ratchet)", "High"],
        ["8", "§5.8 Non-Competition; §1.1 Key Holder; §5.8(c); §6.1(f)", "24 months post-termination; any business that 'uses' AI in any healthcare or life-science application, anywhere; 2% holders sweep in as Key Holders", "12 months; AI-driven oncology diagnostics; United States; Key Holder = Schedule B only; M.G.L. c.149 §24L compliance; non-solicit 12 months (accepted per Memo)", "Memo IV.F (Tier 2). M.G.L. c.149 §24L (12-month cap; garden leave or other agreed consideration). Confirm §24L application to a covenant in an investment agreement", "High"],
        ["9", "§3.34 Survival; §7.1 Indemnity; §1.1 Indemnification Cap and Survival Period", "33 representations survive 36 months; $21.0M cap (50% of the round); no basket; first-dollar recovery; general indemnity for pre-closing business claims (§7.1(a)(iii)); no anti-sandbagging", "18 months (fundamental reps to statute of limitations); $6.3M cap (15%); tipping basket $420K; $50K per-claim de minimis; §7.1(a)(iii) deleted; Fraud narrowed; anti-sandbagging and damages limits added", "Memo IV.H (Tier 2). Note NVCA model has no post-closing company indemnity (confirm against current form)", "High"],
        ["10", "§5.4(c) Series B Secondary Carve-Out; §5.4(a); Exh. D", "Each Series B holder may sell 25% of its shares to anyone, without ROFR, co-sale or Board approval (≈871,000 Cascade shares, ≈$7.0M)", "Deleted. Founder estate-planning transfers permitted; Company's secondary ROFR given a 10-business-day window", "Memo IV.J (firm). Series A SPA §§7.1–7.2 (no investor carve-outs)", "High"],
        ["11", "§5.1(vi),(vii),(viii),(ix),(xii),(xiv),(xv),(xvi); closing para.", "Debt >$250K; any expenditure >$100K (or $250K/yr aggregate); VP-level hire/fire; JV/strategic partnership; subsidiaries; auditor change; board >7; all by Series B majority (= Cascade)", "Debt >$500K with $250K equipment carve-out; capex >$500K [aggregate $1M]; CEO, CFO, CTO (+COO if appointed); ordinary-course collaborations carved out; auditor deleted; board >5; wholly-owned subs permitted", "Memo IV.K (Tier 2). Series A SPA §8.1(f) ($500K + $250K equipment), (g) ($500K single), (i) (CEO/CFO/CTO). Series A consent disclaimer: Issue 15", "High"],
        ["12", "§5.3(a),(e),(f),(g) Information Rights", "Monthly statements in 15 days; real-time dashboard with PHI-adjacent data; inspections on 24-hour notice, unlimited; Major Investor ≥250,000 shares", "Monthly in 30 days; dashboard deleted; inspections on 10 business days' notice, max two per year, confidentiality agreement, no PHI; Major Investor [≥500,000] shares", "Memo IV.L (Tier 2). Series A SPA §9.1(a) (30 days), §9.2 (10 business days; two per 12 months), §9.1 (500,000 threshold)", "High"],
        ["13", "§2.8 Pay-to-Play; §1.1 Qualified Financing", "Automatic conversion on any non-participation; immediate; no cure; no small-holder exemption. QF threshold $10M", "30-day cure after notice; Small Holder exemption for holdings under [$2,000,000]; QF threshold not changed (decide whether to conform to Series A's $15M)", "Memo IV.M (Tier 3). Memo's $1M carve-out does not cover Marsh or Emerald ($1.5M each); see Section 4", "Moderate"],
        ["14", "§5.9 No-Shop; §8.1(c); §8.2(a)", "90 days from signing (to ~May 4, 2025), surviving termination for full period; 24-hour notice", "30 days, automatic termination at Closing; no survival after termination; ordinary-course carve-outs; fiduciary bracket; two business days' notice; Lead cure period 30 days", "Memo IV.N (Tier 3: 30 days; terminate on earlier of closing or 30 days). Email's diligence rationale is answered by the §6.1(g) closing condition", "Moderate"],
        ["15", "§5.1 closing para.; §3.3; §6.1; new §§6.1(n),(o), 6.2(d); Recitals", "Draft states no Series A consent is required. No Series A deliverable at closing. Series A holders not parties to IRA/ROFR/Voting", "Series A Consent defined and made a closing condition for both sides (§§6.1(n), 6.2(d)); Series A joinders (§6.1(o)); §3.3 authorisation rep made subject to the Series A Consent", "Series A SPA §8.1(a),(b),(c),(d),(f),(k),(l) and §11.5. Helix holds 100% of Series A. Not addressed in Memo", "GATING — added"],
        ["16", "§2.1 (pool paragraph); §2.2(e); §3.2(c); §1.1 Fully Diluted Capitalization", "$8.034 = $118M ÷ 14,687,500, which excludes the 1,500,000 pool increase; §2.1 says the increase is 'included within' the pre-money count of 14,687,500", "Bracketed both ways; §3.2(c) rewritten to show pre- and post-amendment counts; valuation statements removed from §2.2(e). Decision D1", "Memo §II (pool 'in the pre-money') vs Memo's own arithmetic. Pool in pre-money: $7.2896/share; +533,852 shares to investors", "GATING — decision"],
        ["17", "Schedule A; §2.2(b)", "Shares total 5,228,775; $42.0M ÷ $8.034 = 5,227,781.9; per-investor rounded-down total 5,227,778. Memo and cap table use 5,228,279", "Recomputed: Cascade 3,485,187; Helix 622,354; Ridgeway 746,825; Marsh 186,706; Emerald 186,706; total 5,227,778. Allocation formula stated in §2.2(b). Re-run cap table", "Appendix A1. Cascade's share of Series B stays at 66.67% (still a majority)", "High (accuracy)"],
        ["18", "§6.1(h) Fairness Opinion", "Company to obtain, at its cost, a fairness opinion from a bank satisfactory to Lead Investor as a closing condition", "Deleted. No fallback; if pressed, Lead Investor may obtain its own opinion at its own cost, not as a condition", "Not in Memo. Email attributes it to 'volatility in life sciences valuations'. That is a pricing point, not a closing condition; it gives a free walk right", "High (added)"],
        ["19", "§6.1(a),(g),(i),(j); §8.1(c); §1.1 MAE", "Bring-down 'true in all material respects'; technical diligence 'sole discretion' (Memo §V accepts 'reasonable satisfaction'); legal opinion 'satisfactory to investor counsel'; 15-business-day cure; MAE with no carve-outs", "MAE-qualified bring-down (fundamental reps in all material respects); DD 'reasonably satisfactory' with a completion deadline; opinion limited to customary corporate matters; 30-day cure; MAE carve-outs for announcement, missed projections, and Lead-requested actions", "Memo §V (DD accepted on reasonable satisfaction). MAE and bring-down are not in Memo", "Moderate (added in part)"],
        ["20", "§1.1 Closing Date; §2.2(c); §8.1(b)", "Closing no later than February 28, 2025 (hard date)", "[March 31, 2025], extendable by agreement of Company and Lead Investor", "Not in Memo. Target closing Feb. 28 (email, Memo §I)", "Moderate (added)"],
        ["21", "§2.5(b) Qualified IPO", "Automatic conversion only on an IPO at ≥3x OIP ($24.102/share) and ≥$75M gross proceeds", "[≥1x OIP ($8.034)]; $75M retained. Otherwise Series B could block conversion in a normal IPO", "Not in Memo. Series A SPA §7.4.3 uses a Qualified IPO sunset but no price test", "Moderate (added)"],
        ["22", "§2.3(d)(iii) Liquidation Event; §2.3(e)(ii) Deemed Liquidation Event", "Redemption counts as a Liquidation Event. DLE includes an exclusive license of 'all or substantially all' of the assets", "Redemption removed from Liquidation Event; 'exclusive license' removed from DLE", "Not in Memo. Series A DLE (Series A SPA §1.1) has no licence limb. An exclusive OncoSight licence could otherwise trigger the full preference waterfall", "High (added)"],
        ["23", "§1.1 Most Favored Nation Securities; §5.6", "Any equity security; 18 months; no exclusions; favourability determined by Series B majority on 'totality of economic and governance terms'", "Preferred issued for cash in a bona fide financing; 12 months; economics only; Board determines; Excluded Issuances carved out", "Memo §III (MFN flagged as overbroad; to be addressed in redline)", "Moderate"],
        ["24", "Preamble; §1.1 Key Holder; §5.8(c); §7.2", "Key Holders are parties personally; §7.2 several personal indemnity capped at FMV of Founder Shares; Key Holder includes any >2% common holder", "§7.2 [Reserved] (client decision D6); Key Holder = Schedule B only; founders encouraged to take independent advice", "Not in Memo. Founders are personally bound (Issues 3, 8, 24)", "Client decision"],
        ["25", "§7.1(b)–(e); §3.34", "No anti-sandbagging (survival 'regardless of any investigation'); Losses include consequential damages and multiples; 'fraud' carve-out undefined; 'willful misconduct' carve-out broader than fraud", "Anti-sandbagging (§7.1(f)); no punitive, consequential or multiple-based damages; net of insurance and tax benefit (§7.1(g)); Fraud defined as intentional Delaware common-law fraud", "Not in Memo. Delaware generally permits recovery for known breaches absent a clause", "Moderate (added)"],
        ["26", "§3.2(e) 409A; §3.2(c) stock valuation (cap table)", "Silverlake 409A as of Sept. 30, 2024 represented as 'in compliance with Section 409A'; no refresh obligation. Cap table: $2.41 common FMV, described as '30% discount to Series B PPS'", "Knowledge-qualified; covenant to obtain a refreshed appraisal before post-closing grants. Cap table note corrected: $2.41 is ~30% of $8.034, a ~70% discount", "Dates: the 409A predates the term sheet. Refresh before the 1.5M pool is granted", "High (added)"],
        ["27", "§3.2(a)(i), (c), (d); §1.1 Fully Diluted Capitalization", "10,000,000 common 'issued and outstanding' incl. 2,500,000 plan shares; 'no other securities' flat", "Common outstanding bracketed at [7,500,000] with [2,500,000] plan awards; FD count avoids double-counting; 'no other securities' qualified by a schedule (to be confirmed with CFO)", "Cap table: 2,500,000 are 'Common Stock Options' (not shares). Series A SPA §1.1: 10,000,000 outstanding of which 2,500,000 'reserved'. Reconcile with the stock ledger", "High (verify before signing)"],
        ["28", "§§3.7, 3.8, 3.14, 3.15, 3.18, 3.20, 3.22, 3.24–3.26, 3.29–3.33; new §3.35", "Flat reps: IP 'wholly owned'; 'no deficiencies asserted' (FDA); 'sufficient' internal controls; 10b-5 full-disclosure rep; undisclosed liabilities 'of any kind'; references to disclosure schedules that do not exist", "Knowledge and materiality qualifiers; Disclosure Schedule introduced; §3.20 full-disclosure rep deleted; §3.35 projections and non-reliance", "Memo IV.H (rep count 'out of market'); Memo IV.L (finance function being built); email (projections discussed with Lead Investor)", "High"],
        ["29", "§5.2(c) Observer; §5.2(d) D&O", "Observer for each holder of ≥500,000 Series B-equivalent shares (Helix, Ridgeway and Cascade); D&O of $5M", "Observer right for Lead Investor only, subject to NDA and trade-secret / patient-data exclusions; D&O 'not less than $5M or such lesser amount available on commercially reasonable terms'", "Series A SPA §5.3 (Lead Investor observer only). D&O quote needed from broker", "Moderate"],
        ["30", "Recitals; §6.1(d); Exh. A–D", "Ancillary agreements not yet drafted; exhibits are summaries 'to be attached'; registration rights stated only in summary", "Forms agreed before signing (§6.1(d)); Series A joinders (§6.1(o)). Request IRA, Voting and ROFR drafts from Breckenridge before the week-of-January-20 call", "Email says ancillaries 'will be circulated within the next week' of January 6. Confirm receipt", "High (timing)"],
        ["31", "Schedule A (Helix address); §9.4; term sheet references", "Helix Seed at 120 Longfellow Ave., Palo Alto (Schedule A) vs 300 Berkeley St., Boston (Series A §11.8). Series A notice e-mail 'pnarasimhan@' for Priya Narayanan. Term sheet: Nov. 15 (cap table) vs Dec. 20 (email)", "Helix address bracketed for confirmation; term sheet date to be confirmed (Decision D2)", "Series A SPA §11.8; cap table pricing reference; transmittal email", "Verify"],
        ["32", "§5.3(b),(c) Quarterly and Annual", "Quarterly within 30 days; audit within 60 days (both accepted in Memo)", "No change (per Memo). Flag: Series A precedent is 45 and 90 days (decision D8)", "Memo §V and Tier 3(a),(b). Series A SPA §9.1(b),(c)", "Client decision"],
        ["33", "§5.2(a)(v), (b) Independent Director", "Mutually agreed by Series B Directors and Common Directors (i.e., Series B-controlled)", "Mutually agreed by Common and Preferred holders (Series A §5.1(d) structure; Memo IV.D)", "Memo IV.D; Series A SPA §5.1(d)", "High"],
        ["34", "§9.6 Amendment; §9.10 Expenses; §9.12 Confidentiality; §9.2 Venue; §8.2", "Series B majority (Cascade alone) can amend or waive for all holders. Breckenridge fees up to $175K accepted. Confidentiality narrow. Delaware Chancery exclusive", "Proportionality proviso (§9.6); fee cap accepted, payable only at Closing (§9.10); disclosure carve-outs to stockholders, financing sources and auditors (§9.12); venue not changed", "Memo §V (fees accepted). Series A SPA §11.2 used Boston arbitration (note for call; low priority)", "Low"],
        ["35", "§5.4(a) ROFR; §5.4(c) Permitted Transfers", "Company's secondary ROFR undated; no estate-planning permitted transfer", "Company secondary ROFR within 10 business days; founder estate-planning and death transfers permitted if transferee joins", "Series A SPA §7.1 (10 business days for Company)", "Moderate"],
    ]
    F.T(["#", "Draft §", "Draft position", "Company markup", "Basis / cross-reference", "Priority"], rows,
        [0.38, 1.45, 2.45, 2.7, 2.35, 0.9], size=7.2)

    # ============================ 4. DISCREPANCIES ============================
    F.H("4. Source discrepancies and corrections to the Memo")
    F.P("These are errors or inconsistencies found in the Memo, the draft, the cap table, and the transmittal email when checked against each other. Items 1–5 change what the Company should say to Breckenridge.", size=8.5, italic=True, after=3)
    F.T(["#", "Item", "Source says", "What the documents actually support"], [
        ["1", "Aggregate Series B share count", "Memo §II and cap table: 5,228,279 shares ('approximately')", f"42,000,000 ÷ 8.034 = {AGG_EXACT:,.1f}, i.e., 5,227,781 whole shares. Per-investor rounding-down gives {REC_TOT:,}. The Memo's figure is wrong by 498 shares."],
        ["2", "Schedule A allocations", "Draft Schedule A and cap table: 5,228,775 total", f"Draft allocations exceed the per-investor arithmetic by {DRAFT_TOT - REC_TOT:,} shares: Cascade +499; Helix +248; Ridgeway +248; Marsh +1; Emerald +1. Replaced in the redline."],
        ["3", "Pool 'included in the pre-money'", "Memo §II; draft §2.1 and §3.2(c)", f"The $8.034 price uses 14,687,500 shares, which excludes the 1.5M pool increase. Including it gives $7.2896 and {REC_B_TOT - REC_TOT:,} more investor shares. Decision D1."],
        ["4", "Drag-along 'forced sale at $50M'", "Memo IV.I", f"§5.5(a) floor is the per-share Series B preference ÷ as-converted shares: $12.05 at 1.5x (≈{money(12.051 * OUT_ASCONV / 1e6)}M on 18.4M shares), $8.03 at 1x (≈{money(8.034 * OUT_ASCONV / 1e6)}M). The control point is single-fund voting at about the Series B price, not a $50M floor."],
        ["5", "$1M pay-to-play de minimis protects small investors", "Memo IV.M", "Dr. Marsh and Emerald Point each invest $1,500,000, above the $1M carve-out. The markup brackets $2,000,000 (client to confirm)."],
        ["6", "Five-year dividend accrual", "Memo IV.B: $19,711,860", f"{money(DIV5_AGG)} on $42.0M (immaterial, but use the correct figure). Draft §2.4(d): per-share $3.7713 should be {DIV5_PS:.4f}; aggregate $19,717,936 on 5,228,775 shares should be ≈$19,715,524."],
        ["7", "Year-4 redemption accrual", "Draft §2.7(d): $15,249,953; total $99,249,953", f"{money(RED4)} accrued; total {money(84_000_000 + RED4)} (draft overstated by ≈$109,417). Corrected in the Part A figures; the redemption clause is deleted in the markup."],
        ["8", "Representation count", "Memo IV.H: '34 representations'", "Article III contains 33 representations (§§3.1–3.33). §3.34 is the survival clause."],
        ["9", "Step-up from Series A", "Memo II: 'approximately 2.7x'; Memo IV.A: 'nearly a 3x step-up'", "$8.034 ÷ $2.98 = 2.70x. Use 2.7x."],
        ["10", "Series A size", "Memo II: '$9,500,000'", f"Series A SPA: {money(SERIES_A)} (3,187,500 shares at $2.98)."],
        ["11", "Technical diligence condition", "Memo §V: 'to the Lead Investor's reasonable satisfaction'", "Draft §6.1(g): 'in its sole discretion'. The Memo describes a standard the draft does not contain; the markup restores the Memo's standard."],
        ["12", "409A 'discount' note", "Cap table (Pre-Series B): '$2.41 … 30% discount to Series B PPS'", "$2.41 is 30% of $8.034, i.e., a ~70% discount. Correct the note."],
        ["13", "Common shares 'issued' vs options", "Draft §3.2(a)(i) (issued and outstanding); cap table ('Common Stock Options')", "Series A SPA §1.1 describes 2,500,000 plan shares as 'reserved'. The three sources cannot all be right. Reconcile with the stock ledger before §3.2 is given."],
        ["14", "Founder service period", "Draft §5.7(f): 'four years and ten months' as of the Closing", "March 14, 2020 to February 28, 2025 is four years and eleven months. Cap table '~4.8 years' is as of the cap table date."],
        ["15", "Founder vesting status", "Cap table (Pre-Series B): 'Fully Vested'. Same tab notes: 'subject to existing vesting schedule'. Pro forma: 'imposes new 4-year revesting'", "Unresolved. Obtain the restricted stock agreements (Decision D5)."],
        ["16", "Helix address and notice e-mail", "Series A §11.8: Boston address; e-mail pnarasimhan@helixseed.com. Series B Schedule A: Palo Alto address", "Bracketed in Schedule A. Confirm the correct address and whether the e-mail belongs to Priya Narayanan."],
        ["17", "Term sheet date", "Cap table: November 15, 2024. Transmittal email: December 20, 2024", "Confirm against the signed term sheet (Decision D2)."],
        ["18", "'Based on the NVCA model forms'", "Transmittal email", "Several provisions in the draft have no NVCA counterpart: Article VII company indemnity, 36-month survival, the 18-month full ratchet override, the secondary-sale carve-out, and the Series B-only drag-along. Use this in the call."],
        ["19", "Qualified Financing threshold", "Draft §1.1 and §2.8: $10,000,000; Series A SPA §1.1: $15,000,000", "Not addressed in Memo. Decide whether to conform (Issue 13)."],
        ["20", "Memo's Tier 3 information-rights concessions", "Memo V and VI(3)(a)–(b): 'acceptable as drafted' (30/60 days)", "These are tighter than Series A precedent (45/90 days). Decision D8."],
    ], [0.35, 2.0, 3.0, 4.35], size=7.6)

    # ============================ APPENDIX A ============================
    F.H("Appendix A — Recalculations used in this markup")
    F.P("A1. Series B allocations (commitment ÷ $8.034, rounded down per Purchaser, as the draft's own Schedule A note requires)", size=9, bold=True, after=2)
    rowsA1 = []
    for (name, commit, draft), rec in zip(COMMIT, REC):
        rowsA1.append([name, money(commit), f"{draft:,}", f"{rec:,}", f"{draft - rec:+,}", f"{rec / REC_TOT:.2%}"])
    rowsA1.append(["Total", money(42_000_000), f"{DRAFT_TOT:,}", f"{REC_TOT:,}", f"{DRAFT_TOT - REC_TOT:+,}", "100.00%"])
    F.T(["Purchaser", "Commitment", "Draft shares", "Recomputed", "Difference", "% of Series B (recomputed)"], rowsA1, [3.0, 1.2, 1.3, 1.3, 1.2, 1.9], size=8)
    F.P(f"Aggregate check: 42,000,000 ÷ 8.034 = {AGG_EXACT:,.2f}. Cascade's share of Series B = {REC[0] / REC_TOT:.2%} (draft text says 66.67%). Post-money at $8.034 on Scenario A share count = {money(FD_A * PPS / 1e6, 1)}M (not $160.0M).", size=8.5, after=6)

    F.P("A2. Pool and price scenarios (Issue 16)", size=9, bold=True, after=2)
    F.T(["Scenario", "Price / share", "Pre-money FD used for price", "Shares to investors", "Post-closing FD (incl. 3.0M pool)", "Investors' FD %", "Post-money at price"], [
        ["A — pool increase outside price (draft math)", "$8.034", "14,687,500", f"{REC_TOT:,}", f"{FD_A:,}", f"{REC_TOT / FD_A:.2%}", money(FD_A * PPS / 1e6, 1) + "M"],
        ["B — pool increase in pre-money (draft text)", f"${PPS_B:.4f}", "16,187,500", f"{REC_B_TOT:,}", f"{FD_B:,}", f"{REC_B_TOT / FD_B:.2%}", money(FD_B * PPS_B / 1e6, 1) + "M"],
    ], [2.6, 1.0, 1.5, 1.2, 1.7, 1.1, 1.2], size=8)

    F.P("A3. Economics of the draft versus the markup", size=9, bold=True, after=2)
    F.T(["Term", "Investor draft", "Company markup", "Arithmetic"], [
        ["Series B liquidation preference (no dividends)", "$63,000,000 (1.5x)", "$42,000,000 (1x)", "1.5 × $42.0M = $63.0M; excess $21.0M"],
        ["Series B preference after 5 years, incl. dividends, with Series A on top", "≈$92,210,529 (63.0 + 19.7 + 9.5)", "≈$51,498,750 (42.0 + 9.5)", f"Dividend accrual on $42.0M = {money(DIV5_AGG)}"],
        ["Accrued dividend per share, year 5", f"$3.7713 (draft); {DIV5_PS:.4f} (correct)", "None (fallback 6% non-cum.: $0.4820/yr, when declared)", "8.034 × (1.08⁵ − 1)"],
        ["Redemption at year 4 (draft)", f"{money(84_000_000 + RED4)} (draft shows $99,249,953)", "Deleted (fallback: 1x in three installments)", "2 × $42.0M + 42.0M × (1.08⁴ − 1)"],
        ["Drag-along floor, per share (as-converted)", "$12.051 (1.5x), ≈$222M equity value", "$8.034 (1x), ≈$148M", "Preference ÷ as-converted shares (18,415,278)"],
        ["Full ratchet at a $4.00 down round", f"Conversion ≈{REC_TOT * PPS / 4:,.0f} common shares (2.0085:1)", "None (broad-based only)", "5,227,778 × 8.034 ÷ 4"],
        ["Secondary carve-out capacity (Cascade)", f"25% × {REC[0]:,} = {0.25 * REC[0]:,.0f} shares ≈ {money(0.25 * REC[0] * PPS / 1e6, 1)}M", "Deleted", "Permitted transfers only"],
        ["Pay-to-play carve-out: Marsh / Emerald", "$1,500,000 each: no protection (draft has none)", "Memo $1M: no protection; markup $2M: protected", "Holdings $1.5M < $2.0M threshold"],
        ["Dates", "Exclusivity: Feb. 3 → May 4, 2025 (90 days). Anti-dilution ratchet: to Aug. 28, 2026 (18 months). Redemption: from Feb. 28, 2029", "Exclusivity: Feb. 3 → Mar. 5, 2025 (30 days, ends at Closing if earlier). Founders' tenure: 4 years 11 months", "Calendar arithmetic"],
    ], [2.5, 2.7, 2.6, 2.0], size=7.8)

    # ============================ APPENDIX B ============================
    F.H("Appendix B — Series A SPA precedent matrix")
    F.P("The Series A SPA (January 18, 2022; Helix Seed sole purchaser) is the most persuasive precedent in this negotiation: it was negotiated with the same lead fund and was accepted by the same Helix partner who is now a Series B purchaser. Where the Memo's position is 'match the Series A', the Series A column is cited.", size=8.5, after=3)
    F.T(["Term", "Series A SPA (Jan. 2022)", "Investor draft (Jan. 6, 2025)", "Company markup"], [
        ["Liquidation preference", "1x non-participating (§3.1)", "1.5x + accrued dividends; non-participating; senior", "1x non-participating; senior kept"],
        ["Dividends", "6% non-cumulative; only when declared (§3.2)", "8% cumulative, compounding", "None; fallback 6% non-cumulative"],
        ["Board", "5 seats: 2 Common, Series A, CEO, independent (§5.1)", "7 seats", "5 seats: 1 Series B, 1 Series A, 2 Common (one is the CEO), 1 independent. Folds Series A's separate CEO seat into the Common seats (needs Helix consent)"],
        ["Board observer", "Lead Investor only (§5.3)", "Any holder of ≥500,000 Series B shares", "Lead Investor only"],
        ["Anti-dilution", "Conversion at OIP (charter, §1.1); ratchet not in excerpts", "Broad-based WA + 18-month full ratchet", "Broad-based WA only"],
        ["Drag-along", "Preferred majority (together) AND Common majority; OIP floor; non-affiliate buyer condition; several liability capped at proceeds; 5-year sunset (§§7.4.1–7.4.3)", "Series B majority alone; floor at Series B preference; no sunset", "Series A structure restored, incl. §7.4.2 conditions"],
        ["ROFR / co-sale", "No investor carve-outs (§§7.1–7.2)", "25% secondary carve-out for Series B", "Deleted; founder permitted transfers"],
        ["Protective: debt", ">$500K; equipment financing up to $250K carved out (§8.1(f))", ">$250K; no equipment carve-out", ">$500K with $250K equipment carve-out"],
        ["Protective: capex / commitments", ">$500K single or related series, outside budget (§8.1(g))", ">$100K individually; $250K aggregate", ">$500K; aggregate [$1M]"],
        ["Protective: hiring", "CEO, CFO, CTO (§8.1(i))", "Any officer at VP level or above", "CEO, CFO, CTO (+COO if appointed)"],
        ["Protective: auditor; board size", "Not in excerpts", "Auditor change; board >7", "Auditor deleted; board >5"],
        ["Reporting: monthly / quarterly / annual", "30 / 45 / 90 days (§9.1)", "15 / 30 / 60 days", "30 / 30 / 60 days (Memo concessions; Series A is 30 / 45 / 90)"],
        ["Real-time dashboard", "None", "Required, daily refresh", "Deleted"],
        ["Inspection", "10 business days' notice; max two per 12 months (§9.2)", "24 hours' notice; unlimited", "10 business days; two per year; no PHI"],
        ["Major Investor threshold", "500,000 Series A shares (§9.1)", "250,000 Series B shares", "[500,000] Series B shares"],
        ["Qualified financing", "$15,000,000 (§1.1)", "$10,000,000", "Not changed; decision"],
        ["Series A consent", "Required for senior securities, charter changes, redemption, debt and budget items (§8.1)", "Disclaimed (§5.1, last paragraph)", "Series A Consent a closing condition (§6.1(n))"],
        ["Amendment", "Company + majority of Series A (§11.5)", "Company + majority of Series B", "Proportionality proviso (§9.6)"],
        ["Dispute resolution", "Delaware law; binding arbitration in Boston (§§11.1–11.2)", "Delaware law; Court of Chancery exclusive", "No markup; note for call"],
        ["Non-compete / Key Holder", "Not in excerpts", "24 months; world-wide; AI in any healthcare; 2% holders included", "12 months; US; AI oncology diagnostics; Schedule B only"],
    ], [1.7, 3.1, 2.7, 2.6], size=7.6)

    F.P("Items for the record. (i) The Series A SPA §8.1 consent is a Helix consent, because Helix is the only Series A holder. (ii) This commentary does not address Massachusetts or Delaware tax, securities-law, or §409A conclusions; those are flagged for specialist review where relevant. (iii) All figures in this Part A were recalculated from the source documents; the Appendix A arithmetic is reproducible from the Schedule A commitments and the stated price.", size=8, italic=True, after=2, before=4)
    F.section_break_landscape()
    return F.elems
