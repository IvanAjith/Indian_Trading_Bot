"""Implied volatility from the NIFTY tape (the broker feed gives iv=0). Black-Scholes (European, r=6.8%, dividend yield 1.2%).
Usage: python iv.py <nifty-tape-date.jsonl>   -> per-row ATM call/put IV plus a summary."""
import sys,json,math,datetime as dt
R,Q=0.068,0.012
def ncdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def bs(S,K,T,v,cp):
    if T<=0 or v<=0: return max(0.0,(S-K) if cp=='CE' else (K-S))
    d1=(math.log(S/K)+(R-Q+0.5*v*v)*T)/(v*math.sqrt(T)); d2=d1-v*math.sqrt(T)
    if cp=='CE': return S*math.exp(-Q*T)*ncdf(d1)-K*math.exp(-R*T)*ncdf(d2)
    return K*math.exp(-R*T)*ncdf(-d2)-S*math.exp(-Q*T)*ncdf(-d1)
def iv(price,S,K,T,cp):
    lo,hi=0.01,3.0
    if price<=max(0.0,(S-K) if cp=='CE' else (K-S))+1e-6: return None
    for _ in range(60):
        mid=(lo+hi)/2
        if bs(S,K,T,mid,cp)>price: hi=mid
        else: lo=mid
    return (lo+hi)/2
def years(date,time,expiry):
    e=dt.datetime.strptime(expiry,'%d%b%Y')+dt.timedelta(hours=15,minutes=30)
    n=dt.datetime.combine(dt.date.fromisoformat(date),dt.time.fromisoformat(time))
    return max((e-n).total_seconds(),0)/(365*24*3600)
def rows(path):
    date=path.split('nifty-tape-')[1][:10]
    for l in open(path):
        r=json.loads(l)
        if not r.get('legs') or '0' not in r['legs']: continue
        leg=r['legs']['0']; T=years(date,r['time'],r['expiry'])
        c=iv(leg['CE']['ltp'],r['spot'],leg['strike'],T,'CE') if 'CE' in leg else None
        p=iv(leg['PE']['ltp'],r['spot'],leg['strike'],T,'PE') if 'PE' in leg else None
        yield dict(time=r['time'],spot=r['spot'],strike=leg['strike'],ce_iv=c,pe_iv=p,T=T,day_chg=r['day_chg'])
if __name__=='__main__':
    out=list(rows(sys.argv[1]))
    for x in out[::max(1,len(out)//14)]:
        print(x['time'],x['spot'],x['strike'],f"CE IV {100*x['ce_iv']:.1f}%" if x['ce_iv'] else '-',f"PE IV {100*x['pe_iv']:.1f}%" if x['pe_iv'] else '-')
    ce=[x['ce_iv'] for x in out if x['ce_iv']]; pe=[x['pe_iv'] for x in out if x['pe_iv']]
    print("rows",len(out),"CE IV min/median/max %.1f/%.1f/%.1f"%tuple(100*v for v in (min(ce),sorted(ce)[len(ce)//2],max(ce))),"PE IV min/median/max %.1f/%.1f/%.1f"%tuple(100*v for v in (min(pe),sorted(pe)[len(pe)//2],max(pe))))
