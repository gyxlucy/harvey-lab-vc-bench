src=open('memo.py',encoding='utf-8').read()
start=src.index('table(["Exit", "Drafts (1.5x + 8% cumulative)"')
end=src.index('size=7.5)', start)+len('size=7.5)')
new='''table(["Exit", "Drafts: Series B", "Drafts: Series A", "Drafts: Common (per sh.)", "TS: Series B", "TS: Series A", "TS: Common (per sh.)"], [
    ["$39M", "39.00 (pref)", "0.00", "0.00 ($0.00)", "26.00 (pref)", "6.30 (pref)", "6.70 ($0.45)"],
    ["$75M", "48.37 (pref)", "6.30 (pref)", "20.33 ($1.37)", "26.00 (pref)", "10.83 (conv.)", "38.17 ($2.58)"],
    ["$100M", "48.37 (pref)", "11.41 (conv.)", "40.21 ($2.72)", "29.50 (conv.)", "15.58 (conv.)", "54.91 ($3.71)"],
    ["$200M", "59.00 (conv.)", "31.17 (conv.)", "109.83 ($7.42)", "59.00 (conv.)", "31.17 (conv.)", "109.83 ($7.42)"],
], [0.7, 1.0, 1.0, 1.2, 1.0, 1.0, 1.2], size=8)'''
src=src[:start]+new+src[end:]
open('memo.py','w',encoding='utf-8').write(src)
print("ok")
