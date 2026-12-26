import math, statistics
# Crew 6001B: frozen amplitude-factor candidates, preregistered in PREREG.md
# Sample/inputs identical to Crew 5999B (heterogeneous apertures flagged there).
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
rho_c=9.2e-27
S=[
 ("Bullet 1E0657-56",15.2,0.112,0.020,None),
 ("MACS J0025.4-1222",5.0,0.09,0.010,None),
 ("El Gordo ACT-CL J0102-4915",11.7,0.133,0.010,None),
 ("Abell 2744 Pandora",17.6,0.20,0.05,1.65),
 ("Musket Ball DLSCL J0916",4.8,0.12,0.02,None),
 ("Abell 520 Train Wreck",10.0,0.15,0.01,None),
 ("Sausage CIZA J2242.8+5301",20.8,0.14,0.02,None),
]
rows=[]
for name,M14,fg,fs,R in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Rm=R*Mpc; obs=1/fb
    gbar=G*Mbar/Rm**2; x=gbar/a0
    mond=0.5+math.sqrt(0.25+1/x)
    Vf=(G*Mbar*a0)**0.25
    vortex=1+Vf**2*Rm/(G*Mbar)   # = 1+sqrt(a0/gbar), asymptotic envelope
    rows.append(dict(name=name,obs=obs,mond=mond,vortex=vortex,x=x,Vf=Vf/1000))
    print(f"{name:28s} obs={obs:.2f} MOND={mond:.2f} Vortex={vortex:.2f} "
          f"need_excess_factor={(obs-1)/(vortex-1):.2f} gbar/a0={x:.3f} Vf={Vf/1000:.0f}")
need=[(r['obs']-1)/(r['vortex']-1) for r in rows]
print(f"\nNeeded excess factor per cluster: median={statistics.median(need):.2f} "
      f"mean={statistics.mean(need):.2f} range={min(need):.2f}-{max(need):.2f}")
# identity check: vortex excess = sqrt(a0/gbar)
print("identity max dev:", max(abs((r['vortex']-1)-math.sqrt(1/r['x'])) for r in rows))
# a0 scaling: excess ~ sqrt(a0_eff/a0); factor f needs a0_eff = f^2 a0
print("a0_eff/a0 needed for median factor:", round(statistics.median(need)**2,2),
      " local/cosmic a0 ratio:", round(1.1375e-10/a0,3))

CANDS=[("C0 baseline x1",1.0),("C6 sqrt2 merger",math.sqrt(2)),
       ("C2 pi/2 projection",math.pi/2),("C5 sqrt3 quadrature",math.sqrt(3)),
       ("C1 kappa=2 lensing",2.0),("C3 kappa x pi/2 = pi",math.pi),
       ("C4 x3 dimensions",3.0)]
def score(preds):
    e=[abs(p-r['obs'])/r['obs']*100 for p,r in zip(preds,rows)]
    return statistics.median(e),statistics.mean(e),max(e),e
print("\nVortex excess-factor candidates (frozen, preregistered):")
for label,f in CANDS:
    med,mean,worst,e=score([1+f*(r['vortex']-1) for r in rows])
    print(f"{label:24s} f={f:.3f} median={med:.1f}% mean={mean:.1f}% worst={worst:.1f}% "
          f"errs="+",".join(f"{v:.0f}" for v in e))
print("\nMOND controls:")
for label,f in [("MOND baseline",1.0),("MOND excess x2",2.0)]:
    med,mean,worst,e=score([1+f*(r['mond']-1) for r in rows])
    print(f"{label:24s} median={med:.1f}% mean={mean:.1f}% worst={worst:.1f}% "
          f"errs="+",".join(f"{v:.0f}" for v in e))
print("\nSensitivity excl A2744:")
sub=[r for r in rows if "2744" not in r['name']]
for label,f in CANDS:
    e=[abs(1+f*(r['vortex']-1)-r['obs'])/r['obs']*100 for r in sub]
    print(f"{label:24s} median={statistics.median(e):.1f}% mean={statistics.mean(e):.1f}% worst={max(e):.1f}%")
# Bullet profile check vs 5999A Meff/Mlens ranges
print("\nBullet 5999A Meff/Mlens main R=1000: 0.23-0.38; x2 -> 0.46-0.76; x3 -> 0.69-1.14")
print("Saturation check: Vf 700-1300 km/s >> scaffold V=234; a cap lowers amplitude, wrong sign.")
