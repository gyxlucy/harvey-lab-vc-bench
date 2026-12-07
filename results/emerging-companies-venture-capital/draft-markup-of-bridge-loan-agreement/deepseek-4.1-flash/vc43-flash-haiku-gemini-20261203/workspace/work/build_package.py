# -*- coding: utf-8 -*-
"""Build comments.xml, register the part, and copy the redlined document.xml
into the unpacked tree."""
import json, shutil, os
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
COMMENTS_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"
COMMENTS_REL = f"{REL}/comments"
AUTHOR = "Marcus Chen (Fernwood & Hale LLP)"
DATE = "2025-03-05T00:00:00Z"

WD = "work/draft_unpacked"

# 1) copy redlined document.xml
shutil.copy("work/redlined_document.xml", f"{WD}/word/document.xml")

# 2) build comments.xml
comments = json.load(open("work/comments_out.json", encoding="utf-8"))
root = etree.Element(f"{{{W}}}comments", nsmap={"w": W})
for c in comments:
    cm = etree.SubElement(root, f"{{{W}}}comment")
    cm.set(f"{{{W}}}id", str(c["id"]))
    cm.set(f"{{{W}}}author", AUTHOR)
    cm.set(f"{{{W}}}date", DATE)
    cm.set(f"{{{W}}}initials", "MC")
    p = etree.SubElement(cm, f"{{{W}}}p")
    r = etree.SubElement(p, f"{{{W}}}r")
    t = etree.SubElement(r, f"{{{W}}}t")
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = c["text"]
etree.ElementTree(root).write(f"{WD}/word/comments.xml",
                              xml_declaration=True, encoding="UTF-8", standalone=True)

# 3) content types
ct_path = f"{WD}/[Content_Types].xml"
ct = etree.parse(ct_path); ctr = ct.getroot()
if not any(o.get("PartName") == "/word/comments.xml" for o in ctr.findall(f"{{{CT}}}Override")):
    o = etree.SubElement(ctr, f"{{{CT}}}Override")
    o.set("PartName", "/word/comments.xml")
    o.set("ContentType", COMMENTS_TYPE)
ct.write(ct_path, xml_declaration=True, encoding="UTF-8", standalone=True)

# 4) relationship
rels_path = f"{WD}/word/_rels/document.xml.rels"
rt = etree.parse(rels_path); rr = rt.getroot()
if not any(rel.get("Type") == COMMENTS_REL for rel in rr):
    used = {rel.get("Id") for rel in rr}
    n = 1
    while f"rId{n}" in used: n += 1
    rel = etree.SubElement(rr, f"{{{PR}}}Relationship")
    rel.set("Id", f"rId{n}")
    rel.set("Type", COMMENTS_REL)
    rel.set("Target", "comments.xml")
rt.write(rels_path, xml_declaration=True, encoding="UTF-8", standalone=True)

print("package parts updated")
