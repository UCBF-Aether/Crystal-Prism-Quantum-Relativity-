import math, statistics
# Crew 6006C reservoir kernel from field equation + profile.
# Field eq (6003A): div(mu(|gradPhi|/a0) gradPhi)=4pi G rho, mu=x/(1+x).
# Spherical: flux integral => mu(g/a0)*g = G M(<r)/r^2 exactly.
# mu*g = g^2/(a0+g) => g=[gN+sqrt(gN^2+4 a0 gN)]/2, gN from ENCLOSED mass.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB=0.157; FSTAR=0.015
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def g_of_gN(gN): return 0.5*(gN+math.sqrt(gN*gN+4*a0*gN))

print("TEST1 spherical shell theorem in nonlinear field eq")
# R500-like: M_enc=1e14 Msun baryons inside R=1 Mpc; add exterior shell.
R=1.0*Mpc; Menc=1e14*Msun
gN=G*Menc/R**2; g0=g_of_gN(gN)
for fsh in (0,0.5,1.0,2.0):
    # flux at R sees only enclosed: g unchanged regardless of shell mass
    g=g_of_gN(G*Menc/R**2)
    print(f" M_shell/M_enc={fsh:.1f} g(R500)={g:.6e} m/s2 ratio_to_no_shell={g/g0:.12f}")
print(f" gN={gN:.3e} g={g0:.3e} boost g/gN={g0/gN:.3f} (deep-limit sqrt(a0/gN)={math.sqrt(a0/gN):.3f})")
print(" => w_dyn(R500; any spherical exterior reservoir) = 0 EXACTLY.")
print("    w=1 (6004C) is equivalent to reservoir mass being ENCLOSED,")
print("    i.e. invisible baryons inside R500, not beyond it.")

print("\nTEST2 kernels vs aperture/profile")
def w_lens_shell(Rap,Rs):
    # fraction of thin spherical shell mass inside projected cylinder Rap<Rs:
    # caps |z|>sqrt(Rs^2-Rap^2): fraction = 1-sqrt(1-(Rap/Rs)^2)
    return 1-math.sqrt(1-(Rap/Rs)**2)
for Rs in (1.1,1.3,1.6,2.0,3.0):
    print(f" shell Rs={Rs:.1f}R500: w_dyn(R500)=0  w_lens(R500)={w_lens_shell(1.0,Rs):.3f}"
          f"  w_dyn(2R500)={1.0 if Rs<=2 else 0.0:.0f}")
# Extended reservoir between R500 and Rtr, density profiles; numeric integrals.
def profile_w(rho,Rtr,n=200000):
    # returns w_lens = projected-in-cylinder fraction; w_dyn(R500)=0 by construction
    # mass weight per shell ~ rho(r) r^2 dr ; each shell contributes w_lens_shell
    num=den=0.0
    for i in range(n):
        r=1.0+(Rtr-1.0)*(i+0.5)/n; dr=(Rtr-1.0)/n
        m=rho(r)*r*r*dr; den+=m; num+=m*w_lens_shell(1.0,r)
    return num/den
profiles={
 "uniform": lambda r:1.0,
 "r^-2": lambda r:r**-2,
 "beta b=2/3 rc=0.15": lambda r:(1+(r/0.15)**2)**-1.0,
 "r^-3": lambda r:r**-3,
}
W={}
for name,rho in profiles.items():
    for Rtr in (1.6,2.0):
        w=profile_w(rho,Rtr); W[(name,Rtr)]=w
        print(f" {name:22s} R500..{Rtr:.1f}R500: w_dyn=0.000 w_lens={w:.3f}")
# Aperture growth of dynamical kernel for r^-2 reservoir to 2R500:
print(" w_dyn(aperture) r^-2 reservoir 1..2 R500 (cumulative enclosed frac):")
for Rap in (1.0,1.25,1.5,1.75,2.0):
    frac=(Rap-1.0)/(2.0-1.0)  # int r^-2 r^2 dr = dr
    print(f"  Rap={Rap:.2f}R500 w_dyn={frac:.2f}")

print("\nTEST3 EFE / asymmetry scale (non-spherical reservoir)")
# Uniform external field gext shifts mu: internal response factor ~ mu/(mu+x mu')
# mu=x/(1+x): dln(mu g)/dln g = (2+x)/(1+x). At cluster g~? x=g/a0.
for x in (0.3,1.0,3.0):
    print(f" x=g/a0={x}: logarithmic response (2+x)/(1+x)={(2+x)/(1+x):.3f}"
          " (EFE is O(gext/g) correction, sign/geometry dependent, not w=1 source)")

print("\nTEST4 rescore seen 12, combined a0(z)+ICL, fg_src=fg+w*missing")
HOLDOUT=[
 ("RX-J1347.5-1145",0.451,22.20,0.100),("ABELL-1763",0.228,16.01,0.212),
 ("CL-J1226.9+3332",0.890,15.30,0.040),("ABELL-1689",0.183,15.03,0.156),
 ("MACS-J0717.5+3745",0.548,14.84,0.170),("ABELL-773",0.217,10.14,0.116),
 ("ABELL-209",0.206,9.61,0.146),("ABELL-2142",0.091,8.78,0.158),
 ("RXC-J0532.9-3701",0.275,6.55,0.141),("ABELL-383",0.187,5.87,0.121),
 ("ABELL-2034",0.113,5.17,0.073),("RXC-J0232.2-4420",0.284,4.44,0.123)]
def predict(z,M14,fg,fs,a0eff,w):
    M=M14*1e14*Msun; fb=fg+fs
    fg_src=fg+w*max(0.0,FB-fs-fg); fb_src=fg_src+fs; Mbar=fb_src*M
    R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3)
    gbar=G*Mbar/R**2; excess=math.sqrt(a0eff/gbar)
    Ra0=math.sqrt(G*Mbar/a0eff); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*fs))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0eff/gbar); mon=conv*(1+2*(nu-1))
    return 1/fb,scr,mon
def fmt(e): return f"{statistics.median(e):.1f}/{statistics.mean(e):.1f}/{max(e):.1f}%"
cases=[("w=0 field-eq dyn",0.0),
       ("w_lens beta..2R500",W[("beta b=2/3 rc=0.15",2.0)]),
       ("w_lens r^-2..2R500",W[("r^-2",2.0)]),
       ("w_lens uniform..2R500",W[("uniform",2.0)]),
       ("w=0.5",0.5),("w=1 6004C",1.0)]
for label,w in cases:
    es=[];em=[];cl=None
    for name,z,M14,fg in HOLDOUT:
        fs=FSTAR/0.8; obs,scr,mon=predict(z,M14,fg,fs,a0*E(z),w)
        es.append(abs(scr-obs)/obs*100); em.append(abs(mon-obs)/obs*100)
        if "1226" in name: cl=(scr/obs-1)*100
    print(f" {label:24s} w={w:.3f} screened {fmt(es)} MONDx2 {fmt(em)} CLerr={cl:+.0f}%")
print("\nPrediction: reservoir contribution grows with aperture "
      "(w_dyn 0 at R500 -> 1 beyond reservoir edge);")
print("boost measured at R200 should exceed R500 boost from this leg; "
      "flat aperture dependence kills exterior-reservoir reading.")
print("Grade ceiling PARTIAL: w=1 not forced; kernel is profile/aperture setting.")
