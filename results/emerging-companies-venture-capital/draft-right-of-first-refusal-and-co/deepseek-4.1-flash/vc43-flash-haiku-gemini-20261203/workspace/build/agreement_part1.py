# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from helpers import *
from helpers import _runs
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def build():
    d = new_doc()
    add_footer(d, "Amended and Restated Right of First Refusal and Co-Sale Agreement — Silverleaf Therapeutics, Inc.")

    # ---------- TITLE ----------
    center(d, "AMENDED AND RESTATED", bold=True, size=Pt(13), space_after=Pt(0))
    center(d, "RIGHT OF FIRST REFUSAL AND CO-SALE AGREEMENT", bold=True, size=Pt(13), space_after=Pt(14))
    center(d, "dated as of", space_after=Pt(2))
    center(d, "December 2, 2024", bold=True, space_after=Pt(14))
    center(d, "among", space_after=Pt(10))
    center(d, "SILVERLEAF THERAPEUTICS, INC.", bold=True, space_after=Pt(2))
    center(d, "a Delaware corporation", space_after=Pt(10))
    center(d, "THE INVESTORS LISTED ON EXHIBIT A HERETO", bold=True, space_after=Pt(10))
    center(d, "and", space_after=Pt(10))
    center(d, "THE KEY HOLDERS LISTED ON EXHIBIT B HERETO", bold=True, space_after=Pt(16))

    body(d, "This AMENDED AND RESTATED RIGHT OF FIRST REFUSAL AND CO-SALE AGREEMENT (this \u201cAgreement\u201d) is entered into as of December 2, 2024, by and among Silverleaf Therapeutics, Inc., a Delaware corporation (the \u201cCompany\u201d), the investors listed on Exhibit A hereto (each, an \u201cInvestor\u201d and collectively, the \u201cInvestors\u201d), and the key holders listed on Exhibit B hereto (each, a \u201cKey Holder\u201d and collectively, the \u201cKey Holders\u201d). This Agreement is entered into in connection with, and as a condition to the closing of the transactions contemplated by, that certain Series B Preferred Stock Purchase Agreement dated as of December 2, 2024, by and among the Company and the purchasers named therein (the \u201cPurchase Agreement\u201d).")

    body(d, "This Agreement amends, restates, supersedes, and replaces in its entirety that certain Right of First Refusal and Co-Sale Agreement dated as of November 15, 2022, by and among the Company, the investors party thereto, and the key holders party thereto (the \u201cPrior ROFR Agreement\u201d), which Prior ROFR Agreement shall have no further force or effect from and after the date hereof except as expressly provided herein.")

    # ---------- RECITALS ----------
    h1(d, "RECITALS")
    body(d, "**WHEREAS**, the Company was incorporated in the State of Delaware on March 12, 2021, and is engaged in the business of developing therapeutics and related biotechnology applications;")
    body(d, "**WHEREAS**, the Key Holders are founders and key employees of the Company who hold shares of the Company\u2019s Common Stock, par value $0.0001 per share (the \u201cCommon Stock\u201d), as more particularly described on Exhibit B hereto;")
    body(d, "**WHEREAS**, the Company has authorized the sale and issuance of 8,400,000 shares of its Series B Preferred Stock, $0.0001 par value per share (the \u201cSeries B Preferred Stock\u201d), at a purchase price of $2.50 per share, for aggregate gross proceeds of $21,000,000 (the \u201cSeries B Financing\u201d), pursuant to the Purchase Agreement;")
    body(d, "**WHEREAS**, in connection with the Series B Financing, the Company has filed an Amended and Restated Certificate of Incorporation (the \u201cRestated Certificate\u201d) with the Secretary of State of the State of Delaware, which Restated Certificate authorizes the Series B Preferred Stock and sets forth the rights, preferences, privileges, and restrictions thereof;")
    body(d, "**WHEREAS**, it is a condition to the closing of the transactions contemplated by the Purchase Agreement that the Company, the Investors, and the Key Holders enter into this Agreement to provide for certain restrictions on the transfer of shares of Common Stock held by the Key Holders, including rights of first refusal in favor of the Company and the Investors, and co-sale rights in favor of the Investors;")
    body(d, "**WHEREAS**, the Company, the Investors, and the Key Holders each desire to enter into this Agreement on the terms and conditions set forth herein, and to amend and restate the Prior ROFR Agreement in its entirety as set forth herein;")
    body(d, "**NOW, THEREFORE**, in consideration of the mutual promises, covenants, and agreements set forth herein, and for other good and valuable consideration, the receipt and sufficiency of which are hereby acknowledged, the parties hereto agree as follows:")

    # ---------- SECTION 1 DEFINITIONS ----------
    h1(d, "SECTION 1 \u2014 DEFINITIONS")
    body(d, "As used in this Agreement, the following terms shall have the meanings set forth below:")

    defs = [
        ("\u201cAffiliate\u201d", "shall mean, with respect to any specified Person, any other Person that directly or indirectly controls, is controlled by, or is under common control with, such specified Person. For purposes of this definition, \u201ccontrol\u201d (including, with correlative meanings, the terms \u201ccontrolling,\u201d \u201ccontrolled by,\u201d and \u201cunder common control with\u201d) means the possession, directly or indirectly, of the power to direct or cause the direction of the management or policies of a Person, whether through the ownership of voting securities, by contract, or otherwise. With respect to an Investor, the term \u201cAffiliate\u201d shall include, without limitation, any fund, entity, or account managed by the same management company, investment adviser, or general partner as such Investor, or by an Affiliate of such management company, investment adviser, or general partner, and any successor fund thereof."),
        ("\u201cBoard of Directors\u201d or \u201cBoard\u201d", "shall mean the board of directors of the Company, as constituted from time to time."),
        ("\u201cBusiness Day\u201d", "shall mean any day other than a Saturday, a Sunday, or a day on which commercial banks in Boston, Massachusetts are authorized or required by law to be closed."),
        ("\u201cCapital Stock\u201d", "shall mean all shares of Common Stock and Preferred Stock of the Company, whether now outstanding or hereafter issued."),
        ("\u201cCharitable Organization\u201d", "shall mean any organization described in Section 501(c)(3) of the Internal Revenue Code of 1986, as amended, and exempt from federal income taxation under Section 501(a) thereof."),
        ("\u201cCommon Stock\u201d", "shall mean the Common Stock, $0.0001 par value per share, of the Company."),
        ("\u201cCompany\u201d", "shall mean Silverleaf Therapeutics, Inc., a Delaware corporation, and any successor entity thereto."),
        ("\u201cCompany Notice\u201d", "shall have the meaning set forth in Section 2.2."),
        ("\u201cCompany ROFR Notice\u201d", "shall have the meaning set forth in Section 3.1."),
        ("\u201cCompetitor\u201d", "shall have the meaning set forth in Section 5.9."),
        ("\u201cDeemed Liquidation Event\u201d", "shall have the meaning ascribed to such term in the Restated Certificate, as in effect from time to time."),
        ("\u201cEquity Securities\u201d", "shall mean all shares of Capital Stock and all options, warrants, convertible securities, and other rights to acquire shares of Capital Stock, whether now outstanding or hereafter issued."),
        ("\u201cExempt Transfer\u201d", "shall have the meaning set forth in Section 4."),
        ("\u201cFamily Member\u201d", "shall mean, with respect to any natural person, such person\u2019s spouse, domestic partner, parents, siblings, children (whether natural or adopted), grandchildren, or the spouses or domestic partners of any of the foregoing."),
        ("\u201cInvestor Notice\u201d", "shall have the meaning set forth in Section 3.2."),
        ("\u201cInvestor Pro Rata Portion\u201d", "shall mean, with respect to each Investor, a fraction, the numerator of which is the number of shares of Common Stock issuable upon conversion of all shares of Preferred Stock then held by such Investor, and the denominator of which is the total number of shares of Common Stock issuable upon conversion of all outstanding shares of Preferred Stock then held by all Investors."),
        ("\u201cInvestors\u201d", "shall mean the persons and entities listed on Exhibit A hereto, and any assignees or transferees of shares of Preferred Stock who become parties to this Agreement in accordance with the terms hereof."),
        ("\u201cKey Holder Shares\u201d", "shall mean, with respect to each Key Holder, (a) all shares of Common Stock now owned or hereafter acquired by such Key Holder (including shares held in the name of such Key Holder by a nominee, custodian, or other person or entity for the benefit of such Key Holder), (b) all shares of Common Stock issuable upon the exercise or conversion of any Equity Securities now owned or hereafter acquired by such Key Holder, and (c) any shares of Common Stock otherwise acquired by such Key Holder after the date hereof, including by way of stock split, stock dividend, or other distribution with respect to such shares."),
        ("\u201cKey Holders\u201d", "shall mean the persons listed on Exhibit B hereto, and any persons who hereafter become parties to this Agreement as Key Holders pursuant to Section 10.11 or otherwise."),
        ("\u201cOffered Shares\u201d", "shall have the meaning set forth in Section 2.1."),
        ("\u201cPermitted Transferee\u201d", "shall mean any Person to whom a Key Holder Transfers Key Holder Shares in an Exempt Transfer described in Section 4(a), 4(b), 4(e), or 4(f), and who executes and delivers a joinder agreement in the form attached hereto as Exhibit C."),
        ("\u201cPerson\u201d", "shall mean any individual, corporation, partnership, limited liability company, trust, estate, association, joint venture, governmental entity, or other entity of any kind or nature."),
        ("\u201cPreferred Stock\u201d", "shall mean the Series A Preferred Stock, $0.0001 par value per share, of the Company, and the Series B Preferred Stock, $0.0001 par value per share, of the Company, or any shares of preferred stock issued upon the reclassification, exchange, or conversion thereof."),
        ("\u201cProposed Transfer\u201d", "shall have the meaning set forth in Section 2.1."),
        ("\u201cProposed Transferee\u201d", "shall have the meaning set forth in Section 2.1."),
        ("\u201cPurchase Agreement\u201d", "shall mean the Series B Preferred Stock Purchase Agreement, dated as of December 2, 2024, by and among the Company and the purchasers named therein, as may be amended from time to time."),
        ("\u201cQualified IPO\u201d", "shall mean a firm-commitment underwritten public offering of shares of Common Stock by the Company pursuant to an effective registration statement filed under the Securities Act of 1933, as amended, on a national securities exchange (including the New York Stock Exchange or The Nasdaq Stock Market), with aggregate gross proceeds to the Company of at least $50,000,000 (before deduction of underwriting discounts and commissions) and at a pre-money valuation of the Company (as determined immediately prior to the pricing of the offering) of not less than $150,000,000."),
        ("\u201cRestated Certificate\u201d", "shall mean the Company\u2019s Amended and Restated Certificate of Incorporation, as amended, restated, supplemented, or otherwise modified from time to time."),
        ("\u201cTransfer\u201d", "shall mean any direct or indirect sale, assignment, transfer, pledge, hypothecation, encumbrance, gift, bequest, or other disposition, whether voluntary or involuntary, by operation of law or otherwise, including without limitation any transfer by means of a merger, consolidation, or similar transaction."),
        ("\u201cTransfer Notice\u201d", "shall have the meaning set forth in Section 2.1."),
    ]
    for term, defn in defs:
        p = d.add_paragraph()
        _runs(p, term + " " + defn)
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.3)
        p.paragraph_format.space_after = Pt(8)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    return d

if __name__ == '__main__':
    d = build()
    d.save('build/part1.docx')
    print("part1 ok")
