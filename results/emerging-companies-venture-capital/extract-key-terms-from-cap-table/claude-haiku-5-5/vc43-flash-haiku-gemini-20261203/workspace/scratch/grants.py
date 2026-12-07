from datetime import date
ss = [ # id, name, date, shares, price, exercised, outstanding
("OPT-001","David Nakamura",date(2019,6,15),200000,0.50,150000,50000),
("OPT-002","Sarah Kim",date(2019,9,1),175000,0.50,100000,75000),
("OPT-003","Marcus Rivera",date(2020,1,10),150000,0.50,75000,75000),
("OPT-004","Hannah Graves",date(2020,4,1),125000,0.50,50000,75000),
("OPT-005","Jason Tremblay",date(2020,7,15),200000,0.50,50000,150000),
("OPT-006","Elena Rossi",date(2020,10,1),175000,0.50,25000,150000),
("OPT-007","Chen Wei",date(2020,12,15),175000,0.50,0,175000),
("OPT-008","Brian Cho",date(2021,1,20),200000,1.25,0,200000),
("OPT-009","Amanda Foster",date(2021,2,10),150000,1.25,0,150000),
("OPT-010","Tomas Delgado",date(2021,3,1),200000,1.25,0,100000),
("OPT-011","Priscilla Haynes",date(2021,3,15),250000,1.25,0,250000),
("OPT-012","Rachel Nguyen",date(2021,8,1),200000,3.50,0,200000),
("OPT-013","James Okafor",date(2021,11,15),200000,3.50,0,200000),
("OPT-014","Lisa Brennfeld",date(2022,2,1),175000,3.50,0,100000),
("OPT-015","Kevin Park",date(2022,4,15),175000,3.50,0,175000),
("OPT-016","Megan Torres",date(2022,7,1),175000,3.50,0,175000),
("OPT-017","Aisha Patel",date(2022,10,1),250000,6.50,0,250000),
("OPT-018","Ryan Mitchell",date(2023,3,1),200000,6.50,0,200000),
("OPT-019","Christine Lee",date(2023,8,15),150000,6.50,0,150000),
("OPT-020","Daniel Hoffman",date(2024,2,1),200000,6.50,0,200000),
]
pl = [
("OPT-001","Tomas Rivera",date(2019,6,1),200000,0.50,200000,0),
("OPT-002","Anika Patel",date(2019,8,15),250000,0.50,250000,0),
("OPT-003","Jordan Kim",date(2019,11,1),175000,0.50,0,175000),
("OPT-004","Fatima Al-Rashid",date(2020,2,1),200000,0.50,0,200000),
("OPT-005","David Okonkwo",date(2020,5,15),150000,0.50,0,150000),
("OPT-006","Sasha Novak",date(2020,9,1),125000,0.50,0,125000),
("OPT-007","Wei Zhang",date(2020,12,1),100000,0.50,0,100000),
("OPT-008","Marcus Bellini",date(2021,1,15),300000,1.25,0,300000),
("OPT-009","Sarah Tannenbaum",date(2021,2,1),200000,1.25,0,200000),
("OPT-010","Chris Loughlin",date(2021,3,1),100000,1.25,0,0),
("OPT-011","Naomi Sunderland",date(2021,3,15),200000,1.25,0,200000),
("OPT-012","Leah Drummond",date(2021,9,1),150000,3.50,0,150000),
("OPT-013","Arjun Mehta",date(2021,11,15),200000,3.50,0,200000),
("OPT-014","Patricia Voss",date(2022,1,15),150000,3.50,0,150000),
("OPT-015","Ryan Cho",date(2022,4,1),175000,3.50,0,175000),
("OPT-016","Elena Marchetti",date(2022,5,1),75000,3.50,0,0),
("OPT-017","Kwame Asante",date(2022,7,1),175000,3.50,0,175000),
("OPT-018","Diane Rourke",date(2022,10,1),200000,6.50,0,200000),
("OPT-019","Prakash Sundaram",date(2023,3,1),175000,6.50,0,175000),
("OPT-020","Cassandra Liu",date(2023,8,15),150000,6.50,0,150000),
("OPT-021","Tomas Herrera",date(2024,1,15),150000,6.50,0,150000),
("OPT-022","Rachel Adebayo",date(2024,6,1),125000,6.50,0,125000),
]
print("ss grants",len(ss),"sum",sum(g[3] for g in ss),"exer",sum(g[5] for g in ss),"out",sum(g[6] for g in ss))
print("pl grants",len(pl),"sum",sum(g[3] for g in pl),"exer",sum(g[5] for g in pl),"out",sum(g[6] for g in pl))
# match by id
same_name=sum(1 for a,b in zip(ss,pl) if a[1]==b[1])
same_date=sum(1 for a,b in zip(ss,pl) if a[2]==b[2])
same_sh=sum(1 for a,b in zip(ss,pl) if a[3]==b[3])
print("IDs compared (first 20):",len(ss),"same name",same_name,"same date",same_date,"same shares",same_sh)
# vesting check as of 2024-11-08 (spreadsheet vested column)
ssv = {"OPT-001":200000,"OPT-002":175000,"OPT-003":150000,"OPT-004":125000,"OPT-005":200000,"OPT-006":175000,"OPT-007":175000,
"OPT-008":200000,"OPT-009":150000,"OPT-010":200000,"OPT-011":250000,"OPT-012":200000,"OPT-013":200000,"OPT-014":131250,"OPT-015":113020,
"OPT-016":101563,"OPT-017":250000,"OPT-018":200000,"OPT-019":150000,"OPT-020":37500}
asof=date(2024,11,8)
def months(a,b):
    m=(b.year-a.year)*12+(b.month-a.month)
    if b.day<a.day: m-=1
    return m
def vested(sh,start):
    m=months(start,asof)
    if m<12: return 0
    return min(sh, sh*m/48)
mism=[]
for g in ss:
    v=vested(g[3],g[2]); sv=ssv[g[0]]
    if abs(v-sv)>1: mism.append((g[0],g[2],g[3],round(v),sv))
print("spreadsheet vested mismatches:",len(mism))
for m in mism: print(m)
# spreadsheet OPT-020 vest 37,500 on 200k from Feb 1 2024 -> months?
print("OPT-020 months", months(date(2024,2,1),asof), vested(200000,date(2024,2,1)))
