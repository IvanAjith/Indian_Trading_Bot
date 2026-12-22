exec(open('/tmp/claude-0/opt/lowo.py').read().split('\nif __name__==')[0])
def E(**kw):
    d=dict(EN0); d.update(kw); return d
def X(**kw):
    d=dict(EX0); d.update(kw); return d
CFG={
 "P0 LIVE now":(E(),X()),
 "P1 package_22dec (early65+vol.8-10+cut13:00)":(E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:00"),X()),
 "P2 = P1 + T1+20":(E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:00"),X(t1=20)),
 "P3 early65+vol.8-10+cut13:30+minprem5":(E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:30",minprem=5),X()),
 "P4 = P3 + put needs NIFTY<=-0.5":(E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:30",minprem=5,put_nifty=0.5),X()),
 "P5 = P4 + T1+20":(E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:30",minprem=5,put_nifty=0.5),X(t1=20)),
 "P6 = P3 + T1+20":(E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:30",minprem=5),X(t1=20)),
}
def daily(items):
    d=collections.defaultdict(lambda:[0,0.0,0.0]); 
    for x in items: d[x[0]][0]+=1; d[x[0]][1]+=x[1]-CHG_B; d[x[0]][2]+=x[2]-CHG_A
    return d
def capsim(items,start=50000.0,loss_limit=None):
    # items: (date,b,a,cost,exit_clock,entry_clock,kind)
    cash=start; bal=start; byd=collections.defaultdict(list)
    for x in items: byd[x[0]].append(x)
    taken=0; skipped_cash=0; skipped_lim=0; peak=bal; mdd=0
    for d in sorted(byd):
        ev=sorted(byd[d],key=lambda x:x[5]); open_=[]; closed_pnl=0.0
        for x in ev:
            # release positions that exited before this entry
            still=[]
            for o in open_:
                if o[4]<=x[5]: cash+=o[3]+o[1]-CHG_B; closed_pnl+=o[1]-CHG_B
                else: still.append(o)
            open_=still
            if loss_limit is not None and closed_pnl<=-loss_limit: skipped_lim+=1; continue
            if x[3]>cash: skipped_cash+=1; continue
            cash-=x[3]; open_.append(x); taken+=1
        for o in open_: cash+=o[3]+o[1]-CHG_B
        peak=max(peak,cash); mdd=min(mdd,cash-peak)
    return cash,taken,skipped_cash,skipped_lim,mdd
print("%-46s %3s %4s %4s | %8s %6s | %8s %6s | %9s | wk nets B | worst day | maxDD(B) | wipes | 50k cap sim: final (ret%%) taken/skipCash | +B loss lim 5k"%("config","n","T1%","stp%","B net","B ret","A net","A ret","B gross"))
for nm,(en,ex) in CFG.items():
    idx=select(**en); ev=evaluate(idx,**ex); it=ev['items']; n,B,A,c=summ(it)
    t1=100*sum(1 for x in it if x[6] in('t1','t2','t1sq'))/n; st=100*sum(1 for x in it if x[6]=='stop')/n
    wins=[x[1] for x in it if x[6] in('t1','t2','t1sq')]; loss=[x[1] for x in it if x[6]=='stop']
    wipes=abs(sum(loss)/len(loss))/(sum(wins)/len(wins)) if wins and loss else 0
    d=daily(it); cum=0;pk=0;mdd=0
    for k in sorted(d): cum+=d[k][1]; pk=max(pk,cum); mdd=min(mdd,cum-pk)
    worst=min(v[1] for v in d.values())
    w=wk_nets(en,ex)
    cs=capsim(it); cl=capsim(it,loss_limit=5000)
    print("%-46s %3d %3.0f%% %3.0f%% | %8d %5.1f%% | %8d %5.1f%% | %9d | %s | %7d | %8d | %.2f | %d (%+.0f%%) %d/%d | %d (%+.0f%%) lim-skip %d"%(
        nm,n,t1,st,B-CHG_B*n,100*(B-CHG_B*n)/c,A-CHG_A*n,100*(A-CHG_A*n)/(2*c),B,[round(a[0]) for a in w],worst,mdd,wipes,cs[0],100*(cs[0]/50000-1),cs[1],cs[2],cl[0],100*(cl[0]/50000-1),cl[3]))
