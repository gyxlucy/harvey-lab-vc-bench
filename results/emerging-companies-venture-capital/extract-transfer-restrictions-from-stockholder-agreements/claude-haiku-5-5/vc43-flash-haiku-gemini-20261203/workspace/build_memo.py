from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
sec = doc.sections[0]
sec.left_margin = sec.right_margin = Inches(1)
sec.top_margin = sec.bottom_margin = Inches(0.9)

st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.line_spacing = 1.08

for name, size in [('Heading 1', 13), ('Heading 2', 11.5), ('Heading 3', 10.5)]:
    h = doc.styles[name]
    h.font.name = 'Calibri'
    h.font.size = Pt(size)
    h.font.bold = True
    h.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    h.paragraph_format.space_before = Pt(10 if name == 'Heading 1' else 8)
    h.paragraph_format.space_after = Pt(4)
    h.paragraph_format.keep_with_next = True

def add_field(par, instr):
    r = par.add_run()
    f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'), 'begin')
    it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = instr
    f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t'); t.text = '1'
    f3 = OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'), 'end')
    for el in (f1, it, f2, t, f3):
        r._r.append(el)
    r.font.size = Pt(8.5)

# header / footer
hp = sec.header.paragraphs[0]
hp.text = 'PRIVILEGED & CONFIDENTIAL | ATTORNEY-CLIENT COMMUNICATION | ATTORNEY WORK PRODUCT | DRAFT'
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in hp.runs:
    r.font.size = Pt(8); r.font.bold = True; r.font.color.rgb = RGBColor(0x80, 0, 0)
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run('Ashford & Lyle LLP | Pinnacle Biosciences: Transfer Restriction Analysis | Page ')
r.font.size = Pt(8.5)
add_field(fp, 'PAGE')

def para(text, bold_lead=None, italic=False, size=None, align=None, space_after=None, indent=None):
    p = doc.add_paragraph()
    if bold_lead:
        rb = p.add_run(bold_lead)
        rb.bold = True
        if size: rb.font.size = Pt(size)
    r = p.add_run(text)
    r.italic = italic
    if size: r.font.size = Pt(size)
    if align: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if indent: p.paragraph_format.left_indent = Inches(indent)
    return p

def bullet(text, bold_lead=None, level=0):
    p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
    if bold_lead:
        rb = p.add_run(bold_lead); rb.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(3)
    return p

def numbered(text, bold_lead=None):
    p = doc.add_paragraph(style='List Number')
    if bold_lead:
        rb = p.add_run(bold_lead); rb.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(4)
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def table(headers, rows, widths, font=8.5, header_fill='1F2A44'):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ''
        p = hdr[i].paragraphs[0]
        rr = p.add_run(h); rr.bold = True; rr.font.size = Pt(font); rr.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        p.paragraph_format.space_after = Pt(0)
        shade(hdr[i], header_fill)
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            txt = str(val)
            # support **bold** lead segment separated by '||'
            if txt.startswith('**') and '**' in txt[2:]:
                end = txt.index('**', 2)
                rb = p.add_run(txt[2:end]); rb.bold = True; rb.font.size = Pt(font)
                rr = p.add_run(txt[end+2:]); rr.font.size = Pt(font)
            else:
                rr = p.add_run(txt); rr.font.size = Pt(font)
            if ri % 2 == 1:
                shade(cells[i], 'F2F4F7')
    for i, w in enumerate(widths):
        t.columns[i].width = Inches(w)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

# ---------- TITLE BLOCK ----------
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
r = p.add_run('MEMORANDUM'); r.bold = True; r.font.size = Pt(16); r.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)
p.paragraph_format.space_after = Pt(6)

tb = doc.add_table(rows=5, cols=2)
tb.autofit = False
meta = [
    ('TO:', 'Margaret Chen, Partner'),
    ('FROM:', 'David Kowalski, Associate (draft for partner review)'),
    ('DATE:', 'January 31, 2025'),
    ('CLIENT:', 'Pinnacle Biosciences, Inc. (the “Company”). Ashford & Lyle represents the Company only. We do not represent Rajiv Anand, Cascade Ventures Fund III, LP, the other Investors, or Arcline. See FSPA §9.8 and ROFR/Co-Sale Agreement §6.10.'),
    ('RE:', 'Transfer restriction analysis for proposed secondary sale of 3,500,000 shares to Arcline Strategic Holdings, LLC (2,000,000 Common from Rajiv Anand; 1,500,000 Series B Preferred from Cascade Ventures Fund III, LP)'),
]
for i, (k, v) in enumerate(meta):
    c0, c1 = tb.rows[i].cells
    c0.width = Inches(0.9); c1.width = Inches(5.6)
    c0.text = ''; c1.text = ''
    rr = c0.paragraphs[0].add_run(k); rr.bold = True
    c1.paragraphs[0].add_run(v)
    for c in (c0, c1):
        c.paragraphs[0].paragraph_format.space_after = Pt(3)
tb.columns[0].width = Inches(0.9); tb.columns[1].width = Inches(5.6)
doc.add_paragraph().paragraph_format.space_after = Pt(0)

# ---------- I. BOTTOM LINE ----------
doc.add_heading('I. Bottom Line', level=1)

para('The two tranches are governed by different regimes. The Anand Common is fully inside the transfer-restriction framework and cannot move without running (or waiving) a layered right-of-first-refusal and co-sale process. The Cascade Series B is largely outside the ROFR/Co-Sale Agreement, but it is still subject to joinder, legend, stop-transfer and opinion requirements, and we cannot yet clear it because the charter and Series B/C financing documents are missing from the binder.')

numbered(' The 2,000,000 Common shares are “Key Holder Shares” under the ROFR/Co-Sale Agreement and are also subject to Anand’s Founder Stock Purchase Agreement (FSPA), as amended in 2019. None of the Permitted Transfer exceptions fits a sale to an unaffiliated strategic buyer, except a unanimous Board approval under §4.1(d), which is impractical. The Company ROFR (under both agreements), the Investor ROFR and the co-sale right all have to run or be waived.', bold_lead='Anand Common (2,000,000 sh.): fully covered.')
numbered(' Preferred Stock is expressly carved out of “Key Holder Shares” (§1.1), the Investor ROFR (§2.2(a)) and the co-sale right (§3.1). Cascade is an Investor, not a Key Holder, so no Transfer Notice or co-sale is required under that agreement. The shares remain subject to Voting Agreement Article 5 (joinder; void if non-compliant), IRA §2.12 (legend, stop-transfer, opinion of counsel) and the IRA §2.10 registration-rights assignment. We have not reviewed the Restated Certificate or the Series B and Series C purchase agreements, which could impose additional restrictions.', bold_lead='Cascade Series B (1,500,000 sh.): outside the ROFR/Co-Sale Agreement, but not free.')
numbered(' Under the ROFR/Co-Sale and FSPA timelines, a compliant Transfer Notice delivered February 3, 2025 produces an earliest unwaived closing in the week of April 14, 2025. A March 31 closing would have required a notice by January 30. The term sheet’s binding exclusivity expires March 11, before any realistic closing date.', bold_lead='The March 31 closing target is not achievable without waivers.')
numbered(' If all three Major Investors (Cascade, Helix, Northbridge) elect to co-sale, they can take roughly 1,839,000 of Anand’s 2,000,000 shares. Arcline would then buy mostly Series A/B/C Preferred at $16.00, which the term sheet does not contemplate. The Investors also hold a pro-rata right to buy all of Anand’s Common at $16.00. That price is about 13.5% below the $18.50 Series C price that Helix and Northbridge paid, so exercise is economically attractive to them.', bold_lead='Co-sale and Investor ROFR are the largest deal risk.')
numbered(' Depending on the document, a non-compliant transfer is void (VA §§5.1(b), 7.2; FSPA §4.5), voidable at the Company’s option (ROFR/Co-Sale §4.2), and exposed to an Investor put at the same price (§3.2) and to injunction without bond (§3.4). For Arcline, that is title risk. For the Company, it is a stop-transfer obligation it cannot waive unilaterally.', bold_lead='Non-compliance is serious and the remedies are inconsistent.')
numbered(' (a) Obtain Arcline’s written consent to disclosure and its acknowledgment of the ROFR rights before any notice goes out. (b) Have Anand’s counsel deliver one combined Transfer Notice under the ROFR/Co-Sale Agreement and the FSPA, with the near-final purchase agreement attached, on a date the Board selects. (c) In parallel, request a waiver package from the Company, Dr. Matsuda (who alone holds 52.9% of Key Holder Shares), and each Major Investor. (d) Do not countersign the term sheet’s Company acknowledgment until the confidentiality and no-shop conflicts are fixed. (e) Extend exclusivity. (f) Collect the documents listed in Part X.', bold_lead='Recommended path.')

