src=open('memo.py',encoding='utf-8').read()
reps=[
("Restore non-cumulative, declared-only dividends, and delete compounding, the junior-dividend block, and cash-on-conversion.",
 "Restore non-cumulative, declared-only dividends, delete compounding and cash-on-conversion, and keep the TS parity language for Common dividends."),
("[1.75, 0.5, 0.8, 0.85, 0.65, 0.75, 1.5], size=7.5)", "[1.65, 0.55, 0.8, 0.85, 0.65, 0.9, 1.5], size=7.5)"),
]
for o,n in reps:
    assert src.count(o)==1, o[:60]
    src=src.replace(o,n)
open('memo.py','w',encoding='utf-8').write(src); print('ok')
