import sys; sys.path.insert(0,'scratch')
from model import *
def m(x,d=2): return f"${x/1e6:,.{d}f}M"
def n(x): return f"{x:,.0f}"
def pct(x,d=2): return f"{x*100:.{d}f}%"

# ---------- pro forma (base) ----------
rows=[("Maya Chen (common)",5_000_000,None,None),
("Raj Venkatesh (common)*",3_500_000,None,None),
("Lena Ostrowski (common)",1_500_000,None,None),
("Exercised option shares (various)",450_000,None,None),
("Firstvale Ventures (Series A)",A_BASE,None,None),
("Summit Arc Capital (Series B)",B,None,None),
("Ridgeline Growth Partners (Series C)",RID_BASE,None,None),
("Existing preferred pro rata buyers (Series C, TBD)",EXI_BASE,None,None),
("Pinnacle National Bank warrant",WARRANT_SH if False else 150_000,None,None),
("Options outstanding (3,100,000)",3_100_000,None,None),
("Unallocated pool after 2,500,000 top-up",3_950_000,None,None)]
ts_post={"Maya Chen (common)":5_000_000,"Raj Venkatesh (common)*":3_500_000,"Lena Ostrowski (common)":1_500_000,
"Exercised option shares (various)":0,"Firstvale Ventures (Series A)":3_500_000,"Summit Arc Capital (Series B)":4_200_000,
"Ridgeline Growth Partners (Series C)":4_278_973,"Existing preferred pro rata buyers (Series C, TBD)":1_221_027,
"Pinnacle National Bank warrant":0,"Options outstanding (3,100,000)":3_100_000,"Unallocated pool after 2,500,000 top-up":1_204_000}
voting_names={"Maya Chen (common)","Raj Venkatesh (common)*","Lena Ostrowski (common)","Exercised option shares (various)","Firstvale Ventures (Series A)","Summit Arc Capital (Series B)","Ridgeline Growth Partners (Series C)","Existing preferred pro rata buyers (Series C, TBD)"}
tot=sum(r[1] for r in rows)
assert tot==POST_BASE, (tot,POST_BASE)
vt=sum(r[1] for r in rows if r[0] in voting_names)
pf_lines=["| Holder | Class | Shares (base) | % fully diluted (post) | % voting (as-converted outstanding) | TS §1.6 basis (post, %) |","|:--|:--|--:|--:|--:|--:|"]
tsfd=sum(ts_post.values())
cls={"Maya Chen (common)":"Common","Raj Venkatesh (common)*":"Common","Lena Ostrowski (common)":"Common","Exercised option shares (various)":"Common","Firstvale Ventures (Series A)":"Series A","Summit Arc Capital (Series B)":"Series B","Ridgeline Growth Partners (Series C)":"Series C","Existing preferred pro rata buyers (Series C, TBD)":"Series C","Pinnacle National Bank warrant":"Warrant","Options outstanding (3,100,000)":"Options","Unallocated pool after 2,500,000 top-up":"Pool"}
for name,sh,_,_ in rows:
    v = pct(sh/vt) if name in voting_names else "n/a"
    tsp = pct(ts_post[name]/tsfd) if ts_post[name] else "0.00%"
    pf_lines.append(f"| {name} | {cls[name]} | {n(sh)} | {pct(sh/POST_BASE)} | {v} | {tsp} |")
pf_lines.append(f"| **Total** | | **{n(POST_BASE)}** | **100.00%** | **{n(vt)}** | **{n(tsfd)} (TS total basis)** |")
PF="\n".join(pf_lines)

# ---------- pro rata ----------
# ---------- waterfall ----------
wf=["| Exit equity value | Series C | Series A | Series B | Common (founders + exercised) | Options (net) | Warrant (net) | Decisions | Value per common share |","|--:|--:|--:|--:|--:|--:|--:|:--|--:|"]
for E in EXITS:
    d=dist(E)
    dec=[]
    for k,lab in [('A','A'),('B','B'),('C','C')]:
        dec.append(f"{lab} {'conv' if k in d['S'] else 'pref'}")
    wf.append(f"| {m(E,0)} | {m(d['C'])} | {m(d['A'])} | {m(d['B'])} | {m(d['Common'])} | {m(d['Opts'])} | {m(d['War'])} | {', '.join(dec)} | ${d['p']:.2f} |")
WF="\n".join(wf)

