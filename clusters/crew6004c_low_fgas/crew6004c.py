import math, statistics
# Crew 6004C low-fgas cluster class (CL-J1226.9+3332 mechanism, no tuning).
# Seen sample (6003B holdout 12) reused: mechanisms are UNIFORM rules applied
# to all 12, constants from outside literature/theory, none fitted per cluster.
# Disclosure: candidate mechanisms chosen after seeing 6003B worst case.
# Bar: median<=15 mean<=15 worst<=25 AND beat MONDx2 given same mechanism.
# Mechanisms:
#  base      screened d=1, fstar=0.015 (6003B reproduction)
#  a0z       a0(z)=a0*E(z)  [a0~cH/2pi relation, Crew 5989B candidate]
#  reservoir source gas at least cosmic: fg_src=max(fg, fb_cosmic-fstar),
#            fb_cosmic=0.157 (Planck Omega_b/Omega_m approx); pred converted
#            to per-measured-baryon units. Missing gas beyond R500 sources.
#  icl       fstar_eff=fstar/0.8 (ICL ~20% of total stellar light, Euclid Q1
#            / HSC ~24%); obs boost recomputed with same fstar_eff.
#  combined  a0z + reservoir + icl
# Audit sensitivity (NOT primary): CL-J1226 literature M500=5.96e14,
# fgas(R500)=0.146 (NIKA 2015) vs scored inputs 15.30e14 / 0.040.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB_COSMIC=0.157; FSTAR=0.015
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def score(e): return statistics.median(e),statistics.mean(e),max(e)
def fmt(t): return f"median={t[0]:.1f}% mean={t[1]:.1f}% worst={t[2]:.1f}%"
HOLDOUT=[
 ("RX-J1347.5-1145",0.451,22.20,0.100),("ABELL-1763",0.228,16.01,0.212),
 ("CL-J1226.9+3332",0.890,15.30,0.040),("ABELL-1689",0.183,15.03,0.156),
 ("MACS-J0717.5+3745",0.548,14.84,0.170),("ABELL-773",0.217,10.14,0.116),
 ("ABELL-209",0.206,9.61,0.146),("ABELL-2142",0.091,8.78,0.158),
 ("RXC-J0532.9-3701",0.275,6.55,0.141),("ABELL-383",0.187,5.87,0.121),
 ("ABELL-2034",0.113,5.17,0.073),("RXC-J0232.2-4420",0.284,4.44,0.123)]

def predict(z,M14,fg,fs,a0eff,fg_src=None):
    """Return obs boost, screened pred, MONDx2 pred (per measured baryon)."""
    M=M14*1e14*Msun; fb=fg+fs
    if fg_src is None: fg_src=fg
    fb_src=fg_src+fs; Mbar_src=fb_src*M
    R=((3*M/(4*math.pi*500*rho_c(z)))**(1/3)); Rm=R
    gbar=G*Mbar_src/Rm**2; excess=math.sqrt(a0eff/gbar)
    Ra0=math.sqrt(G*Mbar_src/a0eff); N=max(1.0,R/Ra0)
    conv=fb_src/fb
    screened=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*fs))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0eff/gbar)
    mondx2=conv*(1+2*(nu-1))
    return 1/fb, screened, mondx2, N

def run(mech):
    rows=[]
    for name,z,M14,fg in HOLDOUT:
        fs=FSTAR/0.8 if mech in ("icl","combined") else FSTAR
        a0eff=a0*E(z) if mech in ("a0z","combined") else a0
        fg_src=max(fg,FB_COSMIC-fs) if mech in ("reservoir","combined") else None
        obs,scr,mon,N=predict(z,M14,fg,fs,a0eff,fg_src)
        rows.append((name,z,fg,obs,scr,mon,N))
    return rows

for mech in ("base","a0z","reservoir","icl","combined"):
    rows=run(mech)
    print(f"\n{mech.upper()} n=12 uniform, no per-cluster tuning")
    for k,idx in (("screened",4),("mondx2",5)):
        e=[abs(r[idx]-r[3])/r[3]*100 for r in rows]
        print(f" {k:9s} {fmt(score(e))} signed%="+
              ",".join(f"{(r[idx]/r[3]-1)*100:+.0f}" for r in rows))
    cl=[r for r in rows if "1226" in r[0]][0]
    print(f" CL-J1226 obs={cl[3]:.2f} screened={cl[4]:.2f} mondx2={cl[5]:.2f} "
          f"screened_err={(cl[4]/cl[3]-1)*100:+.1f}%")
    low=[r for r in rows if r[2]<0.09]
    print(" low-fgas (<0.09): "+", ".join(
        f"{r[0]} fg={r[2]:.3f} err={(r[4]/r[3]-1)*100:+.0f}%" for r in low))

# Required-factor analysis for CL-J1226 at scored inputs (diagnostic)
name,z,M14,fg=HOLDOUT[2]
obs,scr,mon,N=predict(z,M14,fg,FSTAR,a0)
print(f"\nCL required: excess multiplier={(obs-1)/(scr-1):.2f}, "
      f"a0 multiplier={((obs-1)/(scr-1))**2:.2f} (E(z)={E(z):.3f})")
for fg_try in [x/1000 for x in range(40,301,5)]:
    o,s,m,_=predict(z,M14,fg_try,FSTAR,a0)
    if abs(s-o)/o<0.02:
        print(f" fgas={fg_try:.3f} would give obs={o:.2f} screened={s:.2f}"); break

# Audit sensitivity: literature-consistent CL inputs, same frozen model.
# NIKA+2015: M500=5.96e14 Msun, fgas(R500)=0.146. Maughan+2007: M500~5.2e14.
print("\nAUDIT sensitivity (single-cluster literature inputs, not primary score)")
for M14a,fga,label in [(15.30,0.040,"scored inputs"),(5.96,0.146,"NIKA15"),
                       (5.20,0.146,"Maughan07 M + NIKA fg"),(15.30,0.146,"scored M + NIKA fg"),
                       (5.96,0.040,"NIKA M + scored fg")]:
    o,s,m,N=predict(z,M14a,fga,FSTAR,a0)
    print(f" {label:26s} M500={M14a:5.2f}e14 fg={fga:.3f} obs={o:5.2f} "
          f"screened={s:5.2f} err={(s/o-1)*100:+.1f}% mondx2={m:5.2f}")
print("\nBar: median<=15 mean<=15 worst<=25 and beat same-mechanism MONDx2.")
print("Grade ceiling PARTIAL: seen sample, mechanisms post-hoc candidates.")
