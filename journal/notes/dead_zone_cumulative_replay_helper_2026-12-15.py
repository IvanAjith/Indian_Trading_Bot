import sys, collections
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
rows=[r for r in wr.load('/tmp/claude-0/jd/journal') if not r.get('is_index')]
rows=[r for r in rows if r.get('date')]
def run(band):
    config.NIFTY_DEAD_ZONE_PCT=band
    s=rl._alert_set(rows); return s
strict=run(0.0); dz=run(0.2); dz1=run(0.1)
def pnl(idx,k): return sum(rows[i].get(k) or 0 for i in idx)
days=sorted({rows[i]['date'] for i in strict|dz})
print("%-11s|%5s %4s %9s %9s %9s|%5s %4s %9s %9s %9s"%("date","alrt","T1","A","B","cumA","alrt","T1","A","B","cumA"))
cs=cd=0; cbs=cbd=0
for d in days:
    a=[i for i in strict if rows[i]['date']==d]; b=[i for i in dz if rows[i]['date']==d]
    sa,sb=pnl(a,'a_pnl'),pnl(b,'a_pnl'); cs+=sa; cd+=sb; cbs+=pnl(a,'b_pnl'); cbd+=pnl(b,'b_pnl')
    t1=lambda x:sum(1 for i in x if rows[i].get('t1_reached'))
    print("%-11s|%5d %4d %9.0f %9.0f %9.0f|%5d %4d %9.0f %9.0f %9.0f"%(d,len(a),t1(a),sa,pnl(a,'b_pnl'),cs,len(b),t1(b),sb,pnl(b,'b_pnl'),cd))
print("TOTAL strict A %.0f B %.0f | dz0.2 A %.0f B %.0f"%(cs,cbs,cd,cbd))
blocked=strict-dz; added=dz-strict
print("\nBlocked by 0.2 zone:",len(blocked),"alerts; T1",sum(1 for i in blocked if rows[i].get('t1_reached')),"A",round(pnl(blocked,'a_pnl')),"B",round(pnl(blocked,'b_pnl')))
print("  blocked WINNERS (A>0):",sum(1 for i in blocked if (rows[i].get('a_pnl') or 0)>0),"worth",round(sum(rows[i]['a_pnl'] for i in blocked if (rows[i].get('a_pnl') or 0)>0)))
print("  blocked LOSERS  (A<0):",sum(1 for i in blocked if (rows[i].get('a_pnl') or 0)<0),"worth",round(sum(rows[i]['a_pnl'] for i in blocked if (rows[i].get('a_pnl') or 0)<0)))
print("Kept:",len(dz),"; kept winners",sum(1 for i in dz if (rows[i].get('a_pnl') or 0)>0),"kept losers",sum(1 for i in dz if (rows[i].get('a_pnl') or 0)<0))
print("extra alerts only under dz (re-picked):",len(added))
# worst days / drawdown
import itertools
for name,s in (("strict",strict),("dz0.2",dz)):
    cum=0;peak=0;mdd=0
    for d in days:
        cum+=pnl([i for i in s if rows[i]['date']==d],'a_pnl'); peak=max(peak,cum); mdd=min(mdd,cum-peak)
    dd=[pnl([i for i in s if rows[i]['date']==d],'a_pnl') for d in days]
    print(name,"max drawdown A",round(mdd),"worst day",round(min(dd)),"losing days",sum(1 for x in dd if x<0),"of",len(days))
# half split
h=len(days)//2
for name,s in (("strict",strict),("dz0.2",dz)):
    f=sum(pnl([i for i in s if rows[i]['date']==d],'a_pnl') for d in days[:h]); l=sum(pnl([i for i in s if rows[i]['date']==d],'a_pnl') for d in days[h:])
    print(name,"first half",days[0],"-",days[h-1],round(f),"| second half",days[h],"-",days[-1],round(l))
