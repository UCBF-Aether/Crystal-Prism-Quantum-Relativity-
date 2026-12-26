import math, statistics
# Crew 6004A measured-fstar rescore. Same 12 holdout, frozen models 6003B.
# fstar from Chiu+2016 measured scaling (see PREREG.md), not uniform 0.015.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3
def rho_c(z): return 3*(H0*math.sqrt(Om*(1+z)**3+1-Om))**2/(8*math.pi*G)
def score(e): return statistics.median(e),statistics.mean(e),max(e)
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"
HOLDOUT=[("RX-J1347.5-1145",0.451,22.20,0.100),("ABELL-1763",0.228,16.01,0.212),
("CL-J1226.9+3332",0.890,15.30,0.040),("ABELL-1689",0.183,15.03,0.156),
("MACS-J0717.5+3745",0.548,14.84,0.170),("ABELL-773",0.217,10.14,0.116),
("ABELL-209",0.206,9.61,0.146),("ABELL-2142",0.091,8.78,0.158),
("RXC-J0532.9-3701",0.275,6.55,0.141),("ABELL-383",0.187,5.87,0.121),
("ABELL-2034",0.113,5.17,0.073),("RXC-J0232.2-4420",0.284,4.44,0.123)]
def rows(norm=0.011,slope=-0.37,zexp=0.26,icl=1.0):
    out=[]
    for name,z,M14,fg in HOLDOUT:
        fs=icl*norm*(M14/6.0)**slope*((1+z)/1.9)**zexp
        M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
        R=((3*M/(4*math.pi*500*rho_c(z)))**(1/3))/Mpc; Rm=R*Mpc
        gbar=G*Mbar/Rm**2; excess=math.sqrt(a0/gbar)
        Ra0=math.sqrt(G*Mbar/a0)/Mpc; N=max(1.0,R/Ra0)
        nu=0.5+math.sqrt(0.25+a0/gbar)
        out.append(dict(name=name,z=z,M14=M14,fg=fg,fs=fs,fb=fb,R=R,N=N,obs=1/fb,
          single=1+excess,two=1+excess*(math.sqrt(fg)+math.sqrt(fs))/math.sqrt(fb),
          screened=1+excess*(math.sqrt(fg)+math.sqrt(N*fs))/math.sqrt(fb),
          mond=nu,mondx2=1+2*(nu-1)))
    return out
def report(rr,label):
    print(label)
    for k in ["single","two","screened","mond","mondx2"]:
        e=[abs(r[k]-r['obs'])/r['obs']*100 for r in rr]
        print(f" {k:9s} {fmt(score(e))} signed%="+",".join(f"{(r[k]/r['obs']-1)*100:+.0f}" for r in rr))
    w=sum(1 for r in rr if abs(r['screened']-r['obs'])<abs(r['mondx2']-r['obs']))
    print(f" screened beats MONDx2 per-cluster {w}/{len(rr)}")
rr=rows()
print("MEASURED fstar (Chiu+2016 scaling) n=12")
for r in rr: print(f"{r['name']:20s} z={r['z']:.3f} M={r['M14']:5.2f} fgas={r['fg']:.3f} fstar={r['fs']:.4f} N={r['N']:.2f} obs={r['obs']:.2f} screened={r['screened']:.2f} mondx2={r['mondx2']:.2f}")
print(f"fstar range {min(r['fs'] for r in rr):.4f}-{max(r['fs'] for r in rr):.4f} median {statistics.median([r['fs'] for r in rr]):.4f} (was uniform 0.015)")
report(rr,"PRIMARY")
for label,kw in [("slope -0.28",dict(slope=-0.28)),("slope -0.46",dict(slope=-0.46)),
 ("norm 0.010",dict(norm=0.010)),("norm 0.012",dict(norm=0.012)),
 ("ICL x1.4",dict(icl=1.4)),("zexp 0",dict(zexp=0.0))]:
    report(rows(**kw),"SENS "+label)
worst=max(rr,key=lambda r:abs(r['screened']-r['obs'])/r['obs'])
report([r for r in rr if r is not worst],f"SENS excl worst {worst['name']}")
print("Bar: screened med<=15 mean<=15 worst<=25 AND beats MONDx2 med+mean")
