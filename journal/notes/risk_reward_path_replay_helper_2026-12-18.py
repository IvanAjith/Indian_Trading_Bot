import sys, json, glob, collections, statistics as st
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
JD='/tmp/claude-0/jd/journal'
rows=[json.loads(l) for l in open(JD+'/trades.jsonl')]
rows=[r for r in rows if r.get('date') and not r.get('manual')]
ae={}
for f in glob.glob(JD+'/after-exit-*.jsonl'):
    for l in open(f):
        a=json.loads(l); ae[(a['date'],a['symbol'],a['option_type'],a['strike'],round(a['entry'],2))]=a.get('path') or []
def full_path(r):
    p=list(r.get('path') or [])
    extra=ae.get((r['date'],r['symbol'],r['option_type'],r['strike'],round(r['entry'],2)))
    if extra: p+=extra
    return p
# alert set (stage 3 = live rules; stage 2/0 variants) over rows incl indexes
config.BLOCK_AGAINST_DAY_MOVE_PCT=0.5
def aset(nifty,band):
    config.BLOCK_AGAINST_NIFTY=nifty; config.NIFTY_DEAD_ZONE_PCT=band
    return rl._alert_set(rows)
S0=aset(False,0.0); S3=aset(True,0.2)
SL_SLIP=0.99
def sim(r, stop_pct, t1_pct, t2_mult=2.0):
    """returns (B_pct, A_pct, kind) as % of entry; B=1 lot sold at T1; A=2 lots: 1 at T1, 1 at T2 (=t2_mult*t1) with stop to cost after T1."""
    e=r['entry']; path=full_path(r)
    if not path: return None
    stop=e*(1-stop_pct/100); t1=e*(1+t1_pct/100); t2=e*(1+t1_pct*t2_mult/100)
    state='open'; lot1=None
    for ts,p in path:
        if state=='open':
            if p<=stop: v=(p*SL_SLIP/e-1)*100; return (v,v,'stop')
            if p>=t1:
                lot1=(p*SL_SLIP/e-1)*100; state='t1'
                if p>=t2: return (lot1,(lot1+(p*SL_SLIP/e-1)*100)/2,'t2')
        else:
            if p>=t2: return (lot1,(lot1+(p*SL_SLIP/e-1)*100)/2,'t2')
            if p<=e: return (lot1,(lot1+(e*SL_SLIP/e-1)*100)/2,'t1+cost')
    last=path[-1][1]; v=(last*SL_SLIP/e-1)*100
    if state=='t1': return (lot1,(lot1+v)/2,'t1+sqoff')
    return (v,v,'sqoff')
def table(S,label,rup=lambda r:r['entry']*r['lot_size']):
    ix=[i for i in S if rows[i].get('path') and not rows[i].get('is_index')]
    print("\n%s: %d stock alerts with a price path"%(label,len(ix)))
    print("%-5s %-5s | %4s %4s %4s | %7s %7s | %6s | %9s %9s | %s"%("stop","T1","T1%","stp%","oth%","avgwin","avgloss","wipes","B total","A total","B expect/trade"))
    out=[]
    for stp in (6,8,10,12,15,20):
        for t1 in (10,15,20,25,30,40):
            res=[]
            for i in ix:
                r=rows[i]; s=sim(r,stp,t1)
                if s is None: continue
                cost=r['entry']*r['lot_size']
                res.append((s[0]/100*cost,s[1]/100*cost*2,s[2],s[0]))
            n=len(res); w=[x for x in res if x[2] in('t1+cost','t2','t1+sqoff')]; l=[x for x in res if x[2]=='stop']; o=n-len(w)-len(l)
            aw=st.mean(x[0] for x in w) if w else 0; al=st.mean(x[0] for x in l) if l else 0
            wipes=abs(al)/aw if aw else 0
            out.append((stp,t1,len(w)/n,len(l)/n,o/n,aw,al,wipes,sum(x[0] for x in res),sum(x[1] for x in res)))
            print("%3d%% %3d%% | %3.0f%% %3.0f%% %3.0f%% | %7.0f %7.0f | %6.2f | %9.0f %9.0f | %7.0f"%(stp,t1,100*len(w)/n,100*len(l)/n,100*o/n,aw,al,wipes,sum(x[0] for x in res),sum(x[1] for x in res),sum(x[0] for x in res)/n))
    return out
if __name__=='__main__':
    table(S3,"LIVE RULES (stage 3) replay")

def sim2(r, stop_pct, t1_pct, be_pct=None, t2_mult=2.0):
    e=r['entry']; path=full_path(r)
    if not path: return None
    stop=e*(1-stop_pct/100); t1=e*(1+t1_pct/100); t2=e*(1+t1_pct*t2_mult/100); be=e*(1+be_pct/100) if be_pct else None
    state='open'; lot1=None; moved=False
    for ts,p in path:
        if state=='open':
            if moved and p<=e: v=(e*SL_SLIP/e-1)*100; return (v,v,'be-stop')
            if p<=stop: v=(p*SL_SLIP/e-1)*100; return (v,v,'stop')
            if p>=t1:
                lot1=(p*SL_SLIP/e-1)*100; state='t1'
                if p>=t2: return (lot1,(lot1+(p*SL_SLIP/e-1)*100)/2,'t2')
            elif be and p>=be: moved=True
        else:
            if p>=t2: return (lot1,(lot1+(p*SL_SLIP/e-1)*100)/2,'t2')
            if p<=e: return (lot1,(lot1+(e*SL_SLIP/e-1)*100)/2,'t1+cost')
    last=path[-1][1]; v=(last*SL_SLIP/e-1)*100
    if state=='t1': return (lot1,(lot1+v)/2,'t1+sqoff')
    return (v,v,'sqoff')
def table2(S,label,combos):
    ix=[i for i in S if rows[i].get('path') and not rows[i].get('is_index')]
    print("\n%s: %d stock alerts"%(label,len(ix)))
    print("%-18s | %4s %4s %4s %4s | %8s %8s | %6s | %9s %9s"%("rule","T1%","stp%","BE%","oth%","avgwin","avgloss","wipes","B total","A total"))
    for stp,t1,be in combos:
        res=[]
        for i in ix:
            r=rows[i]; s=sim2(r,stp,t1,be)
            if s is None: continue
            cost=r['entry']*r['lot_size']; res.append((s[0]/100*cost,s[1]/100*cost*2,s[2]))
        n=len(res); w=[x for x in res if x[2] in('t1+cost','t2','t1+sqoff')]; l=[x for x in res if x[2]=='stop']; b=[x for x in res if x[2]=='be-stop']
        aw=st.mean(x[0] for x in w) if w else 0; al=st.mean(x[0] for x in l) if l else 0
        print("stop%2d T1 %2d BE %-4s | %3.0f%% %3.0f%% %3.0f%% %3.0f%% | %8.0f %8.0f | %6.2f | %9.0f %9.0f"%(stp,t1,be or '-',100*len(w)/n,100*len(l)/n,100*len(b)/n,100*(n-len(w)-len(l)-len(b))/n,aw,al,abs(al)/aw if aw else 0,sum(x[0] for x in res),sum(x[1] for x in res)))
COMBOS=[(20,15,None),(20,15,6),(20,15,8),(20,15,10),(20,15,12),(15,15,None),(15,15,8),(12,15,8),(20,20,None),(20,20,10),(25,15,None),(25,20,None)]
if __name__=='__main__':
    table2(S3,"LIVE RULES (stage 3)",COMBOS)
    table2(S0,"ALL score>=70 signals (stage 0, bigger sample)",COMBOS)
