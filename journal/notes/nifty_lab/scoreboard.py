"""Candidate scoreboard: first signal per day (one call a day), model option prices on the 5-min NIFTY readings. Run daily; add candidates in CAND."""
import sys,statistics as st,collections
from nl_data import *; import sim; from sim import *
days=load_days(); DAYS=sorted(days)
def pre(R,i,minutes):
    for y in reversed(R[:i]):
        if R[i]['t']-y['t']>=minutes: return y
    return None
def c_gap_fade(R,i):      # open gapped >=0.3% away from yesterday's close and price is back through the open after 10:00: fade the gap
    x=R[i]; o=R[0]; pc=o['spot']/(1+o['day_change_pct']/100); gap=100*(o['spot']/pc-1)
    if x['t']<10*60: return None
    if gap>=0.3 and x['spot']<o['spot']*0.9995: return 'BEARISH'
    if gap<=-0.3 and x['spot']>o['spot']*1.0005: return 'BULLISH'
def c_compress_break(R,i): # last 45 min range <=0.25% (compression) then a close outside it
    x=R[i]
    if x['t']<10*60+45: return None
    w=[y for y in R[:i] if 10<=x['t']-y['t']<=55]
    if len(w)<5: return None
    hi,lo=max(y['spot'] for y in w),min(y['spot'] for y in w)
    if 100*(hi-lo)/lo>0.25:
        return None
    if x['spot']>hi*1.0003: return 'BULLISH'
    if x['spot']<lo*0.9997: return 'BEARISH'
def c_failed_break(R,i):  # price broke yesterday's low/high earlier today and is back inside, with VWAP side agreeing (trap reversal)
    x=R[i]
    if x['t']<10*60+30: return None
    was_lo=any(y.get('below_prev_low') for y in R[:i]); was_hi=any(y.get('above_prev_high') for y in R[:i])
    if was_lo and not x.get('below_prev_low') and x['above_vwap']: return 'BULLISH'
    if was_hi and not x.get('above_prev_high') and x['above_vwap'] is False: return 'BEARISH'
def c_vwap_hold(R,i):     # three readings in a row on the same side of VWAP after having been on the other side in the last 90 min, with 0.1% distance
    x=R[i]
    if x['t']<10*60+30 or i<4: return None
    last3=R[i-2:i+1]; earlier=[y for y in R[:i-2] if x['t']-y['t']<=90]
    for side,state in ((True,'BULLISH'),(False,'BEARISH')):
        if all(y['above_vwap'] is side for y in last3) and any(y['above_vwap'] is (not side) for y in earlier) and abs(100*(x['spot']/x['vwap']-1))>=0.1: return state
def c_trend_pm(R,i):      # afternoon trend day: from 12:00, day move >=0.5% and price on that side of VWAP with the 15-min EMA agreeing
    x=R[i]
    if x['t']<12*60: return None
    if x['day_change_pct']>=0.5 and x['above_vwap'] and x['ema_up_15m']: return 'BULLISH'
    if x['day_change_pct']<=-0.5 and x['above_vwap'] is False and x['ema_up_15m'] is False: return 'BEARISH'
def c_exhaust(R,i):       # 45-min move of >=0.6% in one direction and the last 15 min stalled (<0.05%): fade the exhaustion
    x=R[i]; a=pre(R,i,45); b=pre(R,i,15)
    if not a or not b or x['t']<10*60+15: return None
    m45=100*(x['spot']/a['spot']-1); m15=100*(x['spot']/b['spot']-1)
    if m45>=0.6 and abs(m15)<0.05: return 'BEARISH'
    if m45<=-0.6 and abs(m15)<0.05: return 'BULLISH'
sys.path.insert(0,'/path/to/Indian_Trading_Bot')
import index_triggers as it
def trig(name):
    def f(R,i):
        for n,s in it.evaluate(R[:i+1]):
            if n==name: return s
    return f
CAND={'prev_level_break':trig('prev_level_break'),'vwap_flip':trig('vwap_flip'),'range_break':trig('range_break'),
      'gap_fade':c_gap_fade,'compress_break':c_compress_break,'failed_break':c_failed_break,'vwap_hold':c_vwap_hold,'trend_pm':c_trend_pm,'exhaustion_fade':c_exhaust}
WIN={'09:45-14:00':(9.75,14.0),'11:30-13:30':(11.5,13.5)}
DM={'any expiry':lambda d:True,'skip Mon/Tue':lambda d:dte_of(d)>=2}
def evalc(fn,w,dm,t1=0.15,sl=0.18):
    tr=[]
    for d in DAYS:
        if not DM[dm](d): continue
        R=days[d]
        for i,x in enumerate(R):
            if not (WIN[w][0]*60<=x['t']<=WIN[w][1]*60): continue
            s=fn(R,i)
            if s:
                use=dte_of(d); P0=params(use)['pf']*x['spot']
                r=simulate(R,i,s,use,sl=sl,t1=t1); tr.append((d,r,pnl_b(r,P0))); break
    return tr
if __name__=='__main__':
    print(f"{'candidate':18s} {'window':12s} {'expiry':12s} calls  T1%   Plan B   per call  days+  (model, first signal per day)")
    for name,fn in CAND.items():
        for w in WIN:
            for dm in DM:
                tr=evalc(fn,w,dm)
                if len(tr)<6: print(f"{name:18s} {w:12s} {dm:12s} {len(tr):4d}  (too few)"); continue
                t1=100*sum(1 for _,r,_ in tr if r['t1'])/len(tr); tot=sum(p for *_,p in tr)
                print(f"{name:18s} {w:12s} {dm:12s} {len(tr):4d} {t1:4.0f}% {tot:+8,.0f} {tot/len(tr):+8,.0f}  {sum(1 for *_,p in tr if p>0):2d}/{len(tr)}")
