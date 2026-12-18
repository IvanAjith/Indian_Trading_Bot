import sys, statistics as st
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
rows=[r for r in wr.load('/tmp/claude-0/jd/journal') if r.get('date') and not r.get('manual')]
days=sorted({r['date'] for r in rows}); H='2026-12-09'
config.BLOCK_AGAINST_DAY_MOVE_PCT=0.5; config.BLOCK_AGAINST_NIFTY=True; config.NIFTY_DEAD_ZONE_PCT=0.2
S3=sorted(rl._alert_set(rows))
def clock(r): h=r['entry_clock']; return int(h[:2])+int(h[3:5])/60
def al(r): return (r.get('nifty_chg_pct') or 0)*(1 if r['option_type']=='CE' else -1)
FILT={
 'live (stage 3)':lambda r:True,
 'volume_ratio >= 0.8':lambda r:(r.get('volume_ratio') or 0)>=0.8,
 'before 13:00':lambda r:clock(r)<13,
 'vol>=0.8 & before 13:00':lambda r:(r.get('volume_ratio') or 0)>=0.8 and clock(r)<13,
 'not short_buildup OI':lambda r:r.get('oi_signal')!='short_buildup',
 'vol>=0.8 & not short_buildup':lambda r:(r.get('volume_ratio') or 0)>=0.8 and r.get('oi_signal')!='short_buildup',
 'vol>=0.8 & before 13 & not short_buildup':lambda r:(r.get('volume_ratio') or 0)>=0.8 and clock(r)<13 and r.get('oi_signal')!='short_buildup',
 'calls, or puts only if NIFTY<=-0.5':lambda r:r['option_type']=='CE' or (r.get('nifty_chg_pct') or 0)<=-0.5,
 'vol>=0.8 & before 13 & (call or NIFTY<=-0.5)':lambda r:(r.get('volume_ratio') or 0)>=0.8 and clock(r)<13 and (r['option_type']=='CE' or (r.get('nifty_chg_pct') or 0)<=-0.5),
}
print("%-46s | %4s %4s | %8s %8s %6s | 26Nov-8Dec A (n) | 9-18Dec A (n) | 16-18Dec A (n) | charges saved"%("filter on stage-3 alerts","alrt","T1%","A total","B total","ret%"))
base=len(S3)
for nm,f in FILT.items():
    k=[i for i in S3 if f(rows[i])]
    t=100*sum(1 for i in k if rows[i].get('t1_reached'))/len(k)
    A=sum(rows[i]['a_pnl'] for i in k); B=sum(rows[i]['b_pnl'] for i in k); cap=sum(rows[i]['a_capital'] for i in k)
    seg=lambda lo,hi:(sum(rows[i]['a_pnl'] for i in k if lo<=rows[i]['date']<=hi),sum(1 for i in k if lo<=rows[i]['date']<=hi))
    a,b_,c=seg('0000','2026-12-08'),seg('2026-12-09','9999'),seg('2026-12-16','9999')
    print("%-46s | %4d %3.0f%% | %8.0f %8.0f %5.1f%% | %9.0f (%2d) | %9.0f (%2d) | %9.0f (%2d) | ~Rs %d"%(nm,len(k),t,A,B,100*A/cap,a[0],a[1],b_[0],b_[1],c[0],c[1],(base-len(k))*140))
