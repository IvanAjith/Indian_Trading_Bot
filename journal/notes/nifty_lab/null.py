import sys,random,pickle
from grid import *
def make_grid():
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
    return grid
seed=int(sys.argv[1]); rnd=random.Random(seed); flip={}
for d in DAYS:
    for i in range(len(days[d])): flip[(d,i)]='BULLISH' if rnd.random()<0.5 else 'BEARISH'
robs=[];tots=[];allres=[]
for cfg in make_grid():
    s=summ(run((set(cfg[0]),)+cfg[1:],flip=flip))
    if s and s['n']>=20 and s['n1']>=8 and s['n2']>=8:
        allres.append((cfg,s)); robs.append(min(s["h1"],s["h2"])); tots.append(s['tot'])
pickle.dump(allres,open(f"null_{seed}.pkl","wb")); robs.sort()
print(f"seed {seed}: cells {len(robs)} max worst-half {max(robs):+,.0f}; top5 {robs[-5:]}; cells with worst-half>+7000: {sum(1 for r in robs if r>7000)}; max total {max(tots):+,.0f}; median total {sorted(tots)[len(tots)//2]:+,.0f}")