# ---------- II. DOCUMENTS ----------
doc.add_heading('II. Documents Reviewed and Gaps', level=1)
table(
    ['Document', 'Date', 'Relevance / observations'],
    [
        ['Amended and Restated Right of First Refusal and Co-Sale Agreement (“ROFR/Co-Sale”)', 'Mar. 1, 2024', 'Governs Key Holder Shares (Common held by Matsuda and Anand). Investor ROFR and co-sale for Major Investors. Exhibit A lists Investors; Exhibit B lists Key Holders (Matsuda 4.5M; Anand 4.0M Common).'],
        ['Founder Stock Purchase Agreement, Rajiv Anand (“Anand FSPA”), with First Amendment', 'Mar. 14, 2018; First Amendment Apr. 22, 2019', 'Company ROFR on all Transfers; First Amendment extends the Company ROFR exercise period to 60 days after cessation of Service, regardless of when that occurred. Shares fully vested Mar. 14, 2022.'],
        ['Founder Stock Purchase Agreement, Dr. Elaine Matsuda (“Matsuda FSPA”), with Amendment No. 1', 'Mar. 14, 2018; Amendment Apr. 22, 2019', 'Comparison only. Not selling. 30-day Company ROFR; no 60-day extension.'],
        ['Amended and Restated Investors’ Rights Agreement (“IRA”)', 'Mar. 1, 2024', 'Major Investor definition; legends and stop-transfer (§2.12); registration-rights assignment (§2.10); information rights and confidentiality (§§3.1–3.5); joinder (§6.9).'],
        ['Amended and Restated Voting Agreement (“VA”)', 'Mar. 1, 2024', 'Transfer definition (§1.15); joinder and void rule (Art. 5); drag-along (Art. 4); board composition (§2.1); spousal consent (§9.12).'],
        ['Arcline non-binding term sheet, with Exhibit A cap table (“Term Sheet”)', 'Jan. 10, 2025', 'Price $16.00 for all 3.5M shares; 10% cash escrow; 12-month survival; exclusivity through Mar. 11, 2025 (binding); Company acknowledgment block (§§3, 7, 8). Unsigned.'],
        ['Kowalski/Chen email chain (assignment)', 'Jan. 27, 2025', 'Scope; the five-part assignment; March 31 target; notices not yet sent to Helix or Northbridge.'],
    ],
    [2.1, 1.1, 3.3])

para('Not in the binder and needed before we can give a clean view:', bold_lead=None)
bullet(' The Seventh Amended and Restated Certificate of Incorporation (VA §1.1). It may contain a Company ROFR on Preferred, Series B protective provisions, a competitor-transfer restriction, or conversion and liquidation terms that affect Arcline.', bold_lead='Restated Certificate.')
bullet(' Series B SPA (Nov. 8, 2021) and Series C SPA (Mar. 1, 2024). These may contain transfer covenants or ROFRs on Preferred, and Series C may contain consent rights over a transfer to a strategic buyer.', bold_lead='Financing documents.')
bullet(' 2019 and 2021 ROFR, IRA and VA agreements. The 2024 agreements supersede them (ROFR/Co-Sale §6.7; IRA §6.8; VA §9.6), but we should confirm that nothing survives.', bold_lead='Prior agreements.')
bullet(' Annex A-1 to the ROFR/Co-Sale and Schedule A-1 to the IRA. Without these we cannot identify all “each Investor” notice recipients (about 2.2M Series A angel shares and 625,000 Series B pro-rata shares).', bold_lead='Investor schedules.')
bullet(' Every agreement in the binder shows blank signature lines. The Anand and Matsuda FSPAs also refer to documents dated after their stated execution dates (see Part V.F, item 10). We need executed copies and the original 2018 FSPAs.', bold_lead='Executed versions.')
bullet(' Anand’s marital status and any spousal consent (VA §9.12); his current address (see Part V.F); FSPA escrow release and §83(b) records; any option, award or restricted-stock agreement; the 2018 Equity Incentive Plan; board minutes approving prior transfers or waivers; Arcline’s ownership and any existing Pinnacle holdings; and the escrow agreement draft.', bold_lead='Other items.')

# ---------- III. TRANSACTION ----------
doc.add_heading('III. Transaction Summary and Capitalization', level=1)
table(
    ['Seller', 'Shares', 'Class', 'Price', 'Consideration', '10% cash escrow', 'Pre-sale ownership (of 36.3M out)'],
    [
        ['Rajiv Anand (co-founder; CEO to June 30, 2023)', '2,000,000', 'Common', '$16.00', '$32,000,000', '$3,200,000', 'Total 4.0M Common (11.0%); 2.0M remain after sale'],
        ['Cascade Ventures Fund III, LP', '1,500,000', 'Series B Preferred', '$16.00', '$24,000,000', '$2,400,000', 'Total 11.1M Preferred (30.6%): 9.6M Series A plus 1.5M Series B'],
        ['**Total**', '**3,500,000**', '', '', '**$56,000,000**', '**$5,600,000**', 'Arcline post-closing: 3.5M (about 9.6% of 36.3M outstanding)'],
    ],
    [1.55, 0.7, 0.85, 0.6, 0.95, 0.85, 1.6])
para('Price context. The $16.00 price is about 3.3x the $4.85 Common 409A value (Bayside, Sept. 15, 2024) and about 13.5% below the $18.50 Series C price. The Series C figure is confirmed by the Term Sheet and by arithmetic: 5,400,000 × $18.50 = $99.9M, which matches the stated raise. The ROFR/Co-Sale recital’s “$2.50 per share” is wrong (see Part V.F).', size=9.5)
para('Capitalization check. The Exhibit A and Schedule totals tie out: Common 10,250,000; Series A 12,150,000; Series B 8,500,000; Series C 5,400,000; total 36,300,000. Two items need confirmation. First, the Term Sheet labels 1,750,000 shares as an “Employee Option Pool” within outstanding Common, while ROFR/Co-Sale Exhibit B note 2 describes them as issued shares. Second, Cascade’s 1,500,000 Series B shares sit inside the 2,125,000 “Existing Series A investors” line in the Term Sheet and the VA, and inside the 625,000 pro-rata line in the IRA and ROFR/Co-Sale. Those two lines are consistent with each other (1.5M + 0.625M = 2.125M), so the tie-out holds, but the labels differ.', size=9.5)

