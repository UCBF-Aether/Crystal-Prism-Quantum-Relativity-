import math, statistics
# Crew 6000B: memory/pinning lag scoring, merging clusters. Stdlib only.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
rho_c=9.2e-27
KPC_PER_KMS_MYR=1.022712  # 1 km/s * 1 Myr in kpc
# name, Mtot1e14, fgas, fstar, R500Mpc|None, v_rel km/s, D gal-gas kpc|None,
# obs lens-gas kpc|None, note. Amplitude inputs identical to Crew 5999B.
S=[
 ("Bullet 1E0657-56",15.2,0.112,0.020,None,4500,100,100,"v4500, gas-lensing ~100kpc Mahdavi07/Clowe06"),
 ("MACS J0025.4-1222",5.0,0.09,0.010,None,2000,265,240,"v2000 Bradac08; D from Table2 offsets ~265kpc avg"),
 ("El Gordo ACT-CL J0102",11.7,0.133,0.010,None,2250,290,230,"v1500-2500, SZ-DM 230, BCG-DM 60 Jee14"),
 ("Abell 2744 Pandora",17.6,0.20,0.05,1.65,None,None,None,"offset excluded: complex multi-merger"),
 ("Musket Ball DLSCL J0916",4.8,0.12,0.02,None,1500,300,259,"TSC1.1Gyr Dawson; gal-DM +129/-47 mean41; v,D flagged approx"),
 ("Abell 520 Train Wreck",10.0,0.15,0.01,None,2000,500,0,"dark core at gas, galaxies ~500kpc Mahdavi07/Jee12; counterexample"),
 ("Sausage CIZA J2242.8",20.8,0.14,0.02,None,2500,400,400,"v2500 Molnar17; lensing coincident galaxies; D flagged approx"),
]
rows=[]
for name,M14,fg,fs,R,v,D,obs_off,note in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Rm=R*Mpc; obs_boost=1/fb
    Vf=(G*Mbar*a0)**0.25
    vortex=1+Vf**2*Rm/(G*Mbar)
    s=fs/fb
    t_since=(D/(v*KPC_PER_KMS_MYR)*1000) if D else None  # Myr, D/v approx
    rows.append(dict(name=name,fb=fb,s=s,obs_boost=obs_boost,vortex=vortex,
                     v=v,D=D,obs_off=obs_off,t=t_since,note=note))
    print(f"{name:26s} fb={fb:.3f} obsBoost={obs_boost:.2f} vortex={vortex:.2f} "
          f"s={s:.3f} v={v} D={D} obsOff={obs_off} t_since~{t_since and round(t_since)}Myr")
def score(errs): return (statistics.median(errs),statistics.mean(errs),max(errs))
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"
off=[r for r in rows if r['D'] is not None]
print(f"\nOffset sample n={len(off)} (A2744 excluded), amplitude n={len(rows)}")
# static + centroid memory sign check
for label,fn in [("static centroid s*D",lambda r,tau:r['s']*r['D']),
                 ("centroid-memory s*D-s*v*tau",lambda r,tau:max(r['s']*r['D']-r['s']*r['v']*tau*KPC_PER_KMS_MYR/1000,0))]:
    for tau in ([0] if 'static' in label else [50,100]):
        errs=[abs(fn(r,tau)-r['obs_off'])/max(r['obs_off'],50)*100 for r in off]
        raw=[abs(fn(r,tau)-r['obs_off']) for r in off]
        print(f"{label} tau={tau}: {fmt(score(errs))} rawkpc med={statistics.median(raw):.0f} worst={max(raw):.0f}")
print("\nGalaxy-pinning lag: pred lens-gas = max(D - v*tau,0)")
for tau in [0,5,10,25,50,100]:
    pred=[max(r['D']-r['v']*tau*KPC_PER_KMS_MYR/1000,0) for r in off]
    errs=[abs(p-r['obs_off'])/max(r['obs_off'],50)*100 for p,r in zip(pred,off)]
    raw=[abs(p-r['obs_off']) for p,r in zip(pred,off)]
    print(f" tau={tau:3d}Myr lagkpc="+",".join(f"{r['v']*tau*KPC_PER_KMS_MYR/1000:.0f}" for r in off)+
          f"  {fmt(score(errs))} rawkpc med={statistics.median(raw):.0f} mean={statistics.mean(raw):.0f} worst={max(raw):.0f}")
print("\nAmplitude: vortex asymptotic, no decay (n=7, reproduces 5999B)")
errs=[abs(r['vortex']-r['obs_boost'])/r['obs_boost']*100 for r in rows]
print(" ",fmt(score(errs)))
print("Amplitude with memory decay exp(-t_since/tau) on vortex excess (n=6 offset rows)")
for tau in [5,10,25,50,100,1000]:
    e=[]
    for r in off:
        pred=1+(r['vortex']-1)*math.exp(-r['t']/tau)
        e.append(abs(pred-r['obs_boost'])/r['obs_boost']*100)
    print(f" tau={tau:4d}Myr {fmt(score(e))}")
print("\nHarvey+2015 check: mean DM lag behind stars -5.8+-8.2 kpc (72 collisions).")
print("Pinning predicts lag v*tau>0 behind galaxies; tau=50Myr at v=2000-4500 gives",
      f"{2000*50*KPC_PER_KMS_MYR/1000:.0f}-{4500*50*KPC_PER_KMS_MYR/1000:.0f} kpc, >> observed mean.")
print("Excluding A520 counterexample, pinning offset scores:")
off2=[r for r in off if '520' not in r['name']]
for tau in [0,5,10,25,50,100]:
    errs=[abs(max(r['D']-r['v']*tau*KPC_PER_KMS_MYR/1000,0)-r['obs_off'])/max(r['obs_off'],50)*100 for r in off2]
    print(f" tau={tau:3d}Myr {fmt(score(errs))}")
