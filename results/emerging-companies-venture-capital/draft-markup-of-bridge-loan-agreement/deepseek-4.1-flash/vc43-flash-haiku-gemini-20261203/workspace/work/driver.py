# -*- coding: utf-8 -*-
import sys, json
sys.path.insert(0, "work")
from engine2 import Redliner
import changes as CH

SRC = "work/draft_unpacked/word/document.xml"
OUT = "work/redlined_document.xml"

r = Redliner(SRC)

# 1) Apply paragraph edits (indices refer to the ORIGINAL document)
for idx, edits, comment in CH.CHANGES:
    r.edit_para(idx, edits, comment)

# 2) Apply insertions in reverse order so earlier indices stay valid
for after_idx, text, comment, style_from in sorted(CH.INSERT_AFTER, key=lambda x: -x[0]):
    r.insert_para_after(after_idx, text, comment=comment, style_from=style_from)

r.save(OUT)

# 3) Write comments.xml content
comments = r.comments
print("saved", OUT, "with", len(comments), "comments")
json.dump([{"id": cid, "text": txt} for cid, txt in comments],
          open("work/comments_out.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