# ---------- IV. CATALOG ----------
doc.add_heading('IV. Catalog of Transfer Restrictions', level=1)
para('“Applies” means the provision reaches the shares as drafted. The Anand column refers to the 2,000,000 Common shares offered. The Cascade column refers to the 1,500,000 Series B shares.', size=9.5)
table(
    ['Source', 'Provision', 'Anand Common', 'Cascade Series B', 'Remedy / note'],
    [
        ['ROFR/Co-Sale §2.1', 'Company ROFR; Transfer Notice ≥45 days before closing; Company has 30 days; may buy all or part', 'Applies', 'Does not apply', 'Notice must include §2.1(a)(i)–(vi) items and a copy of the Term Sheet/SPA. Noncompliant notice does not start the clock.'],
        ['ROFR/Co-Sale §2.2', 'Investor ROFR for Major Investors; days 31–45; pro rata with over-allotment', 'Applies', 'Does not apply', 'Investors may buy all 2.0M at $16.00.'],
        ['ROFR/Co-Sale §3.1–3.4', 'Co-sale for Major Investors; days 46–60; pro-rata formula; buyer must buy co-sold shares; put right; injunction', 'Applies', 'Does not apply', 'Put right exercisable within 30 days of awareness. Specific performance without bond.'],
        ['ROFR/Co-Sale §4.1–4.2', 'Exclusive list of Permitted Transfers; (d) requires unanimous Board approval; conditions include joinder', 'No exemption available', 'N/A', 'Noncompliant transfer voidable at Company option (§4.2, final para).'],
        ['ROFR/Co-Sale §5.1–5.2', 'Legend; stop-transfer instructions to Granite Trust; Key Holder may not instruct the agent to register a noncompliant transfer', 'Applies', 'Does not apply (not Key Holder Shares)', 'Instruction is void.'],
        ['ROFR/Co-Sale §6.9', 'Joinder for any person acquiring Key Holder Shares or Preferred; Company may not register until joinder', 'Applies (Exh. C)', 'Joinder “may” be required (Exh. D); recommended', 'Arcline should join as an Investor in any case.'],
        ['Anand FSPA §4.1–4.2 (as amended 2019)', 'Company ROFR for all Transfers, including beneficial or economic interests; 60 days after cessation of Service; all but not less than all; completion within 90 days after the period', 'Applies', 'N/A (Cascade not a party)', 'Transfer Notice is a binding offer to the Company. The 60-day period is the binding constraint on closing.'],
        ['Anand FSPA §4.5 (as amended)', 'Joinder to FSPA, ROFR/Co-Sale, VA and other stockholder agreements; “in form satisfactory to the Company”; applies to all Transfers', 'Applies', 'N/A', 'Noncompliant transfer void ab initio. Company need not recognize.'],
        ['Anand FSPA §6, §9.9', 'Legends (§6.1–6.2); removal only on opinion (§6.3); Company need not process a transfer unless conditions are met to its reasonable satisfaction', 'Applies', 'N/A', 'Gives the Company discretion over the transfer agent instruction.'],
        ['VA §5.1 (joinder; void)', 'No Transfer unless transferee executes joinder before or simultaneous with the Transfer; noncompliant Transfer void; Company may not register', 'Applies', 'Applies', 'VA §7.2: void ab initio; purchaser not treated as holder for any purpose.'],
        ['VA §5.2 (permitted transfers)', 'Enumerated transfers without consent; (f) Board plus majority Preferred approval', 'None applies', 'None applies', 'Joinder still required. Does not displace ROFR/Co-Sale or FSPA.'],
        ['VA §1.15, §5.3 (breadth of “Transfer”)', 'Includes escrow deposit, lien, pledge, and “any assignment of rights to receive Shares”', 'Applies', 'Applies', 'Escrow must be cash-only. No share pledge or holdback. See Part V.B(7).'],
        ['VA Art. 2, 3, 4', 'Board-designation voting; vote to increase authorized shares; drag-along; irrevocable proxy to Company (§2.4)', 'Binds Arcline after joinder', 'Binds Arcline after joinder', 'Drag applies only to an Approved Sale; this sale is not one.'],
        ['IRA §2.12(a)–(d)', 'Legends on Preferred and Key Holder Common; stop-transfer; Company will not remove legends without opinion', 'Applies (Common held by Key Holders)', 'Applies (Preferred)', 'Opinion must be “reasonably satisfactory” to the Company and the transfer agent.'],
        ['IRA §2.10', 'Assignment of registration rights to a transferee of ≥500,000 shares; written notice within 30 days; joinder', 'Applies (Common is Registrable)', 'Applies (Series B conversion shares are Registrable)', 'Registrable Securities exclude shares sold without a rights assignment. The SPA must assign expressly.'],
        ['IRA §3.3(iii)', 'Disclosure of Company information to a prospective purchaser only under an NDA reasonably satisfactory to the Company, before disclosure', 'N/A', 'Applies to Cascade', 'Cascade cannot share Company information with Arcline until an NDA is in place.'],
        ['IRA §2.4(f), §3.5', 'Preemptive and information rights personal to Major Investors; transfer only to Affiliates or to a transferee that independently qualifies', 'N/A', 'Applies', 'Arcline qualifies on its own (1.5M ≥ 1.0M Preferred).'],
        ['Restated Certificate; Series B/C SPAs', 'Not reviewed', 'Unknown', 'Unknown', 'Gating item. See Part X.'],
        ['Federal and state securities laws', 'Securities Act §5; restricted securities; Massachusetts and Minnesota (Arcline) blue sky', 'Applies', 'Applies', 'See Part V.H.'],
    ],
    [1.05, 1.9, 0.9, 1.0, 1.65], font=8)

# ---------- V. ANALYSIS ----------
doc.add_heading('V. Analysis', level=1)

doc.add_heading('A. Which shares the ROFR/Co-Sale Agreement covers', level=2)
para('The ROFR/Co-Sale Agreement applies only to “Key Holder Shares,” defined as Common Stock held by a Key Holder (and Common issuable on conversion of Equity Securities held by a Key Holder), expressly excluding “any shares of Preferred Stock held by such Key Holder in his, her, or its capacity as an Investor or otherwise, regardless of whether such shares of Preferred Stock are convertible” (§1.1, clause (a)). The Agreement repeats the point three times. §2.2(a) states that the Investor ROFR “does not extend to any Transfer of shares of Preferred Stock.” §3.1 states that “A Transfer of Preferred Stock does not trigger the Co-Sale Right.” Exhibit A note 3 makes the same point for Dr. Matsuda’s Series A.')
bullet(' 2,000,000 of Anand’s 4,000,000 Common are Key Holder Shares and are covered. The remaining 2,000,000 stay covered after closing.', bold_lead='Anand:')
bullet(' 1,500,000 Series B Preferred are not Key Holder Shares. Cascade is an Investor, not a Key Holder, so its Preferred is outside §§2 and 3. Helix and Northbridge have no ROFR or co-sale right on Cascade’s Series B under this Agreement, and this sale does not trigger Cascade’s own co-sale or ROFR obligations.', bold_lead='Cascade:')
bullet(' Dr. Matsuda is a Key Holder, but she is not a Major Investor (Exhibit A note 4, under 1,000,000 Preferred). She therefore has no Investor ROFR or co-sale right in Anand’s sale, and her 350,000 Series A are excluded.', bold_lead='Matsuda:')
para('Two caveats on the Cascade analysis. First, §6.9 says a person acquiring Preferred “may become” a party and gives the Company power to refuse registration pending joinder. Arcline should sign the Exhibit D Investor joinder in any case, so there is no argument later about its status. Second, the carve-out holds only as to the ROFR/Co-Sale Agreement. A Company ROFR or consent right on Preferred could exist in the Restated Certificate or the Series B/C documents, and we have not seen them.')

doc.add_heading('B. Anand Common: the ROFR/Co-Sale process and the FSPA overlay', level=2)
para('(1) Transfer Notice. Anand must deliver the Transfer Notice to the Company and to each Investor (not only to Major Investors). That includes Cascade, Helix, Northbridge, Dr. Matsuda (as an Investor), and the angel and Series B pro-rata holders on Annex A-1. Under §2.1(a), the notice must include the proposed transferee’s name and address and TIN, the class and number of shares, price and aggregate consideration, all other material terms, the closing date, a statement that Arcline has been informed of the rights and has agreed to buy subject to them, and an irrevocable offer. It must attach a complete copy of the term sheet or purchase agreement. A deficient notice does not start the 45-day clock. Anand, not the Company, must deliver the notice; Company counsel can prepare the form and check it.')
para('(2) Timeline. The sequence runs as follows, with D equal to the date a compliant notice is received. The Company has 30 days (D+30). Investors have days 31–45 (§2.2(b)). Co-sale elections are due within 15 days after the Investor period ends, so days 46–60 (§3.1). The transfer must complete within 90 days after the co-sale period ends (§2.3(ii)). The minimum notice period is 45 days before the proposed closing (§2.1(a)). Section 3.1 also requires participating Investors to deliver certificates and a power of attorney five business days before closing. Read together, closing cannot occur before the co-sale window closes at D+60 without a waiver.')
para('(3) The FSPA overlay. The First Amendment to the Anand FSPA (Apr. 22, 2019, §1) provides that after Service ceases, the Company ROFR exercise period is 60 days after receipt of the Transfer Notice. The amendment applies “regardless of when such cessation occurred.” Service ended June 30, 2023, so the 60-day period applies. The FSPA ROFR is all-or-none. It also runs independently of the ROFR/Co-Sale Agreement, and both documents say so (FSPA §4.2; First Amendment §1; ROFR/Co-Sale §2.1(b), final paragraph, and §6.7). A transfer also must complete within 90 days after the FSPA period ends (FSPA §4.2). The FSPA period therefore controls the earliest closing date.')
para('Correction to the assignment email. The 60-day extension was not negotiated in connection with the 2023 departure. It was adopted in the April 2019 First Amendment at the Series A closing, and it applies to any notice given after service ends, whenever that occurred. The email is right that the modification was made at Series A. The file should reflect that the extension is not tied to the departure.', italic=True, size=9.5)
para('(4) Conflict-of-rules point. FSPA §9.1 provides that, in a conflict with the ROFR/Co-Sale Agreement, “the provisions of such other agreement shall control.” Anand could argue that the 30-day ROFR/Co-Sale period displaces the 60-day FSPA period. We think that argument is weak. The two rights are cumulative rather than conflicting. The First Amendment (§3) controls over the original FSPA. ROFR/Co-Sale §6.7 preserves Individual Equity Agreements. Both agreements require independent satisfaction. The Company should plan on the 60-day period and not rely on the argument in either direction.')
para('(5) All-or-none versus partial. Under the ROFR/Co-Sale Agreement, the Company may buy part of the offered shares (§2.1(b)). Under the FSPA, it must buy all or none (§4.2). If the Board wants to buy only part, it must buy all 2.0M under the FSPA or waive the FSPA right.')
para('(6) Price and terms are locked. Any sale must be at no less than $16.00, on terms “no more favorable to the Proposed Transferee” than the notice (ROFR/Co-Sale §2.3(i); FSPA §4.2). Any post-notice change that improves Arcline’s position, such as a lower escrow, narrower indemnity, or an added condition, could restart the process. The notice should therefore attach a near-final SPA, and the parties should agree on changes before notice goes out.')
para('(7) Escrow and pledge. The Term Sheet escrow is cash only and no shares are deposited (§4, Mechanics). That matters because VA §1.15 treats any escrow deposit of Shares, lien, or “assignment of rights to receive Shares” as a Transfer, and VA §5.3 applies the same rule to holdback security. Any change to a share-based holdback would convert the escrow into a further Transfer requiring joinder by the escrow agent. Separately, we think the SPA should not be signed in a way that creates a binding present assignment of rights to receive shares before the notice runs. FSPA §4.1 defines “Transfer” to include any “beneficial interest, economic interest, or voting interest.” The safer course is to deliver the notice before signing, and to state that no transfer occurs until closing.')
para('(8) Irrevocable offer. The notice is an irrevocable offer to the Company and the Investors (§2.1(a)(vi)). If the Company or an Investor exercises, Anand must sell to them at $16.00, and Arcline will not get the shares. The purchase agreement must address this with a termination right and an expense or break-fee mechanic.')
para('(9) Co-sale buyer obligation. If the buyer refuses to purchase co-sold shares, the Key Holder “shall not consummate the Proposed Transfer unless [he] first purchases such shares” himself (§3.1). Anand has no apparent means to fund roughly $16.00 per co-sold share. Arcline must confirm in writing that it will buy any co-sold shares.')
para('(10) Investor put right. If the transfer closes without observing the co-sale right, each Investor may, within 30 days of learning of it, require Anand to buy the shares it would have sold, at the same price (§3.2). Specific performance and injunction are available without bond (§3.4). This is Anand’s exposure, but it creates title and timing risk for Arcline and a dispute with Investors that the Company will have to referee.')
para('(11) Joinders. Before completion, Arcline must sign (a) the ROFR/Co-Sale Exhibit C Key Holder joinder (§2.3(iii)); (b) the VA joinder (§2.3(iv); VA §5.1); (c) the FSPA §4.5 joinder in a form satisfactory to the Company; and (d) for its Preferred, the IRA §6.9 joinder and the ROFR/Co-Sale Exhibit D joinder. The Company may not register the transfer until the joinders are in hand.')
para('(12) Company exposure. The Company must not register a noncompliant transfer (ROFR/Co-Sale §5.2; FSPA §9.9; VA §5.1(b)). If it does, it risks claims by Investors and inconsistent positions with the Investors and the transfer agent. The Board should decide the ROFR questions on a documented record.')

