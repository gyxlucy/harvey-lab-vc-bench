# Central numeric model for the memo (base = cap-corrected note, $7.00 price)
from datetime import date
TS_FD=22_004_000; TS_P=8.18; TS_SH=5_500_000
FOUND=10_000_000; EXER=450_000; WARR=150_000; OPTS=3_100_000; B=4_200_000
POOL_AVAIL_PRE=1_450_000; TOPUP=2_500_000
A_DOC=3_820_616; A_BASE=3_881_079
NOTE_DOC=320_616; NOTE_BASE=3_881_079-3_500_000   # 381,079
NOTE_CAPX=369_350  # cap ex-note-shares denominator
PRE_DOC = FOUND+EXER+A_DOC+B+WARR+OPTS+POOL_AVAIL_PRE+TOPUP
PRE_BASE= FOUND+EXER+A_BASE+B+WARR+OPTS+POOL_AVAIL_PRE+TOPUP
PRE_DOC_NOTOP = PRE_DOC-TOPUP; PRE_BASE_NOTOP=PRE_BASE-TOPUP
P_DOC=round(180e6/PRE_DOC,2); P_BASE=round(180e6/PRE_BASE,2)
SH_DOC=int(45e6/P_DOC); SH_BASE=int(45e6/P_BASE)
RID_BASE=int(35e6/P_BASE); EXI_BASE=int(10e6/P_BASE)
POST_BASE=PRE_BASE+SH_BASE
ALT_SH=5_501_222; ALT_POST=PRE_BASE+ALT_SH
ALT_PREMONEY=8.18*PRE_BASE
# note sensitivities
conv=769_479.45
def note_sh(p): return int(conv/p)
cap_circ=(25e6-conv)/(12_000_000); cap_ex=25e6/12_000_000; cap_w=(25e6-conv)/12_150_000
# pro rata
pr_fv_doc=A_DOC/PRE_DOC*45e6; pr_sm_doc=B/PRE_DOC*45e6
pr_fv_base=A_BASE/PRE_BASE*45e6; pr_sm_base=B/PRE_BASE*45e6
pr_fv_ts=3.5e6/TS_FD*45e6; pr_sm_ts=4.2e6/TS_FD*45e6
# authorized
REQ_POST = (FOUND+EXER)+A_BASE+B+SH_BASE+OPTS+(POOL_AVAIL_PRE+TOPUP)+WARR
REQ_PRE  = (FOUND+EXER)+A_BASE+B+(OPTS+POOL_AVAIL_PRE+TOPUP)+WARR
# LP
LPA=A_BASE*3.0; LPB=B*6.0; LPC=1.5*P_BASE*SH_BASE
LP_TOT=LPA+LPB+LPC
LPA_DOC=A_DOC*3.0; LPC_TS=1.5*8.18*5_500_000
# voting (as-converted outstanding)
VOTE_OUT=(FOUND+EXER)+A_BASE+B+SH_BASE
PREF_OUT=A_BASE+B+SH_BASE
# 409A
F409=11.67*22_675_000
# waterfall
COMMON=FOUND+EXER
SER={'C':dict(n=SH_BASE,lp=1.5*P_BASE,rank=1),'A':dict(n=A_BASE,lp=3.0,rank=2),'B':dict(n=B,lp=6.0,rank=2)}
OPT_T=[(750_000,0.50),(700_000,1.25),(850_000,3.50),(800_000,6.50)]
WR=(WARR,3.00)
def payout(E,S):
    lp={}; rem=E
    for rk in (1,2):
        names=[k for k,v in SER.items() if v['rank']==rk and k not in S]
        claim={k:SER[k]['n']*SER[k]['lp'] for k in names}; tot=sum(claim.values())
        if tot==0: continue
        pay=min(rem,tot)
        for k in names: lp[k]=pay*claim[k]/tot
        rem-=pay
    def solve(resid):
        lo,hi=0.0,1000.0
        for _ in range(200):
            p=(lo+hi)/2
            itm=[(n,k) for n,k in OPT_T if p>k]
            sh=COMMON+sum(SER[s]['n'] for s in S)+sum(n for n,k in itm)+(WR[0] if p>WR[1] else 0)
            cash=sum(n*k for n,k in itm)+(WR[0]*WR[1] if p>WR[1] else 0)
            if p*sh-(resid+cash)>0: hi=p
            else: lo=p
        return (lo+hi)/2
    p=solve(rem) if rem>0 else 0.0
    return p,lp
def eq(E):
    S=set()
    for _ in range(30):
        p,lp=payout(E,S)
        nS={k for k in SER if p>SER[k]['lp']}
        if nS==S: break
        S=nS
    return S,p,lp
def dist(E):
    S,p,lp=eq(E)
    out={k:(SER[k]['n']*p if k in S else lp.get(k,0.0)) for k in SER}
    itm=[(n,k) for n,k in OPT_T if p>k]
    opt=sum(n*(p-k) for n,k in itm); war=WR[0]*(p-WR[1]) if p>WR[1] else 0.0
    com=COMMON*p
    return dict(S=sorted(S),p=p,C=out['C'],A=out['A'],B=out['B'],Common=com,Opts=opt,War=war)
EXITS=[100e6,150e6,225e6,300e6,500e6]
def breakpoint(th):
    lo,hi=1e6,2000e6
    for _ in range(100):
        mid=(lo+hi)/2
        if eq(mid)[1]>th: hi=mid
        else: lo=mid
    return (lo+hi)/2
BP={'A':breakpoint(3.0),'B':breakpoint(6.0),'C':breakpoint(1.5*P_BASE)}
if __name__=='__main__':
    print('PRE_DOC',PRE_DOC,'PRE_BASE',PRE_BASE,'P_DOC',P_DOC,'P_BASE',P_BASE)
    print('SH_DOC',SH_DOC,'SH_BASE',SH_BASE,'RID',RID_BASE,'EXI',EXI_BASE,'POST',POST_BASE)
    print('ALT_SH',ALT_SH,'ALT_POST',ALT_POST,'ALT_PREMONEY',ALT_PREMONEY, 'C% alt',ALT_SH/ALT_POST)
    print('note base',NOTE_BASE,'cap_circ',cap_circ, 'cap_ex',cap_ex,'cap_w',cap_w, 'conv sh cap_w',conv/cap_w)
    print('pro rata doc',pr_fv_doc,pr_sm_doc,pr_fv_doc+pr_sm_doc)
    print('pro rata base',pr_fv_base,pr_sm_base,pr_fv_base+pr_sm_base)
    print('pro rata TS',pr_fv_ts,pr_sm_ts,pr_fv_ts+pr_sm_ts)
    print('REQ_POST',REQ_POST,'short',REQ_POST-30e6,'REQ_PRE',REQ_PRE)
    print('LP A',LPA,'B',LPB,'C',LPC,'tot',LP_TOT,'3x',3*LP_TOT,'A doc',LPA_DOC,'C TS',LPC_TS)
    print('VOTE_OUT',VOTE_OUT,'PREF_OUT',PREF_OUT)
    print('409A',F409)
    for E in EXITS:
        d=dist(E); print({k:(round(v/1e6,2) if isinstance(v,float) else v) for k,v in d.items()})
    print('BP',{k:round(v/1e6,1) for k,v in BP.items()})
    print('Series C 1.5x per share base',1.5*P_BASE, 'QIPO 2x', 2*P_BASE)
