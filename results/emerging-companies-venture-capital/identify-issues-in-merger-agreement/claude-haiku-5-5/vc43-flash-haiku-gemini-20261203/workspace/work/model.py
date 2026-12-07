import itertools
# ---------- per-share (draft cap table basis) ----------
def solve_common_price(D, shares_common, opt_n, opt_strike_total, prefs_fixed=0.0, part=None):
    pass

def simple_pps(D_net, common_sh, vested_n, vested_ex_proceeds):
    # all preferred converted; options exercised; pool = D_net + exercise proceeds
    return (D_net + vested_ex_proceeds) / (common_sh + vested_n)

# Draft basis: common+pref = 67.5M ; vested 4.2M @2.10 (exercise proceeds 8.82M)
pre = 485 - 48.5 - 0.5
post = 485 - 0.7 - 8.2 - 6.3 - 48.5 - 0.5
print("LOI/draft headline 485/74.25 =", round(485/74.25,4))
print("Draft illustration (485-48.5-0.5-18.6144)/67.5 =", round((485-48.5-0.5-18.6144)/67.5,4))
for lbl,D in [('pre-adj',pre),('post-adj',post)]:
    print(lbl, 'D_net',D, 'P (draft cap table)=', round(simple_pps(D,67.5,4.2,8.82),4))
# ledger basis: vested 6,530,728 with wtd strike
