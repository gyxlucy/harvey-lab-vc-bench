"""Post-process the redline summary table docx: landscape orientation,
narrower margins, and smaller font in tables for readability."""
import sys
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT

path = sys.argv[1]
doc = Document(path)

# Landscape + narrow margins
for section in doc.sections:
    w, h = section.page_width, section.page_height
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = max(w, h)
    section.page_height = min(w, h)
    section.left_margin = Inches(0.5)
    section.right_margin = Inches(0.5)
    section.top_margin = Inches(0.6)
    section.bottom_margin = Inches(0.6)

# Shrink table fonts
for table in doc.tables:
    table.autofit = True
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.space_before = Pt(2)
                for run in p.runs:
                    run.font.size = Pt(7.5)

doc.save(path)
print("layout fixed:", path)
