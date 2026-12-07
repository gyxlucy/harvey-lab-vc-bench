import sys
sys.path.insert(0,'/workspace/build')
import build_redline, front
out = '/workspace/output/series-b-spa-markup-commentary.docx'
import os; os.makedirs('/workspace/output', exist_ok=True)
build_redline.build(out, front_builder=front.build_front)
print('saved', out)
