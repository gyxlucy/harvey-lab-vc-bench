from lxml import etree
from redlib import *
t = etree.parse('ira/word/document.xml')
ps = t.getroot().find(W+'body').findall('.//'+W+'p')
p = ps[45]
print(view(p)[:80])
replace(ps[57], 'designated by the Lead Investor, initially Derek Yoon', 'designated by the holders of a majority of the outstanding shares of Series B Preferred Stock, voting as a separate class, initially Derek Yoon')
print(etree.tostring(ps[57]).decode()[-1200:])
