import sys, collections
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import rule_lab as rl, weekly_review as wr, config, screener
rows=[r for r in wr.load('/tmp/claude-0/jd/journal') if not r.get('manual')]
rows=[r for r in rows if rl.usable_for_evidence(r)]
print("rows",len(rows),"dates",min(r['date'] for r in rows),max(r['date'] for r in rows))
nif=sum(1 for r in rows if r.get('nifty_chg_pct') is not None and rl.is_stock(r)); print("stock rows with nifty chg",nif,"of",sum(1 for r in rows if rl.is_stock(r)))
def gate_none(r): return True
def gate_flat(x):
    return lambda r: (not rl.is_stock(r)) or r.get('nifty_chg_pct') is None or ((r['nifty_chg_pct']>=-x) if r.get('option_type')=='CE' else (r['nifty_chg_pct']<=x))
GATES={'strict(live)':None,'flat0.1':gate_flat(0.1),'flat0.2':gate_flat(0.2),'flat0.3':gate_flat(0.3),'no gate':gate_none}
def clk(r): return r.get('entry_clock') or '00:00'
TIMES={
 'none(live)':lambda r:True,
 'before 11:00':lambda r:clk(r)<'11:00',
 'before 11:30':lambda r:clk(r)<'11:30',
 'before 12:00':lambda r:clk(r)<'12:00',
 'before 12:30':lambda r:clk(r)<'12:30',
 'before 13:00':lambda r:clk(r)<'13:00',
 'before 13:30':lambda r:clk(r)<'13:30',
 'before 14:00':lambda r:clk(r)<'14:00',
 'before 14:30':lambda r:clk(r)<'14:30',
 'from 09:30':lambda r:clk(r)>='09:30',
 'from 10:00':lambda r:clk(r)>='10:00',
 '10:00-11:59':lambda r:'10:00'<=clk(r)<'12:00',
 '10:00-10:59':lambda r:'10:00'<=clk(r)<'11:00',
 'skip 11:00-12:59':lambda r:not('11:00'<=clk(r)<'13:00'),
 'skip 11:30-12:59':lambda r:not('11:30'<=clk(r)<'13:00'),
 'skip 12:00-12:59':lambda r:not('12:00'<=clk(r)<'13:00'),
 '09:15-10:59 + 13:00+':lambda r:clk(r)<'11:00' or clk(r)>='13:00',
}
def tilt(a,b,c):  # +a for 10:00-11:59 ... generic
    return lambda r: (a if '10:00'<=clk(r)<'12:00' else (-b if clk(r)>='12:00' else 0.0))
TILTS={'tilt +5/-5(shadow)':tilt(5,5,0),'tilt +3/-3':tilt(3,3,0),'tilt 0/-5 (afternoon only)':tilt(0,5,0),'tilt +5/0 (morning only)':tilt(5,0,0),'tilt +8/-8':tilt(8,8,0)}
def run(gname,gate,tname,tgate,delta=lambda r:0.0):
    def g(r):
        if not tgate(r): return False
        return gate(r) if gate else True
    cand={'delta':delta,'gate':g}
    if gate is not None: cand['lifts_nifty_gate']=True
    idx=rl._alert_set(rows,cand)
    return idx
def metrics(idx):
    sel=[rows[i] for i in sorted(idx)]
    n=len(sel)
    if not n: return None
    t1=sum(1 for r in sel if r.get('t1_reached')); w=sum(1 for r in sel if (r.get('a_pnl') or 0)>0)
    A=sum(r.get('a_pnl') or 0 for r in sel); B=sum(r.get('b_pnl') or 0 for r in sel)
    days=collections.defaultdict(float)
    for r in sel: days[r['date']]+=r.get('a_pnl') or 0
    dB=collections.defaultdict(float)
    for r in sel: dB[r['date']]+=r.get('b_pnl') or 0
    return dict(n=n,win=w/n*100,t1=t1/n*100,A=A,B=B,aper=A/n,bper=B/n,worstA=min(days.values()),worstB=min(dB.values()),posdays=sum(1 for v in dB.values() if v>0),days=len(dB))
def period(idx,lo,hi):
    return metrics({i for i in idx if lo<=rows[i]['date']<=hi})
def fmt(m):
    if not m: return "-"
    return f"{m['n']:>3} al {m['win']:>3.0f}%w {m['t1']:>3.0f}%T1 A{m['A']:>8,.0f} B{m['B']:>8,.0f} /tr A{m['aper']:>6,.0f} B{m['bper']:>5,.0f}"
