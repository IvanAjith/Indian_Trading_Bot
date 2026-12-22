import sys, collections, copy
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
JD='/tmp/claude-0/jd/journal'
rows=[r for r in wr.load(JD) if r.get('date') and not r.get('manual')]
rl.load_nifty_paths(JD)
days=sorted({r['date'] for r in rows})
config.BLOCK_AGAINST_DAY_MOVE_PCT=0.5; config.BLOCK_AGAINST_NIFTY=True; config.NIFTY_DEAD_ZONE_PCT=0.2
CAND={c['name']:c for c in rl.CANDIDATES}
is_stock=rl.is_stock
def pn(s,k='a_pnl'): return round(sum(rows[i].get(k) or 0 for i in s))
def cap(s,k='a_capital'): return sum(rows[i].get(k) or 0 for i in s)
def ret(s,k='a_pnl',c='a_capital'):
    cc=cap(s,c); return 100*pn(s,k)/cc if cc else 0
def combo(names,extra=None,cutoff=None):
    ds=[CAND[n] for n in names]
    c={"delta":lambda r,ds=ds:sum(d["delta"](r) for d in ds),
       "gate":lambda r,ds=ds,extra=extra:all(d["gate"](r) for d in ds) and (extra(r) if extra else True),
       "lifts_nifty_gate":False}
    old=config.NO_ALERTS_AFTER
    if cutoff: config.NO_ALERTS_AFTER=cutoff
    s=rl._alert_set(rows,c)
    config.NO_ALERTS_AFTER=old
    return s
def nochase(limit):
    return lambda r:(not is_stock(r)) or r.get('nifty_chg_pct') is None or ((r['nifty_chg_pct']>-limit) if r.get('option_type')=='PE' else (r['nifty_chg_pct']<limit))
def line(name,s):
    n=len(s); t1=sum(1 for i in s if rows[i].get('t1_reached'))
    new=[i for i in s if rows[i]['date']>='2026-12-21']; mid=[i for i in s if rows[i]['date']>='2026-12-16']
    return "%-46s %4d %3d%% | A %8d %5.1f%% | B %8d %5.1f%% | avg A/alert %6d | since16Dec A %7d (%d) | 21-22Dec A %7d (%d)"%(name,n,100*t1/max(n,1),pn(s),ret(s),pn(s,'b_pnl'),ret(s,'b_pnl','b_capital'),pn(s)/max(n,1),pn(mid),len(mid),pn(new),len(new))
print("days",len(days),days[0],days[-1])
base=combo([])
print("%-46s %4s %4s | %s"%("variant","alrt","T1%","...")) 
print(line("LIVE NOW (gates + dead zone, score>=70)",base))
steps=[("+ early_threshold_65",["early_threshold_65"],None,None),
       ("+ quality_vol_08",["early_threshold_65","quality_vol_08"],None,None),
       ("+ stale_volume_block_10",["early_threshold_65","quality_vol_08","stale_volume_block_10"],None,None),
       ("+ no alerts after 13:00",["early_threshold_65","quality_vol_08","stale_volume_block_10"],None,"13:00"),
       ("+ no chase NIFTY beyond 1.0%",["early_threshold_65","quality_vol_08","stale_volume_block_10"],nochase(1.0),"13:00"),
       ]
for nm,names,ex,co in steps:
    print(line(nm,combo(names,ex,co)))
print("--- single tweaks on top of LIVE")
for nm,names,ex,co in [("early_threshold_65 only",["early_threshold_65"],None,None),("quality_vol_08 only",["quality_vol_08"],None,None),
    ("no alerts after 13:00 only",[],None,"13:00"),("no alerts after 12:00 only",[],None,"12:00"),("no chase 1.0 only",[],nochase(1.0),None),
    ("no chase 0.9 only",[],nochase(0.9),None),("stale vol only",["stale_volume_block_10"],None,None),
    ("early65 + vol08",["early_threshold_65","quality_vol_08"],None,None),
    ("early65 + vol08 + after13",["early_threshold_65","quality_vol_08"],None,"13:00"),
    ("early65 + after13",["early_threshold_65"],None,"13:00"),
    ("vol08 + after13",["quality_vol_08"],None,"13:00"),
    ("early65 + vol08 + after13 + nochase1.0",["early_threshold_65","quality_vol_08"],nochase(1.0),"13:00")]:
    print(line(nm,combo(names,ex,co)))
