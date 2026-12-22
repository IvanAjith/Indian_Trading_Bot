import sys, glob, json, os
sys.path.insert(0,'.')
exec(open('/tmp/claude-0/combo.py').read().split('print("days"')[0])
import change_review as cr
after={}
for f in glob.glob(JD+"/after-exit-*.jsonl"):
    for line in open(f):
        try:
            a=json.loads(line); after[(a["date"],a["symbol"],a["option_type"],a["strike"],round(a["entry"],2))]=a.get("path") or []
        except Exception: pass
PKG=rl._alert_set(rows,CAND['package_22dec']); LIVE=combo([])
def grid(sel,stop,t1):
    res=[]
    for i in sel:
        r=rows[i]
        if r.get('is_index') or not r.get('path'): continue
        s=cr._rr_sim(r['entry'],cr._rr_full_path(r,after),stop,t1)
        if not s: continue
        cost=r['entry']*r['lot_size']
        res.append((r['date'],s[0]/100*cost,s[1]/100*cost*2,s[2],cost))
    return res
def row(label,sel,stop,t1):
    res=grid(sel,stop,t1); n=len(res)
    wins=[x[1] for x in res if x[3] in('t1','t2')]; loss=[x[1] for x in res if x[3]=='stop']
    wipes=(abs(sum(loss)/len(loss))/(sum(wins)/len(wins))) if wins and loss else 0
    B=sum(x[1] for x in res); A=sum(x[2] for x in res); capB=sum(x[4] for x in res); capA=2*capB
    new=[x for x in res if x[0]>='2026-12-16']
    return "%-34s n%3d T1 %3.0f%% stop %3.0f%% sq %3.0f%% wipes %.2f | B %7d (%.1f%%) A %7d (%.1f%%) | since16Dec B %6d A %7d (%d)"%(
        label,n,100*len(wins)/n,100*len(loss)/n,100*(n-len(wins)-len(loss))/n,wipes,B,100*B/capB,A,100*A/capA,sum(x[1] for x in new),sum(x[2] for x in new),len(new))
for nm,sel in (("PACKAGE alerts",PKG),("LIVE alerts",LIVE)):
    print("=====",nm)
    for stop,t1 in [(20,15),(20,12),(20,10),(20,20),(20,25),(15,15),(15,10),(15,12),(15,20),(25,15),(25,20),(25,25),(30,20),(30,25),(30,30),(10,10)]:
        print(row("stop %d%% / T1 +%d%%"%(stop,t1),sel,stop,t1))
