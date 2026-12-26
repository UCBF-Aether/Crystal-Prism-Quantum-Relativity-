import math, statistics
# Crew 6005C: derive a0(z)/reservoir from CPQR cosmology strain, no fit.
# Diagnostic scores on seen 12 only; menu choice by score would be fitting.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; c=299792458.0
a0=1.043442e-10; V=234e3; Om=0.3; FB=0.157; FS=0.015/0.8
H0=70e3/Mpc
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def score(e): return statistics.median(e),statistics.mean(e),max(e)
HOLDOUT=[("RX-J1347.5-1145",0.451,22.20,0.100),("ABELL-1763",0.228,16.01,0.212),
("CL-J1226.9+3332",0.890,15.30,0.040),("ABELL-1689",0.183,15.03,0.156),
("MACS-J0717.5+3745",0.548,14.84,0.170),("ABELL-773",0.217,10.14,0.116),
("ABELL-209",0.206,9.61,0.146),("ABELL-2142",0.091,8.78,0.158),
("RXC-J0532.9-3701",0.275,6.55,0.141),("ABELL-383",0.187,5.87,0.121),
("ABELL-2034",0.113,5.17,0.073),("RXC-J0232.2-4420",0.284,4.44,0.123)]

print("== Scaffold identities (no new scale) ==")
print(f"tau=V/a0={V/a0:.4e} s = {V/a0/3.15576e7/1e6:.2f} Myr; Omega0=a0/V={a0/V:.4e} Hz")
print(f"H0(70)={H0:.4e} /s; Omega0/H0={a0/V/H0:.4f}; cH0/(2pi a0)={c*H0/(2*math.pi*a0):.4f}")
print("If medium tick Omega(z)=Omega0*E(z) AND V const: a0(z)=V*Omega(z)=a0*E(z) exact conditional.")
print("Premises supply neither Omega(z) tracking nor V constancy in z: V(z)=V*E(z)^q gives p=1+q.")

print("\n== Strain equation of state by exponent p: a0=a0 E^p, u=k a0(z)^2/G = u0 E^(2p) ==")
for p in (0,0.5,1,2):
    # matter era H~a^-3/2 => u~a^-3p => w=p-1 ; Lambda era H const => w=-1 any p
    print(f" p={p}: u(z=0.89)/u0={E(0.89)**(2*p):.3f}  w_matter={p-1:+.2f}  "
          f"BTFR Vf shift z=.89 {100*(E(0.89)**(p/4)-1):+.1f}%  excess sqrt(a0) shift {100*(E(0.89)**(p/2)-1):+.1f}%")
print("p=1 tracking strain is w=0 in matter era (5989A: excluded as sole DE);")
print("p=0 frozen strain w=-1. Strain premises alone allow both: exponent is a setting")
print("unless a relaxation equation fixes p. Steady eps_dot=-Gamma eps+H gives eps~H/Gamma")
print("=> p=1, but Gamma (and k, eps coefficient) are new settings, not CPQR-derived.")

def predict(z,M14,fg,p,w):
    M=M14*1e14*Msun; fb=fg+FS
    fg_src=fg+w*max(0.0,FB-FS-fg); fb_src=fg_src+FS; Mbar=fb_src*M
    a0e=a0*E(z)**p
    R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3)
    gbar=G*Mbar/R**2; excess=math.sqrt(a0e/gbar)
    Ra0=math.sqrt(G*Mbar/a0e); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*FS))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0e/gbar); mond=conv*(1+2*(nu-1))
    return 1/fb,scr,mond
print("\n== Diagnostic menu on seen 12 (NOT derivation evidence; best-pick = fit) ==")
for p in (0,0.5,1,2):
    for w in (0,0.5,1):
        es=[];em=[]
        for name,z,M14,fg in HOLDOUT:
            o,s,m=predict(z,M14,fg,p,w); es.append(abs(s-o)/o*100); em.append(abs(m-o)/o*100)
        a,b=score(es),score(em)
        print(f" p={p} w={w}: screened {a[0]:.1f}/{a[1]:.1f}/{a[2]:.1f}  MONDx2same {b[0]:.1f}/{b[1]:.1f}/{b[2]:.1f}")
print("6004C combined is p=1,w=1 cell. Neighbour cells also pass/improve: score cannot select p,w.")

print("\n== Reservoir circularity / kernel audit ==")
for name,z,M14,fg in HOLDOUT:
    if fg+FS<FB:
        print(f" {name}: fg={fg:.3f} floor adds dfg={FB-FS-fg:.3f} = {(FB-FS-fg)*M14:.2f}e14 Msun inferred")
print("Floor mass = (fb-fb_meas)*M_obs: missing baryons inferred FROM observed total")
print("mass assuming cosmic closure fb=0.157. Imported closure, not strain-derived.")
print("Kernel weight w: w=0 local source, w=1 full beyond-R500 sourcing (6004C),")
print("w=exp(-d/Ra0)/shell/decaying kernels all satisfy vortex law premises;")
print("nonlinear sqrt superposition gives no unique kernel (6003A: no screening length).")
print("\nCountermodels satisfying all strain/scaffold premises:")
print(" M-frozen p=0,w=0; M-tracking p=1,w=1 (6004C); M-half p=0.5,w=0.5; M-Vevolves q!=0.")
print("Premises entail none uniquely => a0(z)/reservoir NOT derived. Conditional forms exact.")
