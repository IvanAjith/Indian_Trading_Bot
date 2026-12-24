"""Package shadow comparison for one day: python package_day.py <journal_dir> <YYYY-MM-DD>
Prints which alerts the live rules would have sent vs package_final_22dec, with each trade's outcome (journal-recorded), and the totals."""
import sys
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import config
config.PACKAGE_LIVE=False; config.NO_ALERTS_AFTER='14:45'   # since 28 Dec the package is live: replay the rules BEFORE it as 'live' and the candidate as 'package'
import rule_lab as rl, weekly_review as wr
jd=sys.argv[1]; day=sys.argv[2]
rows=[r for r in wr.load(jd) if r.get('date') and not r.get('manual')]
rl.load_nifty_paths(jd)
config.BLOCK_AGAINST_DAY_MOVE_PCT=0.5; config.BLOCK_AGAINST_NIFTY=True; config.NIFTY_DEAD_ZONE_PCT=0.2
cand=next(c for c in rl.CANDIDATES if c['name']=='package_final_22dec')
live=set(i for i in rl._alert_set(rows) if rows[i]['date']==day)
pkg=set(i for i in rl._alert_set(rows,cand) if rows[i]['date']==day)
act=[i for i,r in enumerate(rows) if r['date']==day and r.get('alerted')]
def tot(s):
    n=len(s); t1=sum(1 for i in s if rows[i].get('t1_reached')); A=sum(rows[i]['a_pnl'] for i in s); B=sum(rows[i]['b_pnl'] for i in s)
    cb=sum(rows[i]['b_capital'] for i in s); ca=sum(rows[i]['a_capital'] for i in s)
    return n,t1,A,B,(100*A/ca if ca else 0),(100*B/cb if cb else 0)
def line(i,tag=""):
    r=rows[i]; kind=r.get('exit_level') or r.get('outcome')
    return "| %s | %s %s %s | %.1f | %s | %s | %+d | %+d |"%(r['entry_clock'],r['symbol'],r['option_type'],int(r['strike']) if r.get('strike') else '',r['score'],"T1" if r.get('t1_reached') else "no T1",kind,round(r['a_pnl']),round(r['b_pnl']))
print("## Package shadow comparison - %s"%day)
for nm,s in (("Package alerts (what the package would have sent)",pkg),("Live rules replay (what the live rules would have sent)",live)):
    print("\n### %s"%nm)
    print("| time | trade | score | T1 | exit | Plan A | Plan B |\n|---|---|---|---|---|---|---|")
    for i in sorted(s,key=lambda i:rows[i]['entry_clock']): print(line(i))
    n,t1,A,B,ra,rb=tot(s); print("\nTotal: %d alerts, %d reached T1, Plan A %+d (%.1f%%), Plan B %+d (%.1f%%), B after est. charges %+d"%(n,t1,A,ra,B,rb,B-80*n))
blocked=sorted(live-pkg,key=lambda i:rows[i]['entry_clock']); added=sorted(pkg-live,key=lambda i:rows[i]['entry_clock'])
print("\n### Package skipped %d live alerts: %d winners (B %+d) / %d losers (B %+d)"%(len(blocked),sum(1 for i in blocked if rows[i]['b_pnl']>0),round(sum(rows[i]['b_pnl'] for i in blocked if rows[i]['b_pnl']>0)),sum(1 for i in blocked if rows[i]['b_pnl']<=0),round(sum(rows[i]['b_pnl'] for i in blocked if rows[i]['b_pnl']<=0))))
for i in blocked: print("- skipped:",line(i))
print("\n### Package added %d alerts the live rules did not send"%len(added))
for i in added: print("- added:",line(i))
n,t1,A,B,ra,rb=tot(act); print("\nActual alerts sent today: %d, %d reached T1, Plan A %+d, Plan B %+d"%(n,t1,A,B))
