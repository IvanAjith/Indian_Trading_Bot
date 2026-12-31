import pickle,sys,statistics as st,random,collections
from grid import *
res=pickle.load(open('grid_res.pkl','rb'))
def rob(s): return min(s['h1'],s['h2'])
print("== baselines: live-like silent triggers, nearest expiry, base exits, no filters, one trade per trigger/day ==")
for ss in [('prev_level_break',),('vwap_flip',),('range_break',),('prev_level_break','vwap_flip','range_break'),('regime',)]:
    s=summ(run((set(ss),9.0,15.0,'any',0.0,'any','near','base',9,False)))
    print(ss, f"n={s['n']} T1={s['t1']:.0f}% total={s['tot']:+,.0f} per trade={s['per']:+,.0f}  half1={s['h1']:+,.0f} half2={s['h2']:+,.0f}  pos weeks {s['posw']}/{s['nw']}")
print("== distribution over the whole grid ==")
tots=[s['tot'] for c,s in res]; print("grid cells",len(res),"median total",st.median(tots),"share >0:",100*sum(1 for t in tots if t>0)/len(tots))
pos_both=[(c,s) for c,s in res if s['h1']>0 and s['h2']>0]; print("cells positive in BOTH halves:",len(pos_both),"=",f"{100*len(pos_both)/len(res):.1f}%")
top=sorted([x for x in res if x[1]['n']>=20 and x[1]['n1']>=8 and x[1]['n2']>=8],key=lambda x:-rob(x[1]))[:15]
print("== top 15 by worst-half profit (n>=20, each half >=8 trades) ==")
for c,s in top:
    print(f"{'+'.join(c[0])[:40]:40s} {c[1]}-{c[2]} al={c[3]:7s} mc={c[4]} ag={c[5]:4s} dte={c[6]:11s} ex={c[7]:7s} mx={c[8]} sl={int(c[9])} | n={s['n']} T1={s['t1']:.0f}% tot={s['tot']:+,.0f} h1={s['h1']:+,.0f} h2={s['h2']:+,.0f} weeks+ {s['posw']}/{s['nw']}")
# null: random directions
def null(seed):
    rnd=random.Random(seed); flip={}
    for d in DAYS:
        for i in range(len(days[d])): flip[(d,i)]='BULLISH' if rnd.random()<0.5 else 'BEARISH'
    best=[];cnt=0;N=0
    import grid as G
    for cfg in G_GRID:
        tr=run((set(cfg[0]),)+cfg[1:],flip=flip); s=summ(tr)
        if s and s['n']>=20 and s['n1']>=8 and s['n2']>=8:
            N+=1; best.append(rob(s))
    return max(best),sorted(best)[-5:],N
