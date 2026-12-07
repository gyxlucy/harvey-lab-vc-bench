from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Base style
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15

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

# Title
title = doc.styles['Title']
title.font.name = 'Calibri'
title.font.size = Pt(20)
title.font.bold = True
title.font.color.rgb = RGBColor(0x1F, 0x33, 0x55)

# Table style - use a grid
try:
    tbl = doc.styles['Table Grid']
    tbl.font.size = Pt(9.5)
except KeyError:
    pass

# Margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

doc.save('/workspace/work/reference.docx')
print("template saved")
