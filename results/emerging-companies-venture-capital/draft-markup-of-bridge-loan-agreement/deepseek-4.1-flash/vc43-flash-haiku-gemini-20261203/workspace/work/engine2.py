# -*- coding: utf-8 -*-
"""Tracked-change + comment engine. Comments are injected inline at the exact
location of each change, so anchoring is exact."""
import copy
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML = "http://www.w3.org/XML/1998/namespace"
AUTHOR = "Marcus Chen (Fernwood & Hale LLP)"
DATE = "2025-03-05T00:00:00Z"

def q(tag):
    return f"{{{W}}}{tag}"

class Redliner:
    def __init__(self, path):
        self.tree = etree.parse(path)
        self.root = self.tree.getroot()
        self.body = self.root.find(q("body"))
        self.rev_id = 1000
        self.comment_id = 0
        self.comments = []   # list of (id, text)
        self.paras = [ch for ch in self.body if etree.QName(ch).localname == "p"]

    def _next_id(self):
        self.rev_id += 1
        return self.rev_id

    def _next_cid(self):
        self.comment_id += 1
        return self.comment_id

    def _collapse_runs(self, p):
        runs = p.findall(q("r"))
        if not runs:
            return "", None
        text = "".join(t.text or "" for r in runs for t in r.findall(q("t")))
        rpr = runs[0].find(q("rPr"))
        for r in runs:
            p.remove(r)
        return text, rpr

    def _make_run(self, text, rpr):
        r = etree.Element(q("r"))
        if rpr is not None:
            r.append(copy.deepcopy(rpr))
        t = etree.SubElement(r, q("t"))
        t.set(f"{{{XML}}}space", "preserve")
        t.text = text
        return r

    def _make_ins(self, text, rpr):
        ins = etree.Element(q("ins"))
        ins.set(q("id"), str(self._next_id()))
        ins.set(q("author"), AUTHOR)
        ins.set(q("date"), DATE)
        ins.append(self._make_run(text, rpr))
        return ins

    def _make_del(self, text, rpr):
        d = etree.Element(q("del"))
        d.set(q("id"), str(self._next_id()))
        d.set(q("author"), AUTHOR)
        d.set(q("date"), DATE)
        r = etree.Element(q("r"))
        if rpr is not None:
            r.append(copy.deepcopy(rpr))
        dt = etree.SubElement(r, q("delText"))
        dt.set(f"{{{XML}}}space", "preserve")
        dt.text = text
        d.append(r)
        return d

    def _comment_markers(self, cid):
        cs = etree.Element(q("commentRangeStart")); cs.set(q("id"), str(cid))
        ce = etree.Element(q("commentRangeEnd")); ce.set(q("id"), str(cid))
        ref = etree.Element(q("r"))
        rpr = etree.SubElement(ref, q("rPr"))
        rs = etree.SubElement(rpr, q("rStyle")); rs.set(q("val"), "CommentReference")
        cr = etree.SubElement(ref, q("commentReference")); cr.set(q("id"), str(cid))
        return cs, ce, ref

    def _apply_edits(self, p, edits, comment):
        text, rpr = self._collapse_runs(p)
        tokens = [("eq", text)]
        for find, repl in edits:
            new_tokens = []
            done = False
            for op, seg in tokens:
                if done or op != "eq" or find not in seg:
                    new_tokens.append((op, seg)); continue
                idx = seg.index(find)
                before, after = seg[:idx], seg[idx+len(find):]
                if before: new_tokens.append(("eq", before))
                if repl: new_tokens.append(("ins", repl))
                if find: new_tokens.append(("del", find))
                if after: new_tokens.append(("eq", after))
                done = True
            tokens = new_tokens
            if not done:
                raise ValueError(f"find not found: {find!r}")
        # emit with comment wrapping the first ins (or first del if no ins)
        cid = self._next_cid() if comment else None
        if comment:
            self.comments.append((cid, comment))
        emitted_comment = False
        for op, seg in tokens:
            if not seg: continue
            if op == "eq":
                p.append(self._make_run(seg, rpr))
            elif op == "ins":
                node = self._make_ins(seg, rpr)
                if cid and not emitted_comment:
                    cs, ce, ref = self._comment_markers(cid)
                    p.append(cs); p.append(node); p.append(ce); p.append(ref)
                    emitted_comment = True
                else:
                    p.append(node)
            elif op == "del":
                node = self._make_del(seg, rpr)
                if cid and not emitted_comment:
                    cs, ce, ref = self._comment_markers(cid)
                    p.append(cs); p.append(node); p.append(ce); p.append(ref)
                    emitted_comment = True
                else:
                    p.append(node)

    def edit_para(self, idx, edits, comment=None):
        self._apply_edits(self.paras[idx], edits, comment)

    def insert_para_after(self, idx, text, comment=None, style_from=None):
        src = self.paras[idx] if style_from is None else self.paras[style_from]
        newp = etree.Element(q("p"))
        ppr = src.find(q("pPr"))
        if ppr is not None:
            newp.append(copy.deepcopy(ppr))
        rpr = None
        for r in src.findall(q("r")):
            rpr = r.find(q("rPr"))
            if rpr is not None: break
        node = self._make_ins(text, rpr)
        if comment:
            cid = self._next_cid()
            self.comments.append((cid, comment))
            cs, ce, ref = self._comment_markers(cid)
            newp.append(cs); newp.append(node); newp.append(ce); newp.append(ref)
        else:
            newp.append(node)
        src.addnext(newp)
        self.paras = [ch for ch in self.body if etree.QName(ch).localname == "p"]
        return newp

    def save(self, path):
        self.tree.write(path, xml_declaration=True, encoding="UTF-8", standalone=True)
