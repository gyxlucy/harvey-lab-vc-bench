import sys
from docx import Document
from docx.shared import Pt
path = sys.argv[1]
doc = Document(path)
for table in doc.tables:
    table.autofit = True
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.space_before = Pt(2)
                for run in p.runs:
                    run.font.size = Pt(8.5)
doc.save(path)
print("memo tables adjusted")
