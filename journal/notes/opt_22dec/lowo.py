exec(open('/tmp/claude-0/opt/search.py').read().split('if __name__')[0])
WEEKS=[("W1 26Nov-04Dec","2026-11-26","2026-12-04"),("W2 07Dec-11Dec","2026-12-07","2026-12-11"),("W3 14Dec-18Dec","2026-12-14","2026-12-18"),("W4 21Dec-22Dec","2026-12-21","2026-12-22")]
def wk_nets(en,ex):
    idx=select(**en); ev=evaluate(idx,**ex); out=[]
    for nm,lo,hi in WEEKS:
        it=[x for x in ev['items'] if lo<=x[0]<=hi]; n,B,A,c=summ(it); out.append((B-CHG_B*n,n,B,c))
    return out
def cons_search(train_weeks,rounds=10,min_n=10,verbose=False,tol=0):
    en=dict(EN0); ex=dict(EX0)
    def nets(e,x):
        w=wk_nets(e,x); return [w[k] for k in train_weeks]
    cur=nets(en,ex); curtot=sum(a[0] for a in cur)
    for rd in range(rounds):
        best=None
        for space,dimopts in ((en,ENTRY_OPTS),(ex,EXIT_OPTS)):
            for dim,opts in dimopts.items():
                for o in opts:
                    if space[dim]==o: continue
                    e2=dict(en); x2=dict(ex)
                    (e2 if space is en else x2)[dim]=o
                    nw=nets(e2,x2); tot=sum(a[0] for a in nw)
                    if sum(a[1] for a in nw)<min_n: continue
                    imp=sum(1 for a,b in zip(nw,cur) if a[0]>b[0]+tol); wors=sum(1 for a,b in zip(nw,cur) if a[0]<b[0]-tol)
                    if tot>curtot+500 and imp>=wors and (imp>=2 or len(train_weeks)<3):
                        if best is None or tot>best[0]: best=(tot,e2,x2,dim,o)
        if not best: break
        curtot,en,ex=best[0],best[1],best[2]; cur=nets(en,ex)
        if verbose: print("   +",best[3],best[4],round(curtot))
    return en,ex
if __name__=="__main__":
    live=wk_nets(EN0,EX0)
    print("LIVE weekly net B:",[round(a[0]) for a in live],"n",[a[1] for a in live])
    tot_live=0;tot_proc=0
    for k,(nm,lo,hi) in enumerate(WEEKS):
        tr=[j for j in range(len(WEEKS)) if j!=k]
        en,ex=cons_search(tr)
        w=wk_nets(en,ex)
        print("held out %-16s live %7d | procedure %7d (n %d vs %d) | cfg: %s %s"%(nm,live[k][0],w[k][0],w[k][1],live[k][1],{d:v for d,v in en.items() if EN0[d]!=v},{d:v for d,v in ex.items() if EX0[d]!=v}))
        tot_live+=live[k][0]; tot_proc+=w[k][0]
    print("HELD-OUT TOTAL net B: live %d vs procedure %d"%(tot_live,tot_proc))
    en,ex=cons_search(list(range(4)),verbose=True)
    print("FINAL (all weeks):",{d:v for d,v in en.items() if EN0[d]!=v},{d:v for d,v in ex.items() if EX0[d]!=v})
    w=wk_nets(en,ex); print("weekly net B final:",[round(a[0]) for a in w],"n",[a[1] for a in w],"total",round(sum(a[0] for a in w)),"live",round(sum(a[0] for a in live)))
