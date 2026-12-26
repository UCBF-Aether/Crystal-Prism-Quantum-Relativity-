import math, statistics
# Crew 6004B: derive d=1 filamentary coherence from merger flow?
# 6003A premise needed: L_perp >= R500, L_par = R_a0  =>  N_eff = q, q=R500/R_a0.
# Equivalently transverse coherence must grow by E >= q over isotropic R_a0
# while axial cell stays R_a0 (axial floor). Test flow mechanisms.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10; rho_c=9.2e-27
S=[("Bullet",15.2,0.112,0.020,None),("MACS",5.0,0.09,0.010,None),
("ElGordo",11.7,0.133,0.010,None),("A2744",17.6,0.20,0.05,1.65),
("Musket",4.8,0.12,0.02,None),("A520",10.0,0.15,0.01,None),
("Sausage",20.8,0.14,0.02,None)]
rows=[]
for name,M14,fg,fs,R in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Ra0=math.sqrt(G*Mbar/a0)/Mpc; q=R/Ra0
    single=1+math.sqrt(G*Mbar*a0)*R*Mpc/(G*Mbar)
    rows.append(dict(name=name,q=q,fg=fg,fs=fs,fb=fb,single=single,ob=1/fb,R=R,Ra0=Ra0))
print("== 1. Required transverse coherence factor E >= q ==")
for r in rows: print(f" {r['name']:8s} R500={r['R']:.2f}Mpc R_a0={r['Ra0']*1000:.0f}kpc q={r['q']:.2f}  E_needed>={r['q']:.2f}")
print(f" q range {min(r['q'] for r in rows):.2f}-{max(r['q'] for r in rows):.2f}")

print("\n== 2. Incompressible strain ellipsoid (volume preserving) ==")
# Uniaxial strain s along merger axis: Lpar=Ra0 e^s, Lperp=Ra0 e^{-s/2}.
# Uncapped domain count N=q^3 exactly for ANY s: strain only reshapes cells.
for q in (2.15,2.8,4.67):
    for s in (-1.0,-0.5,0.5,1.0):
        N=max(1,q*math.exp(-s))*max(1,q*math.exp(s/2))**2
        print(f" q={q:.2f} s={s:+.1f} N_capped={N:.2f} d_eff={math.log(N)/math.log(q):.2f} (d1 needs N={q:.2f})")
print(" Sign: post-pericenter separation grows => axial stretch s>0 =>")
print(" Lperp SHRINKS (filament along flow, transverse cells multiply):")
print(" wrong sign. Pre-pericenter compression s<0 gives transverse")
print(" expansion but axial cell shrinks below R_a0, axial cells multiply;")
print(" N=q recovered only by imposing axial floor Lpar>=R_a0 by hand.")

print("\n== 3. Merger trajectory: transverse expansion E with relaxation ==")
# sep(t)=sqrt(sepmin^2+(v t)^2); incompressible transverse expansion
# d lnE/dt = -0.5 dlnsep/dt - lnE/tau_rel. Bullet-like: sepmin=200kpc,
# v=3000km/s=3.07kpc/Myr, start sep=2500kpc, observe sep=720kpc post-peri.
v=3.07; sepmin=200.0
t_start=-math.sqrt(2500**2-sepmin**2)/v
t_obs=math.sqrt(720**2-sepmin**2)/v
print(f" t_start={t_start:.0f}Myr t_obs=+{t_obs:.0f}Myr post-pericenter")
def simulate(tau):
    lnE=0.0; t=t_start; dt=0.5
    while t<t_obs:
        sep=math.sqrt(sepmin**2+(v*t)**2)
        dlnsep=(v*v*t/sep**2)
        relax=0.0 if tau==float('inf') else lnE/tau
        lnE+=dt*(-0.5*dlnsep-relax); t+=dt
    return math.exp(lnE)
Es={}
for tau in (float('inf'),300,150,71,30):
    E=simulate(tau); Es[tau]=E
    print(f" tau_rel={tau} Myr: E_at_obs={E:.2f}  (analytic no-relax sqrt(2500/720)={math.sqrt(2500/720):.2f})")
print(" Even zero relaxation E=1.86 < q for every sample cluster except")
print(" none (qmin=2.15); reaching E=2.8 needs sep_start/sep_obs>=7.8,")
print(" E=4.67 needs >=21.8 (sep_start>=15.7Mpc at sep_obs=720kpc).")
print(" tau=71Myr (V/a0, 6000A) largely erases pre-pericenter expansion.")

print("\n== 4. Amplitude score vs transverse factor E (axial floor granted) ==")
# N = q * max(1,q/E)^2 ; E>=q -> d1. Same E all clusters = illustrative
# upper bound for flow model, disclosed (no per-cluster sep data scored).
def score(Efun,label):
    e=[]
    for r in rows:
        E=Efun(r); N=r['q']*max(1.0,r['q']/E)**2
        boost=1+(r['single']-1)*(math.sqrt(r['fg'])+math.sqrt(N*r['fs']))/math.sqrt(r['fb'])
        e.append(abs(boost-r['ob'])/r['ob']*100)
    print(f" {label:34s} median={statistics.median(e):.1f}% mean={statistics.mean(e):.1f}% worst={max(e):.1f}%")
score(lambda r:1.0,"E=1 isotropic transverse (d=3-like N=q^3)")
score(lambda r:Es[float('inf')],"E=1.86 flow no-relax upper bound")
score(lambda r:Es[71],"E=tau71 flow")
score(lambda r:r['q'],"E=q exact d1 premise (6002B)")
print(" MOND x2 control 6.4/7.5/12.1 (6001B)")

print("\n== 5. Shock-sheet geometry / component coupling ==")
print(" Shock front is a transverse sheet, extent ~R500: geometry matches")
print(" Lperp>=R500. But shock exists in collisional GAS; screened component")
print(" is collisionless STARS/galaxies, which pass through unshocked.")
print(" No premise couples stellar vortex coherence to gas shock planarity;")
print(" granting it is a new premise, and predicts d->2/3 in relaxed")
print(" (shock-free) clusters: falsifiable, currently unscored.")
print(" Taylor/shear dispersion: D_par>>D_perp elongates coherence ALONG")
print(" flow (Lpar>Lperp), again wrong sign for transverse sheets.")

print("\n== 6. Galaxy leg ==")
print(" No merger flow in steady disk: E=1, star/gas co-spatial separation")
print(" <<R_a0 merged, BTFR exact. Unchanged in all models above.")
print("\nVERDICT: flow alignment gives wrong-sign or insufficient transverse")
print("coherence; d1 premise NOT derived. Named setting stands, sharpened:")
print("transverse sheet coherence of stellar component, E>=q, axial floor.")
