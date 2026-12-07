import itertools
NB = 381079  # note conversion shares, cap price, circular denominator
PRE_FD = 25731079
P = 7.00
C_SH = 45e6/P
print("C shares", C_SH)
# ---- Pro rata (base, pre-money FD incl pool top-up)
fv = 3881079; sm = 4200000
print("Firstvale pro rata %", fv/PRE_FD*100, "$", fv/PRE_FD*45e6)
print("Summit pro rata %", sm/PRE_FD*100, "$", sm/PRE_FD*45e6, "sum", (fv+sm)/PRE_FD*45e6)
# term sheet basis
print("TS basis Firstvale", 3.5/22.004*45, "Summit", 4.2/22.004*45, "sum", (3.5+4.2)/22.004*45)
# ---- Authorized shares post closing
need_post = 10.45e6 + fv + sm + 5_000_000 + 3_100_000 + 3_950_000 + 150000
print("common needed post-closing", need_post, "shortfall vs 30M", need_post-30e6)
need_pre = 10.45e6 + fv + sm + 7_050_000 + 150000
print("common needed pre-C (after pool top-up)", need_pre)
# ---- voting (as-converted outstanding)
out = 10.45e6 + fv + sm + 5_000_000 + 1_428_571
print("outstanding as-converted", out)
for n,v in [("Chen",5e6),("Venkatesh",3.5e6),("Ostrowski",1.5e6),("Firstvale",fv),("Summit",sm),("Ridgeline",5e6),("Other C",1428571)]:
    print(n, round(v/out*100,2))
pref_tot = fv+sm+5e6+1428571
print("Preferred total", pref_tot, "Summit %", sm/pref_tot*100, "Firstvale", fv/pref_tot*100, "Ridgeline", 5e6/pref_tot*100)
print("Series C majority Ridgeline %", 5e6/(5e6+1428571)*100)
print("Pre-C preferred majority: Summit % of A+B", 4.2e6/(4.2e6+3.5e6)*100, " Firstvale", 3.5e6/(7.7e6)*100)
print("Pre-C with note: Summit", 4.2e6/(4.2e6+3.881079e6)*100)
# ---- LP stack base
A_LP = fv*3.0; B_LP = 4.2e6*6.0; C_LP = 1.5*P*C_SH
print("LP A",A_LP,"B",B_LP,"C",C_LP,"total",A_LP+B_LP+C_LP,"drag threshold 3x",3*(A_LP+B_LP+C_LP))
# term sheet
print("TS LP stack: A 10.5M B 25.2M C", 1.5*8.18*5.5e6, "total", 10.5e6+25.2e6+1.5*8.18*5.5e6, "3x", 3*(10.5e6+25.2e6+1.5*8.18*5.5e6))
print("TS as-written C LP 1.5x of 8.18 x 5,500,000 =", 1.5*8.18*5.5e6)
print("Series C LP at 45M basis", 1.5*45e6)
# ---- 409A checks
print("409A: 11.67 x 22,675,000 =", 11.67*22.675e6, " vs equity 145M")
print("409A sensitivity check 10.40*22.675M", 10.40*22.675e6, " 12.93*22.675M", 12.93*22.675e6, " 10.40 vs 130.5M")
print("409A max per-share bound: (145-35.7)/(10.45+3.1+0.15+1.275) etc", (145e6-35.7e6)/(10.45e6+3.1e6+0.15e6))
print("409A pre-DLOM implied 145M/22.675M", 145e6/22.675e6)
print("8.75 vs Series C price 7.00 and 8.18:", 8.75/7.00-1, 8.75/8.18-1)
# ---- Series A / B history checks
print("Series B pre per COI 13.5M*6", 13.5e6*6, "spreadsheet 14M*6", 14e6*6, "13.82M*6", (13.5e6+320616)*6)
print("Term sheet 1.8: 1.5M? 10M/8.18", 10e6/8.18, "35M/8.18", 35e6/8.18, "45/8.18", 45e6/8.18)
print("TS 1,221,027 shares implies price", 10e6/1221027, " 4,278,973 implies", 35e6/4278973)
print("TS 1.1 post: 5.5M*8.18", 5.5e6*8.18)
# ---- Pinnacle & 2x
print("2x 8.18 =",2*8.18, " 2x 7.00=",2*7.00, " 1.5x 7.00 =",1.5*7.00)
