import math, statistics
# Crew 6007B aperture R500 vs R200 reservoir prediction test, public profiles.
# 6006C prediction: exterior reservoir w_dyn=0 at R500 -> 1 beyond edge,
# so reservoir leg makes boost grow with aperture. Interior WHIM w=1 flat.
# Public anchors (literature, diagnostic):
#  Perseus Suzaku: fgas=0.13+-0.01 at r500, 0.18+-0.02 at r200.
#  Sample mean (review): fgas(<r500)=0.126+-0.019, fgas(<r200)=0.133+-0.020.
#  Suzaku 14 nearby: massive clusters fgas rises, approaches cosmic near
#   r200; low-mass ~0.1 at r200; norm at 1e14 Msun 0.06 r2500 -> 0.11 r200.
#  X-COP: fgas to r200 close to cosmic mean (qualitative).
# Model: screened d=1 (6002B/6004C formula), combined a0(z) low-z ~a0,
# fstar=0.01875 (ICL), fb_cosmic=0.157. Representative M500=6e14, z=0.05.
# M200/M500 from NFW c200=4 (computed), R from overdensity definition.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB=0.157; FS=0.01875
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def nfw_m(x): return math.log(1+x)-x/(1+x)
# c200=4: R500/R200 = x/4 where M(<x)/M200 = (500/200)*(x/4)^3
lo,hi=0.1,4.0
for _ in range(80):
    x=(lo+hi)/2
    if nfw_m(x)/nfw_m(4.0) > 2.5*(x/4)**3: lo=x
    else: hi=x
x500=(lo+hi)/2; M500_frac=nfw_m(x500)/nfw_m(4.0)
print(f"NFW c200=4: R500/R200={x500/4:.3f} M500/M200={M500_frac:.3f}")

def boost(z,Mtot,delta,fg,w):
    """screened pred boost per measured baryon; fg_src=fg+w*missing."""
    fb=fg+FS; fg_src=fg+w*max(0.0,FB-FS-fg); fb_src=fg_src+FS
    Mbar=fb_src*Mtot
    R=(3*Mtot/(4*math.pi*delta*rho_c(z)))**(1/3)
    gbar=G*Mbar/R**2; excess=math.sqrt(a0*E(z)/gbar)
    Ra0=math.sqrt(G*Mbar/(a0*E(z))); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*FS))/math.sqrt(fb_src))
    return 1/fb,scr,N,R/Mpc

anchors=[("Perseus Suzaku",0.13,0.01,0.18,0.02),
         ("sample mean review",0.126,0.019,0.133,0.020)]
z=0.05; M500=6e14*Msun; M200=M500/M500_frac
print(f"\nRepresentative M500=6.0e14 M200={M200/Msun/1e14:.2f}e14 z={z}")
for name,fg5,e5,fg2,e2 in anchors:
    obs5=1/(fg5+FS); obs2=1/(fg2+FS)
    # error on obs ratio approx quadrature on fb
    r_obs=obs2/obs5
    r_err=r_obs*math.sqrt((e5/(fg5+FS))**2+(e2/(fg2+FS))**2)
    print(f"\n{name}: fgas {fg5:.3f}->{fg2:.3f} obs boost {obs5:.2f}->{obs2:.2f} "
          f"ratio B200/B500={r_obs:.3f}+-{r_err:.3f}")
    for label,w5,w2 in [("exterior w_dyn 0->1",0.0,1.0),
                        ("lensing w 0.31->1",0.31,1.0),
                        ("interior WHIM w=1->1",1.0,1.0),
                        ("no reservoir w=0->0",0.0,0.0)]:
        _,p5,N5,R5=boost(z,M500,500,fg5,w5)
        _,p2,N2,R2=boost(z,M200,200,fg2,w2)
        print(f"  {label:24s} pred {p5:.2f}->{p2:.2f} ratio={p2/p5:.3f} "
              f"err500={(p5/obs5-1)*100:+.1f}% err200={(p2/obs2-1)*100:+.1f}% "
              f"N={N5:.2f}->{N2:.2f} R={R5:.2f}->{R2:.2f}Mpc")

print("\nReservoir leg alone (same aperture inputs, w 0->1 boost factor):")
for name,fg5,e5,fg2,e2 in anchors:
    for delta,M,fg in [(500,M500,fg5),(200,M200,fg2)]:
        _,p0,_,_=boost(z,M,delta,fg,0.0); _,p1,_,_=boost(z,M,delta,fg,1.0)
        print(f" {name} R{delta}: w0={p0:.2f} w1={p1:.2f} factor={p1/p0:.3f}")

# Low-fgas group case: Suzaku low-mass fgas~0.1 at r200, ~0.05 at r500
# (Sun+2012 scale quoted in Suzaku review); M500=1e14. Reservoir leg max here.
print("\nLow-fgas group M500=1e14 fgas 0.05->0.10 (diagnostic):")
for label,w5,w2 in [("exterior 0->1",0.0,1.0),("interior 1->1",1.0,1.0),("none 0->0",0.0,0.0)]:
    o5,p5,_,_=boost(z,1e14*Msun,500,0.05,w5)
    o2,p2,_,_=boost(z,1e14*Msun/M500_frac,200,0.10,w2)
    print(f"  {label:16s} obs {o5:.2f}->{o2:.2f} ratio={o2/o5:.3f} "
          f"pred {p5:.2f}->{p2:.2f} ratio={p2/p5:.3f} "
          f"err500={(p5/o5-1)*100:+.1f}% err200={(p2/o2-1)*100:+.1f}%")

print("\nReading: obs boost FALLS with aperture because fb rises toward")
print("cosmic; exterior-reservoir leg alone pushes pred boost UP with")
print("aperture. Net pred ratio is dominated by fb/excess geometry, so")
print("aperture ratio alone weakly discriminates readings; absolute")
print("err500/err200 and low-fgas systems carry the test. Grade ceiling")
print("PARTIAL diagnostic: 2 anchors, hydrostatic fgas, representative mass.")
