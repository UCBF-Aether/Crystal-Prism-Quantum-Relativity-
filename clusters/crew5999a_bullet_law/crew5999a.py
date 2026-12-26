import math
G=4.3009172706e-6; A0=3219.73; BETA=0.887
for name,Mlens,fbar in [("main",1.5e15,0.13),("sub",1.5e14,0.13),("total",1.65e15,0.13)]:
    Mbar=Mlens*fbar; Vf=(G*Mbar*A0)**0.25
    print(name,f"Mbar={Mbar:.3e} Vf={Vf:.0f} km/s lens/bar={1/fbar:.2f}")
    for R in (250,500,1000):
        for r0 in (100,300,1000):
            Vv=Vf*(1-math.exp(-((R/r0)**BETA)))
            Vbar=math.sqrt(G*Mbar/R); V=math.sqrt(Vbar**2+Vv**2); Meff=V**2*R/G
            print(f" R={R} r0={r0} Vbar={Vbar:.0f} Vv={Vv:.0f} V={V:.0f} Meff={Meff:.3e} Meff/Mbar={Meff/Mbar:.2f} Meff/Mlens={Meff/Mlens:.2f}")
# gas lag order: ram pressure decel vs gravity, offset ~ v*t, t~separation/v
v=3000; sep=720; print(f"crossing time Myr={sep*3.086e19/(v*1e3)/3.154e13:.0f}")
