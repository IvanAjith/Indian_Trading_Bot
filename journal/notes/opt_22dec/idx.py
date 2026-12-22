exec(open('/tmp/claude-0/opt/final.py').read().split('print("%-46s')[0])
raw=[json.loads(l) for l in open(JD+'/trades.jsonl')]
ix=[]
for r in raw:
    if r.get('variant')=='index_trigger' and r['symbol']=='NIFTY' and r.get('path'):
        r['is_index']=True; rows.append(r); ix.append(len(rows)-1)
print("NIFTY trigger rows",len(ix))
def first_per_day(idx,per=1):
    c=collections.Counter(); out=[]
    for i in sorted(idx,key=lambda i:(rows[i]['date'],rows[i]['entry_clock'])):
        d=rows[i]['date']
        if c[d]<per: out.append(i); c[d]+=1
    return out
for lab,sel in (("all NIFTY triggers",ix),("first trigger of the day",first_per_day(ix,1)),("first two per day",first_per_day(ix,2)),
                ("bearish triggers only",[i for i in ix if rows[i]['option_type']=='PE']),("bullish only",[i for i in ix if rows[i]['option_type']=='CE'])):
    for ex in (X(),X(t1=20),X(t1=25),X(stop=25,t1=25)):
        ev=evaluate(sel,**ex); it=ev['items']; n,B,A,c=summ(it)
        if n: print("%-26s %-34s n%3d T1 %3.0f%% B %7d (%5.1f%%) net %7d | A %7d"%(lab,str({k:v for k,v in ex.items() if EX0[k]!=v}),n,100*sum(1 for x in it if x[6] in('t1','t2','t1sq'))/n,B,100*B/c,B-CHG_B*n,A))
# combined with P4 under 50k capital
en,ex=CFG["P4 = P3 + put needs NIFTY<=-0.5"]
base_it=evaluate(select(**en),**ex)['items']
for lab,sel,exi in (("P4 + first NIFTY trigger/day",first_per_day(ix,1),X()),("P4 + first NIFTY trigger/day T1+20",first_per_day(ix,1),X(t1=20)),("P4 + all NIFTY triggers",ix,X())):
    it=base_it+evaluate(sel,**exi)['items']; n,B,A,c=summ(it); cs=capsim(it)
    d=daily(it); cum=pk=mdd=0
    for k in sorted(d): cum+=d[k][1]; pk=max(pk,cum); mdd=min(mdd,cum-pk)
    print("%-38s n%3d B net %7d | 50k sim final %d (%+.0f%%) taken %d skipCash %d | maxDD %d"%(lab,n,B-CHG_B*n,cs[0],100*(cs[0]/50000-1),cs[1],cs[2],mdd))
