# -*- coding: utf-8 -*-
from helpers import *
from helpers import _runs
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def sig_and_exhibits(d):
    # ---------- SIGNATURE PAGES ----------
    page_break(d)
    center(d, "[SIGNATURE PAGES FOLLOW]", bold=True, space_after=Pt(16))
    body(d, "**IN WITNESS WHEREOF**, the parties hereto have executed this Amended and Restated Right of First Refusal and Co-Sale Agreement as of the date first written above.")

    def sigblock(name_lines, addr=None, email=None, shares=None):
        p = d.add_paragraph(); _runs(p, "By: ______________________________", bold=False)
        p.paragraph_format.space_after = Pt(2)
        for ln in name_lines:
            q = d.add_paragraph(); _runs(q, ln); q.paragraph_format.space_after = Pt(2)
        if addr:
            q = d.add_paragraph(); _runs(q, "Address: " + addr); q.paragraph_format.space_after = Pt(2)
        if email:
            q = d.add_paragraph(); _runs(q, "Email: " + email); q.paragraph_format.space_after = Pt(2)
        if shares:
            q = d.add_paragraph(); _runs(q, "Shares of Common Stock: " + shares); q.paragraph_format.space_after = Pt(2)
        d.add_paragraph().paragraph_format.space_after = Pt(6)

    h2(d, "COMPANY:")
    p = d.add_paragraph(); _runs(p, "SILVERLEAF THERAPEUTICS, INC.", bold=True); p.paragraph_format.space_after = Pt(4)
    sigblock(["Name: Dr. Anisha Mehta", "Title: Chief Executive Officer", "Date: December 2, 2024"])

    h2(d, "INVESTORS:")
    for nm, gp, signer, title, addr, email in [
        ("PINECREST VENTURES, LP", "By: Pinecrest Ventures Management, LLC, its General Partner", "Sarah Lindholm", "Managing Partner", "1200 Sand Hill Way, Suite 400, Menlo Park, CA 94025", "slindholm@pinecrestventures.com"),
        ("NORTHBRIDGE HEALTH CAPITAL, LLC", None, "James Whitfield", "Managing Member", "55 Federal Street, Floor 22, Boston, MA 02110", "jwhitfield@northbridgehc.com"),
        ("HORIZON SEED PARTNERS FUND I, LP", "By: Horizon Seed Partners Management, LLC, its General Partner", "David Tanaka", "Managing Partner", "750 Battery Street, Suite 600, San Francisco, CA 94111", "dtanaka@horizonseedpartners.com"),
    ]:
        p = d.add_paragraph(); _runs(p, nm, bold=True); p.paragraph_format.space_after = Pt(2)
        if gp:
            q = d.add_paragraph(); _runs(q, gp); q.paragraph_format.space_after = Pt(2)
        sigblock(["Name: " + signer, "Title: " + title, "Date: December 2, 2024"], addr=addr, email=email)

    h2(d, "KEY HOLDERS:")
    for nm, addr, email, shares in [
        ("Dr. Anisha Mehta", "17 Brattle Lane, Cambridge, MA 02138", "amehta@silverleaftherapeutics.com", "4,150,000 (plus 50,000 shares held by the Mehta Family Irrevocable Trust)"),
        ("Dr. Thomas Engel", "92 Elm Park Road, Brookline, MA 02445", "tengel@silverleaftherapeutics.com", "3,800,000"),
        ("Marcus Reyes", "205 Highland Avenue, Somerville, MA 02143", "mreyes@silverleaftherapeutics.com", "600,000"),
    ]:
        p = d.add_paragraph(); _runs(p, "______________________________"); p.paragraph_format.space_after = Pt(2)
        q = d.add_paragraph(); _runs(q, nm, bold=True); q.paragraph_format.space_after = Pt(2)
        q = d.add_paragraph(); _runs(q, "Date: December 2, 2024"); q.paragraph_format.space_after = Pt(2)
        q = d.add_paragraph(); _runs(q, "Address: " + addr); q.paragraph_format.space_after = Pt(2)
        q = d.add_paragraph(); _runs(q, "Email: " + email); q.paragraph_format.space_after = Pt(2)
        q = d.add_paragraph(); _runs(q, "Shares of Common Stock: " + shares); q.paragraph_format.space_after = Pt(10)

    # ---------- EXHIBIT A ----------
    page_break(d)
    h1(d, "EXHIBIT A")
    center(d, "INVESTORS", bold=True, space_after=Pt(12))
    t = d.add_table(rows=1, cols=4); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = ["Investor Name", "Address", "Series A Preferred Stock", "Series B Preferred Stock"]
    for i, htxt in enumerate(hdr):
        set_cell(t.rows[0].cells[i], htxt, bold=True); shade(t.rows[0].cells[i])
    rows = [
        ("Pinecrest Ventures, LP", "1200 Sand Hill Way, Suite 400, Menlo Park, CA 94025", "\u2014", "4,800,000"),
        ("Northbridge Health Capital, LLC", "55 Federal Street, Floor 22, Boston, MA 02110", "\u2014", "2,400,000"),
        ("Horizon Seed Partners Fund I, LP", "750 Battery Street, Suite 600, San Francisco, CA 94111", "3,000,000", "1,200,000"),
    ]
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r): set_cell(cells[i], v)
    body(d, "Each Investor\u2019s Investor Pro Rata Portion, calculated as of the date hereof on an as-converted to Common Stock basis, is as follows: Horizon Seed Partners Fund I, LP \u2014 36.84%; Pinecrest Ventures, LP \u2014 42.11%; and Northbridge Health Capital, LLC \u2014 21.05%.", space_after=Pt(6))

    # ---------- EXHIBIT B ----------
    page_break(d)
    h1(d, "EXHIBIT B")
    center(d, "KEY HOLDERS", bold=True, space_after=Pt(12))
    t = d.add_table(rows=1, cols=4); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = ["Key Holder Name", "Address", "Shares of Common Stock", "Email"]
    for i, htxt in enumerate(hdr):
        set_cell(t.rows[0].cells[i], htxt, bold=True); shade(t.rows[0].cells[i])
    rows = [
        ("Dr. Anisha Mehta", "17 Brattle Lane, Cambridge, MA 02138", "4,150,000", "amehta@silverleaftherapeutics.com"),
        ("Dr. Thomas Engel", "92 Elm Park Road, Brookline, MA 02445", "3,800,000", "tengel@silverleaftherapeutics.com"),
        ("Marcus Reyes", "205 Highland Avenue, Somerville, MA 02143", "600,000", "mreyes@silverleaftherapeutics.com"),
    ]
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r): set_cell(cells[i], v)
    body(d, "Note: The 50,000 shares of Common Stock held by the Mehta Family Irrevocable Trust (EIN 61-7894532; Vikram Mehta, Trustee), which were transferred by Dr. Anisha Mehta on August 3, 2023, constitute Key Holder Shares and remain subject to this Agreement. The Mehta Family Irrevocable Trust shall execute a joinder agreement in the form attached hereto as Exhibit C.", space_after=Pt(6))

    # ---------- EXHIBIT C ----------
    page_break(d)
    h1(d, "EXHIBIT C")
    center(d, "FORM OF JOINDER AGREEMENT", bold=True, space_after=Pt(12))
    body(d, "This Joinder Agreement (this \u201cJoinder\u201d) is executed and delivered as of the date set forth below by the undersigned (the \u201cNew Party\u201d) in favor of Silverleaf Therapeutics, Inc., a Delaware corporation (the \u201cCompany\u201d), the Investors party to the Agreement (as defined below), and the Key Holders party to the Agreement.")
    h3(d, "RECITALS")
    body(d, "The Company, certain Investors, and certain Key Holders have entered into that certain Amended and Restated Right of First Refusal and Co-Sale Agreement dated as of December 2, 2024 (as amended from time to time, the \u201cAgreement\u201d). Capitalized terms used but not defined herein shall have the meanings ascribed to them in the Agreement.")
    body(d, "Pursuant to Section 10.11 of the Agreement (or, in the case of a Permitted Transferee, as a condition to an Exempt Transfer under Section 4), the Company requires the New Party to execute and deliver this Joinder as a condition to the issuance or Transfer of shares of Common Stock to the New Party.")
    h3(d, "AGREEMENT")
    body(d, "The undersigned New Party hereby acknowledges that the undersigned has read and understands the Agreement, and agrees that upon execution and delivery of this Joinder, the undersigned shall become a party to the Agreement and shall be fully bound by, and subject to, all of the covenants, terms, and conditions of the Agreement as if the undersigned were an original Key Holder party thereto, including without limitation the rights of first refusal, co-sale rights, and transfer restrictions set forth therein. The shares of Common Stock held by the New Party shall constitute \u201cKey Holder Shares\u201d under the Agreement.")
    body(d, "This Joinder shall be governed by and construed in accordance with the internal laws of the State of Delaware, without regard to the principles of conflicts of law.")
    p = d.add_paragraph(); _runs(p, "NEW PARTY:", bold=True); p.paragraph_format.space_after = Pt(4)
    for ln in ["______________________________", "Name: ______________________", "Date: ______________________", "Address: ______________________", "Number of Shares of Common Stock: ______________________"]:
        q = d.add_paragraph(); _runs(q, ln); q.paragraph_format.space_after = Pt(2)
    d.add_paragraph()
    p = d.add_paragraph(); _runs(p, "Accepted and acknowledged:", bold=True); p.paragraph_format.space_after = Pt(4)
    p = d.add_paragraph(); _runs(p, "SILVERLEAF THERAPEUTICS, INC.", bold=True); p.paragraph_format.space_after = Pt(2)
    for ln in ["By: ______________________", "Name: ______________________", "Title: ______________________", "Date: ______________________"]:
        q = d.add_paragraph(); _runs(q, ln); q.paragraph_format.space_after = Pt(2)

    # ---------- EXHIBIT D ----------
    page_break(d)
    h1(d, "EXHIBIT D")
    center(d, "FORM OF SPOUSAL CONSENT", bold=True, space_after=Pt(12))
    body(d, "The undersigned is the spouse of ______________________ (the \u201cKey Holder\u201d), a party to that certain Amended and Restated Right of First Refusal and Co-Sale Agreement dated as of December 2, 2024 (the \u201cAgreement\u201d), by and among Silverleaf Therapeutics, Inc., a Delaware corporation, the Investors party thereto, and the Key Holders party thereto. Capitalized terms used but not defined herein shall have the meanings ascribed to them in the Agreement.")
    body(d, "The undersigned hereby acknowledges that he or she has read and understands the Agreement, and is aware that, by the provisions of the Agreement, the Key Holder has agreed to certain restrictions on the Transfer of the Key Holder Shares, including rights of first refusal in favor of the Company and the Investors and co-sale rights in favor of the Investors.")
    body(d, "The undersigned hereby consents to, approves of, and agrees to be bound by the provisions of the Agreement, and agrees that any interest that the undersigned may have in the Key Holder Shares, whether as community property, marital property, or otherwise, shall be subject to the provisions of the Agreement. The undersigned agrees that he or she will take no action to circumvent or avoid the provisions of the Agreement, and that the Key Holder may Transfer the Key Holder Shares in accordance with the Agreement without the further consent of the undersigned.")
    body(d, "This Spousal Consent shall be governed by and construed in accordance with the internal laws of the State of Delaware, without regard to the principles of conflicts of law.")
    for ln in ["______________________________", "Name: ______________________", "Date: ______________________"]:
        q = d.add_paragraph(); _runs(q, ln); q.paragraph_format.space_after = Pt(2)

    return d
