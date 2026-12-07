import sys
from docx import Document
from docx.shared import Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
def set_widths(table, widths):
    tbl=table._tbl
    tblPr=tbl.tblPr
    # fixed layout
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    tw=tblPr.find(qn('w:tblW'))
    if tw is None:
        tw=OxmlElement('w:tblW'); tblPr.append(tw)
    tw.set(qn('w:type'),'dxa'); tw.set(qn('w:w'),str(int(sum(widths)*1440)))
    grid=tbl.find(qn('w:tblGrid'))
    if grid is not None:
        for gc,w in zip(grid.findall(qn('w:gridCol')),widths):
            gc.set(qn('w:w'),str(int(w*1440)))
    for row in table.rows:
        for cell,w in zip(row.cells,widths):
            cell.width=Inches(w)
def apply(path, spec):
    d=Document(path)
    for i,t in enumerate(d.tables):
        n=len(t.columns)
        if i in spec: set_widths(t,spec[i])
    d.save(path)
    print(path, [len(t.columns) for t in d.tables])
if __name__=='__main__':
    path=sys.argv[1]; which=sys.argv[2]
    if which=='memo':
        apply(path,{0:[1.0,5.7],1:[0.35,3.05,0.85,2.65],2:[2.9,0.9,0.9,0.9,1.3]})
    else:
        apply(path,{0:[2.2,4.3],1:[1.6,2.0,0.9,0.9,1.1],2:[1.8,1.5,1.2,1.5,1.1],3:[3.5,3.0]})
