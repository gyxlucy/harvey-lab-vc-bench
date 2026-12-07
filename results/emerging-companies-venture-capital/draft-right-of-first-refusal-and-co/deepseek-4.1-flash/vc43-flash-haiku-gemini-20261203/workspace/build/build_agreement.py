# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from agreement_part1 import build as build1
from agreement_sections import sections_2_to_10
from agreement_exhibits import sig_and_exhibits

d = build1()
sections_2_to_10(d)
sig_and_exhibits(d)
out = os.path.join(os.environ.get('OUTPUT_DIR', 'output'), 'rofr-co-sale-agreement.docx')
d.save(out)
print("saved", out)
