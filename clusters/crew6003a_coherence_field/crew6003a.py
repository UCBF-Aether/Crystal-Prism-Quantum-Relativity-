import math, statistics
# Crew 6003A: derive R_a0 coherence + cell dimension from vortex field equation?
# Candidate field eq (only one reproducing BTFR/Vf from premises):
#   div( mu(|grad Phi|/a0) grad Phi ) = 4 pi G rho,  mu(x)=x/(1+x)  (MOND-form)
# Deep limit g=sqrt(g_N a0), Vf^4=G Mbar a0 exact. Test coherence/dimension.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10; rho_c=9.2e-27
print("== 1. Unmerging structure from nonlinear field eq (derived) ==")
# Separated components: excess field ~ sum sqrt(Mi); merged: sqrt(sum Mi)
for fg,fs in [(0.112,0.020),(0.15,0.01),(0.09,0.01)]:
    print(f" fg={fg} fs={fs} unmerged/merged excess={(math.sqrt(fg)+math.sqrt(fs))/math.sqrt(fg+fs):.3f}")
print(" sqrt-sum unmerging is a theorem of deep-limit nonlinearity, not ansatz.")
print("\n== 2. Coherence length in candidate equations ==")
print(" Nonlinear Poisson: no mass/screening term; linearized operator is")
print(" anisotropic dielectric div(eps grad phi), eps~mu,mu+x mu' -> Green fn")
print(" power-law, NO finite coherence length. Transition scale where g=a0:")
print(" R_a0=sqrt(G Mbar/a0) is a source-dependent crossover radius, prefactor")
print(" exactly 1 by definition of g_N(R_a0)=a0; but crossover != domain size.")
print(" Yukawa/GL: xi=sqrt(K/|r|) or 1/m; setting xi=R_a0 requires m^2=a0/(G Mbar)")
print(" nonlocal in source mass, K,r,m not in CPQR premises -> prefactor free.")
for c in (0.5,1.0,2.0):
    print(f"  prefactor c={c}: N1 scales x{1/c:.2f}, N2 x{1/c**2:.2f}, N3 x{1/c**3:.3f}")
print("\n== 3. Cell dimension from geometry (domain counting) ==")
print(" Independent domains of size xi in extent R: N=(R/xi)^d, d=dimension")
print(" of region occupied. Stellar component fills 3D cluster volume;")
print(" lensing projection is 2D; merger axis is 1D only if transverse")
print(" extent < xi. Sample R500/R_a0 below: transverse ratio same 2.1-4.7 >1,")
print(" so field eq + geometry predict d=3 (volume) or d=2 (projection),")
print(" NOT d=1. d=1 requires extra premise: coherence elongated transversely")
print(" (filamentary domains / line-of-merger cells), not in field equation.")
S=[("Bullet",15.2,0.112,0.020,None),("MACS",5.0,0.09,0.010,None),("ElGordo",11.7,0.133,0.010,None),
("A2744",17.6,0.20,0.05,1.65),("Musket",4.8,0.12,0.02,None),("A520",10.0,0.15,0.01,None),("Sausage",20.8,0.14,0.02,None)]
rows=[]
for name,M14,fg,fs,R in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Ra0=math.sqrt(G*Mbar/a0)/Mpc; single=1+math.sqrt(G*Mbar*a0)*R*Mpc/(G*Mbar); ob=1/fb
    r={'name':name,'ratio':R/Ra0,'ob':ob}
    for d in (1,2,3):
        N=max(1.0,(R/Ra0)**d); r[d]=1+(single-1)*(math.sqrt(fg)+math.sqrt(N*fs))/math.sqrt(fb)
    rows.append(r); print(f" {name:8s} R/Ra0={R/Ra0:.2f} boost_d1={r[1]:.2f} N2cells={(R/Ra0)**2:.1f} N3cells={(R/Ra0)**3:.1f} obsboost={ob:.2f}")
print("\n== 4. Amplitude scores by dimension (same 7 diagnostic) ==")
for d in (1,2,3):
    e=[abs(r[d]-r['ob'])/r['ob']*100 for r in rows]
    print(f" d={d} median={statistics.median(e):.1f}% mean={statistics.mean(e):.1f}% worst={max(e):.1f}%")
print(" MOND x2 control 6.4/7.5/12.1 (6001B)")
print("\n== 5. Countermodels satisfying premises ==")
print(" M-vol: GL domains d=3, xi=R_a0 -> 49.1/67.7/131.9 excluded by sample,")
print("  not by premises. M-proj: d=2 -> 12.8/18.9/49.0. M-filament: d=1 by")
print("  anisotropic coherence premise -> 12.4/11.5/15.4. All share vortex")
print("  law/BTFR/galaxy merged leg. Premises do not select d. QED underdetermined.")
print(" Galaxy leg: co-spatial separation<<R_a0 merged exact in all models.")
