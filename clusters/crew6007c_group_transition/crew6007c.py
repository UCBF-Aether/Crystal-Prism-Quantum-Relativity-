import math, statistics, hashlib, pathlib
# Crew 6007C group-scale vortex transition: thresholds + mass-bin scoring
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10; V=234e3
H0=70e3/Mpc; Om=0.3; FB=0.157
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def R500(M,z): return (3*M/(4*math.pi*500*rho_c(z)))**(1/3)

print("=== THRESHOLDS (z=0 unless noted) ===")
for fb in (0.157,0.10,0.06):
    # T1 R500=Ra0: (3M/(4pi 500 rho))^(2/3)=G fb M/a0 -> M^(1/3)=(3/(4pi500rho))^(2/3)*a0/(G fb)
    M1=((3/(4*math.pi*500*rho_c(0)))**(2/3)*a0/(G*fb))**3
    print(f"fb={fb}: T1/T3 N=1 <=> gbar=a0 (identical, excess=R/Ra0=N) M={M1/Msun:.3e} Msun ({M1/Msun/1e14:.0f}e14)")
# T2 Vf=V: Mbar=V^4/(G a0)
Mbar2=V**4/(G*a0)
print(f"T2 Vf=V=234: Mbar={Mbar2/Msun:.3e} Msun; M500 at fb=.157: {Mbar2/0.157/Msun/1e14:.2f}e14, fb=.08: {Mbar2/0.08/Msun/1e14:.2f}e14")
for z in (0,0.5,1.0):
    fb=0.157; a0e=a0*E(z)
    M1=((3/(4*math.pi*500*rho_c(z)))**(2/3)*a0e/(G*fb))**3
    print(f" z={z}: T1 M={M1/Msun/1e14:.2f}e14 (a0(z)=a0 E(z) leg)")
print("\nScaling table fb_src=0.157, z=0: M14, R500 Mpc, Ra0 Mpc, N=R/Ra0, Vf km/s, excess sqrt(a0/gbar)")
for M14 in (0.1,0.3,1,3,10,30):
    M=M14*1e14*Msun; Mbar=FB*M; R=R500(M,0); Ra=math.sqrt(G*Mbar/a0)
    Vf=(G*Mbar*a0)**0.25; exc=math.sqrt(a0/(G*Mbar/R**2))
    print(f" {M14:5.1f}  R={R/Mpc:.3f} Ra0={Ra/Mpc:.3f} N={R/Ra:.2f} Vf={Vf/1e3:.0f} excess={exc:.2f}")
print("\nT4 galaxy separation vs Ra0 (fs=0.01875, Ngal=Mstar/1e11, sep=R500/Ngal^(1/3))")
for M14 in (0.1,0.3,1,3,10):
    M=M14*1e14*Msun; R=R500(M,0); Ra=math.sqrt(G*FB*M/a0)
    Ng=0.01875*M14*1e14/1e11; sep=R/max(Ng,1)**(1/3)
    print(f" M14={M14}: Ngal={Ng:.1f} sep={sep/Mpc*1000:.0f}kpc Ra0={Ra/Mpc*1000:.0f}kpc sep/Ra0={sep/Ra:.2f}")

