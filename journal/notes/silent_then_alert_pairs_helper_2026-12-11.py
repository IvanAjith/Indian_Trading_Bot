import sys, collections
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import rule_lab as rl, weekly_review as wr
rows=[r for r in wr.load('/tmp/claude-0/jd/journal') if not r.get('manual') and rl.usable_for_evidence(r)]
live=rl._alert_set(rows)
byk=collections.defaultdict(list)
for i,r in enumerate(rows):
    byk[(r['date'],r['symbol'],r.get('option_type'))].append(i)
def mins(a,b): return (int(b[:2])*60+int(b[3:5]))-(int(a[:2])*60+int(a[3:5]))
pairs=[]
for k,ix in byk.items():
    al=[i for i in ix if i in live]
    if not al: continue
    a=rows[al[0]]
    earlier=[rows[i] for i in ix if i not in live and (rows[i].get('entry_clock') or '')<(a.get('entry_clock') or '') and rl.is_stock(rows[i])]
    if not earlier: continue
    s=min(earlier,key=lambda r:r['entry_clock'])
    rise=(a['entry']/s['entry']-1)*100
    pairs.append((s,a,rise,mins(s['entry_clock'],a['entry_clock'])))
print("pairs",len(pairs))
print("silent T1",sum(1 for s,a,_,_ in pairs if s.get('t1_reached')),"alert T1",sum(1 for s,a,_,_ in pairs if a.get('t1_reached')))
both=sum(1 for s,a,_,_ in pairs if s.get('t1_reached') and a.get('t1_reached'))
sOnly=[(s,a,r,g) for s,a,r,g in pairs if s.get('t1_reached') and not a.get('t1_reached')]
print("silent hit T1 but alert did NOT:",len(sOnly),"both",both)
print("\nsymbol date  silent_clock->alert_clock gap  premium_rise%  alert_outcome  A_pnl")
for s,a,r,g in sorted(sOnly,key=lambda x:x[0]['date']):
    print(f"{s['symbol']:12s}{s['date'][5:]} {s['entry_clock']}->{a['entry_clock']} {g:>4}m  prem {r:+6.1f}%  alert A {a['a_pnl']:>7,.0f} {a.get('outcome')}")
print("\n=== alert outcome by premium rise since first silent signal ===")
for lo,hi in ((-99,0),(0,5),(5,10),(10,20),(20,999)):
    sub=[(s,a) for s,a,r,g in pairs if lo<=r<hi]
    if sub: print(f"rise {lo}..{hi}%: {len(sub)} alerts, T1 {sum(1 for s,a in sub if a.get('t1_reached'))}, A {sum(a['a_pnl'] for s,a in sub):>8,.0f} B {sum(a['b_pnl'] for s,a in sub):>7,.0f}")
print("\n=== alert outcome by gap minutes ===")
for lo,hi in ((0,20),(20,60),(60,120),(120,999)):
    sub=[(s,a) for s,a,r,g in pairs if lo<=g<hi]
    if sub: print(f"gap {lo}..{hi}m: {len(sub)}, alert T1 {sum(1 for s,a in sub if a.get('t1_reached'))}, silent T1 {sum(1 for s,a in sub if s.get('t1_reached'))}, alert A {sum(a['a_pnl'] for s,a in sub):>8,.0f}, silent A {sum(s['a_pnl'] for s,a in sub):>8,.0f}")
# filter: skip alert if premium risen > X% from first silent signal
print("\n=== FILTER: block an alert whose premium is already up X% from the first silent signal (all alerts) ===")
alerts=[rows[i] for i in live]
tot=lambda xs:(len(xs),sum(r['a_pnl'] for r in xs),sum(r['b_pnl'] for r in xs),sum(1 for r in xs if r.get('t1_reached')))
print("live",tot(alerts))
for X in (5,8,10,15,20):
    drop=[a for s,a,r,g in pairs if r>=X]
    keep=[r for r in alerts if all(r is not d for d in drop)]
    print(f"X={X}%: blocks {len(drop)} (their T1 {sum(1 for a in drop if a.get('t1_reached'))}, A {sum(a['a_pnl'] for a in drop):,.0f}, B {sum(a['b_pnl'] for a in drop):,.0f}) -> kept {tot(keep)}")
# silent first signal as alert: what if we alerted at the silent time instead (hindsight, selection-biased)
print("\nIf the FIRST silent signal had been the alert (hindsight, only for stocks that later alerted):",len(pairs),"trades, T1",sum(1 for s,a,_,_ in pairs if s.get('t1_reached')),"A",sum(s['a_pnl'] for s,a,_,_ in pairs),"B",sum(s['b_pnl'] for s,a,_,_ in pairs))
