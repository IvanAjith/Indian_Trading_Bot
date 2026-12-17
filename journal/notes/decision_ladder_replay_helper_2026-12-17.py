import sys, collections
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
JD='/tmp/claude-0/jd/journal'
rows=[r for r in wr.load(JD) if r.get('date') and not r.get('manual')]
rl.load_nifty_paths(JD)
days=sorted({r['date'] for r in rows})
CAND={c['name']:c for c in rl.CANDIDATES}
def stage(day_move, nifty, band, cand=None):
    config.BLOCK_AGAINST_DAY_MOVE_PCT=day_move; config.BLOCK_AGAINST_NIFTY=nifty; config.NIFTY_DEAD_ZONE_PCT=band
    return rl._alert_set(rows, CAND[cand] if cand else None)
def pn(s,k='a_pnl',d=None): return round(sum(rows[i].get(k) or 0 for i in s if d is None or rows[i]['date']==d))
def dd(s):
    cum=peak=mdd=0
    for d in days:
        cum+=pn(s,d=d); peak=max(peak,cum); mdd=min(mdd,cum-peak)
    return round(mdd)
def stats(s): return len(s), sum(1 for i in s if (rows[i].get('a_pnl') or 0)>0), sum(1 for i in s if rows[i].get('t1_reached'))
STAGES=[("0 Start: score>=70, no gates (rules of 26 Nov)",None,False,0.0,None,days[0]),
        ("1 + day-move gate 0.5% (live 27 Nov)",0.5,False,0.0,None,'2026-11-30'),
        ("2 + strict NIFTY gate (4 Dec meeting, live 7 Dec)",0.5,True,0.0,None,'2026-12-07'),
        ("3 + dead zone 0.2% (15 Dec decision, live 16 Dec)",0.5,True,0.2,None,'2026-12-16')]
sets=[]
print("ALL %d days %s..%s"%(len(days),days[0],days[-1]))
print("%-52s %5s %4s %4s | %9s %9s | %9s | %8s | live-since A/B (alerts)"%("stage","alrt","win","T1","A total","B total","A max-dd","d A"))
prev=None
for name,dm,nf,bd,c,live in STAGES:
    s=stage(dm,nf,bd,c); sets.append(s)
    n,w,t=stats(s)
    ls=[i for i in s if rows[i]['date']>=live]
    print("%-52s %5d %4d %4d | %9d %9d | %9d | %8s | %d / %d (%d alerts)"%(name,n,w,t,pn(s),pn(s,'b_pnl'),dd(s),("" if prev is None else "%+d"%(pn(s)-prev)),pn(ls),pn(ls,'b_pnl'),len(ls)))
    prev=pn(s)
# per-day cumulative A for stages
print("\nDAILY CUMULATIVE Plan A by stage")
print("%-10s %8s %8s %8s %8s | %s"%("date","S0","S1","S2","S3","S3 day"))
cum=[0]*4
for d in days:
    day=[pn(s,d=d) for s in sets]; cum=[c+x for c,x in zip(cum,day)]
    print("%-10s %8d %8d %8d %8d | %8d"%(d,*cum,day[3]))
print("\nDAILY CUMULATIVE Plan B by stage")
cum=[0]*4
for d in days:
    day=[pn(s,'b_pnl',d) for s in sets]; cum=[c+x for c,x in zip(cum,day)]
    print("%-10s %8d %8d %8d %8d"%(d,*cum))
# per-meeting split: before/after each go-live, marginal effect
print("\nMARGINAL EFFECT of each change, split by days BEFORE its go-live (in-sample) vs FROM go-live (new days)")
for k in (1,2,3):
    live=STAGES[k][5]
    a,b=sets[k-1],sets[k]
    for lab,sel in (("before go-live",lambda d:d<live),("from go-live",lambda d:d>=live)):
        da=sum(pn(b,d=d)-pn(a,d=d) for d in days if sel(d)); db=sum(pn(b,'b_pnl',d)-pn(a,'b_pnl',d) for d in days if sel(d))
        na=sum(1 for i in a if sel(rows[i]['date'])); nb=sum(1 for i in b if sel(rows[i]['date']))
        print("  change %d %-15s: A %+d B %+d, alerts %d -> %d"%(k,lab,da,db,na,nb))
# overlay: user stops taking new alerts after closed-trade loss limit (Plan A -8000 / B -5000) on stage 3
def clock(x): return x or '99:99'
def overlay(s,key,lim):
    out=[]
    byd=collections.defaultdict(list)
    for i in s: byd[rows[i]['date']].append(i)
    for d,ix in byd.items():
        ix=sorted(ix,key=lambda i:clock(rows[i].get('entry_clock')))
        for i in ix:
            t=clock(rows[i].get('entry_clock'))
            closed=sum(rows[j].get(key) or 0 for j in ix if clock(rows[j].get('exit_clock'))<=t and j!=i and clock(rows[j].get('exit_clock'))!='99:99')
            if closed>-lim: out.append(i)
    return out
oa=overlay(sets[3],'a_pnl',8000); ob=overlay(sets[3],'b_pnl',5000)
print("\nOVERLAY (you stop taking NEW alerts once closed trades reach the loss limit; replay of stage 3)")
print("  Plan A limit -8,000: alerts %d, A %d (stage 3 had %d, A %d)"%(len(oa),pn(oa),len(sets[3]),pn(sets[3])))
print("  Plan B limit -5,000: alerts %d, B %d (stage 3 had %d, B %d)"%(len(ob),pn(ob,'b_pnl'),len(sets[3]),pn(sets[3],'b_pnl')))
# actual alerts for comparison
act=[i for i,r in enumerate(rows) if r.get('alerted')]
print("\nACTUAL alerts sent: %d, A %d, B %d"%(len(act),pn(act),pn(act,'b_pnl')))
# Friday candidates on top of stage 3 (marginal, split first/second half)
print("\nFRIDAY CANDIDATES added on top of stage 3 (all-days A / B / alerts; live-days since 16 Dec)")
base=sets[3]
for nm in ("no_chop_day_0_1","morning_window_10_11","no_chase_10","no_alert_after_13","early_threshold_65"):
    if nm not in CAND: continue
    s=stage(0.5,True,0.2,nm); ls=[i for i in s if rows[i]['date']>='2026-12-16']
    print("  %-22s alerts %3d A %8d B %8d | since 16 Dec: %d alerts A %d | change vs stage 3: %+d"%(nm,len(s),pn(s),pn(s,'b_pnl'),len(ls),pn(ls),pn(s)-pn(base)))
