import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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

def shade_header(tbl):
    if not tbl.rows: return
    for cell in tbl.rows[0].cells:
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),'D9E2F3')
        tcPr.append(shd)
        for p in cell.paragraphs:
            for r in p.runs: r.font.bold = True

def process(inp, out, footer_text):
    d = Document(inp)
    for s in d.sections:
        s.left_margin = s.right_margin = Inches(1)
        s.top_margin = s.bottom_margin = Inches(1)
        fp = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        fp.text = footer_text
        for r in fp.runs: r.font.size = Pt(8); r.font.name='Times New Roman'
    names = ['Normal','Body Text','First Paragraph','Compact','Block Text']
    for st in d.styles:
        try:
            if st.name in names or st.name.startswith('Heading') or st.name in ('Title','Subtitle'):
                st.font.name = 'Times New Roman'
                rpr = st.element.get_or_add_rPr()
                rf = rpr.find(qn('w:rFonts'))
                if rf is None:
                    rf = OxmlElement('w:rFonts'); rpr.append(rf)
                for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),'Times New Roman')
                for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'):
                    if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
                if st.name in names: st.font.size = Pt(11)
                if st.name.startswith('Heading'):
                    st.font.color.rgb = RGBColor(0,0,0); st.font.size = Pt(12)
                if st.name == 'Title': st.font.size = Pt(15); st.font.color.rgb = RGBColor(0,0,0)
                if st.name == 'Subtitle': st.font.size = Pt(11); st.font.color.rgb = RGBColor(0,0,0)
        except Exception as e:
            pass
    for t in d.tables:
        set_borders(t)
        shade_header(t)
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs: r.font.size = Pt(9)
    d.save(out)

if __name__=='__main__':
    process(sys.argv[1], sys.argv[2], sys.argv[3])
