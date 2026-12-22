import sys, glob, json, collections, itertools
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import config, rule_lab as rl, weekly_review as wr, change_review as cr
JD='/tmp/claude-0/jd/journal'
rows=[r for r in wr.load(JD) if r.get('date') and not r.get('manual')]
rl.load_nifty_paths(JD)
days=sorted({r['date'] for r in rows})
config.BLOCK_AGAINST_DAY_MOVE_PCT=0.5; config.BLOCK_AGAINST_NIFTY=True; config.NIFTY_DEAD_ZONE_PCT=0.2
after={}
for f in glob.glob(JD+"/after-exit-*.jsonl"):
    for line in open(f):
        try:
            a=json.loads(line); after[(a["date"],a["symbol"],a["option_type"],a["strike"],round(a["entry"],2))]=a.get("path") or []
        except Exception: pass
SLIP=0.99
FULL={}
def fullpath(i):
    if i not in FULL:
        r=rows[i]; p=list(r.get('path') or [])
        extra=after.get((r['date'],r['symbol'],r['option_type'],r['strike'],round(r.get('entry') or 0,2)))
        if extra: p=p+list(extra)
        # keep only increasing timestamps
        out=[];last=''
        for t,v in p:
            if t>=last: out.append((t,v)); last=t
        FULL[i]=out
    return FULL[i]
OUT={}
def outcome(i,stop=20,t1=15,t2m=2.0,be=None,tx="15:10"):
    """-> (B pct, A pct per two-lot average*2? we return lot pcts (lot1, lot2), kind, exit_clock)"""
    key=(i,stop,t1,t2m,be,tx)
    if key in OUT: return OUT[key]
    r=rows[i]; e=r['entry']; path=fullpath(i)
    res=None
    if path and e:
        st=e*(1-stop/100.0); T1=e*(1+t1/100.0); T2=e*(1+t1*t2m/100.0)
        lot1=None; be_on=False; stopnow=st
        last=None
        for ts,p in path:
            last=(ts,p)
            if ts>=tx:
                v=(p*SLIP/e-1)*100
                res=(lot1 if lot1 is not None else v, v if lot1 is None else v, 'sq' if lot1 is None else 't1sq', ts) if lot1 is None else (lot1, v, 't1sq', ts)
                break
            if lot1 is None:
                if be is not None and not be_on and p>=e*(1+be/100.0):
                    be_on=True; stopnow=e
                if p<=stopnow:
                    v=(p*SLIP/e-1)*100 if not be_on else (SLIP-1)*100
                    res=(v,v,'stop' if not be_on else 'be',ts); break
                if p>=T1:
                    lot1=(p*SLIP/e-1)*100
                    if p>=T2:
                        res=(lot1,(p*SLIP/e-1)*100,'t2',ts); break
            else:
                if p>=T2:
                    res=(lot1,(p*SLIP/e-1)*100,'t2',ts); break
                if p<=e:
                    res=(lot1,(SLIP-1)*100,'t1',ts); break
        if res is None:
            v=(last[1]*SLIP/e-1)*100
            res=(v,v,'sq',last[0]) if lot1 is None else (lot1,v,'t1sq',last[0])
    OUT[key]=res
    return res
def money(i,res):
    r=rows[i]; cost=r['entry']*r['lot_size']
    lots=r.get('lots') or 2
    b=res[0]/100*cost
    a=(res[0]+res[1])/100*cost if lots>=2 else b
    return b,a,cost
CHG_B=80.0; CHG_A=140.0
def evaluate(idx,**ex):
    n=0;t1=0;B=A=capB=0.0;st=0;sq=0;items=[]
    for i in idx:
        res=outcome(i,**ex)
        if not res: continue
        b,a,c=money(i,res); n+=1
        B+=b;A+=a;capB+=c
        k=res[2]; t1+= k in('t1','t2','t1sq'); st+= k=='stop'; sq+= k in('sq',)
        items.append((rows[i]['date'],b,a,c,res[3],rows[i]['entry_clock'],k))
    return dict(n=n,t1=t1,stop=st,sq=sq,B=B,A=A,capB=capB,Bnet=B-CHG_B*n,Anet=A-CHG_A*n,items=items)
def split(items,lo,hi):
    return [x for x in items if lo<=x[0]<=hi]
def summ(items):
    n=len(items); B=sum(x[1] for x in items); A=sum(x[2] for x in items); c=sum(x[3] for x in items)
    return n,B,A,c
# selection
def select(thr=70.0,early=None,cutoff="14:45",vmin=None,vmax=None,dz=0.2,nochase=None,daymove=0.5,nobuild=False,put_nifty=None,minprem=None,
           start=None,chop=None,mom=None,strict=True,oiagree=False,ema15=False,extra=None):
    picked={}
    cap=None
    try:
        from strategy import max_cost_per_lot
        cap=max_cost_per_lot()
    except Exception: pass
    for i,r in enumerate(rows):
        if r.get('is_index') or not r.get('path'): continue
        clk=r.get('entry_clock') or ''
        if clk>=cutoff: continue
        if start and clk<start: continue
        if cap and (r.get('entry') or 0)*(r.get('lot_size') or 0)>cap*(1+config.PAPER_SLIPPAGE_PCT/100.0): continue
        th=thr
        if early and clk<early[1]: th=early[0]
        if rl.live_score(r)<th: continue
        if daymove and rl.moved_pct(r)<=-daymove: continue
        nf=r.get('nifty_chg_pct')
        if strict and nf is not None:
            ok=(nf>=dz) if r.get('option_type')=='CE' else (nf<=-dz)
            if not ok: continue
        v=r.get('volume_ratio') or 0
        if vmin is not None and v<vmin: continue
        if vmax is not None and v>vmax: continue
        if nochase is not None and nf is not None and ((r['option_type']=='PE' and nf<=-nochase) or (r['option_type']=='CE' and nf>=nochase)): continue
        if nobuild and r.get('oi_signal')=='short_buildup': continue
        if put_nifty is not None and r.get('option_type')=='PE' and (nf is None or nf>-put_nifty): continue
        if minprem and (r.get('entry') or 0)<minprem: continue
        if chop and rl._chop(r,chop): continue
        if mom and (r.get('score_parts') or {}).get('mom') is not None and r['score_parts']['mom']<mom: continue
        if oiagree and rl.oi_against(r): continue
        if extra and not extra(r): continue
        key=(r['date'],r['symbol'])
        if key not in picked or clk<(rows[picked[key]].get('entry_clock') or ''): picked[key]=i
    return sorted(picked.values())
TRAIN=("2026-11-26","2026-12-10"); TEST=("2026-12-11","2026-12-22")
def fmt(ev,items=None):
    it=ev['items'] if items is None else items
    n,B,A,c=summ(it)
    if not n: return "n0"
    return "n%3d B %7d (%5.1f%%) A %7d (%5.1f%%) T1 %3.0f%%"%(n,B,100*B/c,A,100*A/(2*c),100*sum(1 for x in it if x[6] in('t1','t2','t1sq'))/n)
