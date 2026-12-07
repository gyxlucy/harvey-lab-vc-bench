"""Minimal tracked-changes + comments engine for WordprocessingML.
Edits paragraphs by rebuilding their runs as w:del / w:ins segments."""
import copy, re
from lxml import etree

W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W = '{%s}' % W_NS
XML_SPACE = '{http://www.w3.org/XML/1998/namespace}space'


def q(tag):
    return W + tag


class Redliner:
    def __init__(self, doc_path, author, date, initials='FH'):
        self.doc_path = doc_path
        self.tree = etree.parse(doc_path)
        self.root = self.tree.getroot()
        self.body = self.root.find(q('body'))
        self.P = list(self.body)          # original body children, stable indices
        self.author = author
        self.date = date
        self.initials = initials
        self._rev = 9000
        self.comments = []                # dicts: key, text, cat, anchor_el
        self.log = []

    # ---------- basic helpers ----------
    def next_id(self):
        self._rev += 1
        return str(self._rev)

    def _attrs(self, el):
        el.set(q('id'), self.next_id())
        el.set(q('author'), self.author)
        el.set(q('date'), self.date)
        return el

    @staticmethod
    def para_text(p):
        out = []
        for r in p.findall(q('r')):
            for c in r:
                if c.tag == q('t'):
                    out.append(c.text or '')
                elif c.tag == q('br'):
                    out.append('\n')
        return ''.join(out)

    def _chars(self, p):
        """List of [char, rPr_element_or_None] for direct runs."""
        chars = []
        for r in p.findall(q('r')):
            rpr = r.find(q('rPr'))
            for c in r:
                if c.tag == q('t'):
                    for ch in (c.text or ''):
                        chars.append([ch, rpr])
                elif c.tag == q('br'):
                    chars.append(['\n', rpr])
                elif c.tag == q('rPr'):
                    continue
                else:
                    raise ValueError('unsupported run child %s' % c.tag)
        return chars

    @staticmethod
    def _rpr_key(rpr):
        return etree.tostring(rpr) if rpr is not None else b''

    def _make_rpr(self, base, bold=None):
        rpr = copy.deepcopy(base) if base is not None else etree.Element(q('rPr'))
        if bold is not None:
            b = rpr.find(q('b'))
            if bold and b is None:
                # w:b must precede color/sz etc; insert after rFonts if present
                b = etree.Element(q('b'))
                fonts = rpr.find(q('rFonts'))
                if fonts is not None:
                    fonts.addnext(b)
                else:
                    rpr.insert(0, b)
            if not bold and b is not None:
                rpr.remove(b)
        return rpr

    def _parse_new(self, new, base):
        """'**' toggles bold for segments. Returns list of (text, rPr)."""
        parts = new.split('**')
        segs = []
        for i, part in enumerate(parts):
            if part == '':
                continue
            bold = True if i % 2 == 1 else None
            segs.append((part, self._make_rpr(base, bold=bold)))
        return segs

    # ---------- core paragraph rebuild ----------
    def edit(self, p, ops, comment=None):
        """ops: list of tuples (kind, anchor, new[, occurrence]).
        kinds: rep, rep_all, ins_after, ins_before, rest."""
        T_chars = self._chars(p)
        T = ''.join(c[0] for c in T_chars)
        n = len(T)
        state = ['keep'] * n          # keep / del
        inserts = {}                  # position -> list of (text, rPr) inserted before index pos
        for op in ops:
            kind, anchor, new = op[0], op[1], op[2]
            if kind == 'rest':
                s = T.find(anchor) + len(anchor) if anchor else 0
                if anchor and T.count(anchor) != 1:
                    raise ValueError('rest anchor not unique: %r' % anchor)
                if anchor and T.find(anchor) < 0:
                    raise ValueError('rest anchor missing: %r' % anchor)
                for i in range(s, n):
                    state[i] = 'del'
                base = T_chars[s][1] if s < n else (T_chars[-1][1] if n else None)
                inserts.setdefault(n if s >= n else s, []).extend(self._parse_new(new, base) if new else [])
                continue
            if kind == 'rep_all':
                cnt = T.count(anchor)
                if cnt == 0:
                    raise ValueError('rep_all anchor missing: %r in %r' % (anchor, T[:80]))
                starts = [m.start() for m in re.finditer(re.escape(anchor), T)]
            else:
                cnt = T.count(anchor)
                if cnt == 0:
                    raise ValueError('anchor missing: %r in para starting %r' % (anchor, T[:60]))
                if cnt > 1 and len(op) < 4:
                    raise ValueError('anchor not unique (%d): %r' % (cnt, anchor))
                occ = op[3] if len(op) > 3 else 1
                idxs = [m.start() for m in re.finditer(re.escape(anchor), T)]
                starts = [idxs[occ - 1]]
            for s in starts:
                e = s + len(anchor)
                if kind in ('rep', 'rep_all'):
                    for i in range(s, e):
                        if state[i] != 'keep':
                            raise ValueError('overlapping edit at %r' % anchor)
                        state[i] = 'del'
                    base = T_chars[s][1]
                    inserts.setdefault(e, [])
                    # insertion placed after deleted span (at position e)
                    inserts[e] = self._parse_new(new, base) + inserts[e] if new else inserts[e]
                elif kind == 'ins_after':
                    base = T_chars[e - 1][1]
                    inserts.setdefault(e, []).extend(self._parse_new(new, base))
                elif kind == 'ins_before':
                    base = T_chars[s][1]
                    inserts.setdefault(s, []).extend(self._parse_new(new, base))
                else:
                    raise ValueError(kind)
        # build token stream
        tokens = []   # (type, text, rPr)
        for i in range(n + 1):
            for text, rpr in inserts.get(i, []):
                tokens.append(('ins', text, rpr))
            if i < n:
                ch, rpr = T_chars[i]
                tokens.append((state[i], ch, rpr))
        # group
        groups = []
        for typ, text, rpr in tokens:
            key = (typ, self._rpr_key(rpr))
            if groups and groups[-1][0] == key:
                groups[-1][1].append(text)
            else:
                groups.append([key, [text], rpr])
        # remove old runs
        for r in list(p):
            if r.tag != q('pPr'):
                p.remove(r)
        for (typ, _), texts, rpr in groups:
            text = ''.join(texts)
            if typ == 'keep':
                p.append(self._run(text, rpr))
            elif typ == 'del':
                d = self._attrs(etree.Element(q('del')))
                d.append(self._run(text, rpr, deleted=True))
                p.append(d)
            elif typ == 'ins':
                ins = self._attrs(etree.Element(q('ins')))
                ins.append(self._run(text, rpr))
                p.append(ins)
        if comment:
            self.add_comment(p, **comment)
        self.log.append(('edit', self.para_text_from_tokens(tokens)))
        return p

    def para_text_from_tokens(self, tokens):
        return ''.join(t for typ, t, _ in tokens if typ != 'del')

    def _run(self, text, rpr, deleted=False):
        r = etree.Element(q('r'))
        if rpr is not None:
            r.append(copy.deepcopy(rpr))
        if text == '\n':
            etree.SubElement(r, q('br'))
            return r
        t = etree.SubElement(r, q('delText') if deleted else q('t'))
        t.text = text
        t.set(XML_SPACE, 'preserve')
        return r

    def delete_para(self, p, comment=None):
        T_chars = self._chars(p)
        for r in list(p):
            if r.tag != q('pPr'):
                p.remove(r)
        if T_chars:
            groups = []
            for ch, rpr in T_chars:
                key = self._rpr_key(rpr)
                if groups and groups[-1][0] == key:
                    groups[-1][1].append(ch)
                else:
                    groups.append([key, [ch], rpr])
            for _, texts, rpr in groups:
                d = self._attrs(etree.Element(q('del')))
                d.append(self._run(''.join(texts), rpr, deleted=True))
                p.append(d)
        # mark paragraph mark as deleted
        ppr = p.find(q('pPr'))
        if ppr is None:
            ppr = etree.Element(q('pPr'))
            p.insert(0, ppr)
        rpr = ppr.find(q('rPr'))
        if rpr is None:
            rpr = etree.SubElement(ppr, q('rPr'))
        rpr.append(self._attrs(etree.Element(q('del'))))
        if comment:
            self.add_comment(p, **comment)
        return p

    def new_para_after(self, ref, template, segments, comment=None, base_rpr_from=None):
        """Insert a tracked new paragraph after element `ref`.
        template: paragraph element whose pPr (and first-run rPr) is copied.
        segments: text with ** for bold."""
        p = etree.Element(q('p'))
        tppr = template.find(q('pPr'))
        ppr = copy.deepcopy(tppr) if tppr is not None else etree.Element(q('pPr'))
        for old in ppr.findall(q('rPr')):
            ppr.remove(old)
        rpr_mark = etree.SubElement(ppr, q('rPr'))
        rpr_mark.append(self._attrs(etree.Element(q('ins'))))
        p.append(ppr)
        src = base_rpr_from if base_rpr_from is not None else template
        base = None
        for r in src.iter(q('rPr')):
            base = r
            break
        base = copy.deepcopy(base) if base is not None else None
        if base is not None:
            # strip bold from base so plain text is not bold; ** re-adds it
            b = base.find(q('b'))
            if b is not None:
                base.remove(b)
        ins = self._attrs(etree.Element(q('ins')))
        for text, rpr in self._parse_new(segments, base):
            ins.append(self._run(text, rpr))
        p.append(ins)
        ref.addnext(p)
        if comment:
            self.add_comment(p, **comment)
        return p

    # ---------- comments ----------
    def add_comment(self, p, text, cat=None, key=None):
        cid = str(len(self.comments))
        self.comments.append({'id': cid, 'text': text, 'cat': cat, 'key': key, 'anchor': p})
        ppr = p.find(q('pPr'))
        start = etree.Element(q('commentRangeStart'))
        start.set(q('id'), cid)
        if ppr is not None:
            ppr.addnext(start)
        else:
            p.insert(0, start)
        end = etree.SubElement(p, q('commentRangeEnd'))
        end.set(q('id'), cid)
        ref_run = etree.SubElement(p, q('r'))
        cr = etree.SubElement(ref_run, q('commentReference'))
        cr.set(q('id'), cid)
        return cid

    def save(self, path):
        self.tree.write(path, xml_declaration=True, encoding='UTF-8', standalone=True)
