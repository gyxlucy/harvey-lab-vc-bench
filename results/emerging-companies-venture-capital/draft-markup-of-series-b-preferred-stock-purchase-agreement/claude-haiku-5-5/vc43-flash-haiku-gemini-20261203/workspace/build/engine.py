"""Tracked-change engine for python-docx paragraphs (w:ins / w:del at word level)."""
import copy, re, difflib
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from lxml import etree

AUTHOR = "Thornwall & Keene LLP (Company counsel)"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
_rev = [100]


def _rid():
    _rev[0] += 1
    return str(_rev[0])


def _rev_el(tag):
    el = OxmlElement(tag)
    el.set(qn("w:id"), _rid())
    el.set(qn("w:author"), AUTHOR)
    return el


def para_chars(p_el):
    """Return list of (char, rPr_element_or_None) for direct text runs."""
    out = []
    for r in p_el.findall(qn("w:r")):
        rpr = r.find(qn("w:rPr"))
        for child in r:
            if child.tag == qn("w:t"):
                for ch in (child.text or ""):
                    out.append((ch, rpr))
            elif child.tag in (qn("w:rPr"),):
                continue
            elif child.tag in (qn("w:tab"), qn("w:br"), qn("w:fldChar"), qn("w:instrText")):
                raise ValueError("unsupported run content in paragraph")
    return out


def make_run(text, rpr, deleted=False, bold=None):
    r = OxmlElement("w:r")
    rp = copy.deepcopy(rpr) if rpr is not None else None
    if bold is not None:
        rp = with_bold(rp, bold)
    if rp is not None and len(rp):
        r.append(rp)
    t = OxmlElement("w:delText" if deleted else "w:t")
    t.set(XML_SPACE, "preserve")
    t.text = text
    r.append(t)
    return r


def with_bold(rpr, bold):
    new = copy.deepcopy(rpr) if rpr is not None else OxmlElement("w:rPr")
    for b in new.findall(qn("w:b")):
        new.remove(b)
    if bold:
        idx = 0
        for i, ch in enumerate(new):
            if ch.tag in (qn("w:rStyle"), qn("w:rFonts")):
                idx = i + 1
        new.insert(idx, OxmlElement("w:b"))
    return new


def parse_marked(s):
    """'**x**' marks bold. Returns (plain_text, bold_mask list)."""
    plain, mask, bold = [], [], False
    parts = re.split(r"(\*\*)", s)
    for part in parts:
        if part == "**":
            bold = not bold
            continue
        for ch in part:
            plain.append(ch)
            mask.append(bold)
    assert not bold, "unbalanced ** in: " + s[:60]
    return "".join(plain), mask


def _tokens(s):
    return re.findall(r"\w+|\s+|[^\w\s]", s)


def _offsets(toks):
    o = [0]
    for t in toks:
        o.append(o[-1] + len(t))
    return o


def _group_old(chars):
    """Group consecutive chars with identical rPr -> list of (text, rpr)."""
    groups = []
    for ch, rpr in chars:
        key = etree.tostring(rpr) if rpr is not None else b""
        if groups and groups[-1][2] == key:
            groups[-1][0].append(ch)
        else:
            groups.append(([ch], rpr, key))
    return [("".join(g[0]), g[1]) for g in groups]


def _clear_runs(p_el):
    for child in list(p_el):
        if child.tag != qn("w:pPr"):
            p_el.remove(child)


def _ppr_mark(p_el, kind):
    """Mark paragraph mark as inserted or deleted."""
    ppr = p_el.find(qn("w:pPr"))
    if ppr is None:
        ppr = OxmlElement("w:pPr")
        p_el.insert(0, ppr)
    rpr = ppr.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        ppr.append(rpr)
    rpr.append(_rev_el("w:" + kind))


def rewrite_paragraph(p_el, new_marked):
    """Replace paragraph text with new_marked text, recording word-level tracked changes."""
    old_chars = para_chars(p_el)
    old_plain = "".join(c for c, _ in old_chars)
    new_plain, newbold = parse_marked(new_marked)
    if old_plain == new_plain:
        return
    ot, nt = _tokens(old_plain), _tokens(new_plain)
    oo, no = _offsets(ot), _offsets(nt)
    sm = difflib.SequenceMatcher(None, ot, nt, autojunk=False)
    _clear_runs(p_el)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            a, b = oo[i1], oo[i2]
            for text, rpr in _group_old(old_chars[a:b]):
                p_el.append(make_run(text, rpr))
            continue
        if op in ("delete", "replace"):
            a, b = oo[i1], oo[i2]
            d = _rev_el("w:del")
            for text, rpr in _group_old(old_chars[a:b]):
                d.append(make_run(text, rpr, deleted=True))
            p_el.append(d)
        if op in ("insert", "replace"):
            ins = _rev_el("w:ins")
            a, b = no[j1], no[j2]
            # base formatting: nearest old char before the insertion point
            ref_idx = oo[i1] - 1 if oo[i1] - 1 >= 0 else 0
            base = old_chars[ref_idx][1] if old_chars else None
            # group by bold flag
            cur_bold, buf = None, ""
            segs = []
            for k in range(a, b):
                bflag = newbold[k]
                if cur_bold is None or bflag == cur_bold:
                    cur_bold = bflag
                    buf += new_plain[k]
                else:
                    segs.append((buf, cur_bold))
                    cur_bold, buf = bflag, new_plain[k]
            if buf:
                segs.append((buf, cur_bold))
            for text, bflag in segs:
                ins.append(make_run(text, base, bold=bflag))
            p_el.append(ins)


def delete_paragraph(p_el):
    old_chars = para_chars(p_el)
    _clear_runs(p_el)
    if old_chars:
        d = _rev_el("w:del")
        for text, rpr in _group_old(old_chars):
            d.append(make_run(text, rpr, deleted=True))
        p_el.append(d)
    _ppr_mark(p_el, "del")


def new_paragraph_el(ref_p_el, marked_text, kind="body"):
    """Build a tracked-inserted paragraph formatted like ref paragraph."""
    p = OxmlElement("w:p")
    ref_ppr = ref_p_el.find(qn("w:pPr"))
    if ref_ppr is not None:
        ppr = copy.deepcopy(ref_ppr)
        for x in ppr.findall(qn("w:rPr")):
            ppr.remove(x)
        p.append(ppr)
    # base run formatting from reference paragraph
    base = None
    runs = [r for r in ref_p_el.findall(qn("w:r")) if r.find(qn("w:t")) is not None]
    for r in runs:
        rpr = r.find(qn("w:rPr"))
        is_bold = rpr is not None and rpr.find(qn("w:b")) is not None
        if kind == "heading" and is_bold:
            base = rpr
            break
        if kind == "body" and not is_bold:
            base = rpr
            break
    if base is None and runs:
        base = runs[0].find(qn("w:rPr"))
    plain, mask = parse_marked(marked_text)
    ins = _rev_el("w:ins")
    cur_bold, buf, segs = None, "", []
    for ch, bflag in zip(plain, mask):
        if cur_bold is None or bflag == cur_bold:
            cur_bold = bflag
            buf += ch
        else:
            segs.append((buf, cur_bold))
            cur_bold, buf = bflag, ch
    if buf:
        segs.append((buf, cur_bold))
    for text, bflag in segs:
        if kind == "heading":
            bflag = True
        ins.append(make_run(text, base, bold=bflag))
    p.append(ins)
    _ppr_mark(p, "ins")
    return p
