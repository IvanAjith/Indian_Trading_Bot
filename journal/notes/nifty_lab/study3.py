import json,datetime as dt,statistics as st,collections
from nl_data import *
days=load_days()
rows=[json.loads(l) for l in open(JD+'/trades.jsonl') if l.strip()]
nf=[r for r in rows if r.get('symbol')=='NIFTY' and r.get('b_capital') and r.get('variant') in('index_trigger','index_regime')]
def dte(r): return (dt.datetime.strptime(r['expiry'],'%d%b%Y').date()-dt.date.fromisoformat(r['date'])).days
def rep(name,sel):
    if len(sel)<5: return
    t1=sum(1 for r in sel if r.get('t1_reached')); pnl=sum(r['b_pnl'] for r in sel)
    print(f"{name:34s} n={len(sel):3d} T1={100*t1/len(sel):3.0f}% Plan B total {pnl:+8,.0f} per trade {pnl/len(sel):+6,.0f} avg minutes open {st.mean(r['minutes_open'] for r in sel):4.0f} median peak gain {st.median(r['peak_gain_pct'] for r in sel):4.1f}% avg worst dip {st.mean(r['worst_dip_pct'] for r in sel):5.1f}%")
print("REAL silent NIFTY index trades (index_trigger + index_regime), real option prices:")
rep("all",nf)
for d in (0,1,4,5,6): rep(f"days to expiry {d}",[r for r in nf if dte(r)==d])
for lo,hi in ((9.0,10.5),(10.5,11.5),(11.5,12.5),(12.5,13.5),(13.5,15)):
    rep(f"entry {int(lo)}:{int(round(lo%1*60)):02d}-{hi}",[r for r in nf if lo*60<=mins(r['entry_clock']+':00')<hi*60])
rep("CE",[r for r in nf if r['option_type']=='CE']); rep("PE",[r for r in nf if r['option_type']=='PE'])
for v in ('range_break','prev_level_break','vwap_flip'): rep(v,[r for r in nf if r.get('trigger')==v])
rep("regime (bull/bear state change)",[r for r in nf if r.get('variant')=='index_regime'])
rep("DTE>=4 and entry 11:30-13:30",[r for r in nf if dte(r)>=4 and 11.5*60<=mins(r['entry_clock']+':00')<13.5*60])
rep("DTE<=1",[r for r in nf if dte(r)<=1]); rep("DTE>=4",[r for r in nf if dte(r)>=4])
tt=[r['minutes_to_t1'] for r in nf if r.get('minutes_to_t1')]
print("minutes to T1: median",st.median(tt),"p75",sorted(tt)[int(.75*len(tt))])
print("losers: median minutes open",st.median(r['minutes_open'] for r in nf if not r.get('t1_reached')),"; exit levels",collections.Counter(r['exit_level'] for r in nf if not r.get('t1_reached')))
# stock-breadth hypothesis: number of stock signals (any journal row, stock) per direction in the prior 30 min -> next-30min NIFTY return
st_rows=[r for r in rows if not r.get('is_index') and r.get('entry_clock') and r['date'] in days]
feat=[]
for d,R in days.items():
    S=[(mins(r['entry_clock']+':00'),1 if r['option_type']=='CE' else -1) for r in st_rows if r['date']==d]
    for i,x in enumerate(R):
        if x['t']<10*60 or x['t']>14*60: continue
        win=[s for t,s in S if x['t']-30<t<=x['t']]
        fwd=None
        for y in R[i+1:]:
            if y['t']-x['t']>=30: fwd=100*(y['spot']/x['spot']-1); break
        if fwd is None: continue
        feat.append((d,x['t'],sum(win),len(win),fwd))
print("\nBREADTH test: (CE signals - PE signals) among stock paper signals in the prior 30 min vs NIFTY next 30 min")
for lab,f in (("net PE signals >=3",lambda b,n:b<=-3),("net PE >=5",lambda b,n:b<=-5),("net CE >=3",lambda b,n:b>=3),("net CE >=5",lambda b,n:b>=5),("balanced |net|<=1, n>=3",lambda b,n:abs(b)<=1 and n>=3)):
    v=[x for x in feat if f(x[2],x[3])]
    if len(v)<10: print(lab,"n",len(v)); continue
    print(f"{lab:26s} n={len(v)} days={len({x[0] for x in v})} mean next-30m NIFTY {st.mean(x[4] for x in v):+.3f}%  down<-0.15:{100*sum(1 for x in v if x[4]<-0.15)/len(v):.0f}% up>0.15:{100*sum(1 for x in v if x[4]>0.15)/len(v):.0f}%")
