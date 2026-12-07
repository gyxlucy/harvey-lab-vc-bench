"""Build a tracked-changes redline by editing document.xml in place.

Preserves all original formatting (bold, underline, tables, styles) by
splitting existing runs and wrapping changed text in <w:ins>/<w:del>.
"""
import copy
import sys
from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML = "http://www.w3.org/XML/1998/namespace"
NSMAP = {"w": W}


def q(tag):
    return f"{{{W}}}{tag}"


def para_text(p):
    return "".join(t.text or "" for t in p.iter(q("t")))


def get_runs(p):
    """Return list of (run_element, text) for direct-child runs that contain w:t."""
    out = []
    for r in p.findall(q("r")):
        ts = r.findall(q("t"))
        if ts:
            out.append((r, "".join(t.text or "" for t in ts)))
    return out


def make_run_like(template_run, text, del_text=False):
    """Clone template_run's rPr, set text."""
    r = etree.Element(q("r"))
    rpr = template_run.find(q("rPr"))
    if rpr is not None:
        r.append(copy.deepcopy(rpr))
    t = etree.SubElement(r, q("delText") if del_text else q("t"))
    t.set(f"{{{XML}}}space", "preserve")
    t.text = text
    return r


def make_ins(run_template, text, rev_id, author, when):
    ins = etree.Element(q("ins"))
    ins.set(q("id"), str(rev_id))
    ins.set(q("author"), author)
    ins.set(q("date"), when)
    ins.append(make_run_like(run_template, text))
    return ins


def make_del(run_template, text, rev_id, author, when):
    d = etree.Element(q("del"))
    d.set(q("id"), str(rev_id))
    d.set(q("author"), author)
    d.set(q("date"), when)
    d.append(make_run_like(run_template, text, del_text=True))
    return d


def apply_replacements(p, replacements, rev_id, author, when):
    """Apply list of (old, new) to paragraph text. Returns new rev_id.

    Strategy: build a list of segments over the paragraph's character stream,
    each tagged eq/ins/del, then rebuild runs preserving per-character source run.
    """
    runs = get_runs(p)
    if not runs:
        return rev_id
    full = "".join(t for _, t in runs)
    # char -> run index map
    char_run = []
    for idx, (_, t) in enumerate(runs):
        char_run.extend([idx] * len(t))

    # Build a list of (op, text) segments by applying replacements sequentially.
    # Represent current text as list of (op, text) where op in eq/ins/del.
    segs = [("eq", full)]

    for old, new in replacements:
        new_segs = []
        for op, text in segs:
            if op != "eq" or old not in text:
                new_segs.append((op, text))
                continue
            # split on first occurrence
            i = text.index(old)
            before, after = text[:i], text[i + len(old):]
            if before:
                new_segs.append(("eq", before))
            if new:
                new_segs.append(("ins", new))
            if old:
                new_segs.append(("del", old))
            if after:
                new_segs.append(("eq", after))
        segs = new_segs

    # Now rebuild paragraph: keep pPr, remove runs, append new content.
    ppr = p.find(q("pPr"))
    for r in p.findall(q("r")):
        p.remove(r)
    # also remove any existing ins/del (none expected)
    for tag in ("ins", "del"):
        for e in p.findall(q(tag)):
            p.remove(e)

    # Map segment positions back to source run for rPr. Track running offset in
    # the ORIGINAL text for eq/del; for ins use the run at the insertion point.
    orig_pos = 0
    for op, text in segs:
        if not text:
            continue
        if op == "eq":
            # may span multiple runs; split by run boundaries
            remaining = text
            pos = orig_pos
            while remaining:
                ridx = char_run[pos] if pos < len(char_run) else (len(runs) - 1)
                run_end = pos
                # find end of this run
                while run_end < len(char_run) and char_run[run_end] == ridx:
                    run_end += 1
                take = min(run_end - pos, len(remaining))
                chunk = remaining[:take]
                p.append(make_run_like(runs[ridx][0], chunk))
                remaining = remaining[take:]
                pos += take
            orig_pos += len(text)
        elif op == "del":
            remaining = text
            pos = orig_pos
            while remaining:
                ridx = char_run[pos] if pos < len(char_run) else (len(runs) - 1)
                run_end = pos
                while run_end < len(char_run) and char_run[run_end] == ridx:
                    run_end += 1
                take = min(run_end - pos, len(remaining))
                chunk = remaining[:take]
                p.append(make_del(runs[ridx][0], chunk, rev_id, author, when))
                rev_id += 1
                remaining = remaining[take:]
                pos += take
            orig_pos += len(text)
        elif op == "ins":
            ridx = char_run[orig_pos] if orig_pos < len(char_run) else (len(runs) - 1)
            p.append(make_ins(runs[ridx][0], text, rev_id, author, when))
            rev_id += 1
    return rev_id
