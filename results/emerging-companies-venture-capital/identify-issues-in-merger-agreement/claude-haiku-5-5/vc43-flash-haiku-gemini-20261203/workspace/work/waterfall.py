import itertools
SER = {  # shares (M), OIP, pref=1x, cap=2x OIP incl pref
 'A': dict(sh=22.5, oip=1.25),
 'B': dict(sh=18.0, oip=2.75),
 'C': dict(sh=12.0, oip=4.50),
}
for k,v in SER.items():
    v['pref']=v['sh']*v['oip']; v['cap']=2*v['sh']*v['oip']

def run(D, common=15.0, opt_n=4.2, opt_ex=8.82, conv=frozenset()):
    """D = $M to equity before option exercise proceeds. Returns payouts ($M) and common price p."""
    nonconv=[s for s in SER if s not in conv]
    prefs=sum(SER[s]['pref'] for s in nonconv)
    pool=D+opt_ex-prefs
    capped={}  # series -> fixed participation amount
    while True:
        rem_pool=pool-sum(capped.values())
        parts=common+opt_n+sum(SER[s]['sh'] for s in SER if s in conv or (s in nonconv and s not in capped))
        p=rem_pool/parts
        newcap={}
        for s in nonconv:
            if s in capped: continue
            if SER[s]['pref']/SER[s]['sh']+p > SER[s]['cap']/SER[s]['sh'] - 1e-12 and (SER[s]['cap']-SER[s]['pref'])/SER[s]['sh'] < p:
                newcap[s]=SER[s]['cap']-SER[s]['pref']
        if not newcap: break
        capped.update(newcap)
    pay={}
    for s in SER:
        if s in conv: pay[s]=p*SER[s]['sh']
        elif s in capped: pay[s]=SER[s]['pref']+capped[s]
        else: pay[s]=SER[s]['pref']+p*SER[s]['sh']
    pay['Common']=p*common
    pay['Options(net)']=p*opt_n-opt_ex
    return pay,p

def equilibrium(D, **kw):
    sers=list(SER)
    eqs=[]
    for r in range(4):
        for conv in itertools.combinations(sers,r):
            conv=frozenset(conv)
            pay,p=run(D,conv=conv,**kw)
            ok=True
            for s in sers:
                alt=conv^{s}
                pay2,_=run(D,conv=alt,**kw)
                if pay2[s]>pay[s]+1e-9: ok=False;break
            if ok: eqs.append((conv,pay,p))
    return eqs

if __name__=='__main__':
    for lbl,D in [('post-adjustment (D=420.8)',420.8),('pre-adjustment (D=436.0)',436.0)]:
        print('==',lbl)
        # draft approach: everyone converts
        pay,p=run(D,conv=frozenset(['A','B','C']))
        print(' Draft forced conversion: p=%.4f'%p, {k:round(v,1) for k,v in pay.items()})
        for conv,pay,p in equilibrium(D):
            print(' Equilibrium converts=%s p=%.4f'%(sorted(conv),p), {k:round(v,1) for k,v in pay.items()}, 'sum=%.1f'%sum(pay.values()))