print("\n=== GATES (no time rule), all days ===")
res={}
for gn,g in GATES.items():
    idx=run(gn,g,'none',lambda r:True); res[gn]=idx
    m=metrics(idx); print(f"{gn:14s}",fmt(m), f"worst day A{m['worstA']:,.0f} B{m['worstB']:,.0f} posdays {m['posdays']}/{m['days']}")
    print(f"{'':14s} 26Nov-4Dec: {fmt(period(idx,'2026-11-26','2026-12-04'))}")
    print(f"{'':14s} 7-11 Dec : {fmt(period(idx,'2026-12-07','2026-12-11'))}")
print("\n=== TIME RULES with live strict gate, all days / pre-gate days / gate week ===")
tr={}
for tn,tg in TIMES.items():
    idx=run('strict',None,tn,tg); m=metrics(idx); tr[tn]=(idx,m)
    print(f"{tn:22s}",fmt(m))
    print(f"{'':22s} 26Nov-4Dec: {fmt(period(idx,'2026-11-26','2026-12-04'))}")
    print(f"{'':22s} 7-11 Dec : {fmt(period(idx,'2026-12-07','2026-12-11'))}")
print("\n=== TILTS with live strict gate ===")
for tn,d in TILTS.items():
    idx=run('strict',None,tn,lambda r:True,delta=d); m=metrics(idx)
    print(f"{tn:28s}",fmt(m)); print(f"{'':28s} 7-11 Dec : {fmt(period(idx,'2026-12-07','2026-12-11'))}")
print("\n=== BEST TIME RULES x GATES (all days, A/B) ===")
for tn in ['none(live)','before 12:00','before 13:00','skip 11:00-12:59','10:00-11:59','before 11:00']:
    line=f"{tn:20s}"
    for gn,g in GATES.items():
        m=metrics(run(gn,g,tn,TIMES[tn])); line+=f" | {gn[:7]} A{m['A']/1000:>6.1f}k B{m['B']/1000:>5.1f}k n{m['n']}"
    print(line)

print("\n=== LIVE ALERTS by half-hour (strict gate) ===")
live=rl._alert_set(rows,None)
b=collections.defaultdict(list)
for i in live:
    r=rows[i]; c=clk(r); h=int(c[:2]); m=int(c[3:]); k=f"{h:02d}:{'00' if m<30 else '30'}"; b[k].append(r)
for k in sorted(b):
    s=b[k]; print(k,len(s),"alerts",sum(1 for r in s if r.get('t1_reached')),"T1",f"A{sum(r['a_pnl'] for r in s):>8,.0f} B{sum(r['b_pnl'] for r in s):>7,.0f}")
print("\n=== DAY BY DAY Plan A / Plan B (alerts) ===")
rules={'live':TIMES['none(live)'],'before 11:30':TIMES['before 11:30'],'before 12:00':TIMES['before 12:00'],'skip 11:30-12:59':TIMES['skip 11:30-12:59']}
sets={k:run('s',None,k,v) for k,v in rules.items()}
dates=sorted({r['date'] for r in rows})
print(f"{'date':11s}"+"".join(f"| {k:18s}" for k in rules))
better={k:[0,0] for k in rules}
for d in dates:
    line=f"{d:11s}"
    base=None
    for k,idx in sets.items():
        sel=[rows[i] for i in idx if rows[i]['date']==d]
        a=sum(r['a_pnl'] for r in sel); bb=sum(r['b_pnl'] for r in sel)
        line+=f"| {len(sel):>2} {a:>7,.0f}/{bb:>6,.0f} "
        if k=='live': base=(a,bb)
        else:
            better[k][0]+= a>base[0]; better[k][1]+= bb>base[1]
    print(line)
print("days beating live (A,B) of",len(dates),better)
# charges + projection
import charges
for k,idx in sets.items():
    sel=[rows[i] for i in idx]
    n=len(sel); ch=sum((r.get('est_charges_b') or 80) for r in sel)
    B=sum(r['b_pnl'] for r in sel); A=sum(r['a_pnl'] for r in sel)
    chA=sum((r.get('est_charges_a') or 140) for r in sel)
    nd=len(dates)
    print(f"{k:18s} alerts/day {n/nd:.1f}  A/day {A/nd:,.0f} B/day {B/nd:,.0f}  after est charges B/day {(B-ch)/nd:,.0f} A/day {(A-chA)/nd:,.0f}  21-day B after charges {(B-ch)/nd*21:,.0f}  A {(A-chA)/nd*21:,.0f}")
