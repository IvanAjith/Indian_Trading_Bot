exec(open('/tmp/claude-0/opt/lowo.py').read().split('\nif __name__==')[0])
live=wk_nets(EN0,EX0)
def row(label,en,ex=EX0):
    w=wk_nets(en,ex); imp=sum(1 for a,b in zip(w,live) if a[0]>b[0]); 
    tot=sum(a[0] for a in w); n=sum(a[1] for a in w)
    print("%-34s wkly net B %s | n %3d | total %7d (live %d) | better in %d/4 weeks | delta by wk %s"%(label,[round(a[0]) for a in w],n,tot,round(sum(a[0] for a in live)),imp,[round(a[0]-b[0]) for a,b in zip(w,live)]))
def E(**kw):
    d=dict(EN0); d.update(kw); return d
def X(**kw):
    d=dict(EX0); d.update(kw); return d
print("LIVE", [round(a[0]) for a in live], [a[1] for a in live])
tests=[("early65<11:00",E(early=(65,"11:00")),EX0),("early62<11:00",E(early=(62,"11:00")),EX0),("early65<11:30",E(early=(65,"11:30")),EX0),
 ("vol 0.8..10",E(vmin=0.8,vmax=10),EX0),("vmax10",E(vmax=10),EX0),("vmin0.8",E(vmin=0.8),EX0),("cutoff13",E(cutoff="13:00"),EX0),("cutoff12",E(cutoff="12:00"),EX0),("cutoff 13:30",E(cutoff="13:30"),EX0),
 ("no short buildup",E(nobuild=True),EX0),("minprem5",E(minprem=5),EX0),("nochase1.0",E(nochase=1.0),EX0),("put NIFTY<=-0.5",E(put_nifty=0.5),EX0),
 ("dz0.5",E(dz=0.5),EX0),("thr73",E(thr=73.0),EX0),("chop 0.2",E(chop=0.2),EX0),
 ("exit T1+20",E(),X(t1=20)),("exit T1+12",E(),X(t1=12)),("exit T1+25",E(),X(t1=25)),("exit stop25",E(),X(stop=25)),("exit stop15",E(),X(stop=15)),
 ("exit be10",E(),X(be=10)),("exit be8",E(),X(be=8)),("exit be6",E(),X(be=6)),("exit be12",E(),X(be=12)),("exit tx14:30",E(),X(tx="14:30")),("exit tx14:00",E(),X(tx="14:00")),
 ("exit T1+20 be10",E(),X(t1=20,be=10)),
 ("PACKAGE early65+vol.8-10+cut13",E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:00"),EX0),
 ("PACKAGE + T1+20",E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:00"),X(t1=20)),
 ("PACKAGE + be10",E(early=(65,"11:00"),vmin=0.8,vmax=10,cutoff="13:00"),X(be=10)),
 ("PACKAGE no cutoff",E(early=(65,"11:00"),vmin=0.8,vmax=10),EX0),
 ("PACKAGE no cutoff + be10",E(early=(65,"11:00"),vmin=0.8,vmax=10),X(be=10)),
 ("early65+vol.8-10+nobuild+be10",E(early=(65,"11:00"),vmin=0.8,vmax=10,nobuild=True),X(be=10)),
]
for t in tests: row(*t)
