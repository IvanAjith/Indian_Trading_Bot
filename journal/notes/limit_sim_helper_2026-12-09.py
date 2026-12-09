import json,collections,sys
sys.path.insert(0,'/home/user/Indian_Trading_Bot')
import rule_lab as rl
rows=[json.loads(l) for l in open('/tmp/claude-0/jd/journal/trades.jsonl')]
idx=rl._alert_set(rows)
by=collections.defaultdict(list)
for i in sorted(idx): by[rows[i]['date']].append(rows[i])
def sec(c): c=c if len(c)>5 else c+':00'; h,m,s=map(int,c.split(':')); return h*3600+m*60+s
def pnl_at(r,t,plan):
    e=sec(r['entry_clock']+':00')
    if t<e: return 0.0
    ex=sec(r['exit_clock']+':00') if r.get('exit_clock') else 10**9
    final=r['b_pnl'] if plan=='B' else r['a_pnl']
    if t>=ex: return final
    price=None
    for c,p in (r.get('path') or []):
        if sec(c)<=t: price=p
        else: break
    if price is None: price=r['entry']
    ls=r['lot_size']; mark=(price-r['entry'])*ls
    t1=sec(r['t1_clock']+':00') if r.get('t1_clock') else None
    if t1 is not None and t>=t1:
        if plan=='B': return r['b_pnl']
        return r['b_pnl']+(r['lots']-1)*mark
    return mark*(1 if plan=='B' else r['lots'])
def curve(day,plan):
    ts=sorted({sec(c) for r in by[day] for c,_ in (r.get('path') or [])}|{sec(r['exit_clock']+':00') for r in by[day] if r.get('exit_clock')})
    return [(t,sum(pnl_at(r,t,plan) for r in by[day])) for t in ts]
def fmt(t): return f"{t//3600:02d}:{t%3600//60:02d}"
if __name__=='__main__':
    for plan in 'BA':
        print('PLAN',plan)
        tot={}
        for d in sorted(by):
            c=curve(d,plan); fin=sum((r['b_pnl'] if plan=='B' else r['a_pnl']) for r in by[d])
            lo=min(c,key=lambda x:x[1]); hi=max(c,key=lambda x:x[1])
            print(d,len(by[d]),'low',round(lo[1]),fmt(lo[0]),'high',round(hi[1]),fmt(hi[0]),'final',round(fin))