doc.add_heading('C. Unanimous Board approval under ROFR/Co-Sale §4.1(d)', level=2)
para('Board approval under §4.1(d) would make the sale a Permitted Transfer. That would eliminate the Investor ROFR and co-sale right for the Anand Common (§§2–3 do not apply to Permitted Transfers). The provision requires approval “unanimously by all members of the Board … then in office.” Based on VA §2.1, four directors appear to be in office (Whitford, Calloway, Sato, and Matsuda), with two seats vacant. We should confirm. Each director would then hold a veto. Mr. Whitford is Cascade’s managing partner and Cascade is a seller. Ms. Calloway and Mr. Sato represent Investors that would benefit from the ROFR. Even with a unanimous vote, the FSPA §4.2 Company ROFR would remain and needs a separate written waiver (FSPA §9.2), and the joinders would still be required. We do not recommend relying on this route.')

doc.add_heading('D. Cascade Series B: what applies and what does not', level=2)
bullet(' Not triggered. Cascade is not a Key Holder, and Preferred is excluded. No Transfer Notice or co-sale is required under the ROFR/Co-Sale Agreement, subject to the caveats in Part V.A.', bold_lead='ROFR/co-sale.')
bullet(' The Voting Agreement applies. Cascade must cause Arcline to sign the VA Exhibit A joinder before or simultaneously with the transfer (§5.1(a), (c)). A noncompliant transfer is void (§5.1(b)). The VA §5.2 enumerated permitted transfers do not cover a sale to Arcline.', bold_lead='Voting Agreement joinder.')
bullet(' IRA §2.12 requires the legend on the Preferred and a stop-transfer instruction. The Company may not remove the legend or direct the transfer agent to register the transfer without an opinion of counsel “reasonably satisfactory” to the Company and Granite Trust that the transfer is exempt (§2.12(c)).', bold_lead='Legend, stop-transfer and opinion.')
bullet(' Cascade keeps 9.6M Series A, so it remains a Major Investor (≥1,000,000 Preferred under the aggregate test) and keeps its Cascade Director seat (VA §2.1(a), ≥3,000,000 Series A), its information rights, and its preemptive rights. Those rights stay with Cascade and do not pass to Arcline.', bold_lead='Cascade keeps its rights.')
bullet(' Arcline holds 1,500,000 Preferred, so it qualifies as a Major Investor on its own (IRA §1.1; §3.5). It does not inherit Cascade’s Board seat or Cascade’s personal rights. Registration rights pass only if the SPA assigns them under IRA §2.10. Under §2.10(a)(iv), a transferee of at least 500,000 shares qualifies, but it must give the Company written notice within 30 days and sign the joinder. If the assignment is not included, the Series B shares lose their registration rights (the “Registrable Securities” definition excludes shares sold without an assignment).', bold_lead='Arcline’s status.')
bullet(' Cascade may not share Company information with Arcline until Arcline has signed an NDA reasonably satisfactory to the Company (IRA §3.3(iii)). Term Sheet §7(b) also requires the Company to give Arcline diligence access, which should be routed through a Company-controlled data room under an NDA and clean-team protocol.', bold_lead='Information.')
bullet(' We have not seen the Restated Certificate or the Series B/C documents. The Series B protective provisions, any Company ROFR on Preferred, and any competitor restriction could each change this analysis. Those documents must be reviewed before the Company confirms that the Cascade tranche is clear.', bold_lead='Charter and financing documents.')

doc.add_heading('E. Co-sale and Investor ROFR scenarios', level=2)
para('The ROFR/Co-Sale Agreement’s formula is: each Participating Investor may sell (its as-converted Common ÷ (all Participating Investors’ as-converted Common + the Key Holder’s offered shares)) × Unsold Shares (§3.1). Investor holdings are counted as-converted at 1:1 (Exhibit A; §3.3). The figures below assume the 2,000,000 offered shares and the Exhibit A holdings: Cascade 11,100,000; Helix 7,575,000; Northbridge 4,200,000. Each scenario assumes the Company does not buy.')
table(
    ['Scenario', 'Investor outcome (shares)', 'Anand shares remaining', 'What Arcline receives'],
    [
        ['1. No Company or Investor action', 'None', '2,000,000', '2,000,000 Common at $16.00, plus 1,500,000 Series B. Matches the Term Sheet.'],
        ['2. Investor ROFR exercised pro rata on Common (all three)', 'Cascade 970,492; Helix 662,295; Northbridge 367,213 (buy Common at $16.00)', '0', 'No Common. Only the 1,500,000 Series B. Deal economics change materially.'],
        ['3. All three Major Investors co-sell', 'Cascade 892,462; Helix 609,045; Northbridge 337,688 (total 1,839,195, sold as Preferred)', '160,805', 'About 160,805 Common plus about 1,839,195 Preferred (Series A, B and C) at $16.00. Any Series C sold would be priced at $16.00, a 13.5% discount to its issue price.'],
        ['4. Cascade alone co-sells', 'Cascade 1,694,656', '305,344', 'About 305,344 Common plus 1,694,656 Cascade Preferred (series to be determined) at $16.00, in addition to the 1,500,000 Series B.'],
        ['5. Company buys all 2.0M under the ROFR/Co-Sale Agreement and the FSPA', 'Company purchases $32,000,000', '0', 'No Common. Unlikely given the Company’s cash position and the price. Confirm.'],
    ],
    [1.7, 2.0, 1.0, 1.8])
para('Two points follow. First, Arcline’s dollar commitment does not change under co-sale, but its security mix does. Arcline would acquire Series A and C shares at $16.00 that the Term Sheet did not price. Second, the Investors (not just Cascade) have a real economic incentive to exercise. The $16.00 Common price is well below the Series C price they paid, and the ROFR is a free option on Anand’s shares. The Company should expect the Investors to take a position early.')

