set -e
cd $(dirname $0)
rm -rf ira && python3 ../skills/docx/scripts/unpack.py ../documents/draft-ira-series-b.docx ira
python3 - <<'PY'
s=open('ira/word/document.xml',encoding='utf-8').read()
MAP={'__SQ_LDQ__':'\u201c','__SQ_RDQ__':'\u201d','__SQ_LSQ__':'\u2018','__SQ_RSQ__':'\u2019','__SQ_MDASH__':'\u2014','__SQ_NDASH__':'\u2013','__SQ_HELLIP__':'\u2026'}
for k,v in MAP.items(): s=s.replace(k,v)
open('ira/word/document.xml','w',encoding='utf-8').write(s)
PY
timeout 50 python3 edits.py
mkdir -p ../output
python3 ../skills/docx/scripts/pack.py ira ../output/marked-up-ira.docx
python3 ../skills/docx/scripts/validate.py ../output/marked-up-ira.docx || true
