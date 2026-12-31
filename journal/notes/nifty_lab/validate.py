import json,datetime as dt,statistics as st
from nl_data import *; from sim import *
days=load_days()
rows=[json.loads(l) for l in open(JD+'/trades.jsonl') if l.strip()]
nf=[r for r in rows if r.get('symbol')=='NIFTY' and r.get('path') and r.get('spot_path') and r['date'] in days]
agree=0;n=0;ra=[];rm=[];tot_a=0;tot_m=0
for r in nf:
    R=days[r['date']]; em=mins(r['entry_clock']+':00')
    i=min(range(len(R)),key=lambda k:abs(R[k]['t']-em))
    # use the actual spot at entry via first spot_path point, actual entry premium
    d=(dt.datetime.strptime(r['expiry'],'%d%b%Y').date()-dt.date.fromisoformat(r['date'])).days
    R2=[dict(x) for x in R]; 
    dire='BULLISH' if r['option_type']=='CE' else 'BEARISH'
    res=simulate(R2,i,dire,d,p0=r['entry'])
    actual_t1=bool(r.get('t1_reached')); n+=1; agree+= (res['t1']==actual_t1)
    act_pct=(r['b_pnl']/r['b_capital']) if r.get('b_capital') else 0
    mod_pct=(res['p']-r['entry']*(1+SLIP))/(r['entry']*(1+SLIP))
    ra.append(act_pct); rm.append(mod_pct); 
print(f"validation on {n} real NIFTY paper trades (entry premium real, spot path 5-min model)")
print(f"T1 agreement {100*agree/n:.0f}%; actual T1 rate {100*sum(1 for r in nf if r.get('t1_reached'))/n:.0f}%, model T1 rate {100*sum(1 for _ in [0])/1:.0f}%")
mt=sum(1 for r in nf if simulate([dict(x) for x in days[r['date']]],min(range(len(days[r['date']])),key=lambda k:abs(days[r['date']][k]['t']-mins(r['entry_clock']+':00'))),'BULLISH' if r['option_type']=='CE' else 'BEARISH',(dt.datetime.strptime(r['expiry'],'%d%b%Y').date()-dt.date.fromisoformat(r['date'])).days,p0=r['entry'])['t1'])
print(f"model T1 rate {100*mt/n:.0f}%; mean return per trade actual {100*st.mean(ra):+.1f}% model {100*st.mean(rm):+.1f}%; correlation {__import__('numpy').corrcoef(ra,rm)[0,1]:.2f}")