# ---- scoring, frozen combined + reservoir weight variants ----
XXL=[("XLSSC001",0.614,2.68,0.106),("XLSSC003",0.836,1.09,0.059),("XLSSC006",0.429,4.09,0.099),
("XLSSC010",0.330,0.725,0.044),("XLSSC011",0.054,0.165,0.010),("XLSSC022",0.293,0.663,0.058),
("XLSSC023",0.328,0.520,0.047),("XLSSC025",0.265,0.969,0.062),("XLSSC027",0.295,0.810,0.047),
("XLSSC029",1.050,2.14,0.098),("XLSSC036",0.492,2.02,0.083),("XLSSC041",0.142,0.486,0.050),
("XLSSC050",0.140,1.75,0.075),("XLSSC052",0.056,0.0619,0.036),("XLSSC054",0.054,0.452,0.040),
("XLSSC055",0.232,0.960,0.045),("XLSSC056",0.348,1.45,0.065),("XLSSC057",0.153,0.705,0.054),
("XLSSC060",0.139,3.69,0.078),("XLSSC061",0.259,0.715,0.063)]
XXL=[(n,z,mg/(10*fg),fg) for n,z,mg,fg in XXL]
XCOP=[("A1644",0.0473,3.48,0.128),("A85",0.0555,5.65,0.150),("A2319",0.0557,7.31,0.189),
("A3266",0.0589,8.80,0.132),("A3158",0.0590,4.26,0.145),("A1795",0.0622,4.63,0.139),
("RXC1825",0.0650,4.08,0.133),("A644",0.0704,5.66,0.132),("A2029",0.0766,8.65,0.141),
("Zw1215",0.0766,7.66,0.106)]
HOLD=[("RXJ1347",0.451,22.20,0.100),("A1763",0.228,16.01,0.212),("CLJ1226",0.890,15.30,0.040),
("A1689",0.183,15.03,0.156),("MACSJ0717",0.548,14.84,0.170),("A773",0.217,10.14,0.116),
("A209",0.206,9.61,0.146),("A2142",0.091,8.78,0.158),("RXCJ0532",0.275,6.55,0.141),
("A383",0.187,5.87,0.121),("A2034",0.113,5.17,0.073),("RXCJ0232",0.284,4.44,0.123)]
def predict(z,M14,fg,w):
    fs=0.015/0.8; M=M14*1e14*Msun; fb=fg+fs
    fg_src=fg+w*max(0.0,FB-fs-fg); fb_src=fg_src+fs; Mbar=fb_src*M
    R=R500(M,z); a0e=a0*E(z); gbar=G*Mbar/R**2; exc=math.sqrt(a0e/gbar)
    Ra=math.sqrt(G*Mbar/a0e); N=max(1.0,R/Ra); conv=fb_src/fb
    scr=conv*(1+exc*(math.sqrt(fg_src)+math.sqrt(N*fs))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0e/gbar); mon=conv*(1+2*(nu-1))
    return 1/fb,scr,mon,N
def score(rows,idx):
    e=[abs(r[idx]-r[4])/r[4]*100 for r in rows]
    return f"n={len(rows)} med={statistics.median(e):.1f} mean={statistics.mean(e):.1f} worst={max(e):.1f}"
ALL=[("XXL",)+r for r in XXL]+[("XCOP",)+r for r in XCOP]+[("HOLD",)+r for r in HOLD]
for w,label in ((1.0,"w=1 frozen combined"),(0.31,"w_lens=0.31"),(0.0,"w=0 no reservoir")):
    rows=[]
    for src,name,z,M14,fg in ALL:
        obs,scr,mon,N=predict(z,M14,fg,w); rows.append((src,name,M14,fg,obs,scr,mon,N))
    print(f"\n=== {label} ===")
    for lo,hi,bl in ((0,1,"M14<1 groups"),(1,3,"1-3 transition"),(3,1e9,">3 clusters")):
        sub=[r for r in rows if lo<=r[2]<hi]
        if sub: print(f" {bl:16s} comb {score(sub,5)} | mondx2 {score(sub,6)} | signed med {statistics.median([(r[5]/r[4]-1)*100 for r in sub]):+.1f}% Nmed={statistics.median([r[7] for r in sub]):.2f}")
    for src in ("XXL","XCOP","HOLD"):
        sub=[r for r in rows if r[0]==src]; print(f" {src:16s} comb {score(sub,5)} | mondx2 {score(sub,6)}")
# correlation signed error vs logM, fgas (XXL, w=1)
rows=[]
for src,name,z,M14,fg in ALL:
    if src!="XXL": continue
    obs,scr,mon,N=predict(z,M14,fg,1.0); rows.append((name,M14,fg,(scr/obs-1)*100,N))
def corr(xs,ys):
    mx,my=statistics.mean(xs),statistics.mean(ys)
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
print("\nXXL signed err corr logM:",round(corr([math.log10(r[1]) for r in rows],[r[3] for r in rows]),3),
      "corr fgas:",round(corr([r[2] for r in rows],[r[3] for r in rows]),3),
      "corr N:",round(corr([r[4] for r in rows],[r[3] for r in rows]),3))
p=pathlib.Path(__file__).with_name("PREREG.md")
print("\nT4 solve sep=Ra0: sep const (Ngal prop M, R prop M^1/3), Ra0 prop sqrt(M)")
for fs in (0.010,0.015,0.01875,0.025):
 for Mg in (5e10,1e11,2e11):
    # sep = R500/(fs*M/Mg)^(1/3); sep^2=G*FB*M/a0 -> solve numeric scan
    lo,hi=1e12,1e17
    for _ in range(80):
        mid=(lo*hi)**0.5; M=mid*Msun; R=R500(M,0); sep=R/max(fs*mid/Mg,1e-9)**(1/3); Ra=math.sqrt(G*FB*M/a0)
        if sep>Ra: lo=mid
        else: hi=mid
    print(f" fs={fs} Mgal={Mg:.0e}: M_trans={(lo*hi)**0.5/1e14:.2f}e14")
print("PREREG sha256",hashlib.sha256(p.read_bytes()).hexdigest())
