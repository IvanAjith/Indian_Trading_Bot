exec(open('/tmp/claude-0/opt/lowo.py').read().split('\nif __name__==')[0])
import itertools
ATOMS=[("early65<11",dict(early=(65,"11:00")),None),("vol.8-10",dict(vmin=0.8,vmax=10),None),("cut13:30",dict(cutoff="13:30"),None),
       ("minprem5",dict(minprem=5),None),("putNIFTY<=-.5",dict(put_nifty=0.5),None),("noShortBuild",dict(nobuild=True),None),
       ("nochase1.0",dict(nochase=1.0),None),("T1+20",{},dict(t1=20))]
def build(sel):
    en=dict(EN0); ex=dict(EX0)
    for k in sel:
        n,e,x=ATOMS[k]; en.update(e); 
        if x: ex.update(x)
    return en,ex
live=wk_nets(EN0,EX0)
RES={}
for r in range(0,len(ATOMS)+1):
    for sel in itertools.combinations(range(len(ATOMS)),r):
        en,ex=build(sel); w=wk_nets(en,ex); RES[sel]=w
def stats(sel,weeks=range(4)):
    w=RES[sel]; tot=sum(w[k][0] for k in weeks); n=sum(w[k][1] for k in weeks); imp=sum(1 for k in weeks if w[k][0]>live[k][0]); return tot,n,imp
print("LIVE total",round(sum(a[0] for a in live)))
rank=sorted(RES,key=lambda s:-stats(s)[0])
print("TOP 15 subsets by total net B (all weeks, in-sample)")
for s in rank[:15]:
    t,n,imp=stats(s); print("  %-62s total %7d n %3d better wks %d | wk nets %s"%("+".join(ATOMS[k][0] for k in s),t,n,imp,[round(a[0]) for a in RES[s]]))
print("TOP 12 subsets with improvement in >=3 of 4 weeks AND n>=30")
c=[s for s in rank if stats(s)[2]>=3 and stats(s)[1]>=30][:12]
for s in c:
    t,n,imp=stats(s); print("  %-62s total %7d n %3d better wks %d | wk nets %s"%("+".join(ATOMS[k][0] for k in s),t,n,imp,[round(a[0]) for a in RES[s]]))
# leave-one-week-out on the subset-selection procedure
print("\nLEAVE-ONE-WEEK-OUT (choose subset on 3 weeks: max total with >=2 of 3 weeks improved and n>=15; test on held-out week)")
tl=tp=0
for k in range(4):
    tr=[j for j in range(4) if j!=k]
    best=None
    for s in RES:
        t,n,imp=stats(s,tr)
        if imp>=2 and n>=15 and (best is None or t>best[0]): best=(t,s)
    s=best[1]; w=RES[s]
    print("held out %s: chose [%s] -> held-out net %d vs live %d"%(WEEKS[k][0],"+".join(ATOMS[j][0] for j in s),w[k][0],live[k][0]))
    tl+=live[k][0]; tp+=w[k][0]
print("held-out total: live %d vs procedure %d"%(tl,tp))
