# Illustrative waterfall, base case (post-Series C, corrected cap; $7.00 price)
COMMON = 10_450_000
SER = {  # name: shares, LP per share, seniority rank (1 = most senior)
 'C': dict(n=6_428_571, lp=10.50, rank=1),
 'A': dict(n=3_881_079, lp=3.00, rank=2),
 'B': dict(n=4_200_000, lp=6.00, rank=2),
}
OPTS = [(750_000,0.50),(700_000,1.25),(850_000,3.50),(800_000,6.50)]
WARR = (150_000, 3.00)

def payout(E, S):
    """Given converting set S, return (common price p, dict payouts, LP paid)."""
    # LP claims of non-converting series
    lp_paid = {}
    remaining = E
    for rank in sorted(set(v['rank'] for v in SER.values())):
        names = [k for k,v in SER.items() if v['rank']==rank and k not in S]
        claim = {k: SER[k]['n']*SER[k]['lp'] for k in names}
        tot = sum(claim.values())
        if tot == 0: continue
        pay = min(remaining, tot)
        for k in names: lp_paid[k] = pay*claim[k]/tot
        remaining -= pay
    resid = remaining
    # solve common price p: p*(N_common + conv + ITM options + warrant) = resid + strike cash of ITM
    def solve(resid):
        lo, hi = 0.0, 1000.0
        for _ in range(200):
            p = (lo+hi)/2
            itm_opts = [(n,k) for n,k in OPTS if p > k]
            shares = COMMON + sum(SER[s]['n'] for s in S) + sum(n for n,k in itm_opts) + (WARR[0] if p > WARR[1] else 0)
            cash = sum(n*k for n,k in itm_opts) + (WARR[0]*WARR[1] if p > WARR[1] else 0)
            val = p*shares - (resid + cash)
            if val > 0: hi = p
            else: lo = p
        return (lo+hi)/2
    p = solve(resid) if resid > 0 else 0.0
    return p, lp_paid, resid

def equilibrium(E):
    S = set()
    for _ in range(20):
        p, lp, resid = payout(E, S)
        newS = {k for k in SER if p > SER[k]['lp']}
        if newS == S: break
        S = newS
    return S, p, lp, resid

for E in [100e6, 150e6, 225e6, 300e6, 500e6]:
    S, p, lp, resid = equilibrium(E)
    out = {}
    for k in SER:
        if k in S:
            out[k] = SER[k]['n']*p
        else:
            out[k] = lp.get(k,0)
    common_val = COMMON*p
    itm = [(n,k) for n,k in OPTS if p>k]
    opt_val = sum(n*(p-k) for n,k in itm)
    war = WARR[0]*(p-WARR[1]) if p>WARR[1] else 0
    tot = sum(out.values())+common_val+opt_val+war
    print(f"E={E/1e6:.0f}M conv={sorted(S)} p={p:.2f} "
          f"C={out['C']/1e6:.2f} A={out['A']/1e6:.2f} B={out['B']/1e6:.2f} "
          f"Common={common_val/1e6:.2f} Opts(net)={opt_val/1e6:.2f} Warr={war/1e6:.2f} check={tot/1e6:.2f}")
