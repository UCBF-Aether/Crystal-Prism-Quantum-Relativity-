import math, statistics
# Crew 6002A: derive merging criterion + sigma ratio. Prereg in PREREG.md.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; kpc=Mpc/1000
a0=1.043442e-10; rho_c=9.2e-27
S=[("Bullet 1E0657-56",15.2,0.112,0.020,None,4500,100,100),
("MACS J0025.4-1222",5.0,0.09,0.010,None,2000,265,240),
("El Gordo ACT-CL J0102",11.7,0.133,0.010,None,2250,290,230),
("Abell 2744 Pandora",17.6,0.20,0.05,1.65,None,None,None),
("Musket Ball DLSCL J0916",4.8,0.12,0.02,None,1500,300,259),
("Abell 520 Train Wreck",10.0,0.15,0.01,None,2000,500,0),
("Sausage CIZA J2242.8",20.8,0.14,0.02,None,2500,400,400)]
def score(e): return statistics.median(e),statistics.mean(e),max(e)
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"
rows=[]
for name,M14,fg,fs,R,v,D,obs in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Rm=R*Mpc; obs_boost=1/fb
    Vf=(G*Mbar*a0)**0.25/1000  # km/s
    # derived sigmas = a0 radii of components, kpc
    sg=math.sqrt(G*fg*M/a0)/kpc; ss=math.sqrt(G*fs*M/a0)/kpc
    q=ss/sg  # = sqrt(fs/fg)
    # merging coherence from entrainment criterion
    C=math.exp(-(v/Vf)**2) if v else 1.0
    ratio_un=(math.sqrt(fs)+math.sqrt(fg))/math.sqrt(fb)
    ratio=C+(1-C)*ratio_un
    boost_single=1+math.sqrt(G*Mbar*a0)*Rm/(G*Mbar)
    boost=1+(boost_single-1)*ratio
    boost_un=1+(boost_single-1)*ratio_un
    rows.append(dict(name=name,fg=fg,fs=fs,R=R,obs_boost=obs_boost,Vf=Vf,v=v,
                     sg=sg,ss=ss,q=q,C=C,boost=boost,boost_un=boost_un,D=D,obs=obs))
    print(f"{name:26s} Vf={Vf:.0f} v={v} C={C:.3f} sg={sg:.0f} ss={ss:.0f} q={q:.3f} "
          f"obsBoost={obs_boost:.2f} pred={boost:.2f} fullUnmerged={boost_un:.2f}")
print("\nAmplitude n=7 (derived merging coherence)")
for k in ["boost","boost_un"]:
    e=[abs(r[k]-r['obs_boost'])/r['obs_boost']*100 for r in rows]
    print(f" {k:9s} {fmt(score(e))} signed%="+",".join(f"{(r[k]/r['obs_boost']-1)*100:+.0f}" for r in rows))
def peak(D,fg,fs,sg,ss):
    Ag=math.sqrt(fg)/sg**2; As=math.sqrt(fs)/ss**2; best=(0,-1)
    for i in range(4001):
        x=D*i/4000
        kk=Ag*math.exp(-x*x/(2*sg*sg))+As*math.exp(-(x-D)**2/(2*ss*ss))
        if kk>best[1]: best=(x,kk)
    return best[0],As/Ag
off=[r for r in rows if r['D'] is not None]
print("\nOffset peak, derived sigmas=r_a,comp (kpc)")
preds=[]
for r in off:
    p,ar=peak(r['D'],r['fg'],r['fs'],r['sg'],r['ss']); preds.append(p)
    print(f" {r['name']:26s} D={r['D']} obs={r['obs']} predPeak={p:.0f} A_star/A_gas={ar:.2f} q={r['q']:.3f}")
e=[abs(p-r['obs'])/max(r['obs'],50)*100 for p,r in zip(preds,off)]
raw=[abs(p-r['obs']) for p,r in zip(preds,off)]
print(f" offset incl A520: {fmt(score(e))} rawkpc med={statistics.median(raw):.0f} worst={max(raw):.0f}")
off2=[r for r in off if '520' not in r['name']]; p2=[p for p,r in zip(preds,off) if '520' not in r['name']]
e2=[abs(p-r['obs'])/max(r['obs'],50)*100 for p,r in zip(p2,off2)]
print(f" offset excl A520: {fmt(score(e2))}")
print("\nGalaxy leg: v_rel=20km/s, Vf=200 => C=exp(-0.01)=%.4f merged, BTFR added error ~0"%math.exp(-0.01))
print("Galaxy sigma check: Mbar=5e10 Msun r_a=%.1f kpc vs gas-law r0~6.3 kpc (worked example), ratio %.2f"
      %(math.sqrt(G*5e10*Msun/a0)/kpc, 6.286/(math.sqrt(G*5e10*Msun/a0)/kpc)))
print("\nSensitivity (scan only): sigma scale factor f (both comps), coherence power p")
for f in [0.5,0.75,1.0,1.5]:
    pp=[peak(r['D'],r['fg'],r['fs'],r['sg']*f,r['ss']*f)[0] for r in off]
    ee=[abs(p-r['obs'])/max(r['obs'],50)*100 for p,r in zip(pp,off)]
    print(f" f={f} offset incl {fmt(score(ee))} preds="+",".join(f"{p:.0f}" for p in pp))
for p in [1,2,4]:
    bb=[]
    for r in rows:
        C=math.exp(-(r['v']/r['Vf'])**p) if r['v'] else 1.0
        # recompute boost from stored full-unmerged via ratio scaling approx: use boost_un and single implicit
        bb.append(C)
    print(f" coherence power p={p} C values="+",".join(f"{c:.3f}" for c in bb))
amp_med=statistics.median([abs(r['boost']-r['obs_boost'])/r['obs_boost']*100 for r in rows])
off_mean=statistics.mean(e)
print(f"\nBAR: amplitude median {amp_med:.1f}% <=20? {amp_med<=20}; offset mean incl A520 {off_mean:.1f}% <=20? {off_mean<=20}")
print("VERDICT:", "SOLVED" if amp_med<=20 and off_mean<=20 else "PARTIAL/NOT SOLVED")