# actual alerts
act=[i for i,r in enumerate(rows) if r.get('alerted')]
print(line("ACTUAL alerts sent",set(act)))

print("\n=== STACK vs LIVE per day (A / B) ===")
STACK=combo(["early_threshold_65","quality_vol_08","stale_volume_block_10"],None,"13:00")
cl=cs=cbl=cbs=0; peakl=peaks=ddl=dds=0
print("%-10s | live n  A    B   cumA | stack n   A    B   cumA"%"date")
for d in days:
    L=[i for i in base if rows[i]['date']==d]; S=[i for i in STACK if rows[i]['date']==d]
    la,lb,sa,sb=pn(L),pn(L,'b_pnl'),pn(S),pn(S,'b_pnl')
    cl+=la;cs+=sa;cbl+=lb;cbs+=sb
    peakl=max(peakl,cl);peaks=max(peaks,cs);ddl=min(ddl,cl-peakl);dds=min(dds,cs-peaks)
    print("%-10s | %2d %7d %7d %8d | %2d %7d %7d %8d"%(d,len(L),la,lb,cl,len(S),sa,sb,cs))
print("max drawdown A: live %d stack %d"%(ddl,dds))
# charges
def chg(s):
    t=0
    for i in s:
        t+= rows[i].get('est_charges_b') or 80
    return round(t)
print("B after est. charges: live %d stack %d (charges %d vs %d)"%(pn(base,'b_pnl')-chg(base),pn(STACK,'b_pnl')-chg(STACK),chg(base),chg(STACK)))
winl=sum(1 for i in base if (rows[i].get('a_pnl') or 0)>0); wins=sum(1 for i in STACK if (rows[i].get('a_pnl') or 0)>0)
print("win rate A live %.0f%% stack %.0f%%"%(100*winl/len(base),100*wins/len(STACK)))
# in-sample vs not: split days by when each tweak was proposed
for lab,lo,hi in (("26Nov-10Dec","2026-11-26","2026-12-10"),("11Dec-18Dec","2026-12-11","2026-12-18"),("21-22Dec (truly new for the vol filter)","2026-12-21","2026-12-22")):
    L=[i for i in base if lo<=rows[i]['date']<=hi]; S=[i for i in STACK if lo<=rows[i]['date']<=hi]
    print("%-40s live %3d alerts A %7d (%.1f%%) | stack %3d alerts A %7d (%.1f%%)"%(lab,len(L),pn(L),ret(L),len(S),pn(S),ret(S)))
# what the stack drops: winners vs losers
dr=base-STACK; ad=STACK-base
print("stack drops %d alerts: %d winners (%d) / %d losers (%d); adds %d alerts: %d winners (%d) / %d losers (%d)"%(len(dr),sum(1 for i in dr if (rows[i].get('a_pnl') or 0)>0),sum(rows[i].get('a_pnl') or 0 for i in dr if (rows[i].get('a_pnl') or 0)>0),sum(1 for i in dr if (rows[i].get('a_pnl') or 0)<=0),sum(rows[i].get('a_pnl') or 0 for i in dr if (rows[i].get('a_pnl') or 0)<=0),len(ad),sum(1 for i in ad if (rows[i].get('a_pnl') or 0)>0),sum(rows[i].get('a_pnl') or 0 for i in ad if (rows[i].get('a_pnl') or 0)>0),sum(1 for i in ad if (rows[i].get('a_pnl') or 0)<=0),sum(rows[i].get('a_pnl') or 0 for i in ad if (rows[i].get('a_pnl') or 0)<=0)))
# peak capital
