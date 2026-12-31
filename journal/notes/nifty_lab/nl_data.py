import json,glob,os,datetime as dt
JD='../..'
def mins(t):
    h,m,s=(t.split(':')+['0'])[:3]; return int(h)*60+int(m)+int(s)/60
def load_days():
    days={}
    for f in sorted(glob.glob(JD+'/regime-*.jsonl')):
        d=os.path.basename(f)[7:17]
        R=[json.loads(l) for l in open(f) if l.strip()]
        R=[x for x in R if x['symbol']=='NIFTY']
        for x in R: x['t']=mins(x['time'])
        # de-duplicate readings closer than 2 minutes
        out=[]
        for x in R:
            if not out or x['t']-out[-1]['t']>=2: out.append(x)
        days[d]=out
    return days
def dte_of(d):
    # NIFTY weekly expiry: Tuesday
    wd=dt.date.fromisoformat(d).weekday()
    return (1-wd)%7
def prev_close(R):
    return R[0]['spot']/(1+R[0]['day_change_pct']/100)
