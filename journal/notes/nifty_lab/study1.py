import statistics as st,collections
from nl_data import *
days=load_days()
# forward spot return study: at each reading, signed forward move in 15/30/60 minutes
rows=[]
for d,R in days.items():
    pc=prev_close(R)
    for i,x in enumerate(R):
        if x['t']<9*60+30 or x['t']>14*60+15: continue
        def fwd(m):
            for y in R[i+1:]:
                if y['t']-x['t']>=m: return 100*(y['spot']/x['spot']-1)
            return None
        f15,f30,f60=fwd(15),fwd(30),fwd(60)
        hi=max(y['day_high'] for y in R[:i+1]) ; lo=min(y['day_low'] for y in R[:i+1])
        pos=(x['spot']-lo)/(hi-lo) if hi>lo else 0.5
        rows.append(dict(d=d,t=x['t'],chg=x['day_change_pct'],above=x['above_vwap'],ema=x['ema_up_15m'],pos=pos,
                         vd=100*(x['spot']/x['vwap']-1),f15=f15,f30=f30,f60=f60,state=x['state'],
                         pl=x.get('below_prev_low'),ph=x.get('above_prev_high')))
print("readings",len(rows))
def rep(name,sel):
    v=[r for r in sel if r['f30'] is not None]
    if len(v)<15: return
    m=st.mean(r['f30'] for r in v); up=sum(1 for r in v if r['f30']>0.1)/len(v); dn=sum(1 for r in v if r['f30']<-0.1)/len(v)
    big=sum(1 for r in v if abs(r['f30'])>=0.2)/len(v)
    print(f"{name:55s} n={len(v):4d} mean30m={m:+.3f}% up>0.1:{100*up:3.0f}% down<-0.1:{100*dn:3.0f}% |move|>=0.2%:{100*big:3.0f}%  days={len({r['d'] for r in v})}")
rep("ALL",rows)
for lab,f in [("above VWAP & ema up",lambda r:r['above'] and r['ema']),("below VWAP & ema down",lambda r:(r['above'] is False) and (r['ema'] is False)),
              ("above VWAP, ema down (mixed)",lambda r:r['above'] and r['ema'] is False),("below VWAP, ema up (mixed)",lambda r:r['above'] is False and r['ema'])]:
    rep(lab,[r for r in rows if f(r)])
for lo,hi in [(-9,-0.6),(-0.6,-0.3),(-0.3,-0.1),(-0.1,0.1),(0.1,0.3),(0.3,0.6),(0.6,9)]:
    rep(f"day change {lo:+.1f}..{hi:+.1f}",[r for r in rows if lo<=r['chg']<hi])
for lo,hi in [(9.5,10.5),(10.5,11.5),(11.5,12.5),(12.5,13.5),(13.5,14.3)]:
    rep(f"time {int(lo)}:{int((lo%1)*60):02d}-{hi:.1f}",[r for r in rows if lo*60<=r['t']<hi*60])
rep("near day low (pos<0.15)",[r for r in rows if r['pos']<0.15]); rep("near day high (pos>0.85)",[r for r in rows if r['pos']>0.85])
rep("below prev day low",[r for r in rows if r['pl']]); rep("above prev day high",[r for r in rows if r['ph']])
for lo,hi in [(-9,-0.3),(-0.3,-0.1),(-0.1,0.1),(0.1,0.3),(0.3,9)]:
    rep(f"distance from VWAP {lo:+.1f}..{hi:+.1f}%",[r for r in rows if lo<=r['vd']<hi])
# trend alignment: below VWAP & chg<-0.3 vs above & chg>0.3  (follow-through test, signed so continuation = positive)
print("--- continuation test (signed in the direction of the day so far) ---")
for lab,f,sgn in [("down trend: chg<=-0.3 & below VWAP",lambda r:r['chg']<=-0.3 and r['above'] is False,-1),("up trend: chg>=+0.3 & above VWAP",lambda r:r['chg']>=0.3 and r['above'],1),
                  ("down trend + ema down",lambda r:r['chg']<=-0.3 and r['above'] is False and r['ema'] is False,-1),("up trend + ema up",lambda r:r['chg']>=0.3 and r['above'] and r['ema'],1)]:
    v=[r for r in rows if f(r) and r['f30'] is not None]
    print(f"{lab:45s} n={len(v)} continuation mean30m={st.mean(sgn*r['f30'] for r in v):+.3f}% hit(>+0.15 in direction)={100*sum(1 for r in v if sgn*r['f30']>0.15)/len(v):.0f}% stop-side(<-0.15)={100*sum(1 for r in v if sgn*r['f30']<-0.15)/len(v):.0f}%  days={len({r['d'] for r in v})}")
