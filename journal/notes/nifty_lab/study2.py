import statistics as st,collections
from nl_data import *
days=load_days()
rows=[]
for d,R in days.items():
    for i,x in enumerate(R):
        if x['t']<9*60+45 or x['t']>14*60+10: continue
        def back(m):
            for y in reversed(R[:i]):
                if x['t']-y['t']>=m: return 100*(x['spot']/y['spot']-1)
            return None
        def fwd(m):
            for y in R[i+1:]:
                if y['t']-x['t']>=m: return 100*(y['spot']/x['spot']-1)
            return None
        # opening range = first 30 min
        orr=[y for y in R if y['t']<9*60+45]
        orh=max(y['spot'] for y in orr); orl=min(y['spot'] for y in orr)
        rows.append(dict(d=d,t=x['t'],b15=back(15),b30=back(30),b60=back(60),f15=fwd(15),f30=fwd(30),f60=fwd(60),orb_up=x['spot']>orh*1.0003 and x['t']>=10*60,orb_dn=x['spot']<orl*0.9997 and x['t']>=10*60,
                         above=x['above_vwap'],ema=x['ema_up_15m'],chg=x['day_change_pct']))
def rep(name,sel,sgn=1,key='f30'):
    v=[r for r in sel if r[key] is not None]
    if len(v)<12: print(f"{name:52s} n={len(v)} (too few)"); return
    m=st.mean(sgn*r[key] for r in v); hit=sum(1 for r in v if sgn*r[key]>0.2)/len(v); miss=sum(1 for r in v if sgn*r[key]<-0.25)/len(v)
    print(f"{name:52s} n={len(v):4d} days={len({r['d'] for r in v}):2d} mean={m:+.3f}% reach+0.2%:{100*hit:3.0f}% hit-0.25%:{100*miss:3.0f}%  (half1 mean {st.mean(sgn*r[key] for r in v if r['d']<'2026-12-14'):+.3f}, half2 {st.mean(sgn*r[key] for r in v if r['d']>='2026-12-14'):+.3f})")
print("== momentum after a thrust (signed in the thrust direction) ==")
for th in (0.15,0.25,0.35):
    rep(f"up thrust last 30m >= +{th}% -> next 30m",[r for r in rows if r['b30'] is not None and r['b30']>=th],1)
    rep(f"down thrust last 30m <= -{th}% -> next 30m (signed down)",[r for r in rows if r['b30'] is not None and r['b30']<=-th],-1)
for th in (0.1,0.2):
    rep(f"up thrust last 15m >= +{th}% -> next 15m",[r for r in rows if r['b15'] is not None and r['b15']>=th],1,'f15')
    rep(f"down thrust last 15m <= -{th}% -> next 15m",[r for r in rows if r['b15'] is not None and r['b15']<=-th],-1,'f15')
print("== opening-range breakout (first 30 min), from 10:00 ==")
rep("ORB up -> next 30m",[r for r in rows if r['orb_up']],1); rep("ORB down -> next 30m (down)",[r for r in rows if r['orb_dn']],-1)
rep("ORB up & above VWAP & ema up",[r for r in rows if r['orb_up'] and r['above'] and r['ema']],1)
rep("ORB down & below VWAP & ema down",[r for r in rows if r['orb_dn'] and r['above'] is False and r['ema'] is False],-1)
print("== volatility by time of day (|30m move| >=0.2%) ==")
for lo in (9.75,10.5,11.5,12.5,13.25):
    v=[r for r in rows if lo*60<=r['t']<(lo+1)*60 and r['f30'] is not None]
    print(f"{int(lo)}:{int(round((lo%1)*60)):02d}+1h n={len(v)} share |f30|>=0.2%: {100*sum(1 for r in v if abs(r['f30'])>=0.2)/len(v):.0f}%  mean|f30|={st.mean(abs(r['f30']) for r in v):.3f}%")
print("== per-day: first-hour direction vs rest-of-day (continuation of 10:30 level to close) ==")
for d,R in days.items():
    a=[y for y in R if y['t']>=10*60+30][0]; z=R[-1]; o=R[0]
    pc=o['spot']/(1+o['day_change_pct']/100)
    print(d, f"open->10:30 {100*(a['spot']/o['spot']-1):+.2f}%  10:30->close {100*(z['spot']/a['spot']-1):+.2f}%  day {z['day_change_pct']:+.2f}%  dte {dte_of(d)}")
