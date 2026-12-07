from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ---- base styles ----
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.08

for sec in doc.sections:
    sec.top_margin = Inches(0.8)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.8)
    sec.right_margin = Inches(0.8)

NAVY = RGBColor(0x1F, 0x33, 0x55)
ACCENT = RGBColor(0x8C, 0x1D, 0x1D)
GREY = RGBColor(0x55, 0x55, 0x55)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def set_cell(cell, text, bold=False, size=9, color=None, align=None):
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.space_before = Pt(1)
    if align: p.alignment = align
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return cell

def h1(text):
    p = doc.add_heading(text, level=1)
    for r in p.runs:
        r.font.color.rgb = NAVY
        r.font.size = Pt(15)
    return p

def h2(text):
    p = doc.add_heading(text, level=2)
    for r in p.runs:
        r.font.color.rgb = NAVY
        r.font.size = Pt(12.5)
    return p

def h3(text):
    p = doc.add_heading(text, level=3)
    for r in p.runs:
        r.font.color.rgb = ACCENT
        r.font.size = Pt(11)
    return p

def para(text, bold=False, italic=False, size=10.5, color=None, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return p

def bullet(text, bold_lead=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True
    p.add_run(text)
    return p

def make_table(headers, rows, widths=None, header_fill='1F3355', font=8.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, htext in enumerate(headers):
        set_cell(hdr[i], htext, bold=True, size=font, color=RGBColor(0xFF,0xFF,0xFF))
        shade(hdr[i], header_fill)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            set_cell(cells[i], str(val), size=font)
        if ri % 2 == 1:
            for c in cells:
                shade(c, 'F2F4F7')
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Inches(w)
    return t

# ============================================================
# TITLE BLOCK
# ============================================================
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('RIDGELINE BIOSCIENCES, INC.')
r.bold = True; r.font.size = Pt(18); r.font.color.rgb = NAVY
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('Consolidated Convertible Note Term Extraction & Series A Dilution Analysis')
r.bold = True; r.font.size = Pt(13); r.font.color.rgb = ACCENT
meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = meta.add_run('Prepared by Whitfield & Crane LLP  |  Privileged & Confidential — Attorney Work Product\n'
                 'Prepared for: Dr. Elena Vasquez, Founder & CEO  |  Date: October 28, 2024')
r.font.size = Pt(9); r.italic = True; r.font.color.rgb = GREY

doc.add_paragraph()

# ============================================================
# 1. EXECUTIVE SUMMARY
# ============================================================
h1('1. Executive Summary')

para('Ridgeline Biosciences, Inc. (the "Company") issued four convertible promissory notes during its 2024 bridge round, '
     'raising $1,250,000 in aggregate principal. Each note was separately negotiated and the terms are materially different. '
     'This memorandum extracts and compares every material economic and legal term across the four notes, identifies '
     'inconsistencies and risks for the upcoming Series A, and provides the specific dilution-modeling inputs requested for '
     'Brindley Accounting Partners LLP.')

h3('The four notes at a glance')
make_table(
    ['Holder', 'Principal', 'Issued', 'Maturity', 'Rate', 'Valuation Cap', 'Discount', 'QF Threshold'],
    [
        ['Cascadia Ventures Fund II, LP', '$500,000', 'Aug 15, 2024', 'Aug 15, 2026', '6% simple', '$12,000,000', '20%', '$2,000,000'],
        ['Apex Innovation Partners, LLC', '$250,000', 'Sep 3, 2024', 'Mar 3, 2026', '8% simple', '$10,000,000', '20%', '$1,000,000'],
        ['Northstar Biofund I, LP', '$400,000', 'Sep 18, 2024', 'Sep 18, 2026', '6% simple', '$12,000,000', '15%', '$2,000,000'],
        ['David Okafor', '$100,000', 'Sep 27, 2024', 'Sep 27, 2026', '5% compounding', '$15,000,000', '20%', '$2,000,000'],
        ['TOTAL', '$1,250,000', '—', '—', '—', '—', '—', '—'],
    ],
    widths=[1.55, 0.75, 0.85, 0.85, 0.85, 0.95, 0.6, 0.9], font=8)

doc.add_paragraph()
h3('Key takeaways')
bullet('The notes are NOT on a common form. Interest rates (5%–8%), interest type (simple vs. compounding), '
       'valuation caps ($10M–$15M), discount rates (15%–20%), qualified-financing thresholds ($1M–$2M), maturity dates, '
       'change-of-control treatment, and investor rights all differ. This is the single largest diligence exposure.',
       bold_lead='Four different deals. ')
bullet('Apex holds the most investor-favorable economics (lowest $10M cap, highest 8% rate, lowest $1M QF threshold) '
       'but the least investor-favorable downside (no maturity conversion, no MFN, no pro rata, no information rights). '
       'Cascadia and Northstar both hold MFN clauses that Apex\u2019s lower cap likely triggers.',
       bold_lead='Apex is the outlier in both directions. ')
bullet('Apex\u2019s note matures March 3, 2026 — roughly four months before the other three and, critically, before the '
       'Company\u2019s July 1, 2025 Series A target is comfortably de-risked. Apex has NO right to convert at maturity; '
       'if no Qualified Financing has closed, the note is due in cash. This is the most acute near-term risk.',
       bold_lead='Apex matures first and demands cash. ')
bullet('At the $2.50/share Series A proxy, all four notes convert at their cap price (every cap is below the discounted '
       'Series A price). The notes convert into approximately 894,000 shares, or ~9.8% of the pro forma fully diluted '
       'capitalization — before any MFN adjustment.',
       bold_lead='All notes convert at cap, not discount. ')
bullet('If Cascadia and Northstar exercise MFN to adopt Apex\u2019s $10M cap, their combined share count rises by '
       '~129,000 shares, increasing note-holder dilution by roughly 1.4 percentage points of the fully diluted company.',
       bold_lead='MFN could add ~129,000 shares. ')

# ============================================================
# 2. SIDE-BY-SIDE COMPARISON
# ============================================================
doc.add_page_break()
h1('2. Side-by-Side Term Comparison')

para('The following tables extract every material term from the four executed notes. Where a term is absent from a note, '
     'it is marked "Not addressed." Differences that create legal or economic risk are flagged in Section 3.', italic=True, size=9.5)

h2('2.1 Economic Terms')
make_table(
    ['Term', 'Cascadia', 'Apex', 'Northstar', 'Okafor'],
    [
        ['Principal amount', '$500,000', '$250,000', '$400,000', '$100,000'],
        ['Issue date', 'Aug 15, 2024', 'Sep 3, 2024', 'Sep 18, 2024', 'Sep 27, 2024'],
        ['Interest rate', '6.0%', '8.0%', '6.0%', '5.0%'],
        ['Interest type', 'Simple, 365-day', 'Simple, 365-day', 'Simple, 365-day', 'Compounded annually'],
        ['Default rate', '12% (or max legal)', '12% (or max legal)', '12% (or max legal)', 'None specified'],
        ['Maturity date', 'Aug 15, 2026', 'Mar 3, 2026', 'Sep 18, 2026', 'Sep 27, 2026'],
        ['Term length', '24 months', '18 months', '24 months', '24 months'],
        ['Valuation cap', '$12,000,000', '$10,000,000', '$12,000,000', '$15,000,000'],
        ['Discount rate', '20%', '20%', '15%', '20%'],
        ['QF threshold', '$2,000,000', '$1,000,000', '$2,000,000', '$2,000,000'],
        ['QF includes note conversions?', 'No (excluded)', 'Not specified', 'Yes (included)', 'No (excluded)'],
        ['Prepayment', 'Prohibited w/o consent', 'Prohibited w/o consent', 'Permitted w/ consent', 'Prohibited w/o consent'],
        ['Conversion at maturity?', 'Yes — Holder option', 'No — cash only', 'Yes — Holder option', 'Yes — Holder option'],
        ['Cap price / share (FD 8.2M)', '$1.4634', '$1.3889*', '$1.4634', '$1.8293'],
    ],
    widths=[1.5, 1.25, 1.25, 1.25, 1.25], font=8)
para('* Apex uses "Company Capitalization" (issued and outstanding only, 7,200,000 shares) rather than fully diluted '
     'capitalization. If the option pool were included, Apex\u2019s cap price would be $1.2195. See Section 3.2.',
     italic=True, size=8, color=GREY)

doc.add_paragraph()
h2('2.2 Conversion Mechanics')
make_table(
    ['Term', 'Cascadia', 'Apex', 'Northstar', 'Okafor'],
    [
        ['Conversion price formula', 'Lesser of cap price or 80% of QF price', 'Lesser of cap price or 80% of QF price', 'Lesser of cap price or 85% of QF price', 'Lesser of cap price or 80% of QF price'],
        ['Automatic on QF?', 'Yes', 'Yes', 'Yes', 'Yes'],
        ['Interest converts?', 'Yes (in Conversion Amount)', 'Yes', 'Yes', 'Yes (incl. compounded)'],
        ['Denominator for cap price', 'Fully Diluted Capitalization (8.2M)', 'Company Capitalization (7.2M outstanding)', 'Fully Diluted Capitalization (8.2M)', 'Fully Diluted Capitalization (8.2M)'],
        ['Includes option pool in denominator?', 'Yes — full 1.0M pool', 'No — outstanding only', 'Yes — full 1.0M pool', 'Yes — full 1.0M pool'],
        ['Includes other notes in denominator?', 'No — excluded', 'No — excluded', 'Yes — included (circularity)', 'No — excluded'],
        ['Liquidation preference on converted shares', 'Same as QF shares (or separate series at conv. price)', 'Equal to Conversion Price', 'Same as QF shares', 'Equal to Conversion Price'],
        ['Fractional shares', 'Cash in lieu', 'Not addressed', 'Cash in lieu', 'Rounded down, cash in lieu'],
        ['Maturity conversion price', 'Cap price (Common)', 'N/A — no conversion', 'Cap price (Common)', 'Cap price (Common)'],
    ],
    widths=[1.5, 1.25, 1.25, 1.25, 1.25], font=8)

doc.add_paragraph()
h2('2.3 Change of Control, MFN & Investor Rights')
make_table(
    ['Term', 'Cascadia', 'Apex', 'Northstar', 'Okafor'],
    [
        ['Change of Control treatment', '2x principal + 1x interest, cash', 'Election: 1.5x cash OR convert at cap', 'Mandatory conversion to Common at cap', '1x principal + interest, cash'],
        ['CoC payment timing', 'At/promptly after closing (≤5 bus. days)', 'Condition precedent to closing', 'N/A (converts)', 'Within 5 bus. days of closing'],
        ['CoC conversion election?', 'No — cash only', 'Yes — Holder elects', 'No — automatic conversion', 'No — cash only'],
        ['MFN clause?', 'Yes — broad, term-by-term', 'No', 'Yes — broad, term-by-term', 'No'],
        ['MFN notice period', '5 bus. days to notify; 15 days to elect', 'N/A', '10 bus. days to notify; 30 days to elect', 'N/A'],
        ['Pro rata rights?', 'Yes', 'No', 'Yes', 'No'],
        ['Information rights?', 'No', 'No', 'Yes — quarterly + annual budget', 'No'],
        ['Board observer rights?', 'No', 'No', 'Yes — 1 observer', 'No'],
        ['Subordination clause?', 'No', 'No', 'No', 'Yes — subordinated to Senior Indebtedness'],
        ['Senior debt covenant', 'Yes — $250K equip / $500K revolver carve-outs', 'No', 'Yes — $250K carve-out', 'Subordination instead'],
        ['Transfer restrictions', 'Consent req\u2019d; affiliate/LP carve-outs', 'Consent req\u2019d; affiliate carve-out', 'Affiliate or consent; securities-law carve-out', 'Consent req\u2019d; family/trust carve-outs'],
        ['Governing law / venue', 'Delaware / King County, WA', 'Delaware / King County, WA', 'Delaware / JAMS arbitration, Seattle', 'Delaware'],
        ['Legal fee reimbursement', 'Up to $15,000', 'Not addressed', 'Not addressed', 'Not addressed'],
    ],
    widths=[1.5, 1.25, 1.25, 1.25, 1.25], font=8)

# ============================================================
# 3. INCONSISTENCIES & DISCREPANCIES
# ============================================================
doc.add_page_break()
h1('3. Inconsistencies, Discrepancies & Ambiguities')

para('The four notes were negotiated independently and are not on a common form. The following discrepancies are material '
     'and should be understood before the Series A process begins.', italic=True, size=9.5)

h2('3.1 The notes are not a single "series" despite the cross-references')
para('The Northstar and Okafor notes each describe themselves as "one of a series of convertible promissory notes" issued '
     'in an aggregate principal amount of up to $1,500,000. The actual aggregate issued is $1,250,000, and the notes are '
     'expressly "subject to variations in certain economic provisions as negotiated with each holder" (Northstar preamble). '
     'The Cascadia and Apex notes contain no such series language. The practical consequence: there is no single set of '
     'governing terms, no cross-default provision tying the notes together, and no majority-holder amendment mechanic. '
     'Each note can only be amended with its own holder\u2019s consent (all four notes require bilateral written amendment). '
     'This makes any pre-Series A cleanup — e.g., a uniform amendment or a note-conversion agreement — a four-party '
     'negotiation, and any single holder can hold out.')

h2('3.2 Apex\u2019s "Company Capitalization" denominator is ambiguous and inconsistent with the other notes')
para('Apex defines the cap-price denominator as "Company Capitalization," meaning "the total number of shares of issued and '
     'outstanding capital stock of the Company as of immediately prior to the Qualified Financing." The other three notes '
     'use "Fully Diluted Capitalization," which expressly includes the full 1,000,000-share option pool. Apex\u2019s definition '
     'omits the option pool entirely.')
bullet('If "Company Capitalization" means issued and outstanding only (7,200,000 shares), Apex\u2019s cap price is $1.3889 and '
       'it converts into ~191,875 shares.', bold_lead='Interpretation A (Company-favorable to Apex): ')
bullet('If the option pool is included (8,200,000 shares), Apex\u2019s cap price is $1.2195 and it converts into ~218,524 shares '
       '— about 26,650 more shares.', bold_lead='Interpretation B (Holder-favorable): ')
para('The cap table itself flags this ambiguity. Because Apex\u2019s cap is the lowest of the four, the denominator question '
     'directly affects the MFN analysis in Section 3.3 and the dilution numbers in Section 5. This should be resolved by '
     'written agreement with Apex before the Series A, ideally by conforming the definition to the other notes.', italic=True, size=9.5)

h2('3.3 MFN clauses in Cascadia and Northstar are likely triggered by Apex')
para('Cascadia (Section 6) and Northstar (Section 6) each hold a most-favored-nation right: if the Company later issues a '
     'convertible instrument on terms more favorable to its holder, the MFN holder may adopt those terms. Both notes were '
     'issued BEFORE Apex\u2019s September 3, 2024 note, and Apex\u2019s terms are more favorable on the economic axis that matters '
     'most — a lower $10,000,000 valuation cap (vs. $12,000,000), a higher 8% interest rate, and a lower $1,000,000 '
     'qualified-financing threshold.')
bullet('Cascadia (Aug 15, 2024) precedes Apex (Sep 3, 2024), so Cascadia\u2019s MFN is clearly triggered by Apex\u2019s '
       'more favorable terms. Northstar (Sep 18, 2024) post-dates Apex, so its MFN looks forward only — but Northstar\u2019s '
       'own terms (15% discount) are less favorable than Apex\u2019s 20% discount, and Northstar may argue the "series" '
       'framing entitles it to conform.',
       bold_lead='Timing: ')
bullet('Cascadia\u2019s MFN is broad and term-by-term — it may adopt a lower cap, higher discount, lower QF threshold, more '
       'favorable CoC terms, or additional rights, individually or as a package. Northstar\u2019s MFN is similarly broad.',
       bold_lead='Scope: ')
bullet('If Cascadia adopts Apex\u2019s $10M cap, its cap price falls from $1.4634 to $1.2195 and its share count rises from '
       '~359,639 to ~431,567 (+71,928 shares). If Northstar also adopts it, Northstar rises from ~286,184 to ~343,420 '
       '(+57,236 shares). Combined MFN impact: ~129,164 additional shares.', bold_lead='Quantified impact: ')
para('Note that Cascadia\u2019s MFN notice obligation is triggered by the issuance of Apex\u2019s note on September 3, 2024, and '
     'the Company was required to deliver a complete copy of the Apex note within five business days. If that notice was '
     'not given, Cascadia\u2019s MFN right is expressly preserved regardless of the passage of time (Section 6.2). The Company '
     'should confirm whether MFN notices were delivered to Cascadia and Northstar and, if not, cure promptly.', italic=True, size=9.5)

h2('3.4 Qualified-financing thresholds and the Northstar circularity')
bullet('Apex\u2019s QF threshold is only $1,000,000 — half the others. Apex\u2019s note will therefore convert automatically on a '
       'much smaller financing than the other three. If the Company raises a $1.5M round, Apex converts but Cascadia, '
       'Northstar, and Okafor do not (they need $2M). This could produce a partial conversion and a messy cap table.',
       bold_lead='Apex threshold is half the others. ')
bullet('Northstar\u2019s QF definition counts the principal and interest converted under the notes themselves toward the '
       '$2,000,000 threshold, while Cascadia and Okafor expressly EXCLUDE note conversions. This creates a circularity: '
       'the notes only count toward the threshold if they convert, but they only convert if the threshold is met. The cap '
       'table flags this. The Company should confirm the intended reading with Northstar\u2019s counsel (Greenvale Law Group).',
       bold_lead='Northstar counts its own conversion. ')
bullet('Apex\u2019s QF definition does not state whether note conversions count. This is a gap that should be clarified.',
       bold_lead='Apex is silent. ')

h2('3.5 Change-of-control provisions are inconsistent and one is a trap')
bullet('Cascadia: 2x principal + 1x interest, paid in cash. The most expensive CoC outcome for the Company.',
       bold_lead='Cascadia — 2x cash. ')
bullet('Apex: Holder elects 1.5x cash OR conversion at cap. If the Holder fails to elect, it is DEEMED to have elected '
       '1.5x cash, and that payment is a condition precedent to closing the CoC. This gives Apex a blocking right over any '
       'acquisition.', bold_lead='Apex — 1.5x or convert, deemed cash. ')
bullet('Northstar: mandatory conversion to Common at cap — no cash. The cheapest CoC outcome, but it converts the Holder '
       'into Common, which sits behind the preferred in a liquidation.', bold_lead='Northstar — mandatory conversion. ')
bullet('Okafor: 1x principal + interest, cash. The most Company-favorable CoC term.', bold_lead='Okafor — 1x cash. ')
para('The spread between 2x (Cascadia) and 1x (Okafor) on the same $1.25M of debt is a $500,000+ swing in a change-of-control '
     'scenario. More importantly, Apex\u2019s condition-precedent payment right and Cascadia\u2019s 2x cash right could each '
     'independently block or complicate an acquisition.', italic=True, size=9.5)

h2('3.6 Interest-type inconsistency: Okafor compounds, the others do not')
para('Okafor\u2019s note is the only one that compounds interest (annually at 5%). The other three are simple interest. While '
     'Okafor\u2019s rate is the lowest, compounding means its effective cost rises over time. Over the ~22-month period to the '
     'July 1, 2025 Series A target, the difference is modest (~$3,795 accrued vs. ~$3,600 if simple), but it is a term '
     'inconsistency that should be normalized if the notes are amended.')

h2('3.7 Subordination: only Okafor is subordinated')
para('Only the Okafor note contains a subordination clause (subordinated to "Senior Indebtedness" — bank, venture debt, and '
     'equipment financing). The other three notes are pari passu with each other and, absent a subordination clause, rank '
     'equally with any future senior debt. Cascadia and Northstar instead impose a negative covenant limiting senior debt '
     '($250K equipment / $500K revolver for Cascadia; $250K for Northstar). Apex has neither a subordination clause nor a '
     'senior-debt covenant — meaning Apex could be structurally primed by future debt without its consent.')

h2('3.8 Investor-rights asymmetry')
para('Northstar is the only note with information rights (quarterly financials, annual budget, material-event notices) and '
     'board observer rights (one non-voting observer, initially Jonathan Liang). Cascadia has pro rata rights but no '
     'information or observer rights. Apex and Okafor have neither pro rata nor information nor observer rights. This '
     'asymmetry is a governance issue: Northstar will have board-level visibility and information flow that the other '
     'bridge investors do not, which the Series A lead may view as an unusual pre-existing governance arrangement.')

h2('3.9 Miscellaneous inconsistencies')
bullet('Cascadia is the only note with a legal-fee reimbursement provision (up to $15,000). The others are silent.',
       bold_lead='Legal fees: ')
bullet('Northstar requires binding JAMS arbitration in Seattle; the other three specify court litigation in Delaware '
       '(Cascadia and Apex specify King County, WA venue).', bold_lead='Dispute resolution: ')
bullet('Cascadia\u2019s note references a "Note Purchase Agreement" as a separate governing document. The other three notes '
       'are standalone. The Company should confirm the Cascadia Note Purchase Agreement does not contain additional terms '
       'not reflected in the note.', bold_lead='Side documents: ')
bullet('Apex\u2019s note references "Amended and Restated Certificate of Incorporation" in its no-conflicts representation, '
       'but the Company has no preferred stock authorized and no such A&R charter exists. This is a scrivener\u2019s error '
       'but should be corrected.', bold_lead='Apex charter reference: ')

# ============================================================
# 4. RISK FLAGS
# ============================================================
doc.add_page_break()
h1('4. Risk Flags for the Series A')

para('The following issues should be addressed before or during the Series A process. They are ordered by severity.', italic=True, size=9.5)

h2('4.1 HIGH — Apex matures March 3, 2026 with no conversion right')
para('Apex\u2019s note matures on March 3, 2026 — 18 months from issuance and roughly four months before the other three '
     'notes. Critically, Apex has NO right to convert at maturity (Section 3.2: "this Note shall not convert into Equity '
     'Securities or any other securities"). If no Qualified Financing has closed by March 3, 2026, the full $250,000 '
     'principal plus accrued interest is due and payable in cash, and the Company has no right to satisfy the obligation '
     'in equity. The Company\u2019s burn rate is ~$175,000/month, so a $250,000+ cash demand would consume roughly six weeks '
     'of runway at the worst possible time.')
bullet('If the Series A slips past March 3, 2026, the Company must either (a) repay Apex in cash, (b) negotiate an '
       'extension or amendment with Apex (which will likely require economic concessions), or (c) risk an Event of Default '
       'and acceleration. The Company should begin extension discussions with Apex well before the maturity date.',
       bold_lead='Worst case: ')
bullet('Apex\u2019s maturity is the binding constraint on the Series A timeline. The July 1, 2025 target provides only ~8 '
       'months of cushion before Apex matures. Any slip in the Series A process compresses that cushion quickly.',
       bold_lead='Timeline pressure: ')

h2('4.2 HIGH — MFN clauses may re-price Cascadia and Northstar')
para('As detailed in Section 3.3, Cascadia\u2019s MFN is likely triggered by Apex\u2019s lower cap. If Cascadia (and possibly '
     'Northstar) exercise MFN, the notes convert at a $10M cap instead of $12M, adding ~129,000 shares of dilution. The '
     'Company should model the MFN scenario and, if it intends to avoid it, consider negotiating a waiver or a uniform '
     'amendment with Cascadia and Northstar before the Series A. Note that Cascadia\u2019s MFN right is preserved '
     'indefinitely if notice was not properly given.')

h2('4.3 HIGH — Change-of-control provisions could block a strategic co-investment or acquisition')
para('The CEO has flagged a potential strategic/corporate co-investment alongside the Series A. Two CoC provisions are '
     'relevant:')
bullet('Apex\u2019s CoC payment (1.5x cash, deemed elected if no election is made) is a condition precedent to closing any '
       'Change of Control. A corporate investor acquiring a controlling stake could trigger this and give Apex a blocking '
       'right.', bold_lead='Apex condition precedent: ')
bullet('Cascadia\u2019s 2x cash payment right is the most expensive CoC term and would be triggered by a >50% change of '
       'control.', bold_lead='Cascadia 2x: ')
para('Importantly, a minority strategic co-investment (a corporate investor taking a piece of the Series A, not control) '
     'should NOT trigger the change-of-control definitions, all of which require >50% of voting power or a sale of '
     'substantially all assets. The Company should confirm the co-investor\u2019s stake stays below 50% and that the '
     'transaction is structured as a minority equity investment, not an acquisition. If the corporate investor seeks '
     'board control or a majority stake, the CoC provisions become live.', italic=True, size=9.5)

h2('4.4 MEDIUM — Apex\u2019s "Company Capitalization" ambiguity')
para('The denominator ambiguity (Section 3.2) creates a ~26,650-share swing in Apex\u2019s conversion and affects the MFN '
     'analysis. Series A counsel will likely flag this. Resolve it by written agreement before the round.')

h2('4.5 MEDIUM — Northstar\u2019s QF circularity and information/observer rights')
para('Northstar\u2019s QF definition counts note conversions toward the $2M threshold, creating a circularity that could '
     'delay or complicate the determination of whether a Qualified Financing has occurred. Separately, Northstar\u2019s '
     'information and board-observer rights will need to be addressed in the Series A documents — the Series A lead may '
     'require Northstar to waive or subordinate these rights, and Northstar may resist.')

h2('4.6 MEDIUM — No cross-default or collective amendment mechanic')
para('Because the notes are not a true series, there is no cross-default provision and no majority-holder amendment '
     'mechanic. Any cleanup (uniform amendment, conversion agreement, MFN waiver) requires the consent of all four '
     'holders. A single holdout can extract concessions. The Company should consider negotiating a single omnibus '
     'amendment with all four holders as part of the Series A preparation.')

h2('4.7 LOW — Interest-type and subordination inconsistencies')
para('Okafor\u2019s compounding interest and its unique subordination clause are outliers. Neither is likely to be a '
     'deal-breaker, but both should be normalized if the notes are amended. Apex\u2019s lack of any subordination or '
     'senior-debt covenant is a minor structural gap.')

h2('4.8 LOW — Apex charter reference error')
para('Apex\u2019s no-conflicts representation references an "Amended and Restated Certificate of Incorporation" that does '
     'not exist. This is a scrivener\u2019s error but should be corrected by amendment to avoid a diligence question.')

# ============================================================
# 5. DILUTION MODELING INPUTS
# ============================================================
doc.add_page_break()
h1('5. Dilution Modeling Inputs')

para('The following inputs are provided for Brindley Accounting Partners LLP to run dilution scenarios. All figures assume '
     'a Series A closing on July 1, 2025 and a $2.50/share Series A price (the CEO\u2019s proxy: $20M pre-money on ~8.2M '
     'fully diluted shares). Interest is accrued through July 1, 2025.', italic=True, size=9.5)

h2('5.1 Conversion price per share under each note\u2019s cap')
make_table(
    ['Note', 'Valuation Cap', 'Denominator', 'Cap Price / Share'],
    [
        ['Cascadia', '$12,000,000', '8,200,000 (fully diluted)', '$1.4634'],
        ['Apex', '$10,000,000', '7,200,000 (outstanding only)*', '$1.3889'],
        ['Northstar', '$12,000,000', '8,200,000 (fully diluted)', '$1.4634'],
        ['Okafor', '$15,000,000', '8,200,000 (fully diluted)', '$1.8293'],
    ],
    widths=[1.4, 1.5, 2.2, 1.4], font=9)
para('* Apex\u2019s denominator is ambiguous. If the option pool is included (8,200,000), Apex\u2019s cap price is $1.2195. '
     'Model both.', italic=True, size=8, color=GREY)

doc.add_paragraph()
h2('5.2 Estimated accrued interest as of July 1, 2025')
make_table(
    ['Note', 'Principal', 'Rate', 'Type', 'Days Accrued', 'Accrued Interest', 'Conversion Amount'],
    [
        ['Cascadia', '$500,000', '6.0%', 'Simple', '320', '$26,301.37', '$526,301.37'],
        ['Apex', '$250,000', '8.0%', 'Simple', '301', '$16,493.15', '$266,493.15'],
        ['Northstar', '$400,000', '6.0%', 'Simple', '286', '$18,805.48', '$418,805.48'],
        ['Okafor', '$100,000', '5.0%', 'Compounded', '277', '$3,794.52', '$103,794.52'],
        ['TOTAL', '$1,250,000', '—', '—', '—', '$65,394.52', '$1,315,394.52'],
    ],
    widths=[1.1, 1.0, 0.7, 1.0, 1.0, 1.15, 1.25], font=8.5)

doc.add_paragraph()
h2('5.3 Conversion shares at (a) cap price and (b) $2.50 Series A price')
para('At a $2.50/share Series A price, every note\u2019s cap price is below the discounted Series A price (80% or 85% of '
     '$2.50 = $2.00 or $2.125), so all four notes convert at their CAP price, not the discount. The two columns are '
     'therefore identical at this price point.', italic=True, size=9.5)
make_table(
    ['Note', 'Conversion Amount', 'Cap Price', '(a) Shares at Cap', 'Disc. Price', '(b) Shares at $2.50', 'Applicable Price'],
    [
        ['Cascadia', '$526,301.37', '$1.4634', '359,639', '$2.0000', '359,639', 'Cap'],
        ['Apex', '$266,493.15', '$1.3889', '191,875', '$2.0000', '191,875', 'Cap'],
        ['Northstar', '$418,805.48', '$1.4634', '286,184', '$2.1250', '286,184', 'Cap'],
        ['Okafor', '$103,794.52', '$1.8293', '56,741', '$2.0000', '56,741', 'Cap'],
        ['TOTAL', '$1,315,394.52', '—', '894,439', '—', '894,439', '—'],
    ],
    widths=[1.0, 1.2, 0.85, 1.05, 0.85, 1.15, 0.9], font=8.5)

doc.add_paragraph()
h2('5.4 Pro forma fully diluted capitalization (notes converted at cap)')
make_table(
    ['Component', 'Shares', '% of Fully Diluted'],
    [
        ['Common Stock outstanding (founders)', '7,200,000', '79.17%'],
        ['Option pool (granted + available)', '1,000,000', '11.00%'],
        ['Cascadia (as-converted)', '359,639', '3.95%'],
        ['Apex (as-converted)', '191,875', '2.11%'],
        ['Northstar (as-converted)', '286,184', '3.15%'],
        ['Okafor (as-converted)', '56,741', '0.62%'],
        ['TOTAL (pre-Series A, notes converted)', '9,094,439', '100.00%'],
    ],
    widths=[3.0, 1.5, 1.5], font=9)
para('Note-holder dilution: the four notes convert into 894,439 shares, or 9.84% of the pro forma fully diluted company '
     '(pre-Series A). This compares to the cap table\u2019s principal-only estimate of 874,665 shares (9.64%) — the '
     'difference is accrued interest.', italic=True, size=8.5, color=GREY)

doc.add_paragraph()
h2('5.5 Series A scenario matrix (pre-money $20M–$25M, raise $3M–$5M)')
para('The following matrix shows founder and note-holder ownership across the Series A range, assuming notes convert at '
     'cap and the Series A price is pre-money ÷ 8,200,000 fully diluted shares.', italic=True, size=9.5)
make_table(
    ['Pre-Money', 'Raise', 'Price/Share', 'New Shares', 'Total FD', 'Founder %', 'Notes %', 'New Inv %'],
    [
        ['$20M', '$3M', '$2.4390', '1,230,000', '10,324,439', '52.30%', '8.66%', '11.91%'],
        ['$20M', '$5M', '$2.4390', '2,050,000', '11,144,439', '48.45%', '8.03%', '18.39%'],
        ['$25M', '$3M', '$3.0488', '984,000', '10,078,439', '53.58%', '8.87%', '9.76%'],
        ['$25M', '$5M', '$3.0488', '1,640,000', '10,734,439', '50.31%', '8.33%', '15.28%'],
    ],
    widths=[0.9, 0.7, 1.0, 1.0, 1.1, 0.95, 0.85, 0.9], font=8.5)
para('Founder % is Dr. Vasquez\u2019s 5,400,000 shares as a percentage of total fully diluted shares. Note % is the four '
     'notes\u2019 894,439 shares. New Inv % is the Series A investors\u2019 shares. The remaining ownership is the two '
     'departed co-founders (1,800,000 shares) and the option pool (1,000,000 shares).', italic=True, size=8.5, color=GREY)

doc.add_paragraph()
h2('5.6 MFN sensitivity (Cascadia and Northstar adopt Apex\u2019s $10M cap)')
make_table(
    ['Note', 'Shares at $12M Cap', 'Shares at $10M Cap (MFN)', 'Incremental Shares'],
    [
        ['Cascadia', '359,639', '431,567', '+71,928'],
        ['Northstar', '286,184', '343,420', '+57,236'],
        ['TOTAL MFN IMPACT', '645,823', '774,987', '+129,164'],
    ],
    widths=[1.8, 1.7, 2.0, 1.5], font=9)
para('If MFN is exercised, total note shares rise from 894,439 to 1,023,603, and note-holder ownership rises from 9.84% '
     'to approximately 11.1% of the pro forma fully diluted company (pre-Series A). This is the single largest swing in '
     'the dilution model and should be modeled as a separate scenario.', italic=True, size=8.5, color=GREY)

doc.add_paragraph()
h2('5.7 Apex denominator sensitivity')
make_table(
    ['Apex Denominator', 'Cap Price', 'Conversion Shares', 'Difference'],
    [
        ['7,200,000 (outstanding only)', '$1.3889', '191,875', '—'],
        ['8,200,000 (fully diluted)', '$1.2195', '218,524', '+26,649'],
    ],
    widths=[2.2, 1.3, 1.6, 1.3], font=9)

# ============================================================
# 6. PLAIN-ENGLISH SUMMARY
# ============================================================
doc.add_page_break()
h1('6. Plain-English Summary for the CEO')

para('If you read nothing else, read this.', bold=True, italic=True)

h3('What we agreed to')
para('You raised $1.25M from four investors on four different sets of terms. Cascadia and Northstar got the "standard" '
     'deal ($12M cap, 6% interest). Apex got a better deal for itself (lower $10M cap, higher 8% interest) but gave up '
     'downside protections (no conversion at maturity, no MFN, no pro rata rights). David Okafor got the highest cap '
     '($15M) but the lowest interest rate (5%) and is the only one subordinated to bank debt.')

h3('Does the different cap matter?')
para('Yes, but less than you might think at a $2.50/share Series A price. Because all four caps ($10M–$15M) are below the '
     'Series A price, every note converts at its cap. Apex\u2019s lower cap means Apex gets more shares per dollar invested '
     'than Cascadia or Northstar — about 0.77 shares per dollar vs. 0.68 — but the absolute difference is modest. The '
     'bigger issue is that Apex\u2019s lower cap may let Cascadia and Northstar re-price their own notes via MFN, which '
     'would add ~129,000 shares of dilution.')

h3('Does Apex\u2019s lower cap trigger Cascadia\u2019s MFN?')
para('Almost certainly yes. Cascadia\u2019s note was signed August 15, 2024; Apex\u2019s was signed September 3, 2024 with a '
     'lower cap. Cascadia\u2019s MFN clause lets it adopt Apex\u2019s more favorable terms. Practically, Cascadia could '
     're-price its note from a $12M cap to a $10M cap, increasing its shares by ~72,000. Northstar\u2019s MFN is trickier '
     'because Northstar signed after Apex, but Northstar may argue the "series" language entitles it to conform. You '
     'should assume both could exercise and model accordingly.')

h3('What happens if the Series A doesn\u2019t close by Apex\u2019s maturity?')
para('Apex matures March 3, 2026. Unlike the other three notes, Apex has NO right to convert at maturity — it must be '
     'repaid in cash. If the Series A hasn\u2019t closed by then, you owe Apex $250,000 plus interest in cash, immediately. '
     'At a $175,000/month burn, that\u2019s about six weeks of runway. Your options would be to repay, negotiate an '
     'extension (likely with concessions), or default. This is the most important date on your calendar.')

h3('Does the strategic co-investment trigger change of control?')
para('Not if it\u2019s a minority investment. All four notes define change of control as a >50% change in voting power or a '
     'sale of substantially all assets. A corporate investor taking a minority piece of the Series A should not trigger '
     'any CoC provision. But if the corporate investor seeks control or a majority stake, Apex\u2019s condition-precedent '
     'payment right and Cascadia\u2019s 2x cash right become live and could block the deal. Keep the co-investor below 50% '
     'and structured as a minority equity investment.')

h3('What should we clean up before the Series A?')
bullet('Resolve Apex\u2019s "Company Capitalization" ambiguity in writing.')
bullet('Confirm whether MFN notices were delivered to Cascadia and Northstar; if not, cure promptly.')
bullet('Consider a single omnibus amendment with all four holders to normalize terms and obtain MFN waivers.')
bullet('Begin extension discussions with Apex well before March 3, 2026.')
bullet('Clarify Northstar\u2019s QF circularity with Greenvale Law Group.')
bullet('Correct Apex\u2019s charter reference error.')

# ============================================================
# 7. APPENDIX
# ============================================================
doc.add_page_break()
h1('7. Appendix — Methodology & Assumptions')

h3('Sources reviewed')
bullet('Cascadia Ventures Fund II, LP convertible note, dated August 15, 2024 (executed).')
bullet('Apex Innovation Partners, LLC convertible note, dated September 3, 2024 (executed).')
bullet('Northstar Biofund I, LP convertible note, dated September 18, 2024 (executed).')
bullet('David Okafor convertible note, dated September 27, 2024 (executed).')
bullet('Ridgeline Biosciences, Inc. capitalization table as of September 30, 2024.')

h3('Key assumptions')
bullet('Series A closing date: July 1, 2025 (CEO\u2019s working assumption).')
bullet('Series A price: $2.50/share ($20M pre-money ÷ 8,200,000 fully diluted shares).')
bullet('Fully diluted capitalization (excluding notes): 8,200,000 shares (7,200,000 outstanding + 1,000,000 option pool).')
bullet('Interest accrued on a 365-day year, actual days elapsed, through July 1, 2025.')
bullet('Okafor interest compounded annually on each anniversary of issuance.')
bullet('All notes convert at the lesser of cap price and discounted Series A price.')
bullet('No MFN exercise in the base case; MFN modeled separately in Section 5.6.')
bullet('No anti-dilution adjustments, no additional issuances, and no changes to the option pool between the cap table '
       'date and the Series A closing.')

h3('Limitations')
para('This memorandum is based solely on the executed notes and the September 30, 2024 cap table provided. It does not '
     'reflect any side letters, board consents, Note Purchase Agreements (other than the Cascadia note\u2019s reference '
     'thereto), or correspondence with investor counsel that may contain additional terms. The Cascadia Note Purchase '
     'Agreement in particular should be reviewed to confirm it contains no terms not reflected in the note. This '
     'memorandum is privileged attorney work product prepared for the Company and is not a legal opinion or tax advice. '
     'Dilution figures are estimates for modeling purposes and should be confirmed by Brindley Accounting Partners LLP '
     'and Series A counsel.', italic=True, size=9.5)

doc.add_paragraph()
end = doc.add_paragraph()
end.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = end.add_run('— End of Memorandum —')
r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GREY

doc.save('output/convertible-note-term-extraction.docx')
print('Saved.')
