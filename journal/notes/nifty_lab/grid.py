import sys,itertools,random,statistics as st,collections,json
sys.path.insert(0,'/path/to/Indian_Trading_Bot')
import index_triggers as it
from nl_data import *; from sim import *
days=load_days(); DAYS=sorted(days)
HALF='2026-12-14'
EXITS={'base':dict(),'t10':dict(t1=0.10),'t20':dict(t1=0.20),'stall30':dict(stall=(30,0.05)),'be10':dict(be=0.10)}
# ---- signals / features per reading
feat={}
for d in DAYS:
    R=days[d]; F=[]
    orr=[y for y in R if y['t']<9*60+45]; orh=max(y['spot'] for y in orr); orl=min(y['spot'] for y in orr)
    for i,x in enumerate(R):
        def back(m):
            for y in reversed(R[:i]):
                if x['t']-y['t']>=m: return 100*(x['spot']/y['spot']-1)
            return 0.0
        sig=set()
        pre=R[:i+1]
        for name,st_ in it.evaluate(pre): sig.add((name,st_))
        if x['t']>=10*60:
            if x['spot']>orh*1.0003: sig.add(('orb','BULLISH'))
            if x['spot']<orl*0.9997: sig.add(('orb','BEARISH'))
        b15,b30=back(15),back(30)
        if b15>=0.15: sig.add(('thrust15','BULLISH'))
        if b15<=-0.15: sig.add(('thrust15','BEARISH'))
        if b30>=0.25: sig.add(('thrust30','BULLISH'))
        if b30<=-0.25: sig.add(('thrust30','BEARISH'))
        if x['state'] in('BULLISH','BEARISH'): sig.add(('regime',x['state']))
        # fade signals (counter-trend): stretched from VWAP
        vd=100*(x['spot']/x['vwap']-1)
        if vd>=0.3: sig.add(('fade_vwap','BEARISH'))
        if vd<=-0.3: sig.add(('fade_vwap','BULLISH'))
        F.append(dict(sig=sig,t=x['t'],chg=x['day_change_pct'],above=x['above_vwap'],ema=x['ema_up_15m'],b30=b30,vd=vd))
    feat[d]=F
memo={}
def sim_at(d,i,dire,dmode,ex):
    dte=dte_of(d)
    if dmode=='near': use=dte
    elif dmode=='next_if_le1': use=dte+7 if dte<=1 else dte
    elif dmode=='skip_le1':
        if dte<=1: return None
        use=dte
    key=(d,i,dire,dmode,ex)
    if key in memo: return memo[key]
    R=days[d]; P0=params(use)['pf']*R[i]['spot']
    res=simulate(R,i,dire,use,**EXITS[ex]); res['P0']=P0; res['pnl']=pnl_b(res,P0); res['pct']=(res['p']-P0*(1+SLIP))/(P0*(1+SLIP))
    memo[key]=res; return res
def run(cfg,flip=None):
    sigset,t0,t1_,align,minchg,agree,dmode,ex,maxn,stoploss=cfg
    trades=[]
    for d in DAYS:
        F=feat[d]; n=0; lossd=False; last_dir_t={}
        for i,f in enumerate(F):
            if n>=maxn or (stoploss and lossd): break
            if not (t0*60<=f['t']<=t1_*60): continue
            for (name,dire) in f['sig']:
                if name not in sigset: continue
                if flip is not None: dire=flip[(d,i)] if (d,i) in flip else dire
                s=1 if dire=='BULLISH' else -1
                if align=='with' and f['chg']*s<=0: continue
                if align=='counter' and f['chg']*s>=0: continue
                if abs(f['chg'])<minchg: continue
                if agree=='vwap' and (f['above'] is not (s==1)): continue
                if agree=='both' and not (f['above'] is (s==1) and f['ema'] is (s==1)): continue
                if (d,dire,name) in last_dir_t: continue
                r=sim_at(d,i,dire,dmode,ex)
                if r is None: continue
                last_dir_t[(d,dire,name)]=1
                trades.append((d,i,dire,r)); n+=1
                if r['pnl']<0: lossd=True
                break
    return trades
def summ(tr):
    if not tr: return None
    tot=sum(t[3]['pnl'] for t in tr); n=len(tr); t1=sum(1 for t in tr if t[3]['t1'])
    h1=sum(t[3]['pnl'] for t in tr if t[0]<HALF); h2=sum(t[3]['pnl'] for t in tr if t[0]>=HALF)
    n1=sum(1 for t in tr if t[0]<HALF); n2=n-n1
    wk=collections.defaultdict(float)
    for t in tr: wk[t[0][:8]+str((int(t[0][8:])-1)//7)]+=t[3]['pnl']
    return dict(n=n,t1=100*t1/n,tot=tot,per=tot/n,h1=h1,h2=h2,n1=n1,n2=n2,days=len({t[0] for t in tr}),posw=sum(1 for v in wk.values() if v>0),nw=len(wk))
SIGS=['prev_level_break','vwap_flip','range_break','orb','thrust15','thrust30','regime','fade_vwap']
if __name__=='__main__':
    grid=[]
    sigsets=[(s,) for s in SIGS]+[('prev_level_break','vwap_flip','range_break'),('orb','thrust30','range_break'),tuple(SIGS[:7])]
    for ss in sigsets:
      for t0 in (9.75,10.0,10.5,11.5):
        for t1_ in (11.0,12.5,13.5,14.0):
          if t1_<=t0+0.5: continue
          for al in ('any','with','counter'):
            for mc in (0.0,0.2,0.4):
              for ag in ('any','vwap','both'):
                for dm in ('near','next_if_le1','skip_le1'):
                  for ex in EXITS:
                    for mx in (1,2):
                      for sl in (False,True):
                        if mx==1 and sl: continue
                        grid.append((ss,t0,t1_,al,mc,ag,dm,ex,mx,sl))
    print("grid size",len(grid))
    res=[]
    for k,cfg in enumerate(grid):
        tr=run((set(cfg[0]),)+cfg[1:]); s=summ(tr)
        if s and s['n']>=12: res.append((cfg,s))
    print("evaluated",len(res))
    import pickle; pickle.dump(res,open('grid_res.pkl','wb'))
