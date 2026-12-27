import math, statistics
# Crew 6008C aperture excess turn-on derive R200. Reads 6007B.
# 6007B failure: screened R500 formula reused at R200 overpredicts
# +36..+91% while R500 fits. Here: aperture-consistent profile.
# Excess mass E(R)=mult*Vf^2*T(R)*S(R)*R/G, Vf/mult fixed by TOTAL
# baryons Mb(<R200); boost B(R)=1+E(R)/Mb(<R). T=vortex turn-on
# (1-exp(-(R/r0)^beta))^2. S=candidate suppression (see PREREG).
# Anchors/inputs identical to 6007B (seen, diagnostic, no blind claim).
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FS=0.01875; BETA=0.887; z=0.05
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def nfw_m(x): return math.log(1+x)-x/(1+x)
lo,hi=0.1,4.0
for _ in range(80):
    x=(lo+hi)/2
    if nfw_m(x)/nfw_m(4.0) > 2.5*(x/4)**3: lo=x
    else: hi=x
frac500=nfw_m((lo+hi)/2)/nfw_m(4.0)   # M500/M200, NFW c200=4 (6007B)
print(f"NFW c200=4 M500/M200={frac500:.3f} R500/R200={(lo+hi)/8:.3f}")

anchors=[("Perseus",6e14,0.13,0.18),("sample",6e14,0.126,0.133),
         ("group",1e14,0.05,0.10)]
def system(M5_14,fg5,fg2):
    M5=M5_14*Msun; M2=M5/frac500
    R5=(3*M5/(4*math.pi*500*rho_c(z)))**(1/3)
    R2=(3*M2/(4*math.pi*200*rho_c(z)))**(1/3)
    legs=[]
    for lab,M,R,fg in [("500",M5,R5,fg5),("200",M2,R2,fg2)]:
        fb=fg+FS; Mb=fb*M
        Nenc=R/math.sqrt(G*Mb/(a0*E(z)))          # =sqrt(a0/gbar)
        mult_enc=(math.sqrt(fg)+math.sqrt(Nenc*FS))/math.sqrt(fb)
        legs.append(dict(lab=lab,M=M,R=R,fg=fg,fb=fb,Mb=Mb,Nenc=Nenc,
                         mult_enc=mult_enc,obs=1/fb))
    Mbtot=legs[1]["Mb"]; Ra0tot=math.sqrt(G*Mbtot/(a0*E(z)))
    Ntot=R2/Ra0tot
    mult_tot=(math.sqrt(fg2)+math.sqrt(Ntot*FS))/math.sqrt(fg2+FS)
    Vf2=math.sqrt(G*Mbtot*a0*E(z))
    return legs,Ra0tot,mult_tot,Vf2

def boosts(legs,Ra0tot,mult_tot,Vf2,r0fac,p):
    """A reuse, B fixed-total saturated, C B*T, D C*S(Nenc^-p)."""
    out={}
    for L in legs:
        A=1+L["Nenc"]*L["mult_enc"]
        sat=mult_tot*Vf2*L["R"]/(G*L["Mb"])       # B-1 saturated
        T=(1-math.exp(-((L["R"]/(r0fac*Ra0tot))**BETA)))**2
        S=min(1.0,L["Nenc"]**(-p))
        out[L["lab"]]=(A,1+sat,1+sat*T,1+sat*T*S,T,S,sat)
    return out

