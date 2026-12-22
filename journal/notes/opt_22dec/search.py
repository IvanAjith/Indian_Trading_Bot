exec(open('/tmp/claude-0/opt/eng.py').read())
import copy
ENTRY_OPTS={
 'early':[None,(65,"10:30"),(65,"11:00"),(65,"11:30"),(62,"11:00"),(67,"11:00"),(65,"12:00")],
 'thr':[70.0,68.0,72.0,73.0],
 'cutoff':["14:45","14:00","13:30","13:00","12:30","12:00","11:30"],
 'vmin':[None,0.6,0.8,1.0],
 'vmax':[None,10],
 'dz':[0.2,0.1,0.3,0.4,0.5],
 'nochase':[None,1.0,0.9,0.8,1.2],
 'nobuild':[False,True],
 'put_nifty':[None,0.3,0.5],
 'minprem':[None,3,5,10],
 'chop':[None,0.1,0.2],
 'start':[None,"09:50","10:00"],
}
EXIT_OPTS={
 'stop':[20,15,18,22,25,30],
 't1':[15,12,18,20,22,25,30],
 't2m':[2.0,1.5,2.5,3.0],
 'be':[None,6,8,10,12],
 'tx':["15:10","14:45","14:30","14:00"],
}
EN0=dict(early=None,thr=70.0,cutoff="14:45",vmin=None,vmax=None,dz=0.2,nochase=None,nobuild=False,put_nifty=None,minprem=None,chop=None,start=None)
EX0=dict(stop=20,t1=15,t2m=2.0,be=None,tx="15:10")
def score(en,ex,lo=None,hi=None,metric='B'):
    idx=select(**en)
    ev=evaluate(idx,**ex)
    it=ev['items']
    if lo: it=[x for x in it if lo<=x[0]<=hi]
    n,B,A,c=summ(it)
    net=B-CHG_B*n; return net,n,B,c
def search(lo,hi,rounds=3,min_n=18,verbose=True,fix_entry=None):
    en=dict(fix_entry or EN0); ex=dict(EX0)
    cur=score(en,ex,lo,hi)[0]
    for rd in range(rounds):
        improved=False
        # entry dims
        best=None
        for dim,opts in ENTRY_OPTS.items():
            for o in opts:
                if en[dim]==o: continue
                e2=dict(en); e2[dim]=o
                net,n,B,c=score(e2,ex,lo,hi)
                if n<min_n: continue
                if best is None or net>best[0]: best=(net,dim,o,n)
        if best and best[0]>cur+300:
            en[best[1]]=best[2]; cur=best[0]; improved=True
            if verbose: print("  round",rd,"entry",best[1],"->",best[2],"net",round(cur),"n",best[3])
        best=None
        for dim,opts in EXIT_OPTS.items():
            for o in opts:
                if ex[dim]==o: continue
                x2=dict(ex); x2[dim]=o
                net,n,B,c=score(en,x2,lo,hi)
                if best is None or net>best[0]: best=(net,dim,o,n)
        if best and best[0]>cur+300:
            ex[best[1]]=best[2]; cur=best[0]; improved=True
            if verbose: print("  round",rd,"exit",best[1],"->",best[2],"net",round(cur))
        if not improved: break
    return en,ex,cur
if __name__=="__main__":
    ALL=(days[0],days[-1])
    print("=== greedy on ALL days"); en,ex,cur=search(*ALL,rounds=12); print(en,ex,round(cur))
    print("=== greedy on TRAIN only (26 Nov-10 Dec), evaluate on TEST (11-22 Dec)"); en2,ex2,cur2=search(*TRAIN,rounds=12); print(en2,ex2,round(cur2))
    for lab,(e,x) in (("LIVE",(EN0,EX0)),("ALL-days greedy",(en,ex)),("TRAIN-only greedy",(en2,ex2))):
        for pl,(lo,hi) in (("train",TRAIN),("test",TEST),("all",ALL)):
            net,n,B,c=score(e,x,lo,hi); print("%-20s %-5s n%3d B %7d (%5.1f%%) net %7d"%(lab,pl,n,B,100*B/max(c,1),net))
    print("=== greedy on TEST only, evaluate on TRAIN"); en3,ex3,cur3=search(*TEST,rounds=12); print(en3,ex3,round(cur3))
    for pl,(lo,hi) in (("train",TRAIN),("test",TEST)):
        net,n,B,c=score(en3,ex3,lo,hi); print("%-20s %-5s n%3d B %7d (%5.1f%%) net %7d"%("TEST-only greedy",pl,n,B,100*B/max(c,1),net))
