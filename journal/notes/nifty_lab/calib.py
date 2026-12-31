import json,datetime as dt,collections,statistics as st,sys
import numpy as np
jd='../..'
rows=[json.loads(l) for l in open(jd+'/trades.jsonl') if l.strip()]
nf=[r for r in rows if r.get('symbol')=='NIFTY' and r.get('path') and r.get('spot_path')]
def mins(t):
    h,m,s=(t.split(':')+['0'])[:3]; return int(h)*60+int(m)+int(s)/60
def dte(r):
    return (dt.datetime.strptime(r['expiry'],'%d%b%Y').date()-dt.date.fromisoformat(r['date'])).days
X=collections.defaultdict(list)
for r in nf:
    sign=1 if r['option_type']=='CE' else -1
    sp=[(mins(t),v) for t,v in r['spot_path']]
    pa=[(mins(t),v) for t,v in r['path']]
    # align premium points to nearest spot point within 90s
    pts=[]
    for tm,p in pa:
        j=min(range(len(sp)),key=lambda k:abs(sp[k][0]-tm))
        if abs(sp[j][0]-tm)<=1.5: pts.append((tm,p,sp[j][1]))
    # use pairs separated by >=4 min to reduce noise
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            dtm=pts[j][0]-pts[i][0]
            if dtm>=4 and dtm<=40:
                X[dte(r)].append((sign*(pts[j][2]-pts[i][2]), dtm, pts[j][1]-pts[i][1], pts[i][1]))
                break
for d,v in sorted(X.items()):
    a=np.array(v); A=np.c_[a[:,0],-a[:,1]]; y=a[:,2]
    coef,res,_,_=np.linalg.lstsq(A,y,rcond=None)
    pred=A@coef; r2=1-((y-pred)**2).sum()/((y-y.mean())**2).sum()
    print(f"dte {d}: n={len(v)} delta={coef[0]:.2f} decay/min={coef[1]:.3f} (avg prem {a[:,3].mean():.0f}; decay per hour as % of prem {100*coef[1]*60/a[:,3].mean():.1f}%) R2={r2:.2f}")
