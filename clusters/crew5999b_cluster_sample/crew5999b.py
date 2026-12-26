import math, statistics
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
rho_c=9.2e-27 # approx z~0.3, kg/m3, only for R500 estimate where not given
# name, Mtot(1e14 Msun), fgas, fstar, R500 Mpc or None, source note
S=[
 ("Bullet 1E0657-56",15.2,0.112,0.020,None,"M500 sum Springel&Farrar sim masses; fgas=0.7*0.16 Afshordi via SF08; fstar assumed 0.02"),
 ("MACS J0025.4-1222",5.0,0.09,0.010,None,"Bradac+08 fgas/fstar; M approx 2x2.5e14 subclusters"),
 ("El Gordo ACT-CL J0102-4915",11.7,0.133,0.010,None,"Menanteau+12 M500c,fgas,fstar<0.01"),
 ("Abell 2744 Pandora",17.6,0.20,0.05,1.65,"Ebeling+10 M500/R500; NASA/Merten fractions approx, aperture mismatch flagged"),
 ("Musket Ball DLSCL J0916",4.8,0.12,0.02,None,"Dawson thesis mass; 86/12/2 composition"),
 ("Abell 520 Train Wreck",10.0,0.15,0.01,None,"Mahdavi+07 fgas~0.15, rich 1e15; fstar<0.01 generic"),
 ("Sausage CIZA J2242.8+5301",20.8,0.14,0.02,None,"Jee+15 M200~2.08e15 used as Mtot proxy; sim fgas=0.14"),
]
rows=[]
for name,M14,fg,fs,R,src in S:
    M=M14*1e14*Msun; fb=fg+fs; Mbar=fb*M
    if R is None: R=((3*M/(4*math.pi*500*rho_c))**(1/3))/Mpc
    Rm=R*Mpc
    obs=1/fb
    gbar=G*Mbar/Rm**2; x=gbar/a0
    mond=0.5+math.sqrt(0.25+1/x)
    Vf=(G*Mbar*a0)**0.25
    vortex=1+Vf**2*Rm/(G*Mbar)  # asymptotic turn-on=1, upper envelope
    rows.append((name,M14,fb,R,obs,mond,vortex,Vf/1000,gbar/a0,src))
    print(f"{name:28s} Mtot={M14:5.1f}e14 fb={fb:.3f} R500={R:.2f}Mpc obsBoost={obs:.2f} MOND={mond:.2f} VortexAsym={vortex:.2f} Vf={Vf/1000:.0f}km/s gbar/a0={x:.2f}")
for label,idx in [("baryons-only",None),("MOND simple-nu",5),("Vortex asymptotic",6),("NFW fitted halo",4)]:
    errs=[]
    for r in rows:
        pred=1.0 if idx is None else r[idx]
        errs.append(abs(pred-r[4])/r[4]*100)
    print(f"{label:18s} median={statistics.median(errs):.1f}% mean={statistics.mean(errs):.1f}% worst={max(errs):.1f}%  errs="+",".join(f"{e:.0f}" for e in errs))
print("NFW note: pred=obs by construction, halo mass fitted per cluster; not a prediction.")
print("Vortex note: asymptotic turn-on factor=1; finite r0 turn-on only lowers boost, worsening underprediction if below obs.")
print("\nSensitivity: exclude A2744 (aperture-mismatched fractions)")
sub=[r for r in rows if "2744" not in r[0]]
for label,idx in [("MOND",5),("Vortex",6)]:
    e=[abs(r[idx]-r[4])/r[4]*100 for r in sub]
    print(label, f"median={statistics.median(e):.1f}% mean={statistics.mean(e):.1f}%")
print("All vortex/MOND boosts underpredict obs in every cluster:", all(r[6]<r[4] and r[5]<r[4] for r in rows))
