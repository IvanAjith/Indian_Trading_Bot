import json,glob,collections,sys
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import index_triggers as it
def sec(c): h,m,s=map(int,c.split(':')); return h*3600+m*60+s
def run(files, idxs=('NIFTY','BANKNIFTY','FINNIFTY'), verbose=None):
    res=collections.defaultdict(list)
    for f in files:
        day=f[-16:-6]; rs=[json.loads(l) for l in open(f)]
        for idx in idxs:
            r=[x for x in rs if x['symbol']==idx]
            seen=set()
            for i in range(len(r)):
                if sec(r[i]['time'])>=sec('14:45:00'): break
                for name,state in it.evaluate(r[:i+1]):
                    k=(name,state)
                    if k in seen: continue
                    seen.add(k); e=r[i]; sg=-1 if state=='BEARISH' else 1
                    fut=[x for x in r[i+1:] if sec(x['time'])<=sec('15:10:00')]
                    if not fut: continue
                    fav=lambda x: sg*(x['spot']/e['spot']-1)*100
                    out='open'
                    for x in fut:
                        v=fav(x)
                        if v>=0.23: out='T1'; break
                        if v<=-0.28: out='STOP'; break
                    res[(idx,name,state)].append((day,e['time'][:5],round(fav(fut[-1]),2),out))
    return res
if __name__=='__main__':
    res=run(sorted(glob.glob('/tmp/claude-0/jd/journal/regime-2026-*.jsonl')))
    tot=collections.defaultdict(lambda:[0,0,0])
    for k,v in sorted(res.items()):
        t1=sum(1 for x in v if x[3]=='T1'); st=sum(1 for x in v if x[3]=='STOP')
        print(k,'n',len(v),'T1',t1,'STOP',st)
        a=tot[(k[1],k[2])]; a[0]+=len(v); a[1]+=t1; a[2]+=st
        if k[0]=='NIFTY': print('    ',[(x[0][5:],x[1],x[3]) for x in v])
    print('ALL INDEXES'); 
    for k,a in sorted(tot.items()): print(' ',k,'n',a[0],'T1',a[1],'STOP',a[2])
