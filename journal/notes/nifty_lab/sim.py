import json,statistics as st,collections
from nl_data import *
LOT=65
# option model by DTE: ATM premium as fraction of spot, delta, decay (fraction of entry premium per hour)
def params(dte):
    if dte<=0: return dict(pf=0.0024,delta=0.40,decay=0.20)
    if dte==1: return dict(pf=0.0042,delta=0.48,decay=0.12)
    if dte<=3: return dict(pf=0.0052,delta=0.50,decay=0.07)
    if dte<=5: return dict(pf=0.0062,delta=0.52,decay=0.035)
    if dte<=7: return dict(pf=0.0070,delta=0.52,decay=0.017)
    return dict(pf=0.0095,delta=0.52,decay=0.012)
SL,T1,SLIP,CH=0.18,0.15,0.01,65.0
def simulate(R,i,direction,dte_use,p0=None,sl=SL,t1=T1,stall=None,be=None,end_t=15*60+10):
    """enter at reading i (CE for BULLISH, PE for BEARISH); returns dict. R is the day's reading list."""
    pr=params(dte_use); sign=1 if direction=='BULLISH' else -1
    x0=R[i]; S0=x0['spot']; P0=p0 if p0 else pr['pf']*S0
    entry=P0*(1+SLIP)
    stop=entry*(1-sl); tgt=entry*(1+t1)
    pk=entry; trough=entry; tl=entry
    prev=x0
    for j in range(i+1,len(R)):
        y=R[j]; dtm=y['t']-x0['t']
        hi_sp=y['spot']; lo_sp=y['spot']
        if y['day_high']>prev['day_high']+1e-9: hi_sp=max(hi_sp,y['day_high'])
        if y['day_low']<prev['day_low']-1e-9: lo_sp=min(lo_sp,y['day_low'])
        hi_sp=max(hi_sp,prev['spot']) if False else hi_sp
        def prem(S,dm): return P0+pr['delta']*sign*(S-S0)-P0*pr['decay']*dm/60.0
        best_sp,worst_sp=(hi_sp,lo_sp) if sign==1 else (lo_sp,hi_sp)   # best/worst for the option holder
        p_best=prem(best_sp,dtm); p_worst=prem(worst_sp,dtm); p_end=prem(y['spot'],dtm)
        if be and pk>=entry*(1+be): stop=max(stop,entry)
        pk=max(pk,p_best); 
        if p_worst<=stop:           # conservative: stop first when both touched
            return dict(exit='SL' if stop<entry else 'BE',p=stop*(1-SLIP),t1=False,minutes=dtm,peak=pk/entry-1,end=y['t'])
        if p_best>=tgt:
            return dict(exit='T1',p=tgt*(1-SLIP),t1=True,minutes=dtm,peak=pk/entry-1,end=y['t'])
        if stall and dtm>=stall[0] and pk<entry*(1+stall[1]) and p_end<entry:
            return dict(exit='STALL',p=p_end*(1-SLIP),t1=False,minutes=dtm,peak=pk/entry-1,end=y['t'])
        prev=y
        if y['t']>=end_t: break
    dtm=prev['t']-x0['t']; pe=P0+pr['delta']*sign*(prev['spot']-S0)-P0*pr['decay']*dtm/60.0
    return dict(exit='TIME',p=max(pe,0.5)*(1-SLIP),t1=False,minutes=dtm,peak=pk/entry-1,end=prev['t'])
def pnl_b(res,P0):
    entry=P0*(1+SLIP); return (res['p']-entry)*LOT-CH
