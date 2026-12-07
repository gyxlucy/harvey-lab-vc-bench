import sys, copy
sys.path.insert(0, '/workspace/build')
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.run import Run
from docx.text.paragraph import Paragraph
import engine, edits

SRC = '/workspace/documents/series-b-spa-investor-draft.docx'
AUTH = engine.AUTHOR
INIT = "TK"


def attach_comment(doc, p_el, text):
    start = OxmlElement('w:r')
    end = OxmlElement('w:r')
    ppr = p_el.find(qn('w:pPr'))
    if ppr is not None:
        ppr.addnext(start)
    else:
        p_el.insert(0, start)
    p_el.append(end)
    para = Paragraph(p_el, doc._body)
    doc.add_comment([Run(start, para), Run(end, para)], text=text, author=AUTH, initials=INIT)


def apply(doc):
    body_ps = [p._p for p in doc.paragraphs]
    for i, new in edits.EDIT.items():
        if i in edits.DEL:
            continue
        engine.rewrite_paragraph(body_ps[i], new)
    for i in edits.DEL:
        engine.delete_paragraph(body_ps[i])
    for (t, r, c), new in edits.TBL.items():
        cell = doc.tables[t].cell(r, c)
        p_el = cell.paragraphs[0]._p
        engine.rewrite_paragraph(p_el, new)
    inserted = {}
    for after in sorted(edits.INS):
        anchor = body_ps[after]
        for n, (kind, text, ref) in enumerate(edits.INS[after]):
            el = engine.new_paragraph_el(body_ps[ref], text, kind=kind)
            anchor.addnext(el)
            anchor = el
            inserted[(after, n)] = el
    # comments on original paragraphs
    for i, texts in edits.COM.items():
        for t in texts:
            attach_comment(doc, body_ps[i], t)
    for key, t in edits.ICOM.items():
        attach_comment(doc, inserted[key], t)
    return body_ps, inserted


def build(out_path, front_builder=None):
    doc = docx.Document(SRC)
    body_ps, inserted = apply(doc)
    if front_builder:
        elems = front_builder(doc)
        body = doc.element.body
        first = body[0]
        for el in elems:
            if el.getparent() is not None:
                body.remove(el)
            first.addprevious(el)
    doc.core_properties.title = "Series B SPA - Company markup and commentary"
    doc.core_properties.author = AUTH
    doc.save(out_path)
    return out_path

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/workspace/build/test_redline.docx'
    build(out)
    print('saved', out)