# ---------- scenarios ----------
sc=["| Scenario | Pre-money FD shares | Series C price | Series C shares | Ridgeline shares | Implied post-money at price | Series C 1.5x pref per share |","|:--|--:|--:|--:|--:|--:|--:|"]
sc.append(f"| 1. Term sheet as drafted (§§1.6–1.8) | 22,004,000 | $8.18 | 5,500,000 (rounded) | 4,278,973 (as stated; 4,278,729 exact) | $224.99M | $12.27 |")
sc.append(f"| 2. Documented records, note at $2.40 (320,616 sh), pool top-up included | {n(PRE_DOC)} | ${P_DOC:.2f} | {n(SH_DOC)} | {n(int(35e6/P_DOC))} | ${(P_DOC*(PRE_DOC+SH_DOC))/1e6:,.2f}M | ${1.5*P_DOC:.2f} |")
sc.append(f"| **3. Base: note recomputed at cap (381,079 sh), pool top-up included** | **{n(PRE_BASE)}** | **${P_BASE:.2f}** | **{n(SH_BASE)}** | **{n(RID_BASE)}** | **${(P_BASE*POST_BASE)/1e6:,.2f}M** | **${1.5*P_BASE:.2f}** |")
sc.append(f"| 4. Base, holding the $8.18 price (pre-money re-stated) | {n(PRE_BASE)} | $8.18 | {n(ALT_SH)} | {n(int(35e6/8.18))} | ${(8.18*ALT_POST)/1e6:,.2f}M | $12.27 |")
SC="\n".join(sc)

# ---------- note sensitivities ----------
nt=["| Conversion basis | Denominator used for cap price | Conversion price | Series A shares issued | Difference vs. 320,616 issued |","|:--|--:|--:|--:|--:|"]
nt.append("| As issued (Exhibit B; discount price governs) | 10,000,000 (founders only) | $2.40 (discount) | 320,616 | — |")
nt.append("| Cap price, note shares excluded from denominator | 12,000,000 (10.0M common + 2.0M options granted pre-closing) | $2.08 | 369,350 | +48,734 |")
nt.append("| **Cap price, base reading (denominator includes the note shares, as NPA §2.4(a)(ii) states)** | **12,000,000 + note shares** | **$2.02** | **381,079** | **+60,463** |")
nt.append("| Sensitivity: warrant also counted in denominator | 12,150,000 + note shares | $1.99 | 385,843 | +65,227 |")
NT="\n".join(nt)

# ---------- authorized ----------
au=["| Reservation / issuance (base, post-closing) | Shares |","|:--|--:|"]
au+= [f"| Common outstanding (founders 10,000,000 + exercised 450,000) | 10,450,000 |",
f"| Series A conversion (3,500,000 + 381,079 note shares) | {n(A_BASE)} |",
f"| Series B conversion | 4,200,000 |",
f"| Series C conversion (base) | {n(SH_BASE)} |",
f"| Options outstanding | 3,100,000 |",
f"| Unallocated pool after top-up | 3,950,000 |",
f"| Pinnacle warrant | 150,000 |",
f"| **Total required** | **{n(REQ_POST)}** |",
f"| Authorized Common (COI Art. IV) | 30,000,000 |",
f"| **Shortfall** | **({n(REQ_POST-30e6)})** |"]
AU="\n".join(au)

# ---------- LP table ----------
lp=["| Series | Shares (base) | Original issue price | Multiple | Liquidation preference (base) | Term sheet basis |","|:--|--:|--:|--:|--:|--:|",
f"| Series C (senior) | {n(SH_BASE)} | ${P_BASE:.2f} | 1.5x | {m(LPC)} | $67.49M ($8.18 × 5.5M × 1.5) |",
f"| Series A (pari passu with B) | {n(A_BASE)} | $3.00 | 1.0x | {m(LPA)} | $10.50M (implied by 3.5M sh) |",
f"| Series B (pari passu with A) | 4,200,000 | $6.00 | 1.0x | {m(LPB)} | $25.20M |",
f"| **Total preference stack** | | | | **{m(LP_TOT)}** | **$103.19M** |",
f"| Drag-along threshold (3x stack, TS §4.2) | | | | **{m(3*LP_TOT,1)}** | $309.6M |"]
LP="\n".join(lp)

# ---------- pro rata ----------
pr=["| Holder | Pro rata % (documented FD, 25,670,616) | $ entitlement | Pro rata % (base FD) | $ entitlement (base) | Entitlement on TS §1.6 basis |","|:--|--:|--:|--:|--:|--:|",
f"| Firstvale Ventures (3,820,616 sh documented) | 14.88% | {m(pr_fv_doc)} | {pct(A_BASE/PRE_BASE)} | {m(pr_fv_base)} | {m(pr_fv_ts)} |",
f"| Summit Arc Capital (4,200,000 sh) | 16.36% | {m(pr_sm_doc)} | {pct(B/PRE_BASE)} | {m(pr_sm_base)} | {m(pr_sm_ts)} |",
f"| **Total entitlement** | **31.24%** | **{m(pr_fv_doc+pr_sm_doc)}** | | **{m(pr_fv_base+pr_sm_base)}** | **{m(pr_fv_ts+pr_sm_ts)}** |",
f"| Allocated to existing preferred (TS §1.4) | | $10.00M | | $10.00M | $10.00M |"]
PR="\n".join(pr)

# ---------- 409A ----------
print(PF); print(); print(WF); print(); print(SC); print(); print(NT); print(); print(AU); print(); print(LP); print(); print(PR)
print("tsfd",tsfd,"vt",vt)
