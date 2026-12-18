import sys, json, collections, statistics as st, ast
sys.path.insert(0,'.')
import config, rule_lab as rl, weekly_review as wr
JD='/tmp/claude-0/jd/journal'
raw=[json.loads(l) for l in open(JD+'/trades.jsonl')]
rows=[r for r in raw if r.get('date') and not r.get('manual') and not r.get('is_index') and not r.get('trigger') and (r.get('score') or 0)>=60 and r.get('a_capital')]
days=sorted({r['date'] for r in rows}); H=days[len(days)//2]
def g(d,k,default=None):
    if isinstance(d,str):
        try: d=ast.literal_eval(d)
        except Exception: return default
    return (d or {}).get(k,default)
def sgn(r): return 1 if r['option_type']=='CE' else -1
def b(x,cuts,labels):
    for c,l in zip(cuts,labels):
        if x<c: return l
    return labels[-1]
def feats(r):
    f={}
    f['side']=r['option_type']
    h=r['entry_clock']; hh=int(h[:2])+int(h[3:5])/60
    f['time']=b(hh,(10,11,12,13,14),('a<10:00','b10-11','c11-12','d12-13','e13-14','f14+'))
    n=r.get('nifty_chg_pct'); 
    if n is not None: f['nifty_aligned']=b(n*sgn(r),(-0.2,0,0.2,0.5),('a<-0.2','b-0.2..0','c0..0.2','d0.2..0.5','e>0.5'))
    sp=r.get('spot_chg_pct')
    if sp is not None: f['stock_move_with_trade']=b(sp*sgn(r),(0,1,2.5,4),('a<0 against','b0-1','c1-2.5','d2.5-4','e>4'))
    rs=r.get('rsi')
    if rs is not None: f['rsi_toward']=b(rs if sgn(r)>0 else 100-rs,(40,50,60,70),('a<40','b40-50','c50-60','d60-70','e>70'))
    f['volume_ratio']=b(r.get('volume_ratio') or 0,(0.8,1.2,2),('a<0.8','b0.8-1.2','c1.2-2','d>2'))
    f['oi_signal']=r.get('oi_signal')
    f['score']=b(r['score'],(65,70,75,80),('a60-65','b65-70','c70-75','d75-80','e80+'))
    f['premium']=b(r['entry'],(5,15,40,100),('a<5','b5-15','c15-40','d40-100','e>100'))
    f['cost_per_lot']=b(r.get('cost_per_lot') or 0,(10000,20000),('a<10k','b10-20k','c>20k'))
    if r.get('dte') is not None: f['dte']=b(r['dte'],(3,8,15),('a<=2','b3-7','c8-14','d15+'))
    it=r.get('intraday'); 
    if isinstance(it,str):
        try: it=ast.literal_eval(it)
        except Exception: it=None
    if it:
        eu=it.get('ema_up_15m'); av=it.get('above_vwap')
        if eu is not None: f['15m_trend_agrees']=(eu==(sgn(r)>0))
        if av is not None: f['above_vwap_agrees']=(av==(sgn(r)>0))
    sc=r.get('sector_chg_pct')
    if sc is not None: f['sector_aligned']=b(sc*sgn(r),(-0.3,0,0.3),('a<-0.3','b-0.3..0','c0..0.3','d>0.3'))
    sp_=r.get('score_parts')
    if isinstance(sp_,str):
        try: sp_=ast.literal_eval(sp_)
        except Exception: sp_=None
    if sp_:
        f['mom_part']=b(sp_.get('mom',0),(50,70,85),('a<50','b50-70','c70-85','d>85'))
        f['oi_part']=b(sp_.get('oi',0),(40,70,90),('a<40','b40-70','c70-90','d>90'))
    for c in (r.get('good_codes') or []): f['good:'+c]=True
    for c in (r.get('risk_codes') or []): f['risk:'+c]=True
    f['t1']=bool(r.get('t1_reached')); f['ret']=(r['a_pnl']/r['a_capital']*100); f['alerted']=bool(r.get('alerted'))
    return f
F=[(feats(r),r) for r in rows]
def report(sel,label,minn=18):
    base=[f for f,r in sel]
    nT=sum(f['t1'] for f in base); print("\n=== %s: n=%d, T1 %.0f%%, avg Plan-A return %.1f%%"%(label,len(base),100*nT/len(base),st.mean(f['ret'] for f in base)))
    agg=collections.defaultdict(list)
    for f,r in sel:
        for k,v in f.items():
            if k in('t1','ret','alerted') or v is None: continue
            agg[(k,v)].append((f['t1'],f['ret'],r['date']<H))
    out=[]
    for (k,v),L in agg.items():
        if len(L)<minn: continue
        t=100*sum(x[0] for x in L)/len(L); ret=st.mean(x[1] for x in L)
        e=[x for x in L if x[2]]; l=[x for x in L if not x[2]]
        te=100*sum(x[0] for x in e)/len(e) if len(e)>=6 else None; tl=100*sum(x[0] for x in l)/len(l) if len(l)>=6 else None
        out.append((t,k,v,len(L),ret,te,tl))
    out.sort(reverse=True)
    f1=lambda x:'  - ' if x is None else '%3.0f%%'%x
    print("%-28s %-12s %4s | %5s %7s | first-half second-half"%("feature","bucket","n","T1%","ret%"))
    for t,k,v,n,ret,te,tl in out[:9]: print("%-28s %-12s %4d | %4.0f%% %6.1f%% | %s %s"%(k,str(v),n,t,ret,f1(te),f1(tl)))
    print("   ... worst:")
    for t,k,v,n,ret,te,tl in out[-9:]: print("%-28s %-12s %4d | %4.0f%% %6.1f%% | %s %s"%(k,str(v),n,t,ret,f1(te),f1(tl)))
if __name__=='__main__':
    print('rows',len(F),'days',len(days),'halves split at',H)
    report([x for x in F if x[0]['alerted']],"ALERTED trades (stock)")
    report([x for x in F if not x[0]['alerted']],"SILENT trades (stock, score>=60)")
