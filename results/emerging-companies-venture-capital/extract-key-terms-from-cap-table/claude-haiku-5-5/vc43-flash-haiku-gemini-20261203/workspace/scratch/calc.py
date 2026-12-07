from datetime import date
# ---- Note interest
d0, d1 = date(2021,1,15), date(2021,6,22)
days = (d1-d0).days
interest = 750000*0.06*days/365
conv_amt = 750000+round(interest,2)
print("days",days,"interest",round(interest,2),"conv amt",conv_amt)
# discount price
disc = 3.00*0.8
print("discount price",disc, "shares@disc", conv_amt/disc)
# Pre-Series A FD: common 10M + options granted pre-6/22/21 = 2.0M (1.2M $0.50 + 0.8M $1.25)
base_D = 10_000_000 + 2_000_000
cap_ex_note = 25e6/base_D
print("cap price excl note shares (D=12.0M)",cap_ex_note, "shares",conv_amt/cap_ex_note)
# circular: denominator includes note conversion shares N = conv_amt/P ; P = (25M - conv_amt)/D
P_circ = (25e6-conv_amt)/base_D
N_circ = conv_amt/P_circ
print("cap price circular",P_circ,"shares",N_circ)
# with warrant 150k in denominator (if issued pre-closing)
D2=base_D+150000
P2=(25e6-conv_amt)/D2; print("circular incl warrant",P2, conv_amt/P2)
print("Exhibit B 10M denom cap", 25e6/10e6)
print("note shares as recorded", 320616, "under-issuance vs circular", N_circ-320616, "vs excl-note", conv_amt/cap_ex_note-320616)

# ---- Pre-money FD scenarios
common_out = 10_000_000 + 450_000
pool_old_avail = 5_000_000 - 450_000 - 3_100_000   # plan reserve less issued & outstanding
print("pool available (correct, forfeitures returned)", pool_old_avail)
print("spreadsheet pool 5M-3.725M", 5_000_000-3_725_000)
inc = 2_500_000
opts = 3_100_000; wh=150_000; B=4_200_000
def fd(note_sh, pool_avail, pool_inc_on=True):
    pa = pool_avail + (inc if pool_inc_on else 0)
    total = common_out + 3_500_000 + note_sh + B + wh + opts + pa
    return total
scen = {}
scen['A Term sheet as drafted (22,004,000)'] = (22_004_000, 8.18)
scen['B Documented: note at $2.40 (320,616), pool top-up incl.'] = (fd(320_616, pool_old_avail), None)
scen['C Base: note at cap, circular (381,093), pool top-up incl.'] = (fd(round(N_circ), pool_old_avail), None)
scen['D Base w/o pool top-up (note circular)'] = (fd(round(N_circ), pool_old_avail, False), None)
scen['E Note at cap excl. note shares (369,350), pool incl'] = (fd(round(conv_amt/cap_ex_note), pool_old_avail), None)
for k,(n,p) in scen.items():
    price = 180e6/n
    price_r = round(price,2)
    sh = 45e6/price_r
    print(f"{k}: preFD={n:,.0f} price={price:.4f} rounded={price_r} C shares={sh:,.0f} Ridgeline={35e6/price_r:,.0f} existing={10e6/price_r:,.0f} postFD={n+sh:,.0f} postval={price_r*(n+sh):,.0f}")
# Base FD detail
nb = round(N_circ)
print("BASE components: common",common_out,"A",3_500_000+nb,"B",B,"warrant",wh,"opts",opts,"pool avail",pool_old_avail+inc)
print("BASE FD", fd(nb,pool_old_avail))
print("Firstvale A total base", 3_500_000+nb)
