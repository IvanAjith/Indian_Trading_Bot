import sys
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
rows=[r for r in wr.load('/tmp/claude-0/jd/journal') if not r.get('is_index') and r.get('date')]
config.BLOCK_AGAINST_NIFTY=False; allset=rl._alert_set(rows)
config.BLOCK_AGAINST_NIFTY=True; config.NIFTY_DEAD_ZONE_PCT=0.2
band=0.2
def agrees(r): return rl.nifty_agrees(r)
def pnl(ix,k='a_pnl'): return round(sum(rows[i].get(k) or 0 for i in ix))
keep=[i for i in allset if agrees(rows[i])]
blocked=[i for i in allset if not agrees(rows[i])]
print("days",len({r['date'] for r in rows}),"| dead zone keeps",len(keep),"A",pnl(keep),"B",pnl(keep,'b_pnl'),"| blocked",len(blocked),"A",pnl(blocked),"B",pnl(blocked,'b_pnl'))
print("today blocked calls:",[(rows[i]['symbol'],rows[i]['option_type'],rows[i].get('spot_chg_pct'),round(rows[i]['a_pnl'] or 0)) for i in blocked if rows[i]['date']=='2026-12-16'])
for X in (0.5,1.0,1.5,2.0):
    # override: allow blocked signal when stock's own move with the trade >= X
    ov=[i for i in blocked if rl.moved_pct(rows[i])>=X]; rest=[i for i in blocked if i not in set(ov)]
    t1=sum(1 for i in ov if rows[i].get('t1_reached'))
    days=sorted({rows[i]['date'] for i in ov})
    print("override stock move>=%.1f%%: +%d alerts (T1 %d) A %d B %d on %d days | new total %d alerts A %d B %d"%(X,len(ov),t1,pnl(ov),pnl(ov,'b_pnl'),len(days),len(keep)+len(ov),pnl(keep)+pnl(ov),pnl(keep,'b_pnl')+pnl(ov,'b_pnl')))
