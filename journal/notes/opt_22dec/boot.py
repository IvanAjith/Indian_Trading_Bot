exec(open('/tmp/claude-0/opt/final.py').read().split('print("%-46s')[0])
import random
random.seed(7)
dayset=sorted({r['date'] for r in rows if r['date']>='2026-11-26'})
def daynet(en,ex):
    it=evaluate(select(**en),**ex)['items']; d=collections.defaultdict(float); n=collections.Counter(); c=collections.defaultdict(float)
    for x in it: d[x[0]]+=x[1]-CHG_B; n[x[0]]+=1; c[x[0]]+=x[3]
    return d,n,c
live=daynet(*CFG["P0 LIVE now"])
for nm in ("P1 package_22dec (early65+vol.8-10+cut13:00)","P3 early65+vol.8-10+cut13:30+minprem5","P4 = P3 + put needs NIFTY<=-0.5","P5 = P4 + T1+20"):
    cand=daynet(*CFG[nm]); wins=0; diffs=[]; wr=0
    for _ in range(4000):
        s=[random.choice(dayset) for _ in dayset]
        a=sum(cand[0][d] for d in s); b=sum(live[0][d] for d in s)
        diffs.append(a-b); wins+= a>b
    diffs.sort()
    ret_c=[];ret_l=[]
    print("%-46s P(beats live over resampled days) %.0f%% | median gain %d | 5th pct %d | 95th pct %d"%(nm,100*wins/4000,diffs[2000],diffs[200],diffs[3800]))
# day-level: how many sessions better/worse/equal
for nm in ("P4 = P3 + put needs NIFTY<=-0.5","P5 = P4 + T1+20"):
    cand=daynet(*CFG[nm]); b=w=e=0
    for d in dayset:
        x=cand[0].get(d,0)-live[0].get(d,0)
        if x>1: b+=1
        elif x<-1: w+=1
        else: e+=1
    print(nm,"sessions better/worse/same vs live:",b,w,e,"of",len(dayset))
