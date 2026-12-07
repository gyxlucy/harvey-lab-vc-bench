from datetime import date
from dateutil.relativedelta import relativedelta
import math, json
R={}
asof=date(2025,7,1)
notes={
 'Cascadia':dict(P=500000,rate=0.06,start=date(2024,8,15),cap=12e6,disc=0.20,mat=date(2026,8,15),cf=2e6),
 'Apex':dict(P=250000,rate=0.08,start=date(2024,9,3),cap=10e6,disc=0.20,mat=date(2026,3,3),cf=1e6),
 'Northstar':dict(P=400000,rate=0.06,start=date(2024,9,18),cap=12e6,disc=0.15,mat=date(2026,9,18),cf=2e6),
 'Okafor':dict(P=100000,rate=0.05,start=date(2024,9,27),cap=15e6,disc=0.20,mat=date(2026,9,27),cf=2e6),
}
FD=8.2e6; OUT=7.2e6
def simple_int(n,d,to):
    return n['P']*n['rate']*(to-n['start']).days/365
def amt(n,to):
    # Okafor: annual compounding on anniversary (Sep 27 2025); simple within year
    if n is notes['Okafor'] or n['rate']==0.05 and n['P']==100000:
        ann=date(2025,9,27)
        if to<ann: return n['P']+simple_int(n,0,to)
        bal=n['P']*1.05
        return bal+bal*0.05*(to-ann).days/365
    return n['P']+simple_int(n,0,to)
for k,n in notes.items():
    print(k,'days to 7/1/25',(asof-n['start']).days,'int',round(amt(n,asof)-n['P'],2),'amt',round(amt(n,asof),2),
          'days to mat',(n['mat']-n['start']).days,'amt at mat',round(amt(n,n['mat']),2),'per diem',round(n['P']*n['rate']/365,2))
print('total per diem', sum(n['P']*n['rate']/365 for n in notes.values()))
tot_int=sum(amt(n,asof)-n['P'] for n in notes.values()); print('total int',tot_int, 'total amt', sum(amt(n,asof) for n in notes.values()))

print('\n--- conversion ---')
def cap_price(cap,den): return cap/den
res={}
for k,n in notes.items():
    A=amt(n,asof)
    cp8=cap_price(n['cap'],FD); cp7=cap_price(n['cap'],OUT)
    sh_cap=A/cp8
    sh_cap7=A/cp7
    naive=A/2.5
    contract=min(cp8, (1-n['disc'])*2.5)
    res[k]=dict(A=A,cp8=cp8,cp7=cp7,sh8=sh_cap,sh7=sh_cap7,naive=naive,contract_px=contract,sh_contract=A/contract,
                eff_disc=1-cp8/2.5, liq_pref_cap=None)
    print(k, 'cp8 %.4f cp7 %.4f | sh@cap8 %.0f sh@cap7 %.0f | naive@2.50 %.0f | contract px %.4f sh %.0f | eff disc vs 2.50 %.1f%% | principal-only sh@8.2 %.0f'%(
        cp8,cp7,sh_cap,sh_cap7,naive,contract,A/contract,(1-cp8/2.5)*100, n['P']/cp8))
tot8=sum(r['sh8'] for r in res.values()); print('total note shares @cap 8.2 basis', round(tot8))
# Northstar literal circular FD (notes included in FD)
A_list=[(amt(notes[k],asof),notes[k]['cap']) for k in notes]
s=sum(a/c for a,c in A_list)
N=FD/(1-s)
print('circular N',round(N), 'cap price NS literal', 12e6/N, 'NS shares', amt(notes['Northstar'],asof)/(12e6/N))
# Apex MFN scenario for Cascadia: Apex cap 10M, interest 8%
cas=notes['Cascadia']
A_mfn = cas['P'] + cas['P']*0.08*(asof-cas['start']).days/365
print('Cascadia MFN (8% int, $10M cap) amt',round(A_mfn,2),'shares',round(A_mfn/(10e6/FD)), 'vs base', round(res['Cascadia']['sh8']), 'delta', round(A_mfn/(10e6/FD)-res['Cascadia']['sh8']))
# Apex 'Company Capitalization' 7.2M
# Series A price sensitivities: which governs
for P in [2.00,2.20,2.4390,2.50,3.0488]:
    out=[]
    for k,n in notes.items():
        cp=min(n['cap']/FD,(1-n['disc'])*P)
        out.append(f"{k}:{'cap' if n['cap']/FD<=(1-n['disc'])*P else 'disc'}")
    print(P,out)
# breakpoints
for k,n in notes.items():
    print(k,'discount binds below P=',round(n['cap']/FD/(1-n['disc']),4))
# liquidation overhang at 2.50 (Northstar full pref) vs amount
for k in notes:
    A=res[k]['A']; sh=res[k]['sh8']
    print(k,'pref at 2.50 on shares', round(sh*2.5), 'amount', round(A), 'overhang', round(sh*2.5-A))
# CoC payouts at 7/1/25
print('Cascadia CoC', 2*500000+ (res['Cascadia']['A']-500000))
print('Apex CoC cash', 1.5*250000+(res['Apex']['A']-250000))
print('Okafor CoC', res['Okafor']['A'])
# worst-case maturity cash
print('Sum amt at maturity', sum(amt(n,n['mat']) for n in notes.values()))
# Series A pro forma
def pf(price, raise_amt, pool_add=0, verbose=False):
    notesh={k: res[k]['A']/min(cap_price(notes[k]['cap'],FD+pool_add),(1-notes[k]['disc'])*price) for k in notes}
    nsh=sum(notesh.values())
    new=raise_amt/price
    post=FD+pool_add+nsh+new
    return notesh,nsh,new,post
for price in [2.50]:
  for r in [3e6,4e6,5e6]:
    notesh,nsh,new,post=pf(price,r)
    print('raise',r,'new sh',round(new),'note sh',round(nsh),'post FD',round(post),'SeriesA%',round(new/post*100,2),'notes%',round(nsh/post*100,2),'founder Vasquez%',round(5.4e6/post*100,2),'pool%',round(1e6/post*100,2), 'founders_total', round((5.4e6)/post*100,2))
    for k in notes: print('   ',k, round(notesh[k]), round(notesh[k]/post*100,2))