allerr={k:[] for k in "ABCD"}
for name,M5,fg5,fg2 in anchors:
    legs,Ra0tot,mult_tot,Vf2=system(M5,fg5,fg2)
    b=boosts(legs,Ra0tot,mult_tot,Vf2,0.355,0.25)
    bC1=boosts(legs,Ra0tot,mult_tot,Vf2,1.0,0.0)
    print(f"\n{name}: Ra0tot={Ra0tot/Mpc:.3f}Mpc mult_tot={mult_tot:.3f} "
          f"Vf={math.sqrt(Vf2)/1e3:.0f}km/s")
    for L in legs:
        A,B,C,D,T,S,sat=b[L["lab"]]; C1=bC1[L["lab"]][2]
        for k,v in zip("ABCD",(A,B,C,D)): allerr[k].append(abs(v/L["obs"]-1)*100)
        print(f" R{L['lab']}: obsB={L['obs']:.2f} Nenc={L['Nenc']:.2f} "
              f"A={A:.2f}({(A/L['obs']-1)*100:+.1f}%) "
              f"B={B:.2f}({(B/L['obs']-1)*100:+.1f}%) "
              f"C(r0=Ra0)={C1:.2f}({(C1/L['obs']-1)*100:+.1f}%) "
              f"C(r0=.355Ra0)={C:.2f}({(C/L['obs']-1)*100:+.1f}%) "
              f"D={D:.2f}({(D/L['obs']-1)*100:+.1f}%) T={T:.3f} S={S:.3f}")
    # Required suppression on saturated fixed-total excess, and proof
    # turn-on alone cannot supply it: T increasing => T200/T500>=1,
    # required S200/S500 from obs excess / saturated excess.
    req=[]
    for L in legs:
        sat=b[L["lab"]][6]; req.append((L["obs"]-1)/sat)
    Eobs=[L["M"]-L["Mb"] for L in legs]
    alpha=math.log(Eobs[1]/Eobs[0])/math.log(legs[1]["R"]/legs[0]["R"])
    print(f" required S500={req[0]:.3f} S200={req[1]:.3f} "
          f"S200/S500={req[1]/req[0]:.3f} (<1: turn-OFF needed, "
          f"T200/T500>=1 always)  obs excess-mass slope alpha="
          f"{alpha:.2f} (E~R^alpha; saturated vortex alpha=1, "
          f"D alpha~1-1/4=0.75 at fixed Ra0)")

print("\n6-leg |err| median/mean/worst %:")
for k in "ABCD":
    e=allerr[k]; print(f" {k}: {statistics.median(e):.1f}/"
                       f"{statistics.mean(e):.1f}/{max(e):.1f}")

print("\nExponent sensitivity D(p), 6-leg median/mean/worst %:")
for p in [0,0.125,0.25,1/3,0.5]:
    e=[]
    for name,M5,fg5,fg2 in anchors:
        legs,Ra0tot,mult_tot,Vf2=system(M5,fg5,fg2)
        b=boosts(legs,Ra0tot,mult_tot,Vf2,0.355,p)
        for L in legs: e.append(abs(b[L["lab"]][3]/L["obs"]-1)*100)
    print(f" p={p:.3f}: {statistics.median(e):.1f}/"
          f"{statistics.mean(e):.1f}/{max(e):.1f}")

# r0 scan: no turn-on radius fixes both apertures (Perseus shown).
print("\nTurn-on r0 scan (Perseus, fixed-total, S=1): err500/err200 %")
legs,Ra0tot,mult_tot,Vf2=system(6e14,0.13,0.18)
for r0fac in [0.1,0.355,0.5,1.0,1.5,2.0,4.0]:
    b=boosts(legs,Ra0tot,mult_tot,Vf2,r0fac,0.0)
    e=[(b[L["lab"]][2]/L["obs"]-1)*100 for L in legs]
    print(f" r0={r0fac:.3f}Ra0tot: {e[0]:+.1f} / {e[1]:+.1f}")

print("\nReading: aperture-consistent fixed-total profile fixes boost")
print("RATIO direction (obs falls) vs 6007B reuse (pred rises), but")
print("saturated/turn-on forms still overpredict R200. Required")
print("suppression S<1 decreasing outward = excess mass slope")
print("alpha~0.72-0.84, not isothermal alpha=1. Candidate")
print("S=Nenc^-1/4 (alpha~3/4) passes seen-anchor bar; exponent and")
print("r0=0.355Ra0 are settings, not derived. Grade ceiling PARTIAL.")
