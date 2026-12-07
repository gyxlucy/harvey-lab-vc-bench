import shutil, os, zipfile, re
src = 'draft'; pkg = 'pkg'
if os.path.exists(pkg): shutil.rmtree(pkg)
shutil.copytree(src, pkg)
shutil.copy('out_document.xml', f'{pkg}/word/document.xml')
shutil.copy('out_comments.xml', f'{pkg}/word/comments.xml')
# rels
rp = f'{pkg}/word/_rels/document.xml.rels'
rels = open(rp, encoding='utf8').read()
if 'comments.xml' not in rels:
    rels = rels.replace('</Relationships>', '<Relationship Id="rId99" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments" Target="comments.xml"/></Relationships>')
    open(rp, 'w', encoding='utf8').write(rels)
# content types
cp = f'{pkg}/[Content_Types].xml'
ct = open(cp, encoding='utf8').read()
if '/word/comments.xml' not in ct:
    ct = ct.replace('</Types>', '<Override PartName="/word/comments.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/></Types>')
    open(cp, 'w', encoding='utf8').write(ct)
# settings: turn on track changes so counterparty edits are tracked
sp = f'{pkg}/word/settings.xml'
st = open(sp, encoding='utf8').read()
if 'trackRevisions' not in st:
    st = st.replace('<w:defaultTabStop', '<w:trackRevisions/><w:defaultTabStop', 1)
    open(sp, 'w', encoding='utf8').write(st)
out = 'redlined-bridge-loan-agreement.docx'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(cp, '[Content_Types].xml')
    for root, _, files in os.walk(pkg):
        for f in files:
            full = os.path.join(root, f)
            arc = os.path.relpath(full, pkg)
            if arc == '[Content_Types].xml': continue
            z.write(full, arc)
print('wrote', out)
