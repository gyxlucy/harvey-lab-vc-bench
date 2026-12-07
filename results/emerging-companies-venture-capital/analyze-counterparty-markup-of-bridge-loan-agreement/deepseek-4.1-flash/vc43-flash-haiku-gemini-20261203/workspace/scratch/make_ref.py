from docx import Document
from docx.shared import Pt, RGBColor
doc = Document()
n = doc.styles['Normal']
n.font.name = 'Calibri'
n.font.size = Pt(11)
h1 = doc.styles['Heading 1']
h1.font.name = 'Calibri'
h1.font.size = Pt(16)
h1.font.bold = True
h1.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
h2 = doc.styles['Heading 2']
h2.font.name = 'Calibri'
h2.font.size = Pt(13)
h2.font.bold = True
h2.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
h3 = doc.styles['Heading 3']
h3.font.name = 'Calibri'
h3.font.size = Pt(11.5)
h3.font.bold = True
h3.font.italic = True
h3.font.color.rgb = RGBColor(0x2E, 0x5A, 0x88)
doc.save('/workspace/scratch/reference.docx')
print("saved")