doc.add_heading('F. Conflicts, overlaps and drafting inconsistencies', level=2)
table(
    ['#', 'Issue', 'Provisions', 'Analysis and recommendation'],
    [
        ['1', 'Company ROFR runs 30 days (ROFR/Co-Sale) and 60 days (FSPA); all-or-none under the FSPA but partial under ROFR/Co-Sale', 'ROFR/Co-Sale §2.1(b); FSPA §4.2; First Am. §1', 'Cumulative. Plan on 60 days. The Board must decide whether to buy all 2.0M under the FSPA or waive it in writing (FSPA §9.2).'],
        ['2', 'FSPA §9.1 says the other agreement controls on conflict; ROFR/Co-Sale §6.7 preserves Individual Equity Agreements', 'FSPA §9.1; First Am. §3; ROFR/Co-Sale §§2.1(b), 6.7', 'Anand may argue the shorter period controls. Expect a dispute. Obtain an express FSPA waiver if the Board wants certainty.'],
        ['3', 'Remedies are inconsistent: void (VA §5.1(b), §7.2; FSPA §4.5), voidable (ROFR/Co-Sale §4.2), put (§3.2) and injunction (§3.4)', 'As listed', 'Assume the most severe rule would be applied. Treat the transfer as void if any joinder or notice is missing. Build the title and closing conditions around that.'],
        ['4', 'VA §5.1 imposes a joinder condition but no consent requirement; VA §5.2 says enumerated transfers are permitted “without the prior written consent of the Company or any other Stockholder,” which implies consent is otherwise required', 'VA §§5.1, 5.2', 'Ambiguous. Read §5.1 as joinder-only, but obtain a Company and Investor consent as belt-and-suspenders in the waiver package.'],
        ['5', 'ROFR/Co-Sale §4.1(d) requires unanimous Board approval; VA §5.2(f) permits Board plus majority-Preferred approval', 'ROFR/Co-Sale §4.1 (final paragraph); VA §5.2(f)', 'VA §5.2(f) does not displace ROFR/Co-Sale. The ROFR/Co-Sale says there is “no general carve-out” for majority-Investor consent. Do not rely on VA §5.2(f).'],
        ['6', 'Co-sale of Preferred: §3.1 says co-sale does not extend to Preferred, but the formula lets Investors sell as-converted shares, which are Preferred', 'ROFR/Co-Sale §§3.1, 3.3', 'Ambiguous. The better reading is that Investors sell Preferred (or convert and sell Common) in the Anand deal. Resolve in the waiver package or by written clarification from the Company and Investors.'],
        ['7', 'Dispute forum: IRA §6.12 requires AAA arbitration in Boston; ROFR/Co-Sale §6.4 and VA §9.4 require Delaware Chancery', 'IRA §6.12; ROFR/Co-Sale §6.4; VA §9.4', 'Disputes about the same transfer could split. Flag for the Company and Arcline.'],
        ['8', 'Term Sheet §4 says shares are delivered “free and clear of all … restrictions”; Term Sheet §5(a), (e) carve out securities laws and stockholder agreements', 'Term Sheet §§4, 5', 'Internal inconsistency. Conform to the carve-out version.'],
        ['9', 'Term Sheet §8 confidentiality and §9 no-shop are binding (§11). Disclosure to the Company Board is allowed, but disclosure to Investors and the ROFR process is not. A Company acknowledgment would bind the Company to §8', 'Term Sheet §§8, 9, 11', 'ROFR notices and Investor communications need an express carve-out. Do not countersign until the carve-out is in. Arcline must consent to disclosure to Helix, Northbridge, the angels and Dr. Matsuda.'],
        ['10', 'Anachronisms: the 2018 Anand and Matsuda FSPAs refer to the 2024 ROFR/Co-Sale and VA (and, in Anand’s case, the 2019 First Amendment)', 'Anand FSPA §§4.2, 4.5, 6.2, 9.2; Matsuda FSPA §1, §9.2', 'The binder copies appear to be conformed or later-revised copies. Obtain originals and confirm which text was executed when.'],
        ['11', 'Series C price: ROFR/Co-Sale recital says $2.50 per share; Term Sheet says $18.50 and the raise amount ties to $18.50', 'ROFR/Co-Sale recitals; Term Sheet §2', 'Recital error. $18.50 is confirmed. Correct by amendment (ROFR/Co-Sale §6.2) at the next opportunity, or confirm the Series C SPA controls.'],
        ['12', 'Addresses and notices: Anand is at 47 Elm Street (FSPA) and 72 Holland Street (ROFR/Co-Sale); VA shows “on file.” Company notice email is legal@ (ROFR/Co-Sale) and ceo@ (IRA, VA). A&L is at 200 Clarendon Street in the agreements and Term Sheet, and 300 Berkeley Street in the email signature', 'FSPA §9.5; ROFR/Co-Sale §6.5; IRA §6.5; VA §9.2; Term Sheet §8', 'Serve notices by hand or overnight courier to every address on file, and by email with confirmation of receipt. Confirm the current addresses.'],
        ['13', 'Officer titles: Dr. Matsuda is “Chief Executive Officer” in the 2024 signature blocks, but “Chief Scientific Officer and Director” in the Term Sheet', 'ROFR/Co-Sale, IRA, VA signature pages; Term Sheet', 'Confirm the current CEO before Company signatures and the notice address. Matters for the Company waiver.'],
        ['14', 'Exclusivity (Term Sheet §9) expires March 11, 2025; signing targeted February 15; closing targeted March 31', 'Term Sheet §§3, 9', 'The exclusivity period expires before any realistic closing. Extend it to at least the outside date.'],
        ['15', 'Anand’s representation that no spousal consent is required (Term Sheet §5(d)) versus VA §9.12, which requires a spousal consent if a Key Holder was married on March 1, 2024', 'Term Sheet §5(d); VA §9.12, Exh. B', 'Unknown marital status. Obtain a spousal consent if applicable, or revise the representation.'],
    ],
    [0.3, 2.0, 1.55, 2.65], font=8)

doc.add_heading('G. Exceptions and carve-outs', level=2)
table(
    ['Exception', 'Source', 'Available here?', 'Comment'],
    [
        ['Transfer to immediate family, family trust or family entity', 'ROFR/Co-Sale §4.1(a)–(b)', 'No', 'Arcline is unrelated.'],
        ['Transfer by an entity to an Affiliate', 'ROFR/Co-Sale §4.1(c)', 'No (for Cascade’s sale)', 'Anand is an individual. Cascade’s sale is outside §§2–3 for the reasons above. Relevant to Arcline’s later transfers (see Part VIII).'],
        ['Unanimous Board approval', 'ROFR/Co-Sale §4.1(d)', 'Theoretically; not practical', 'See Part V.C.'],
        ['Company’s exercise of a repurchase option, ROFR or similar right', 'ROFR/Co-Sale §4.1(e)', 'No', 'Applies only to a transfer to the Company.'],
        ['Investor-level permitted transfers (partnership, LLC, corporate affiliate)', 'VA §5.2(a)–(d)', 'No (for Cascade’s sale)', 'Cascade is selling to a third party. Arcline may use these after closing (Part VIII).'],
        ['Board plus majority-Preferred approval', 'VA §5.2(f)', 'Available for the VA only', 'Does not displace the ROFR/Co-Sale or FSPA process. Consider only as part of the waiver package.'],
        ['Repurchase option on unvested shares', 'FSPA §3', 'No (lapsed)', 'All 4,000,000 shares vested by Mar. 14, 2022. The 90-day repurchase window after the June 30, 2023 departure ended Sept. 28, 2023. Confirm no unvested shares and no escrow remains. If any certificates are still held by the Secretary, release them.'],
        ['Written waiver or amendment', 'ROFR/Co-Sale §6.2; VA §9.1; FSPA §9.2; IRA §6.6', 'Yes, with the required signatories', 'See Part V.H. This is the realistic path to a March–April closing.'],
        ['Securities-law exemption (non-contractual)', 'Securities Act §4(a)(1)/(a)(1½), §4(a)(7), Rule 144', 'Yes, subject to analysis', 'Not a contract exception. See Part V.I.'],
    ],
    [1.8, 1.4, 1.2, 2.1], font=8)
para('Neither the Anand sale nor the Cascade sale is a Deemed Liquidation Event (3.5M shares, about 9.6% of the outstanding stock, do not involve a merger or sale of substantially all assets). The VA Article 4 drag-along therefore does not apply. Note that VA §4.3(d) would use a 15% threshold for escrow and indemnity in a future Approved Sale.', size=9.5)

doc.add_heading('H. Waiver and amendment pathways', level=2)
para('Each agreement can be waived by written instrument, but the signatories differ. The Company is a party to each and must sign.')
table(
    ['Agreement', 'Required signatories', 'Practical application here'],
    [
        ['ROFR/Co-Sale §6.2', 'Company; Key Holders holding a majority of Key Holder Shares; Investors holding a majority of Preferred (as-converted). An adversely and disproportionately affected party must also consent.', 'Dr. Matsuda holds 4,500,000 of 8,500,000 Key Holder Shares (52.9%), so she alone can supply the Key Holder majority. Preferred majority is more than 13,025,000 of 26,050,000. Cascade (11.1M) plus Helix (7.575M) is enough. Helix plus Northbridge (11.775M) is not. Each Major Investor should sign, because a waiver of its own co-sale right is likely disproportionate to it.'],
        ['VA §9.1', 'Company; majority of Shares held by Investors; majority of Shares held by Key Holders', 'Same practical analysis. Also needed to waive the Article 5 joinder, although we think the joinder should simply be signed.'],
        ['FSPA §9.2', 'Company and Founder in writing', 'Company waiver of the 60-day FSPA ROFR must be authorized by the Board. Anand signs as the other party.'],
        ['IRA §6.6', 'Company; majority of Registrable Securities (for registration rights); majority of Preferred (for information and covenants)', 'Not generally needed for the transfer. Needed only if the registration-rights assignment or information rights are to be modified for Arcline.'],
    ],
    [1.3, 2.4, 2.8], font=8)
