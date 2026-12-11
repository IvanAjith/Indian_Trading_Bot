import json,collections,sys
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import config
SL=config.PAPER_SLIPPAGE_PCT/100
def sec(c): c=c if len(c)>5 else c+':00'; h,m,s=map(int,c.split(':')); return h*3600+m*60+s
def lots_by_level(r):
    n=r['lots']; nt=r['n_targets']
    if n==1: return {'T1':0,'T2':1,'T3':0}
    if nt<=2:
        t1=max(round(n/2),1); return {'T1':t1,'T2':n-t1,'T3':0}
    t1=round(n/3); t2=round(n/3); return {'T1':t1,'T2':t2,'T3':n-t1-t2}
def simulate(r, giveback=None):
    """Re-run the plan on the premium path. giveback=None|'half'|'all': at the first giveback point (peak>=P before T1, back to cost+C%) sell one lot / every lot."""
    e=r['entry']; stop=e*0.8119      # the bot's original stop sits about 18.8% below the filled entry (median of the journal)
    lots=dict(lots_by_level(r)); rem=r['lots']; ls=r['lot_size']; t1,t2,t3=r['target1'],r['target2'],r.get('target3') or 0
    nt=r['n_targets']; pnl=0.0; t1hit=False; peak=e; gb_fired=False; gb_p=None
    P,C=getattr(config,'GB_P',8.0),getattr(config,'GB_C',1.0)
    force=sec('15:10:00'); last=None
    for c,p in r['path']:
        if rem<=0: break
        last=p
        peak=max(peak,p)
        if sec(c)>=force: break
        if giveback and not gb_fired and not t1hit and (peak/e-1)*100>=P and p<=e*(1+C/100) and p>stop:
            gb_fired=True; gb_p=p
            sell=rem if giveback=='all' else 1
            if giveback=='half3': stop=max(stop,e*0.97)    # kept lot: stop tightened to 3% below cost
            sell=min(sell,rem)
            pnl+=(p*(1-SL)-e)*sell*ls; rem-=sell
            if giveback in ('half','half3'):
                # the lot sold early is the one that would have sold at Target 1
                lots['T1']=max(lots['T1']-1,0)
            if rem<=0: break
        if p<=stop:
            pnl+=(p*(1-SL)-e)*rem*ls; rem=0; break
        if not t1hit and p>=t1:
            t1hit=True; stop=max(stop,e)
        for lvl,tp in (('T1',t1),('T2',t2),('T3',t3)):
            if lvl=='T3' and nt<3: continue
            if lvl=='T3' and not tp: continue
            if tp and p>=tp and lots.get(lvl,0)>0 and rem>0:
                q=min(lots[lvl],rem); pnl+=(p*(1-SL)-e)*q*ls; rem-=q; lots[lvl]=0
                if lvl=='T2' and nt>=3: stop=max(stop,t1)
    if rem>0:
        # the path is sampled about once a minute and misses the exit tick itself: finish the trade the way the journal says it ended
        lvl=r.get('exit_level')
        if lvl=='SL':
            pnl+=(stop*(1-SL)-e)*rem*ls; rem=0
        elif lvl in ('T2','T3'):
            tp=t2 if lvl=='T2' else t3
            q=min(lots.get(lvl,0),rem)
            if tp and q>0:
                pnl+=(tp*(1-SL)-e)*q*ls; rem-=q
    if rem>0 and last is not None:
        pnl+=(last*(1-SL)-e)*rem*ls
    return round(pnl,2), gb_fired, gb_p, t1hit
