import math, statistics
# Crew 6001A two-component vortex: merged in galaxies, unmerged in cluster mergers.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10; rho_c=9.2e-27
S=[ # identical inputs to 5999B/6000B: name,M14,fgas,fstar,R500Mpc|None,v,D,obs_off
 ("Bullet 1E0657-56",15.2,0.112,0.020,None,4500,100,100),
 ("MACS J0025.4-1222",5.0,0.09,0.010,None,2000,265,240),
 ("El Gordo ACT-CL J0102",11.7,0.133,0.010,None,2250,290,230),
 ("Abell 2744 Pandora",17.6,0.20,0.05,1.65,None,None,None),
 ("Musket Ball DLSCL J0916",4.8,0.12,0.02,None,1500,300,259),
 ("Abell 520 Train Wreck",10.0,0.15,0.01,None,2000,500,0),
 ("Sausage CIZA J2242.8",20.8,0.14,0.02,None,2500,400,400),
]
def score(e): return statistics.median(e),statistics.mean(e),max(e)
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"
rows=[]
for name,M14,fg,fs,R,v,D,obs in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Rm=R*Mpc; obs_boost=1/fb
    Vf2_single=math.sqrt(G*Mbar*a0)
    boost_single=1+Vf2_single*Rm/(G*Mbar)
    # unmerged two-component: Vf2 = sqrt(G a0)(sqrt(Mstar)+sqrt(Mgas))
    ratio=(math.sqrt(fs)+math.sqrt(fg))/math.sqrt(fb)
    boost_two=1+(boost_single-1)*ratio
    rows.append(dict(name=name,fg=fg,fs=fs,fb=fb,R=R,obs_boost=obs_boost,
                     single=boost_single,two=boost_two,ratio=ratio,D=D,obs=obs))
    print(f"{name:26s} R500={R:.2f}Mpc obsBoost={obs_boost:.2f} single={boost_single:.2f} "
          f"two-comp={boost_two:.2f} excessRatio={ratio:.3f}")
print("\nAmplitude n=7")
for k in ["single","two"]:
    e=[abs(r[k]-r['obs_boost'])/r['obs_boost']*100 for r in rows]
    print(f" {k:7s} {fmt(score(e))} signed%="+",".join(f"{(r[k]/r['obs_boost']-1)*100:+.0f}" for r in rows))

# Offset: 1D peak of kappa = A_g exp(-x^2/2sg^2)+A_s exp(-(x-D)^2/2ss^2)
# A_comp prop sqrt(M_comp)/sigma_comp^2 (2D concentration), prereg sg=R500/2, ss=R500/5
def peak(D,fg,fs,sg,ss):
    Ag=math.sqrt(fg)/sg**2; As=math.sqrt(fs)/ss**2
    best=(0,-1)
    for i in range(2001):
        x=D*i/2000
        k=Ag*math.exp(-x*x/(2*sg*sg))+As*math.exp(-(x-D)**2/(2*ss*ss))
        if k>best[1]: best=(x,k)
    return best[0],As/Ag
off=[r for r in rows if r['D'] is not None]
print("\nOffset peak, prereg sigma_gas=R500/2 sigma_star=R500/5 (kpc)")
preds=[]
for r in off:
    sg=r['R']*1000/2; ss=r['R']*1000/5
    p,ar=peak(r['D'],r['fg'],r['fs'],sg,ss); preds.append(p)
    print(f" {r['name']:26s} D={r['D']} obs={r['obs']} predPeak={p:.0f} A_star/A_gas={ar:.2f}")
e=[abs(p-r['obs'])/max(r['obs'],50)*100 for p,r in zip(preds,off)]
raw=[abs(p-r['obs']) for p,r in zip(preds,off)]
print(f" offset incl A520: {fmt(score(e))} rawkpc med={statistics.median(raw):.0f} worst={max(raw):.0f}")
off2=[r for r in off if '520' not in r['name']]; p2=[p for p,r in zip(preds,off) if '520' not in r['name']]
e2=[abs(p-r['obs'])/max(r['obs'],50)*100 for p,r in zip(p2,off2)]
print(f" offset excl A520: {fmt(score(e2))}")
print("\nSensitivity sigma_star/sigma_gas ratio (scan only, not bar):")
for q in [1.0,0.7,0.5,0.4,0.3,0.2]:
    pp=[]
    for r in off:
        sg=r['R']*1000/2; pp.append(peak(r['D'],r['fg'],r['fs'],sg,sg*q)[0])
    ee=[abs(p-r['obs'])/max(r['obs'],50)*100 for p,r in zip(pp,off)]
    print(f" q={q:.1f} {fmt(score(ee))} preds="+",".join(f"{p:.0f}" for p in pp))

print("\nGalaxy leg: merged (co-spatial) Vf^4=G Mbar a0 exact, added BTFR error 0%.")
print("Unmerged counterfactual Vf error if star/gas vortices never merged:")
for fs_frac in [0.9,0.5,0.2,0.05]:
    fg_frac=1-fs_frac
    ratio=(math.sqrt(fs_frac)+math.sqrt(fg_frac))  # vs sqrt(1)
    print(f" fstar_of_baryons={fs_frac:.2f} Vf2 ratio={ratio:.3f} Vf error={(math.sqrt(ratio)-1)*100:+.1f}%")
print("=> merging when overlap/separation<<r0 is required; cluster D=100-500kpc >> galaxy r0~kpc, unmerged there.")
print("\nCentroid check: two-comp centroid fraction toward galaxies = sqrt(fs)/(sqrt(fs)+sqrt(fg))")
for r in off:
    print(f" {r['name']:26s} centroidFrac={math.sqrt(r['fs'])/(math.sqrt(r['fs'])+math.sqrt(r['fg'])):.2f} (peak can exceed centroid via concentration)")