para('Governance point. Dr. Matsuda’s decision as a Key Holder is separate from her duties as a director and officer. The Company waiver must be approved by the Board, and Mr. Whitford should recuse. The Company’s counsel should advise the Board in writing on the decision and the basis for it.')

doc.add_heading('I. Securities law analysis', level=2)
bullet(' The shares were issued in private transactions and bear legends. The sale requires an exemption from Securities Act §5. The Company should not be a party to any offering, and no general solicitation may be used.', bold_lead='Starting point.')
bullet(' A private, negotiated sale by a non-issuer, non-underwriter holder to one accredited buyer for investment is typically analyzed under Securities Act §4(a)(1), together with the private-resale principles often labeled §4(a)(1½). That is the right primary path, and it should be supported by (i) Arcline’s accredited-investor and investment-intent representations (Term Sheet §5(b)–(d)); (ii) confirmation that neither seller is an underwriter (no purchase with a view to distribution); (iii) no general solicitation; and (iv) disclosure to Arcline sufficient for it to make an informed decision.', bold_lead='Primary exemption (§4(a)(1) / §4(a)(1½)).')
bullet(' §4(a)(7) is an alternative for a private resale by a non-issuer. It requires delivery of specified issuer information (broadly the Rule 144A(d)(4) information) to the buyer. Because the Company is not an Exchange Act reporting company, the information requirement is practical. We recommend delivering the information package to Arcline to support the opinion, and treating §4(a)(7) as a belt-and-suspenders basis.', bold_lead='Alternative (§4(a)(7)).')
bullet(' Rule 144 is a safe harbor for any resale, including a private one. The one-year holding period is satisfied for both sellers (acquired 2018 and 2021). If Anand is not an affiliate, Rule 144(b)(1) permits resale of shares held more than one year without conditions for a non-reporting issuer. That would be the cleanest path for his Common, and it would also support legend removal under IRA §2.12(d)(iii) and FSPA §6.3 (with an opinion). Affiliate status is factual. Anand is a former CEO and director who holds about 11% of the stock. The Company should confirm his board, officer and control history. If he is an affiliate, Rule 144 volume and manner-of-sale limits apply, and that route is impractical in a single negotiated block.', bold_lead='Rule 144.')
bullet(' Cascade (30.6% of the stock, with a board designee) is likely an affiliate. Rule 144 is therefore not a practical route, and the private-resale exemption should be used.', bold_lead='Cascade.')
bullet(' IRA §2.12(c) requires an opinion of counsel reasonably satisfactory to the Company and to Granite Trust. FSPA §6.3 requires an opinion for legend removal. Term Sheet §3(f) requires a closing opinion from “counsel to each Seller and/or the Company” that the transfer is exempt. Ashford & Lyle should not give that opinion, because we represent the Company and the Company is not the seller. Seller opinions should come from Whitmore & Tate for Cascade and from Anand’s personal counsel. The Company can then accept the opinions, through counsel’s review, as satisfactory for the transfer agent letter.', bold_lead='Opinion and transfer agent.')
bullet(' Massachusetts (Anand and Cascade are both in Massachusetts) and Arcline’s state. Isolated non-issuer transaction exemptions are generally available for a single private resale, but we have not confirmed the specific state requirements and should do so before signing. The Company should not need a Form D for a secondary sale, but this should be confirmed.', bold_lead='State blue sky.')
bullet(' Information the Company provides to Arcline in diligence is a disclosure by the Company. It should be under an NDA and clean-team protocol, and the Company should avoid making representations beyond those in the definitive agreements. Arcline is a strategic buyer in the same sector, so competitively sensitive information requires special handling.', bold_lead='Company disclosure.')

doc.add_heading('J. Other regulatory matters', level=2)
bullet(' A $56 million acquisition of voting securities is below the current HSR size-of-transaction threshold (about $120–126 million for 2024–2025). Confirm the threshold at signing and confirm that Arcline has no existing Pinnacle holdings to aggregate.', bold_lead='HSR.')
bullet(' Arcline is a Delaware LLC with a public corporate parent. Confirm the ownership of Arcline and its parent, including any foreign investor with rights to control or information. Pinnacle’s engineered microbial platform may raise export-control or CFIUS sensitivities. We have not analyzed these points.', bold_lead='CFIUS and export controls.')
bullet(' The $16.00 secondary price is about 3.3x the $4.85 409A value of Common, and it is an arm’s-length data point. The Board should tell Bayside Valuation Advisors and consider the price in the next 409A valuation.', bold_lead='Section 409A.')
bullet(' Anand’s Common may qualify as QSBS under IRC §1202 (original issuance in 2018). IRA §4.4 requires the Company to cooperate. Tax counsel should confirm the position for both sellers and for Arcline’s purchase, which is secondary and will not qualify.', bold_lead='Tax (not analyzed).')

# ---------- VI. PROCEDURE ----------
doc.add_heading('VI. Procedural Steps and Timeline', level=1)
para('The table below lists each step with its governing provision. The dates in the illustrative calendar assume a compliant notice is received on Monday, February 3, 2025 (D). Dates are calendar days unless marked as business days. Presidents’ Day (February 17) falls within the notice period but does not affect the listed deadlines.')
table(
    ['#', 'Step', 'Responsible', 'Provision', 'Timing'],
    [
        ['1', 'Obtain missing documents; confirm executed versions, cap table, Restated Certificate, Series B/C documents; review charter for ROFR and competitor restriction', 'Company; A&L', 'Part X', 'Immediately; before any notice'],
        ['2', 'Arcline written consent to disclosure of the Term Sheet to the Company Board, Investors and angels; acknowledgment that it has been informed of the ROFR/co-sale rights and agrees to purchase subject to them; TIN; commitment to buy co-sold shares', 'Arcline (Ridgeline); Anand counsel', 'ROFR/Co-Sale §2.1(a)(i), (v); §3.1; Term Sheet §8', 'Before notice'],
        ['3', 'Board process: appoint a committee or act with Whitford recused; decide on waiver package; authorize counsel', 'Company Board', 'ROFR/Co-Sale §§2.1(b), 6.2; FSPA §9.2', 'Before notice; decision by D+30 for ROFR and D+60 for FSPA'],
        ['4', 'Deliver a combined Transfer Notice (ROFR/Co-Sale §2.1(a) and FSPA §4.1) with the near-final SPA attached, to the Company (CEO and A&L) and to each Investor (Cascade, Helix, Northbridge, Matsuda, Annex A-1 holders)', 'Anand (through his counsel)', 'ROFR/Co-Sale §§2.1(a), 6.5; FSPA §§4.1, 9.5', 'D (illustrative: Feb. 3). Overnight courier (deemed given one business day after deposit) plus email with confirmation of receipt'],
        ['5', 'Company ROFR (ROFR/Co-Sale §2.1(b)); written notice of exercise, in whole or part', 'Company Board', '§2.1(b)', 'D+30 (Mar. 5)'],
        ['6', 'Investor ROFR (§2.2(b)); Investor ROFR notices; Company notice of final allocation including over-allotment (§2.2(c))', 'Major Investors; Company', '§2.2', 'D+31 to D+45 (Mar. 6–20)'],
        ['7', 'Co-sale notices (§3.1)', 'Major Investors', '§3.1', 'D+46 to D+60 (Mar. 21–Apr. 4)'],
        ['8', 'FSPA Company ROFR expires (all-or-none)', 'Company Board', 'FSPA §4.2 (as amended)', 'D+60 (Apr. 4)'],
        ['9', 'Participating Investors deliver certificates (or book-entry instructions) and power of attorney', 'Participating Investors', '§3.1', 'Five business days before closing'],
        ['10', 'Joinders in escrow, released at closing: VA Exh. A; IRA Exh. A (§6.9); ROFR/Co-Sale Exh. C (Common) and Exh. D (Preferred); FSPA §4.5 joinder', 'Arcline; Company acceptance', 'VA §5.1(a), (c); IRA §6.9; ROFR/Co-Sale §§4.2(a), 6.9; FSPA §4.5', 'Before closing; company acceptance at closing'],
        ['11', 'Opinions: seller counsel opinions for exemption; transfer agent letter; Company acceptance', 'Whitmore & Tate; Anand counsel; Company', 'IRA §2.12(c); FSPA §6.3; Term Sheet §3(f)', 'Before closing'],
        ['12', 'Closing: Arcline pays $56M, of which $50.4M goes to the Sellers and $5.6M in cash goes to the escrow agent; stock powers; Granite Trust instruction; new legends on Arcline’s shares', 'All', 'Term Sheet §§3–4; ROFR/Co-Sale §5.2; IRA §2.12', 'Earliest unwaived: week of Apr. 14 (certificates due Apr. 7)'],
        ['13', 'Post-closing: written notice of registration-rights assignment; update stock ledger; update IRA Schedule A, VA Schedule A and ROFR/Co-Sale Exh. A/B', 'Arcline; Company', 'IRA §2.10(a)(A); VA §5.1(a); ROFR/Co-Sale §6.9', 'Notice within 30 days after closing'],
        ['14', 'Completion deadline; if missed, new Transfer Notice required', 'Anand; Company', 'ROFR/Co-Sale §2.3(ii); FSPA §4.2', 'D+150 (July 3)'],
    ],
    [0.3, 2.4, 1.2, 1.5, 1.6], font=8)

