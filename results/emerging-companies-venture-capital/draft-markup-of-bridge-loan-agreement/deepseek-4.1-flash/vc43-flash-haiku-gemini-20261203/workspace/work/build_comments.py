# -*- coding: utf-8 -*-
"""Build comments.json by anchoring each change's comment to a distinctive
snippet of the inserted (or deleted) text that will exist in the redlined doc."""
import sys, json, re
sys.path.insert(0, "work")
import changes as CH

def clean(s):
    return s.replace("__SQ_MDASH__", "\u2014")

comments = []

def anchor_from_edit(find, repl):
    """Pick a distinctive snippet from repl (inserted text) if present, else find."""
    src = repl if repl else find
    src = clean(src)
    # strip leading list markers / quotes
    src = src.strip()
    # take a chunk of up to ~60 chars, trimmed at word boundary
    if len(src) <= 60:
        return src
    cut = src[:60]
    # trim to last space
    if " " in cut:
        cut = cut[:cut.rfind(" ")]
    return cut

for idx, edits, comment in CH.CHANGES:
    find, repl = edits[0]
    a = anchor_from_edit(find, repl)
    comments.append({"anchor_text": a, "author": "Marcus Chen (Fernwood & Hale LLP)", "comment": comment})

for after_idx, text, comment, style_from in CH.INSERT_AFTER:
    a = anchor_from_edit(text, text)
    comments.append({"anchor_text": a, "author": "Marcus Chen (Fernwood & Hale LLP)", "comment": comment})

json.dump(comments, open("work/comments.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", len(comments), "comments")
for c in comments:
    print(" -", repr(c["anchor_text"][:70]))
