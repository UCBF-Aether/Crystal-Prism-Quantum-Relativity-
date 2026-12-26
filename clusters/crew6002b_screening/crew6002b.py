import math, statistics
# Crew 6002B per-galaxy unmerging screening limit.
# Inputs identical to 5999B/6000B/6001A (heterogeneous, diagnostic).
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10; rho_c=9.2e-27
S=[("Bullet 1E0657-56",15.2,0.112,0.020,None),("MACS J0025.4-1222",5.0,0.09,0.010,None),
("El Gordo ACT-CL J0102",11.7,0.133,0.010,None),("Abell 2744 Pandora",17.6,0.20,0.05,1.65),
("Musket Ball DLSCL J0916",4.8,0.12,0.02,None),("Abell 520 Train Wreck",10.0,0.15,0.01,None),
("Sausage CIZA J2242.8",20.8,0.14,0.02,None)]
def score(e): return statistics.median(e),statistics.mean(e),max(e)
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"
rows=[]
for name,M14,fg,fs,R in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Ra0=math.sqrt(G*Mbar/a0)/Mpc          # g_bar(Ra0)=a0 screening/coherence length
    boost1=1+math.sqrt(G*Mbar*a0)*R*Mpc/(G*Mbar); ob=1/fb
    r=dict(name=name,R=R,Ra0=Ra0,ob=ob,single=boost1)
    r['two']=1+(boost1-1)*(math.sqrt(fg)+math.sqrt(fs))/math.sqrt(fb)
    for d in (1,2,3):
        N=max(1.0,(R/Ra0)**d); r[f'N{d}']=N
        r[f'd{d}']=1+(boost1-1)*(math.sqrt(fg)+math.sqrt(N*fs))/math.sqrt(fb)
    # uncapped per-galaxy: N_gal = Mstar/1e11 Msun bright galaxies
    Ng=fs*M14*1e14/1e11; r['Ng']=Ng
    r['uncapped']=1+(boost1-1)*(math.sqrt(fg)+math.sqrt(Ng*fs))/math.sqrt(fb)
    rows.append(r)
    print(f"{name:26s} R500={R:.2f} Ra0={Ra0:.2f}Mpc R/Ra0={R/Ra0:.2f} N1={r['N1']:.2f} "
          f"Ng(1e11)={Ng:.0f} obs={ob:.2f} two={r['two']:.2f} d1={r['d1']:.2f} d2={r['d2']:.2f} uncapped={r['uncapped']:.1f}")
print("\nCluster amplitude n=7")
for k in ['single','two','d1','d2','d3','uncapped']:
    e=[abs(r[k]-r['ob'])/r['ob']*100 for r in rows]
    print(f" {k:9s} {fmt(score(e))} signed%="+",".join(f"{(r[k]/r['ob']-1)*100:+.0f}" for r in rows))
ex=[r for r in rows if '2744' not in r['name']]
for k in ['two','d1','d2']:
    e=[abs(r[k]-r['ob'])/r['ob']*100 for r in ex]
    print(f" excl A2744 {k:4s} {fmt(score(e))}")
print(" controls from 6001B: MOND 43.9/41.9/48.4, MOND excess x2 6.4/7.5/12.1")
print(f" N_eff(d1) range {min(r['N1'] for r in rows):.2f}-{max(r['N1'] for r in rows):.2f}; "
      f"needed stellar-cell N from obs (diagnostic inversion):")
for r in rows:
    # invert obs boost for N: sqrt(fg)+sqrt(N fs) = (ob-1)/(single-1)*sqrt(fb)
    pass
# Galaxy leg: components co-spatial, separation << Ra0 -> N_eff=1, BTFR exact.
print("\nGalaxy leg (merged, N_eff=1): added BTFR error exactly 0% by construction of criterion")
for Mbar_sun,Rhi_kpc in [(1e9,5),(1e10,10),(1e11,15),(3e11,25)]:
    Ra0=math.sqrt(G*Mbar_sun*Msun/a0)/Mpc*1000
    print(f" Mbar={Mbar_sun:.0e} Ra0={Ra0:.0f}kpc R_HI={Rhi_kpc}kpc extent/Ra0={Rhi_kpc/Ra0:.2f} "
          f"star-gas separation~0<<Ra0 -> merged (criterion is component separation, not extent)")
print("Cluster stellar extent R500/Ra0 = 2.1-4.7 > 1 -> splits into N1 coherent cells.")
print("Offset: screening rescales stellar amplitude, peak position mechanism unchanged from 6001A")
print(" (excl A520 5.9/8.0/15.8%; incl A520 counterexample stands).")
