import sys, statistics as st
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
rows=[r for r in wr.load('/tmp/claude-0/jd/journal') if not r.get('is_index') and r.get('date')]
config.NIFTY_DEAD_ZONE_PCT=0.0; s0=rl._alert_set(rows); config.NIFTY_DEAD_ZONE_PCT=0.2; s2=rl._alert_set(rows)
bl=s0-s2
W=[rows[i] for i in bl if (rows[i].get('a_pnl') or 0)>0]; L=[rows[i] for i in bl if (rows[i].get('a_pnl') or 0)<=0]
def f(g,k): v=[x.get(k) for x in g if x.get(k) is not None]; return round(st.mean(v),2) if v else None
for k in ('score','nifty_chg_pct','spot_chg_pct','entry'):
    print(k,'blocked winners',f(W,k),'blocked losers',f(L,k))
def hr(g): return round(st.mean(int((x.get('entry_clock') or '12')[:2])+int((x.get('entry_clock') or '0:30')[3:5])/60 for x in g),2)
print('mean entry hour W',hr(W),'L',hr(L))
print('CE share W',round(sum(x['option_type']=='CE' for x in W)/len(W),2),'L',round(sum(x['option_type']=='CE' for x in L)/len(L),2))
print('before 11:00  W',sum((x['entry_clock'] or '')<'11:00' for x in W),'L',sum((x['entry_clock'] or '')<'11:00' for x in L))
print('nifty abs move >=0.1 W',sum(abs(x['nifty_chg_pct'])>=0.1 for x in W),'L',sum(abs(x['nifty_chg_pct'])>=0.1 for x in L))
print('spot with trade >=0.5 W',sum(rl.moved_pct(x)>=0.5 for x in W),'L',sum(rl.moved_pct(x)>=0.5 for x in L))