doc.add_heading('Timing scenarios', level=2)
table(
    ['Scenario', 'Earliest closing', 'Conditions'],
    [
        ['A. Compliant, no waivers; notice Feb. 3', 'Week of April 14, 2025', 'Requires the Company, Investors and Anand to run every period. Certificates due one week before closing. Any Investor exercise moves the Common outside Arcline’s deal.'],
        ['B. Waiver package signed before notice; all periods waived', 'Late March 2025 (the target is achievable only in this scenario)', 'Requires written waivers from the Company (ROFR/Co-Sale and FSPA), each Major Investor (§§2.2, 3.1), and Key Holder and Preferred majorities under §6.2, plus joinders and opinions. Realistically requires Investor cooperation before the notice date.'],
        ['C. Investors exercise ROFR', 'Investors close on the Common (by about Apr. 3, 2025)', 'Arcline does not buy the Common. The deal must be restructured or terminated under the SPA’s conditions.'],
        ['D. March 31 with notice on Jan. 30 (the strict date)', 'March 31', 'Not realistic. The notice needs Arcline’s acknowledgment, a near-final SPA and a complete package. The Jan. 30 date has effectively passed.'],
    ],
    [2.0, 1.7, 2.8], font=8)

# ---------- VII. RISK ----------
doc.add_heading('VII. Risk Register', level=1)
table(
    ['#', 'Risk', 'Rating', 'Mitigation'],
    [
        ['1', 'March 31 closing is not achievable without waivers; exclusivity expires March 11', 'High', 'Set a realistic timeline; extend exclusivity to at least June 30, 2025; set the outside date near July 3 with an extension mechanic.'],
        ['2', 'Investors exercise ROFR on the Common at $16.00 (below Series C price)', 'High', 'Early Investor engagement; decide the waiver package before notice; SPA conditioned on the outcome; termination right and expense mechanic for Arcline.'],
        ['3', 'Co-sale reduces Anand’s Common and changes Arcline’s security mix', 'High', 'Agree the co-sale allocation in advance. Arcline confirms in writing that it will buy any co-sold shares and at what price for each series.'],
        ['4', 'Title defect: void or voidable transfer if any notice, joinder or consent is missing', 'High', 'Closing conditions for each joinder and waiver; opinion; Company acknowledgment at closing; Arcline’s title representation given by the sellers.'],
        ['5', 'Investor put and injunction after closing if co-sale is not observed', 'High', 'Do not close without co-sale resolved. Special seller indemnity covering put claims. Anand’s counsel to advise on exposure.'],
        ['6', 'Unknown charter and Series B/C restrictions (ROFR on Preferred, competitor restriction, protective provisions)', 'High', 'Obtain and review the Restated Certificate and Series B/C documents before the Company confirms the Cascade tranche.'],
        ['7', 'Company ROFR under FSPA: 60 days, all-or-none, and conflict argument under FSPA §9.1', 'Medium–High', 'Plan on 60 days. Board decision documented. Written FSPA waiver if the Board does not exercise.'],
        ['8', 'Signing the SPA could be argued to be a “Transfer” (VA §1.15; FSPA §4.1)', 'Medium', 'Deliver the notice before signing. SPA states that no transfer or assignment of rights to shares occurs until closing.'],
        ['9', 'Post-notice changes favorable to Arcline restart the process', 'Medium', 'Attach a near-final SPA; lock terms; any later change requires a new notice analysis.'],
        ['10', 'Confidentiality and no-shop conflicts (Term Sheet §§8, 9; binding under §11)', 'Medium–High', 'Carve-outs for legally required notices, Investor and Company communications, and any exercise. Arcline’s written consent. Company does not countersign the acknowledgment until fixed.'],
        ['11', 'Term Sheet internal inconsistencies (§4 “free and clear of restrictions”; §5(d) spousal consent)', 'Medium', 'Conform language. Obtain spousal consent if applicable.'],
        ['12', 'Opinion allocation; A&L as Company counsel asked to opine', 'Medium', 'Seller counsel opines; A&L limits its role to the Company’s acceptance.'],
        ['13', 'Securities exemption: Cascade likely an affiliate, so Rule 144 is unavailable', 'Medium', 'Private-resale exemption supported by reps, disclosure and §4(a)(7) information package.'],
        ['14', 'Strategic buyer receives competitively sensitive information through IRA rights or diligence', 'Medium–High', 'NDA (IRA §3.3(iii)); clean-team protocol; information limits under IRA §3.2; Company board controls.'],
        ['15', 'Arcline bound by VA voting covenants, irrevocable proxy to Company (§2.4), and drag-along (Art. 4)', 'Medium (buyer-side)', 'Arcline will ask for carve-outs; any carve-out needs VA §9.1 amendment. Company should not agree to informal exceptions.'],
        ['16', 'Indemnity: 12-month survival and exclusive remedy (escrow) do not match transfer-restriction claims', 'Medium', 'Survival through the later of 36 months or the limitations period for transfer-restriction claims. Carve transfer-restriction and Investor claims out of basket and exclusive remedy.'],
        ['17', 'Split dispute forums (IRA arbitration; ROFR/Co-Sale and VA in Chancery)', 'Low–Medium', 'Flag for Arcline and the parties. Consider consent to a single forum in the waiver package.'],
        ['18', 'Document inaccuracies (Series C price; employee pool label; addresses; CEO/CSO; notice emails; unsigned copies; anachronisms)', 'Medium', 'Correct by amendment where needed. Do not rely on copies for notices until addresses are confirmed.'],
        ['19', 'Company liability for registering a noncompliant transfer', 'Medium', 'Company should record the stop-transfer and require the full package before any registration.'],
        ['20', 'Company ROFR cash commitment (2.0M shares; $32M) and valuation effects', 'Low–Medium', 'Board analysis documented. Inform Bayside for the 409A.'],
        ['21', 'HSR, CFIUS, export control', 'Low (HSR); unknown (CFIUS)', 'Confirm thresholds and Arcline’s ownership.'],
    ],
    [0.3, 2.5, 0.95, 2.75], font=8)

# ---------- VIII. ARCLINE ----------
doc.add_heading('VIII. Rights and Obligations That Transfer to Arcline', level=1)
para('Arcline would become a party to the VA, IRA and ROFR/Co-Sale Agreement, and it would be bound by the FSPA with respect to the Common, by joinder. The table lists what passes and what stays with the sellers. Several points matter for Arcline’s negotiating position.')
table(
    ['Category', 'Arcline’s position after closing', 'Source', 'Comments'],
    [
        ['Major Investor status (1.5M Preferred)', 'Arcline qualifies independently; Investor ROFR and co-sale on future Key Holder transfers; preemptive right on New Securities', 'IRA §§1.1, 2.4; ROFR/Co-Sale §§2.2, 3.1', 'Preemptive right is personal to Major Investors and not assignable beyond Affiliates (§2.4(f)). Arcline acquires it directly. Arcline is not an Investor at the time of the Anand notice, so it cannot use the ROFR on Anand’s shares.'],
        ['Information and inspection', 'Monthly, quarterly and annual financials; budget; inspection (once per quarter)', 'IRA §§3.1–3.2', 'Subject to IRA §3.3 confidentiality. Ends on IPO, Exchange Act registration or Deemed Liquidation Event (§3.4). Loss of Major Investor status ends it.'],
        ['Registration rights', 'Demand (40% threshold for S-1; S-3 limits); piggyback; expenses; indemnity', 'IRA §§2.1–2.6, 2.10', 'Assignment requires the SPA to assign expressly, written notice within 30 days, and joinder. Demand thresholds are not met by Arcline alone.'],
        ['Market stand-off', 'Lock-up up to 180 days in an IPO or later underwritten offering', 'IRA §§2.9, 2.11', 'Company must bind holders of 1% or more (§2.9(c)). Arcline would qualify.'],
        ['Voting (Art. 2)', 'Must vote for Cascade, Helix and Northbridge designees, two Common Directors and the Independent Director; no board increase above six without Preferred majority consent (§2.2(c)); irrevocable proxy to the Company (§2.4)', 'VA §§2.1–2.4', 'Designation rights are personal. Arcline gets no board seat and no observer right. The voting covenant binds Arcline as a holder.'],
        ['Authorized-share vote (Art. 3)', 'Must vote for increases needed for financings the Board approved', 'VA Art. 3', ''],
        ['Drag-along (Art. 4)', 'Obligation to vote for, tender into and not dissent from an Approved Sale; equal-consideration protection; no non-compete unless employed', 'VA §§4.2–4.3', 'Significant for a strategic buyer. The 15% escrow test in §4.3(d) and the 66⅔% Preferred approval test apply to future Approved Sales.'],
        ['Transfer restrictions on Arcline’s future sales', 'Common: ROFR/Co-Sale process; affiliate transfers permitted (§4.1(c)). Preferred: VA Art. 5 joinder only; ROFR/Co-Sale does not apply to Preferred', 'ROFR/Co-Sale §§2–4; VA §5.2(b), (d)', 'As an LLC, Arcline may transfer Investor shares to its members and affiliates (VA §5.2(b), (d)), with joinder. Its transferees will need joinders.'],
        ['Legends and stop-transfer', 'Shares carry VA, IRA, ROFR/Co-Sale and (for Common) FSPA legends; transfer agent stop instruction', 'VA §6.1; IRA §2.12; ROFR/Co-Sale §5; FSPA §6', 'Legends remain until the agreements terminate or an opinion permits removal.'],
        ['Indemnity and escrow', 'Seller indemnity capped at proceeds ($32M Anand; $24M Cascade); $100k tipping basket; cash escrow of $5.6M for 12 months; Arcline indemnifies sellers for its own securities-law failures', 'Term Sheet §§4, 6', 'Limited for transfer-restriction claims as drafted (Part VII, item 16). Arcline should seek a specific indemnity.'],
        ['What does not transfer', 'Cascade’s Director seat (VA §2.1(a)); Cascade’s Series A (9.6M) and related rights; Cascade’s personal co-sale and ROFR rights; Anand’s rights (none survive as to the sold shares); Company repurchase option (lapsed)', 'VA §2.1(a); IRA §3.5; ROFR/Co-Sale §§2–3', 'Cascade retains its Director seat and Major Investor status, so the existing board composition is unchanged.'],
    ],
    [1.25, 1.95, 1.3, 2.0], font=8)

