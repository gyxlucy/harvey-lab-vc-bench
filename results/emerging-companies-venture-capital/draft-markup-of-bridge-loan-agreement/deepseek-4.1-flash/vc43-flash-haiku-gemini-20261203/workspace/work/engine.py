"""Tracked-change engine for the Meridian bridge loan redline.

Operates on word/document.xml. For each targeted paragraph we:
  1. Collapse all runs into one run (keeping the first run's rPr).
  2. Apply a list of (find, replace) text edits, emitting <w:ins>/<w:del>.
  3. Optionally insert brand-new paragraphs (as <w:ins>).
"""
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
        self.paras = [ch for ch in self.body if etree.QName(ch).localname == "p"]

    def _next_id(self):
        self.rev_id += 1
        return self.rev_id

    # ---- run helpers -------------------------------------------------
    def _collapse_runs(self, p):
        """Merge all <w:r> children into a single run; return (run, rPr, text)."""
        runs = p.findall(q("r"))
        if not runs:
            return None, None, ""
        text = "".join(t.text or "" for r in runs for t in r.findall(q("t")))
        rpr = runs[0].find(q("rPr"))
        # remove all runs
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

    def _apply_edits(self, p, edits):
        """edits: list of (find, replace). Applied sequentially to the paragraph text.
        Produces eq/ins/del runs. find must be unique in the current text."""
        text, rpr = self._collapse_runs(p)
        # Build a token list of (op, text)
        tokens = [("eq", text)]
        for find, repl in edits:
            new_tokens = []
            done = False
            for op, seg in tokens:
                if done or op != "eq" or find not in seg:
                    new_tokens.append((op, seg))
                    continue
                idx = seg.index(find)
                before = seg[:idx]
                after = seg[idx+len(find):]
                if before:
                    new_tokens.append(("eq", before))
                if repl:
                    new_tokens.append(("ins", repl))
                if find:
                    new_tokens.append(("del", find))
                if after:
                    new_tokens.append(("eq", after))
                done = True
            tokens = new_tokens
            if not done:
                raise ValueError(f"find not found: {find!r}")
        # emit
        for op, seg in tokens:
            if not seg:
                continue
            if op == "eq":
                p.append(self._make_run(seg, rpr))
            elif op == "ins":
                p.append(self._make_ins(seg, rpr))
            elif op == "del":
                p.append(self._make_del(seg, rpr))

    def edit_para(self, idx, edits):
        self._apply_edits(self.paras[idx], edits)

    def delete_para(self, idx):
        """Mark an entire paragraph's text as deleted (keeps paragraph mark)."""
        p = self.paras[idx]
        text, rpr = self._collapse_runs(p)
        if text:
            p.append(self._make_del(text, rpr))

    def insert_para_after(self, idx, text, style_from=None):
        """Insert a new paragraph (as tracked insertion) after paragraph idx."""
        src = self.paras[idx] if style_from is None else self.paras[style_from]
        newp = etree.Element(q("p"))
        ppr = src.find(q("pPr"))
        if ppr is not None:
            newp.append(copy.deepcopy(ppr))
        # find rPr from src
        rpr = None
        for r in src.findall(q("r")):
            rpr = r.find(q("rPr"))
            if rpr is not None:
                break
        newp.append(self._make_ins(text, rpr))
        src.addnext(newp)
        # refresh paras list
        self.paras = [ch for ch in self.body if etree.QName(ch).localname == "p"]
        return newp

    def save(self, path):
        self.tree.write(path, xml_declaration=True, encoding="UTF-8", standalone=True)
