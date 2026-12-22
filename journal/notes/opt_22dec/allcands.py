exec(open('/tmp/claude-0/opt/eng.py').read().split("\nTRAIN=")[0])
WK=[("2026-11-26","2026-12-04"),("2026-12-07","2026-12-11"),("2026-12-14","2026-12-18"),("2026-12-21","2026-12-22")]
def wk(idx):
    out=[]
    for lo,hi in WK:
        s=[i for i in idx if lo<=rows[i]['date']<=hi]; out.append(sum(rows[i]['b_pnl'] for i in s)-80*len(s))
    return out
live=set(rl._alert_set(rows)); lw=wk(live)
def line(nm,idx):
    n=len(idx); B=sum(rows[i]['b_pnl'] for i in idx); A=sum(rows[i]['a_pnl'] for i in idx); cb=sum(rows[i]['b_capital'] for i in idx)
    w=wk(idx); imp=sum(1 for a,b in zip(w,lw) if a>b)
    return "| %s | %d | %+d (%.1f%%) | %+d | %s | %d/4 |"%(nm,n,B,100*B/max(cb,1),A,"/".join("%+d"%round(x/1000) for x in w)+"k",imp)
print("| Candidate (on top of live) | Alerts | Plan B (return) | Plan A | Plan B net of charges by week | Weeks better than live |")
print("|---|---|---|---|---|---|")
print(line("LIVE now",live))
for c in rl.CANDIDATES:
    try:
        s=set(rl._alert_set(rows,c))
        print(line(c['name'],s))
    except Exception as e: print("|",c['name'],"error",e)
