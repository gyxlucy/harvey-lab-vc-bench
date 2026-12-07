from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Base style
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.08

# Headings
h1 = doc.styles['Heading 1']
h1.font.name = 'Calibri'
h1.font.size = Pt(15)
h1.font.bold = True
h1.font.color.rgb = RGBColor(0x1F, 0x33, 0x55)

h2 = doc.styles['Heading 2']
h2.font.name = 'Calibri'
h2.font.size = Pt(12.5)
h2.font.bold = True
h2.font.color.rgb = RGBColor(0x1F, 0x33, 0x55)

h3 = doc.styles['Heading 3']
h3.font.name = 'Calibri'
h3.font.size = Pt(11)
h3.font.bold = True
h3.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

# Title style
try:
    t = doc.styles['Title']
    t.font.name = 'Calibri'
    t.font.size = Pt(20)
    t.font.bold = True
    t.font.color.rgb = RGBColor(0x1F, 0x33, 0x55)
except KeyError:
    pass

# Table style tweaks
for sname in ['Table Grid']:
    try:
        st = doc.styles[sname]
        st.font.name = 'Calibri'
        st.font.size = Pt(9)
    except KeyError:
        pass

# Margins
for section in doc.sections:
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.9)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)

doc.add_paragraph("Reference template")
doc.save('build/reference.docx')
print("template written")
