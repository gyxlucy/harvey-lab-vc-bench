import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_borders(tbl):
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:space'),'0'); el.set(qn('w:color'),'808080')
        borders.append(el)
    for old in tblPr.findall(qn('w:tblBorders')):
        tblPr.remove(old)
    tblPr.append(borders)

def add_page_number(section, label):
    p = section.footer.paragraphs[0] if section.footer.paragraphs else section.footer.add_paragraph()
    p.text = ''
    r = p.add_run(label + '  |  Page ')
    r.font.size = Pt(8)
    for code in ['PAGE']:
        run = p.add_run()
        run.font.size = Pt(8)
        f1 = OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin')
        it = OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text = code
        f2 = OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'end')
        run._r.append(f1); run._r.append(it); run._r.append(f2)
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

def fmt(path, label, body_pt=11):
    d = Document(path)
    for sec in d.sections:
        sec.left_margin = sec.right_margin = Inches(1)
        sec.top_margin = sec.bottom_margin = Inches(1)
        add_page_number(sec, label)
    styles = d.styles
    for name in ['Normal','Body Text','First Paragraph','Compact','Block Text']:
        if name in [s.name for s in styles]:
            st = styles[name]
            st.font.name = 'Times New Roman'
            st.font.size = Pt(body_pt if name!='Compact' else body_pt-1)
            rpr = st.element.get_or_add_rPr()
            rf = rpr.find(qn('w:rFonts'))
            if rf is None:
                rf = OxmlElement('w:rFonts'); rpr.append(rf)
            for a in ['w:ascii','w:hAnsi','w:eastAsia','w:cs']:
                rf.set(qn(a),'Times New Roman')
            pf = st.paragraph_format
            if name in ('Body Text','First Paragraph'):
                pf.space_after = Pt(6); pf.space_before = Pt(0)
    for name in ['Heading 1','Heading 2','Heading 3','Title']:
        if name in [s.name for s in styles]:
            st = styles[name]
            st.font.name = 'Times New Roman'
            st.font.color.rgb = RGBColor(0,0,0)
            st.font.size = Pt({'Heading 1':14,'Heading 2':12,'Heading 3':11,'Title':16}[name])
            st.font.bold = True
            rpr = st.element.get_or_add_rPr()
            rf = rpr.find(qn('w:rFonts'))
            if rf is None:
                rf = OxmlElement('w:rFonts'); rpr.append(rf)
            for a in ['w:ascii','w:hAnsi','w:eastAsia','w:cs']:
                rf.set(qn(a),'Times New Roman')
            st.paragraph_format.space_before = Pt(10); st.paragraph_format.space_after = Pt(4)
            st.paragraph_format.keep_with_next = True
    for t in d.tables:
        set_borders(t)
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(9)
                    p.paragraph_format.space_after = Pt(2)
    d.save(path)
    print('formatted', path)

if __name__ == '__main__':
    fmt(sys.argv[1], sys.argv[2])
