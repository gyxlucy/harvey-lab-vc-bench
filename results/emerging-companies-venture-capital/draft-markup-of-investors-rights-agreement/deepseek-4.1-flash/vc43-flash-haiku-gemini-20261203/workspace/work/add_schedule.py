# -*- coding: utf-8 -*-
import copy, sys
from lxml import etree
sys.path.insert(0, "work")
from redline_engine import W, XML, q, get_runs, make_run_like, make_ins

AUTHOR = "Birchwood & Sato LLP (Company Counsel)"
WHEN = "2025-03-20T00:00:00Z"
DOC = "work/draft_unpacked/word/document.xml"
tree = etree.parse(DOC)
body = tree.getroot().find(q("body"))
paras = [ch for ch in body if etree.QName(ch).localname == "p"]

# find last paragraph (index 316) and the sectPr
last_p = paras[-1]
tmpl = paras[65]

rev_id = 200
def ins_para(text, bold=False):
    global rev_id
    p = etree.Element(q("p"))
    ppr = tmpl.find(q("pPr"))
    if ppr is not None:
        p.append(copy.deepcopy(ppr))
    runs = get_runs(tmpl)
    tmpl_run = runs[0][0]
    ins = make_ins(tmpl_run, text, rev_id, AUTHOR, WHEN)
    rev_id += 1
    p.append(ins)
    return p

# Insert after last paragraph, before sectPr
sect = body.find(q("sectPr"))
lines = [
    "",
    "SCHEDULE 9.2",
    "GOVERNMENT-FUNDED INTELLECTUAL PROPERTY",
    "The following Intellectual Property of the Company is subject to rights retained by the United States government or other governmental or quasi-governmental entities, and the representations and warranties set forth in Section 9.2 are qualified by the following disclosures:",
    "1. USDA SBIR Phase II Grant. Grant awarded to the Company on June 15, 2023, in the amount of $1,150,000. A portion of the Company's computer vision and weed-identification algorithms were developed or substantially refined using funds from this grant. Under the Bayh-Dole Act (35 U.S.C. Sections 200-212), the United States government retains a nonexclusive, nontransferable, irrevocable, paid-up license to practice or have practiced the subject inventions for governmental purposes, and march-in rights under 35 U.S.C. Section 203. The Company also has ongoing federal reporting obligations in connection with this grant.",
    "2. Future Government Funding. The Company may in the future receive additional government grants, contracts, or awards (including from the USDA, DOE, NSF, or DARPA), and any Intellectual Property developed in connection therewith may be subject to similar retained government rights.",
]
for ln in lines:
    p = ins_para(ln)
    if sect is not None:
        sect.addprevious(p)
    else:
        body.append(p)

tree.write(DOC, xml_declaration=True, encoding="UTF-8", standalone=True)
print("schedule added")
