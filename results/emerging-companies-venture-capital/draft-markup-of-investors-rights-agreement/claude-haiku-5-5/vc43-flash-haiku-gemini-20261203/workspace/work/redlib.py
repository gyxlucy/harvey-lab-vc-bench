import copy, re
from lxml import etree
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W = '{%s}' % W_NS
XS = '{http://www.w3.org/XML/1998/namespace}space'
AUTHOR = 'Birchwood & Sato LLP'
DATE = '2025-03-20T09:00:00Z'
_id = [5000]

def nid():
    _id[0] += 1
    return str(_id[0])

def norm(s):
    return s.translate(str.maketrans({'\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"'}))

def smart(s):
    out = []
    for i, ch in enumerate(s):
        prev = s[i-1] if i > 0 else ' '
        if ch == '"':
            out.append('\u201c' if (prev.isspace() or prev in '([{\u2014/') else '\u201d')
        elif ch == "'":
            out.append('\u2018' if (prev.isspace() or prev in '([{\u201c') and i > 0 else '\u2019')
        else:
            out.append(ch)
    return ''.join(out)

TOK = re.compile(r"\w+|\s+|[^\w\s]")

def tokens(s):
    t = TOK.findall(s)
    assert ''.join(t) == s
    return t

def rtext(r):
    return ''.join(t.text or '' for t in r.findall(W + 't'))

def direct_runs(p):
    return [r for r in p if r.tag == W + 'r']

def view(p):
    return ''.join(rtext(r) for r in direct_runs(p))

def set_text(r, s):
    ts = r.findall(W + 't')
    if not ts:
        t = etree.SubElement(r, W + 't')
    else:
        t = ts[0]
        for extra in ts[1:]:
            r.remove(extra)
    t.text = s
    t.set(XS, 'preserve')

def split_at(p, pos):
    """Ensure a run boundary exists at character offset pos (in direct-run view)."""
    acc = 0
    for r in direct_runs(p):
        L = len(rtext(r))
        if L == 0:
            continue
        if acc < pos < acc + L:
            k = pos - acc
            t = rtext(r)
            if r.find(W + 'br') is not None:
                raise ValueError('cannot split run containing br')
            r2 = copy.deepcopy(r)
            set_text(r, t[:k])
            set_text(r2, t[k:])
            r.addnext(r2)
            return
        acc += L

def _mk(tag, **attrs):
    el = etree.Element(W + tag)
    el.set(W + 'id', nid())
    el.set(W + 'author', AUTHOR)
    el.set(W + 'date', DATE)
    return el

def _new_run(rpr_src, text, bold=None):
    r = etree.Element(W + 'r')
    if rpr_src is not None:
        rpr = copy.deepcopy(rpr_src)
        r.append(rpr)
    else:
        rpr = None
    if bold is not None and rpr is not None:
        b = rpr.find(W + 'b')
        if bold and b is None:
            # insert w:b after rFonts if present
            rf = rpr.find(W + 'rFonts')
            nb = etree.Element(W + 'b')
            if rf is not None:
                rf.addnext(nb)
            else:
                rpr.insert(0, nb)
        if not bold and b is not None:
            rpr.remove(b)
    t = etree.SubElement(r, W + 't')
    t.text = text
    t.set(XS, 'preserve')
    return r

def _apply(p, s, e, ins):
    split_at(p, s)
    split_at(p, e)
    runs = direct_runs(p)
    pos = 0
    dels, anchor_before, first_after = [], None, None
    for r in runs:
        L = len(rtext(r))
        if L == 0:
            if pos == s and anchor_before is None:
                pass
            continue
        rs, re_ = pos, pos + L
        if e > s and rs >= s and re_ <= e:
            if r.find(W + 'br') is not None:
                raise ValueError('br inside deletion')
            dels.append(r)
        if re_ == s:
            anchor_before = r
        if rs == s and first_after is None and e == s:
            first_after = r
        pos = re_
    rpr_src = None
    if dels:
        rpr_src = dels[0].find(W + 'rPr')
    elif anchor_before is not None:
        rpr_src = anchor_before.find(W + 'rPr')
    elif first_after is not None:
        rpr_src = first_after.find(W + 'rPr')
    last = None
    if dels:
        d = _mk('del')
        dels[0].addprevious(d)
        for r in dels:
            d.append(r)  # moves
            for t in r.findall(W + 't'):
                t.tag = W + 'delText'
        last = d
    if ins:
        ie = _mk('ins')
        ie.append(_new_run(rpr_src, smart(ins)))
        if last is not None:
            last.addnext(ie)
        elif anchor_before is not None:
            anchor_before.addnext(ie)
        elif first_after is not None:
            first_after.addprevious(ie)
        else:
            p.append(ie)
        last = ie
    return last

