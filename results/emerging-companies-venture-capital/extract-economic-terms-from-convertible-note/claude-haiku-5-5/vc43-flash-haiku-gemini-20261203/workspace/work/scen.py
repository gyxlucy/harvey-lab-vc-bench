from datetime import date
exec(open('work/calc.py').read().split("print('\\n--- conversion ---')")[0].replace('print(','(lambda *a,**k: None)('))
FD=8.2e6
A={k:amt(n,asof) for k,n in notes.items()}
def note_sh(price, fd=FD, amts=A, caps=None):
    out={}
    for k,n in notes.items():
        cap=n['cap'] if caps is None or k not in caps else caps[k]
        cp=min(cap/fd,(1-n['disc'])*price)
        out[k]=amts[k]/cp
    return out
base=note_sh(2.5)
print('base', {k:round(v) for k,v in base.items()}, round(sum(base.values())))
# Apex 7.2M
s=note_sh(2.5, caps=None)
apex72=A['Apex']/min(10e6/7.2e6,0.8*2.5)
print('Apex 7.2M', round(apex72), 'delta', round(apex72-base['Apex']))
# Northstar circular
N=FD/(1-sum(A[k]/notes[k]['cap'] for k in notes)); ns_cp=12e6/N
print('NS circ N',round(N),'cp',round(ns_cp,4),'sh',round(A['Northstar']/min(ns_cp,0.85*2.5)),'delta',round(A['Northstar']/ns_cp-base['Northstar']))
# Cascadia MFN (Apex package: $10M cap, 8% from original date)
mfn_amt=500000+500000*0.08*320/365
mfn_sh=mfn_amt/min(10e6/FD,0.8*2.5)
print('Cascadia MFN sh',round(mfn_sh),'delta',round(mfn_sh-base['Cascadia']),'pts',round((mfn_sh-base['Cascadia'])/9.1e6*100,2))
# Counterfactuals
print('Apex at 12M cap sh', round(A['Apex']/(12e6/FD)), 'Apex lower cap adds', round(A['Apex']/10e6*FD-0)-0, round(A['Apex']/(12e6/FD)-base['Apex']))
print('Okafor at 12M cap sh', round(A['Okafor']/(12e6/FD)), 'Okafor $15M cap costs', round(base['Okafor']-A['Okafor']/(12e6/FD)))
# per 100k principal
for k,n in notes.items(): print(k,'per $100k at cap8', round(100000/(n['cap']/FD)), 'at cap7', round(100000/(n['cap']/7.2e6)))
# pool top-up 1,000,000 at FD 9.2M
fd2=9.2e6
tp=note_sh(2.5,fd=fd2)
print('pool top-up note sh', {k:round(v) for k,v in tp.items()}, round(sum(tp.values())), 'delta', round(sum(tp.values())-sum(base.values())))
# Series A price sensitivities; pre-money incl notes iteration
def pre_incl(pre_val):
    p=pre_val/FD
    for _ in range(200):
        sh=note_sh(p); p=pre_val/(FD+sum(sh.values()))
    return p, sh
for lab,p in [('2.00',2.00),('20M/8.2M',20e6/FD),('25M/8.2M',25e6/FD),('2.50',2.5)]:
    sh=note_sh(p); print(lab, round(p,4), {k:round(v) for k,v in sh.items()}, round(sum(sh.values())), {k:('cap' if notes[k]['cap']/FD<=(1-notes[k]['disc'])*p else 'disc') for k in notes})
p,sh=pre_incl(20e6); print('20M pre incl notes -> price',round(p,4),round(sum(sh.values())),{k:('cap' if notes[k]['cap']/FD<=(1-notes[k]['disc'])*p else 'disc') for k in notes})
p,sh=pre_incl(25e6); print('25M pre incl notes -> price',round(p,4),round(sum(sh.values())))
# delay scenario: close Sept 30 2025 and Dec 31 2025
for d in [date(2025,9,30),date(2025,12,31)]:
    B={k:amt(n,d) for k,n in notes.items()}
    sh=note_sh(2.5,amts=B); print('close',d,'int total',round(sum(B.values())-1.25e6),'sh',round(sum(sh.values())))
# Pro-forma tables at $2.50
for r in [3e6,4e6,5e6]:
    new=r/2.5; nsh=sum(base.values()); post=FD+nsh+new
    print('raise',r,'new',round(new),'post',round(post),'SA%',round(new/post*100,2),'notes%',round(nsh/post*100,2),
          'Vas%',round(5.4e6/post*100,2),'CoA%',round(0.9e6/post*100,2),'Pool%',round(1e6/post*100,2),
          'casc%',round(base['Cascadia']/post*100,2),'apex%',round(base['Apex']/post*100,2),'ns%',round(base['Northstar']/post*100,2),'ok%',round(base['Okafor']/post*100,2),
          'postmoney',round(post*2.5/1e6,2))
    # pro rata sizing: casc & NS post-money % * round
    cpct=base['Cascadia']/post; npct=base['Northstar']/post
    print('   pro rata $: casc',round(cpct*r),'ns',round(npct*r), 'shares casc',round(cpct*r/2.5),'ns',round(npct*r/2.5))
# post-money pre-existing pct
print('current FD pcts: Vas', round(5.4/8.2*100,2))
