import math, statistics
# Crew 6003B blind/holdout uniform lensing cluster sample.
# Model/bar frozen in PREREG.md before extracting holdout values.
# Amplitude sample: Corasaniti+2021 (ApJ 911,82; VizieR J/ApJ/911/82)
# table1 (weak-lensing M500c) x table2 (fgas) intersection, 12 clusters.
# Values transcribed from the published table intersection; fstar=0.015
# uniform named assumption (sensitivities 0.010/0.020). These 12 were not
# in the 5999B/6001A/6002B scored 7. Holdout, not double-blind (same agent).
# Offset leg: prior 6 merging clusters, seen, diagnostic replication only.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3
def rho_c(z): return 3*(H0*math.sqrt(Om*(1+z)**3+1-Om))**2/(8*math.pi*G)
def score(e): return statistics.median(e),statistics.mean(e),max(e)
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"

# name, z, M500c (1e14 Msun, weak lensing), fgas(r500)
HOLDOUT=[
 ("RX-J1347.5-1145",0.451,22.20,0.100),
 ("ABELL-1763",0.228,16.01,0.212),
 ("CL-J1226.9+3332",0.890,15.30,0.040),
 ("ABELL-1689",0.183,15.03,0.156),
 ("MACS-J0717.5+3745",0.548,14.84,0.170),
 ("ABELL-773",0.217,10.14,0.116),
 ("ABELL-209",0.206,9.61,0.146),
 ("ABELL-2142",0.091,8.78,0.158),
 ("RXC-J0532.9-3701",0.275,6.55,0.141),
 ("ABELL-383",0.187,5.87,0.121),
 ("ABELL-2034",0.113,5.17,0.073),
 ("RXC-J0232.2-4420",0.284,4.44,0.123),
]
def amplitude(fstar):
    rows=[]
    for name,z,M14,fg in HOLDOUT:
        M=M14*1e14*Msun; fb=fg+fstar; Mbar=fb*M
        R=((3*M/(4*math.pi*500*rho_c(z)))**(1/3))/Mpc
        Rm=R*Mpc; gbar=G*Mbar/Rm**2; excess=math.sqrt(a0/gbar)
        Ra0=math.sqrt(G*Mbar/a0)/Mpc; N=max(1.0,R/Ra0)
        nu=0.5+math.sqrt(0.25+a0/gbar)
        rows.append(dict(name=name,z=z,M14=M14,fg=fg,fb=fb,R=R,Ra0=Ra0,N=N,
            obs=1/fb,baryons=1.0,single=1+excess,
            two=1+excess*(math.sqrt(fg)+math.sqrt(fstar))/math.sqrt(fb),
            screened=1+excess*(math.sqrt(fg)+math.sqrt(N*fstar))/math.sqrt(fb),
            mond=nu,mondx2=1+2*(nu-1)))
    return rows

rows=amplitude(0.015)
print("AMPLITUDE HOLDOUT n=12, uniform lensing M500c + fgas, fstar=0.015")
for r in rows:
    print(f"{r['name']:20s} z={r['z']:.3f} M500={r['M14']:5.2f}e14 fgas={r['fg']:.3f} "
          f"R500={r['R']:.2f} Ra0={r['Ra0']:.2f} N={r['N']:.2f} obs={r['obs']:.2f} "
          f"screened={r['screened']:.2f} mondx2={r['mondx2']:.2f}")
print()
for k in ["baryons","single","two","screened","mond","mondx2"]:
    e=[abs(r[k]-r['obs'])/r['obs']*100 for r in rows]
    print(f" {k:9s} {fmt(score(e))} signed%="+
          ",".join(f"{(r[k]/r['obs']-1)*100:+.0f}" for r in rows))
# head-to-head screened vs MOND x2
wins=sum(1 for r in rows if abs(r['screened']-r['obs'])<abs(r['mondx2']-r['obs']))
print(f" screened beats MONDx2 per-cluster: {wins}/12")
for fs in (0.010,0.020):
    rr=amplitude(fs)
    for k in ("screened","mondx2"):
        e=[abs(r[k]-r['obs'])/r['obs']*100 for r in rr]
        print(f" sensitivity fstar={fs:.3f} {k:9s} {fmt(score(e))}")
# sensitivity excl worst screened cluster (disclosed, not bar)
worst=max(rows,key=lambda r:abs(r['screened']-r['obs'])/r['obs'])
sub=[r for r in rows if r is not worst]
for k in ("screened","mondx2"):
    e=[abs(r[k]-r['obs'])/r['obs']*100 for r in sub]
    print(f" sensitivity excl worst ({worst['name']}) {k:9s} {fmt(score(e))}")

# OFFSET replication (seen sample, frozen 6001A inputs; NOT blind)
rho_c0=9.2e-27
OFF=[("Bullet 1E0657-56",15.2,0.112,0.020,None,100,100),
("MACS J0025.4-1222",5.0,0.09,0.010,None,265,240),
("El Gordo ACT-CL J0102",11.7,0.133,0.010,None,290,230),
("Musket Ball DLSCL J0916",4.8,0.12,0.02,None,300,259),
("Abell 520 Train Wreck",10.0,0.15,0.01,None,500,0),
("Sausage CIZA J2242.8",20.8,0.14,0.02,None,400,400)]
def peak(D,fg,fs,sg,ss,star_mult=1.0):
    Ag=math.sqrt(fg)/sg**2; As=star_mult*math.sqrt(fs)/ss**2
    best=(0,-1)
    for i in range(2001):
        x=D*i/2000
        k=Ag*math.exp(-x*x/(2*sg*sg))+As*math.exp(-(x-D)**2/(2*ss*ss))
        if k>best[1]: best=(x,k)
    return best[0]
print("\nOFFSET replication n=6 (seen; sigma_gas=R500/2 sigma_star=R500/5)")
for label,screened in [("two-comp",False),("screened",True)]:
    preds=[]
    for name,M14,fg,fs,R,D,obs in OFF:
        M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
        if R is None: R=((3*M/(4*math.pi*500*rho_c0))**(1/3))/Mpc
        Ra0=math.sqrt(G*Mbar/a0)/Mpc; N=max(1.0,R/Ra0)
        p=peak(D,fg,fs,R*1000/2,R*1000/5,math.sqrt(N) if screened else 1.0)
        preds.append(p)
        if label=="two-comp":
            print(f" {name:26s} D={D} obs={obs} pred={p:.0f} N={N:.2f}")
    for branch,obslist in [("Jee A520 obs=0",[o[6] for o in OFF]),
                           ("Clowe A520 obs=D",[o[6] if '520' not in o[0] else o[5] for o in OFF])]:
        e=[abs(p-o)/max(o,50)*100 for p,o in zip(preds,obslist)]
        raw=[abs(p-o) for p,o in zip(preds,obslist)]
        print(f" {label:9s} {branch:16s} {fmt(score(e))} rawkpc med={statistics.median(raw):.0f} worst={max(raw):.0f}")
    ex=[(p,o[6]) for p,o in zip(preds,OFF) if '520' not in o[0]]
    e=[abs(p-o)/max(o,50)*100 for p,o in ex]
    print(f" {label:9s} excl A520        {fmt(score(e))}")
print("\nBars (PREREG): amplitude screened med<=15 mean<=15 worst<=25 AND beats MONDx2 med+mean;")
print("offset med<=15 mean<=20 incl A520 Jee. Grade ceiling PARTIAL (no field-eq derivation).")
