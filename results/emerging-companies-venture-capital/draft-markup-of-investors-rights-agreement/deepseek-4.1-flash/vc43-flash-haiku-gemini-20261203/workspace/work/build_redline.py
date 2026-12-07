# -*- coding: utf-8 -*-
import copy, sys, zipfile, shutil
from pathlib import Path
from lxml import etree
sys.path.insert(0, "work")
from redline_engine import (W, XML, q, para_text, get_runs, make_run_like,
                            make_ins, make_del, apply_replacements)
from edits import EDITS

AUTHOR = "Birchwood & Sato LLP (Company Counsel)"
WHEN = "2025-03-20T00:00:00Z"

SRC = Path("work/draft_unpacked")
DOC = SRC / "word" / "document.xml"

tree = etree.parse(str(DOC))
body = tree.getroot().find(q("body"))
paras = [ch for ch in body if etree.QName(ch).localname == "p"]

rev_id = 1

# 1) Apply text replacements
for idx, reps in EDITS.items():
    p = paras[idx]
    rev_id = apply_replacements(p, reps, rev_id, AUTHOR, WHEN)

# 2) Insert new paragraphs. We insert AFTER a given paragraph element.
def new_para_like(template_p, text, indent=False):
    """Create a new paragraph cloned from template_p's pPr, with a single run."""
    p = etree.Element(q("p"))
    ppr = template_p.find(q("pPr"))
    if ppr is not None:
        p.append(copy.deepcopy(ppr))
    # find a run to clone rPr from
    runs = get_runs(template_p)
    tmpl_run = runs[0][0] if runs else None
    if tmpl_run is not None:
        p.append(make_run_like(tmpl_run, text))
    else:
        r = etree.SubElement(p, q("r"))
        t = etree.SubElement(r, q("t"))
        t.set(f"{{{XML}}}space", "preserve")
        t.text = text
    return p

def new_para_ins(template_p, text):
    """Create a new paragraph whose content is a tracked insertion."""
    p = etree.Element(q("p"))
    ppr = template_p.find(q("pPr"))
    if ppr is not None:
        p.append(copy.deepcopy(ppr))
    runs = get_runs(template_p)
    tmpl_run = runs[0][0] if runs else None
    global rev_id
    if tmpl_run is not None:
        p.append(make_ins(tmpl_run, text, rev_id, AUTHOR, WHEN))
        rev_id += 1
    else:
        r = etree.SubElement(p, q("r"))
        t = etree.SubElement(r, q("t"))
        t.set(f"{{{XML}}}space", "preserve")
        t.text = text
    return p

# Insert 2.8 and 2.9 after paragraph index 70 (2.7)
anchor = paras[70]
tmpl = paras[65]  # body paragraph style
new28 = new_para_ins(tmpl,
    "2.8 Confidentiality. Each Investor and each Holder that receives information under this Section 2 agrees to hold such information in strict confidence and shall not disclose such information to any third party without the prior written consent of the Company, except that such Investor or Holder may disclose such information: (a) to its attorneys, accountants, consultants, and other professionals to the extent necessary for the evaluation and management of its investment in the Company, provided that such recipients are bound by obligations of confidentiality no less restrictive than those set forth herein; (b) to any affiliate, partner, member, stockholder, or wholly owned subsidiary of such Investor or Holder in the ordinary course of business, provided that such recipient is bound by obligations of confidentiality no less restrictive than those set forth herein; or (c) as may be required by applicable law, regulation, or legal process, provided that the Investor or Holder shall give the Company prompt written notice of such required disclosure (to the extent legally permissible) and shall cooperate with the Company to obtain a protective order or other appropriate remedy. Each Investor and Holder further agrees not to use any information received under this Section 2 for any purpose other than monitoring and managing its investment in the Company, and not to disclose any such information to any portfolio company, co-investor, or other person that is a Competitor. Upon the Company's request or upon termination of such Investor's or Holder's information rights, such Investor or Holder shall promptly return or destroy all confidential information received from the Company.")
new29 = new_para_ins(tmpl,
    "2.9 Competitive Information Limitation. Notwithstanding anything in this Section 2 to the contrary, the Company shall not be obligated to provide information under Sections 2.1 through 2.4 to any Major Investor if the Board of Directors reasonably determines in good faith that such Major Investor (or any entity controlling, controlled by, or under common control with such Major Investor) is a Competitor of the Company or is an investor in, advisor to, or otherwise affiliated with a Competitor of the Company. For purposes of this Agreement, \"Competitor\" means any person or entity that derives more than twenty-five percent (25%) of its consolidated annual revenue from products or services that are competitive with the Company's products or services. In the event of such a determination, the Company shall notify such Major Investor in writing of such determination and the reasonable basis therefor within ten (10) business days. The affected Major Investor shall have thirty (30) days following receipt of such notice to cure the competitive concern identified by the Board (for example, by establishing an information barrier or ethical wall reasonably satisfactory to the Board), and if such cure is effected to the Board's reasonable satisfaction, the Company's obligation to provide information to such Major Investor shall be reinstated.")
anchor.addnext(new29)
anchor.addnext(new28)

# Insert Schedule 9.2 reference after paragraph 205 (9.2(e))
anchor2 = paras[205]
new_sched = new_para_ins(tmpl,
    "9.2(f) Schedule 9.2 sets forth a true, correct, and complete description of all Intellectual Property that is subject to rights retained by the United States government or any other governmental or quasi-governmental entity, including the USDA SBIR Phase II grant awarded to the Company on June 15, 2023, and the nature of such retained rights. The representations and warranties in this Section 9.2 are qualified in their entirety by the disclosures set forth on Schedule 9.2.")
anchor2.addnext(new_sched)

tree.write(str(DOC), xml_declaration=True, encoding="UTF-8", standalone=True)
print("document.xml updated; rev_id =", rev_id)
