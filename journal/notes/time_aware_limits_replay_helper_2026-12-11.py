import sys; sys.path.insert(0,'/tmp/claude-0/jd/journal/notes')
import importlib.util
spec=importlib.util.spec_from_file_location('ls','/tmp/claude-0/jd/journal/notes/limit_sim_helper_2026-12-09.py'); ls=importlib.util.module_from_spec(spec); spec.loader.exec_module(ls)
by=ls.by; sec=ls.sec; fmt=ls.fmt
days=sorted(by)
def state(day,plan,t):
    eq=sum(ls.pnl_at(r,t,plan) for r in by[day])
    cl=0.0; t1=0; opn=0
    for r in by[day]:
        ex=sec(r['exit_clock']+':00') if r.get('exit_clock') else 10**9
        e=sec(r['entry_clock']+':00')
        fin=r['b_pnl'] if plan=='B' else r['a_pnl']
        if t>=ex: cl+=fin
        elif t>=e: opn+=1
        if r.get('t1_clock') and t>=sec(r['t1_clock']+':00'): t1+=1
    return eq,cl,t1,opn
CUR={}
def curve(day,plan):
    k=(day,plan)
    if k not in CUR:
        ts=sorted({sec(c) for r in by[day] for c,_ in (r.get('path') or [])}|{sec(r['exit_clock']+':00') for r in by[day] if r.get('exit_clock')})
        CUR[k]=[(t,)+state(day,plan,t) for t in ts]
    return CUR[k]
def run(plan,lock=None,loss=None,loss_mode='closed',loss_after=None,prot=None,prot_t1=2):
    tot=0; res=[]
    for d in days:
        fin=sum((r['b_pnl'] if plan=='B' else r['a_pnl']) for r in by[d]); out=fin; note=''
        for t,eq,cl,t1,opn in curve(d,plan):
            if lock is not None and eq>=lock: out=eq; note=f'lock {fmt(t)}'; break
            if prot is not None and eq>=prot and t1>=prot_t1 and opn>0: out=eq; note=f'protect {fmt(t)}'; break
            if loss is not None and (loss_after is None or t>=sec(loss_after+':00')):
                v=cl if loss_mode=='closed' else eq
                if v<=-loss: out=eq; note=f'loss {fmt(t)}'; break
        res.append((d,round(out),round(fin),note)); tot+=out
    return tot,res
for plan,LK,LS in (('B',5000,5000),('A',5000,8000)):
    print('=== PLAN',plan)
    base=sum((r['b_pnl'] if plan=='B' else r['a_pnl']) for d in days for r in by[d])
    print('no limits                      ',round(base))
    print(f'lock {LK} only                  ',round(run(plan,lock=LK)[0]))
    print(f'current: lock {LK} + closed loss {LS}',round(run(plan,lock=LK,loss=LS)[0]))
    print(f'loss {LS} closed only, no lock   ',round(run(plan,loss=LS)[0]))
    print(f'loss {LS} on open+closed (old)   ',round(run(plan,loss=LS,loss_mode='eq')[0]))
    for T in ('11:00','12:00','13:00','14:00'):
        print(f'closed loss {LS} only after {T} (wait before), no lock',round(run(plan,loss=LS,loss_after=T)[0]), '| with lock',round(run(plan,lock=LK,loss=LS,loss_after=T)[0]))
    for P in (3000,4000):
        for n in (2,3):
            print(f'protect: equity>={P} and {n}+ T1 hits -> exit open; + closed loss {LS}',round(run(plan,prot=P,prot_t1=n,loss=LS)[0]),'| lock none:',round(run(plan,prot=P,prot_t1=n)[0]))
    print('--- per day current vs no-limit vs protect(3000,2)')
    cur=run(plan,lock=LK,loss=LS)[1]; pr=run(plan,prot=3000,prot_t1=2,loss=LS)[1]
    for a,b in zip(cur,pr): print(a[0],'final',a[2],'| current',a[1],a[3],'| protect',b[1],b[3])
print("\n##### protect 3+ T1 hits, equity>=3000, per day")
for plan,LS in (('B',5000),('A',8000)):
    cur=run(plan,lock=5000,loss=LS)[1]; p3=run(plan,prot=3000,prot_t1=3,loss=LS)[1]
    print('PLAN',plan)
    for a,b in zip(cur,p3): print(a[0],'final',a[2],'| current',a[1],a[3],'| protect3',b[1],b[3])
    for P in (2000,3000,4000,5000):
        print(' P',P,'3 hits',round(run(plan,prot=P,prot_t1=3,loss=LS)[0]),' 4 hits',round(run(plan,prot=P,prot_t1=4,loss=LS)[0]))