def replace(p, old, new, first_ok=False):
    v = view(p)
    n = norm(v)
    o = norm(old)
    cnt = n.count(o)
    if cnt != 1:
        raise ValueError('expected 1 match, got %d for: %r\nIN: %r' % (cnt, old[:80], v[:160]))
    s = n.index(o)
    return _replace_at(p, v, s, old, new)

def _replace_at(p, v, s, old, new):
    e = s + len(old)
    ot, nt = tokens(old), tokens(new)
    i = 0
    while i < min(len(ot), len(nt)) and norm(ot[i]) == norm(nt[i]):
        i += 1
    j = 0
    while j < min(len(ot), len(nt)) - i and norm(ot[-1-j]) == norm(nt[-1-j]):
        j += 1
    pre = ''.join(ot[:i])
    suf = ''.join(ot[len(ot)-j:]) if j else ''
    s2, e2 = s + len(pre), e - len(suf)
    ins_txt = ''.join(nt[i:len(nt)-j])
    if e2 <= s2 and not ins_txt:
        return
    return _apply(p, s2, e2, ins_txt)

def replace_all(p, old, new):
    v = view(p)
    n = norm(v); o = norm(old)
    idxs = []
    k = 0
    while True:
        k = n.find(o, k)
        if k < 0:
            break
        idxs.append(k)
        k += len(o)
    assert idxs, old
    for s in reversed(idxs):
        _replace_at(p, v, s, old, new)
    return len(idxs)

def rewrite_after(p, marker, new):
    v = view(p)
    idx = norm(v).find(norm(marker))
    assert idx >= 0, (marker, v[:120])
    old = v[idx+len(marker):]
    return replace(p, old, new)

def delete_para(p):
    v = view(p)
    if v:
        _apply(p, 0, len(v), '')
    ppr = p.find(W + 'pPr')
    if ppr is None:
        ppr = etree.Element(W + 'pPr')
        p.insert(0, ppr)
    rpr = ppr.find(W + 'rPr')
    if rpr is None:
        rpr = etree.SubElement(ppr, W + 'rPr')
    rpr.append(_mk('del'))

def _base_rpr(p):
    best, bl = None, -1
    for r in direct_runs(p):
        L = len(rtext(r))
        if L > bl and r.find(W + 'rPr') is not None:
            best, bl = r.find(W + 'rPr'), L
    return best

def _segments(text):
    # '**' toggles bold
    parts = text.split('**')
    segs = []
    for k, part in enumerate(parts):
        if part:
            segs.append((part, k % 2 == 1))
    return segs

def new_para(like, text):
    p = etree.Element(W + 'p')
    lppr = like.find(W + 'pPr')
    ppr = copy.deepcopy(lppr) if lppr is not None else etree.Element(W + 'pPr')
    # strip any existing rPr in pPr and add ins marker
    for old in ppr.findall(W + 'rPr'):
        ppr.remove(old)
    rpr = etree.SubElement(ppr, W + 'rPr')
    rpr.append(_mk('ins'))
    p.append(ppr)
    base = _base_rpr(like)
    ie = _mk('ins')
    for seg, bold in _segments(text):
        ie.append(_new_run(base, smart(seg), bold=bold))
    p.append(ie)
    return p

def insert_after(ref, text, like=None):
    np_ = new_para(like if like is not None else ref, text)
    ref.addnext(np_)
    return np_

def insert_before(ref, text, like=None):
    np_ = new_para(like if like is not None else ref, text)
    ref.addprevious(np_)
    return np_
