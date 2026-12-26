import math
# Crew 6003C cluster profile shape: screened vortex vs NFW vs MOND.
# Units kpc, Msun, km/s. G_astro, a0 scaffold (3219.73 (km/s)^2/kpc).
G=4.3009172706e-6; A0=3219.73; BETA=0.887; A0_MOND=3703.0  # 1.2e-10 SI
# Bullet main (5999A): Mlens~1.5e15, fbar=0.13. Fractions split from 6002B
# sample row fg=0.112 fs=0.020 (fb=0.132) rescaled to fbar=0.13 proportions.
Mlens=1.5e15; fbar=0.13; Mbar=fbar*Mlens
fg,fs=0.112,0.020; fb=fg+fs
Ra0=math.sqrt(G*Mbar/A0)
R500=1748.0  # 6002B sample Bullet R500 kpc (total system; scale reference)
N=max(1.0,R500/Ra0)
mult=(math.sqrt(fg)+math.sqrt(N*fs))/math.sqrt(fb)  # excess multiplier, 6002B d=1
Vf2=math.sqrt(G*Mbar*A0)  # Vf^2 single vortex
print(f"Bullet main Mbar={Mbar:.3e} Ra0={Ra0:.0f}kpc N_eff={N:.2f} screened excess mult={mult:.3f}")
print(f"Vf single={math.sqrt(Vf2):.0f} km/s  Vf screened(eff)={math.sqrt(mult*Vf2):.0f} km/s")
def meff_vortex(R,r0,m):
    turn=(1-math.exp(-((R/r0)**BETA)))**2
    return Mbar + m*Vf2*turn*R/G
def meff_mond(R):
    gbar=G*Mbar/R**2; y=gbar/A0_MOND
    nu=0.5+math.sqrt(0.25+1.0/y)
    return nu*gbar*R**2/G
def meff_nfw(R,c=4.0,M200=1.5e15,R200=2000.0):
    # 3D enclosed, fitted-halo shape control (not a prediction)
    x=c*R/R200
    f=lambda t: math.log(1+t)-t/(1+t)
    return M200*f(x)/f(c)
Rs=[100,250,500,1000,1500,2000]
print("\n R(kpc)  single(r0=Ra0) screened(r0=Ra0) screened(r0=300) screened(r0=100)   MOND      NFWc4   [1e14 Msun]")
tab={}
for R in Rs:
    vals=dict(single=meff_vortex(R,Ra0,1.0),scr=meff_vortex(R,Ra0,mult),
              scr300=meff_vortex(R,300,mult),scr100=meff_vortex(R,100,mult),
              mond=meff_mond(R),nfw=meff_nfw(R))
    tab[R]=vals
    print(f"{R:6d} "+" ".join(f"{vals[k]/1e14:14.2f}" for k in
          ['single','scr','scr300','scr100','mond','nfw']))
obs250=2.8e14; obs250e=0.2e14
print(f"\nObserved projected M(<250kpc) main = 2.8+-0.2e14 (Bradac+2006 via Paraficz+2012)")
for k in ['single','scr','scr300','scr100','mond','nfw']:
    v=tab[250][k]; print(f" {k:7s} M250={v/1e14:.2f}e14 err={(v/obs250-1)*100:+.1f}%  ({(v-obs250)/obs250e:+.1f} sigma, proj-vs-3D caveat)")
print("\nShape ratios M1000/M250 and log-slope 250->1000:")
for k in ['single','scr','scr300','scr100','mond','nfw']:
    r=tab[1000][k]/tab[250][k]
    print(f" {k:7s} ratio={r:.2f} slope={math.log(r)/math.log(4):.2f}  M500/M250={tab[500][k]/tab[250][k]:.2f}")
print("\nBullet profile factor (5999A revisited): Meff/Mlens_total(1.5e15)")
for R in [250,500,1000]:
    print(f" R={R}: single={tab[R]['single']/Mlens:.2f} screened(Ra0)={tab[R]['scr']/Mlens:.2f} "
          f"screened(100)={tab[R]['scr100']/Mlens:.2f} MOND={tab[R]['mond']/Mlens:.2f} NFW={tab[R]['nfw']/Mlens:.2f}")
print(" Note: Mlens_total is whole-system scale, NOT aperture mass; factor~3 at")
print(" R=1000 in 5999A conflated aperture profile with total mass (6001B).")
# Asymptotic shape: vortex/MOND Meff ~ R (isothermal), NFW ~ ln R.
print("\nAsymptotic: vortex & MOND Meff grows ~linear in R (flat Vf); NFW ~ln R.")
for R in [2000,4000]:
    print(f" R={R}: screened={meff_vortex(R,Ra0,mult)/1e14:.1f}e14 MOND={meff_mond(R)/1e14:.1f}e14 NFW={meff_nfw(R)/1e14:.1f}e14")
# Required r0 to hit obs250 exactly (diagnostic inversion, not a fit claim)
lo,hi=10.0,5000.0
for _ in range(80):
    mid=(lo+hi)/2
    if meff_vortex(250,mid,mult)>obs250: lo=mid
    else: hi=mid
print(f"\nr0 required for screened M250=obs exactly: {(lo+hi)/2:.0f} kpc (vs Ra0={Ra0:.0f})")
print("Prediction: screened profile is isothermal-like, M(<R) ratio")
print(f" M1000/M250={tab[1000]['scr']/tab[250]['scr']:.2f} (r0=Ra0), boost rising with R;")
print(" NFW ratio is smaller. Uniform weak-lensing profile to 1Mpc on merging")
print(" sample discriminates: ratio <2.0 kills r0=Ra0 screened shape;")
print(" ratio >3.5 kills NFW c=4 shape control.")

print("\nNFW shape degeneracy (normalize at 250, vary scale radius rs):")
f=lambda t: math.log(1+t)-t/(1+t)
for rs in [125,250,500,1000]:
    print(f" rs={rs}kpc M1000/M250={f(1000/rs)/f(250/rs):.2f}")
print(" Concentrated NFW (rs~125) mimics screened ratio 2.86: shape alone")
print(" does not separate screened vortex from fitted halo. Amplitude+offset")
print(" +profile jointly required (6001A/6002B).")
print("\nBaryon-extent sensitivity: point-Mbar assumption inflates inner Meff.")
for Rc in [0,200,400]:
    frac=1.0 if Rc==0 else 250/(250+Rc)
    print(f" core Rc={Rc}kpc Mbar(<250)/Mbar={frac:.2f} -> inner Meff lower, M250 err worse")
print("CORRECTED prediction: screened(r0=Ra0) M1000/M250=2.86, MOND 2.17,")
print(" NFW rs500 5.99 / rs125 3.03. Ratio <2.0 kills screened-Ra0 shape;")
print(" ratio ~2.9 with M250 matching screened amplitude supports it over")
print(" MOND; fitted concentrated NFW remains degenerate on shape alone.")
