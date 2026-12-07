from datetime import date
from dateutil.relativedelta import relativedelta
asof=date(2024,9,30)
grants=[('OPT-001',200000,date(2023,4,15),48,12,91667),('OPT-002',150000,date(2023,6,1),48,12,62500),
('OPT-003',120000,date(2023,9,1),48,12,32500),('OPT-004',60000,date(2023,11,15),48,12,0),
('OPT-005',40000,date(2024,1,10),48,12,0),('OPT-006',30000,date(2024,3,20),24,0,7500),('OPT-007',20000,date(2024,7,1),48,12,0)]
tv=0;tot_sheet=0;tot_calc=0
for g,sh,start,m,cliff,shown in grants:
    months=(asof.year-start.year)*12+(asof.month-start.month)-(1 if asof.day<start.day else 0)
    # monthly anniversary convention; cliff: nothing before cliff, then 25% at cliff, then monthly
    if cliff and months<cliff: v=0
    else: v=round(sh*min(months,m)/m)
    tv+=v; tot_sheet+=shown
    print(g,'months',months,'calc vested',v,'sheet',shown,'diff',shown-v)
print('total calc',tv,'sheet',tot_sheet, 'unvested calc', 620000-tv)