# ---------- IX. RECOMMENDATIONS ----------
doc.add_heading('IX. Recommended Structure and Contract Protections', level=1)
para('These are recommendations for the Company’s negotiation and sequencing. The Company is not a party to the purchase agreement and should not sign the Term Sheet acknowledgment until items 1–3 are settled.')
numbered(' Make the Company Board decision on the ROFR and waiver package a condition to signing. Do not countersign the Term Sheet acknowledgment until the confidentiality and no-shop carve-outs are in place.', bold_lead='Board sequencing.')
numbered(' Carve out from Term Sheet §§8 and 9 (i) the legally required notices and their contents, (ii) Investor and Company communications and any exercise, and (iii) the joinder and opinion process. Obtain Arcline’s written consent to disclosure to Helix, Northbridge, the angels and Dr. Matsuda.', bold_lead='Term Sheet carve-outs.')
numbered(' Extend exclusivity to at least June 30, 2025 and set the outside date to July 3, 2025, with an extension if the ROFR process is delayed, to stay within the 90-day completion window.', bold_lead='Exclusivity and outside date.')
numbered(' Closing conditions: (a) Company Board approval and written waivers, or expiry of each period without exercise; (b) executed joinders (VA, IRA, ROFR/Co-Sale Exhibits C and D, FSPA §4.5); (c) seller counsel opinions and the transfer agent letter; (d) no Investor exercise, or agreed restructuring; (e) resolution of the co-sale allocation; (f) Granite Trust stop-transfer lifted only for the transferred shares; (g) Restated Certificate and financing documents reviewed with no contrary restriction.', bold_lead='Closing conditions.')
numbered(' Arcline confirms it will buy any co-sold shares (ROFR/Co-Sale §3.1). The purchase agreement states Arcline’s price per series for any co-sold Preferred. Arcline acknowledges that the Investor ROFR and co-sale may change the Anand share count.', bold_lead='Co-sale mechanics.')
numbered(' Keep the escrow cash-only. Confirm the escrow agreement contains no share pledge, lien or holdback (VA §§1.15, 5.3). Extend survival and carve out transfer-restriction and Investor put claims from the basket and exclusive-remedy provisions.', bold_lead='Escrow and indemnity.')
numbered(' Conform the “free and clear” language in Term Sheet §4 to the carve-outs in §5. Replace §5(d) with a representation that matches VA §9.12 and attach any spousal consent.', bold_lead='Representations.')
numbered(' Assign the registration rights under IRA §2.10 expressly. Require Arcline to deliver the 30-day notice. Confirm that no other registration or preemptive right is affected.', bold_lead='Registration rights.')
numbered(' Before any diligence, sign a Company–Arcline NDA with a clean-team protocol, and confirm that Cascade’s disclosures comply with IRA §3.3(iii).', bold_lead='Information.')
numbered(' The Company should not sign any agreement that makes it a guarantor of the transfer or that restricts its ROFR rights. Its role should be limited to receiving notices, deciding its ROFR, approving joinders, and instructing the transfer agent.', bold_lead='Company role.')

# ---------- X. OPEN ITEMS ----------
doc.add_heading('X. Open Items and Questions', level=1)
table(
    ['#', 'Item', 'From', 'Why it matters'],
    [
        ['1', 'Seventh A&R Certificate of Incorporation', 'Company', 'Gating. May contain a Preferred ROFR, competitor restriction, protective provisions, conversion and liquidation terms.'],
        ['2', 'Series B SPA (2021) and Series C SPA (2024)', 'Company; Helix; Northbridge', 'May contain transfer covenants, ROFRs, consent rights and information limits.'],
        ['3', 'Superseded 2019 and 2021 agreements', 'Company', 'Confirm nothing survives.'],
        ['4', 'Annex A-1 (ROFR/Co-Sale) and Schedule A-1 (IRA)', 'Company', 'Required to identify all “each Investor” notice recipients.'],
        ['5', 'Executed copies of all six agreements; original 2018 FSPAs', 'Company; Anand; Matsuda', 'Binder copies are unsigned and contain anachronisms.'],
        ['6', 'Anand: marital status and spousal consent; current address (47 Elm vs. 72 Holland); affiliate status; any other agreements (option, award, restricted stock, indemnity); any pledge or loan involving the shares; §83(b) election; FSPA escrow release', 'Anand counsel; Company', 'Affects the representations, notice, the opinion and the exemption analysis.'],
        ['7', 'Cascade: GP approvals; fund-level restrictions; any pledge; intentions on co-sale; Whitford conflict policy', 'Cascade (Whitmore & Tate)', 'Authority, co-sale election and Board process.'],
        ['8', 'Dr. Matsuda: current title (CEO or CSO); willingness to deliver the waiver', 'Company; Matsuda', 'Signatory for Company and Key Holder majority.'],
        ['9', 'Cap table: whether 1,750,000 shares are issued Common or option pool; any outstanding options on Common', 'Company; Hartwick', 'Affects Key Holder and Common counts and the fully diluted base.'],
        ['10', 'Company notice addresses (legal@ vs. ceo@); A&L address (200 Clarendon vs. 300 Berkeley)', 'Company; A&L', 'Notices must be valid.'],
        ['11', 'Arcline: ownership, parent, foreign investors, existing Pinnacle holdings, QIB status, funding of $56M and any co-sale purchases', 'Arcline (Ridgeline)', 'HSR, CFIUS, funding and exemption analysis.'],
        ['12', 'Current directors and vacancies; Board process and recusals', 'Company', 'Determines unanimity and the Board decision.'],
        ['13', 'Correction of Series C price in the ROFR/Co-Sale recital', 'Company; Investors', 'Accuracy of the operative documents.'],
        ['14', 'Whether Helix and Northbridge are still represented by their designees and remain Major Investors', 'Company', 'Affects scenarios in Part V.E.'],
    ],
    [0.3, 2.6, 1.4, 2.2], font=8)

# ---------- XI. ASSUMPTIONS ----------
doc.add_heading('XI. Assumptions and Limitations', level=1)
bullet('This memo is based solely on the six documents and the email chain listed in Part II. We have not reviewed the Restated Certificate, the financing documents, the prior agreements, or any board minutes. Conclusions on the Cascade tranche are provisional for that reason.')
bullet('We assume the binder copies reflect the executed agreements and that no amendment, waiver or side letter exists beyond those shown. Anand’s and Matsuda’s FSPAs contain post-execution references, so we need the originals to confirm the operative text.')
bullet('Dates are calendar days unless stated. We have not adjusted for holidays beyond noting Presidents’ Day. Business-day counts should be rechecked when the notice date is fixed.')
bullet('Delaware law governs the ROFR/Co-Sale Agreement, IRA and VA. The FSPAs are also governed by Delaware law. Massachusetts blue-sky, the current HSR thresholds and any CFIUS or export-control points are flagged, not resolved.')
bullet('This is an internal analysis for the Company and is not an opinion to any party. It is not tax advice. It should not be shared with Arcline, Anand, Cascade or any Investor without partner review.')

doc.save('/workspace/output/transfer-restriction-memo.docx')
print('saved')
