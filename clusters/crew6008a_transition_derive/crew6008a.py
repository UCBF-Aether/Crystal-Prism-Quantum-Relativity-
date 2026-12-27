import math, hashlib, pathlib
# Crew 6008A: transition from galaxy LF separation + coherence/field eq
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def R500(M,z=0.0): return (3*M/(4*math.pi*500*rho_c(z)))**(1/3)
def Ra0(M,fb=0.157,z=0.0): return math.sqrt(G*fb*M/(a0*E(z)))  # a0(z) leg as in 6007C T1 note; z=0 default
def fstar_chiu(M14,z=0.0): return 0.011*(M14/6.0)**-0.37*(1+z)**0.26

# Schechter moments by log-grid integration: dN/dm=(A/Mch) x^alpha e^-x, x=m/Mch
def I(alpha,k,xmin=0.0):
    # int_xmin^inf x^(alpha+k) e^-x dx ; xmin=0 -> Gamma(alpha+k+1) if >-1
    if xmin==0.0 and alpha+k+1>0: return math.gamma(alpha+k+1)
    lo=math.log(max(xmin,1e-12)); hi=math.log(200.0); n=4000; s=0.0
    for i in range(n+1):
        lx=lo+(hi-lo)*i/n; x=math.exp(lx)
        f=x**(alpha+k+1)*math.exp(-x)  # dx = x dlx
        s+=f*(0.5 if i in (0,n) else 1.0)
    return s*(hi-lo)/n

_cache={}
def lf_stats(alpha,Mch):
    if (alpha,Mch) in _cache: return _cache[(alpha,Mch)]
    # per unit Mstar_tot/Mch: A = Mstar_tot/(Mch*Gamma(alpha+2))
    g2=math.gamma(alpha+2)
    out={}
    for thr in (1e9,1e10,0.1*Mch,Mch):
        out[f"N>{thr:.3g}"]=I(alpha,0,thr/Mch)/g2      # N / (Mstar_tot/Mch)
        out[f"massfrac>{thr:.3g}"]=I(alpha,1,thr/Mch)/g2
    # sqrt-sum effective number and mass
    out["N_sqrt_per"]= (math.gamma(alpha+1.5)/g2)**2   # N_sqrt/(Mstar_tot/Mch)
    out["m_eff_sqrt"]=Mch/out["N_sqrt_per"]
    out["m_massweighted"]=Mch*math.gamma(alpha+3)/g2
    out["m_number_mean>1e10"]=Mch*I(alpha,1,1e10/Mch)/I(alpha,0,1e10/Mch)
    # sum m^(3/2) moment for percolation: sum m^1.5 = A*Mch^1.5*Gamma(alpha+2.5)
    out["sum_m32_per"]=math.gamma(alpha+2.5)/g2
    _cache[(alpha,Mch)]=out; return out

print("=== 1. LF moments (cluster SMF alpha=-1.09 Mch=1.23e11) ===")
st=lf_stats(-1.09,1.23e11)
for k,v in st.items(): print(f" {k}: {v:.4g}")
print(" field alpha=-1.155 Mch=6.7e10: m_eff_sqrt=%.3g m_massw=%.3g"%(
    lf_stats(-1.155,6.7e10)["m_eff_sqrt"],lf_stats(-1.155,6.7e10)["m_massweighted"]))

# separation definitions: N = C * Mstar_tot/Mch, sep = pref * R500/N^(1/3)
def sep_kpc(M14,alpha,Mch,fs_mode,definition,z=0.0):
    M=M14*1e14*Msun; fs=0.01875 if fs_mode=="fixed" else fstar_chiu(M14,z)
    s=lf_stats(alpha,Mch); Mt=fs*M14*1e14
    if definition.startswith("N>"): C=s[definition]
    elif definition=="N_sqrt": C=s["N_sqrt_per"]
    elif definition=="N_massw": C=Mch/s["m_massweighted"]
    N=max(C*Mt/Mch,1e-9)
    return R500(M,z)/N**(1/3)/Mpc*1000, N, fs

def solve_Mtrans(alpha,Mch,fs_mode,definition,pref=1.0,fb=0.157,z=0.0):
    lo,hi=1e-3,1e4  # M14
    def ratio(M14):
        sep,_,_=sep_kpc(M14,alpha,Mch,fs_mode,definition,z)
        return pref*sep/(Ra0(M14*1e14*Msun,fb,z)/Mpc*1000)
    if ratio(lo)<1 or ratio(hi)>1: return None
    for _ in range(80):
        mid=(lo*hi)**0.5
        if ratio(mid)>1: lo=mid
        else: hi=mid
    return (lo*hi)**0.5

print("\n=== 2. M_trans (1e14 Msun) sep=Ra0 by definition, alpha=-1.09 Mch=1.23e11 z=0 ===")
for fs_mode in ("fixed","chiu"):
    for d in ("N>1e+09","N>1e+10","N_sqrt","N_massw"):
        print(f" fs={fs_mode:5s} {d:9s} cell: {solve_Mtrans(-1.09,1.23e11,fs_mode,d)}"
              f"  NN(0.554): {solve_Mtrans(-1.09,1.23e11,fs_mode,d,pref=0.554)}")
    # thresholds 0.1Mch / Mch keys
    for thr in (0.1*1.23e11,1.23e11):
        d=f"N>{thr:.3g}"
        print(f" fs={fs_mode:5s} {d:9s} cell: {solve_Mtrans(-1.09,1.23e11,fs_mode,d)}")
print("\n sensitivity N_sqrt cell, chiu fs:")
for alpha in (-1.3,-1.09,-0.9):
    for Mch in (6.7e10,1.0e11,1.23e11):
        print(f"  alpha={alpha} Mch={Mch:.2g}: M_trans={solve_Mtrans(alpha,Mch,'chiu','N_sqrt'):.2f}e14"
              f" fixed-fs={solve_Mtrans(alpha,Mch,'fixed','N_sqrt'):.2f}e14")
for fb in (0.11,0.157):
    print(f"  fb={fb}: M_trans(N_sqrt,chiu)={solve_Mtrans(-1.09,1.23e11,'chiu','N_sqrt',fb=fb):.2f}e14")
for z in (0.0,0.5,1.0):
    print(f"  z={z}: M_trans(N_sqrt,chiu)={solve_Mtrans(-1.09,1.23e11,'chiu','N_sqrt',z=z):.2f}e14")

print("\n sep/Ra0 table (N_sqrt, chiu fs, z=0): M14 sep_kpc Ra0_kpc ratio N_sqrt fs")
for M14 in (0.3,1,3,10):
    sep,N,fs=sep_kpc(M14,-1.09,1.23e11,"chiu","N_sqrt")
    print(f"  {M14}: {sep:.0f} {Ra0(M14*1e14*Msun)/Mpc*1000:.0f} {sep/(Ra0(M14*1e14*Msun)/Mpc*1000):.2f} N={N:.1f} fs={fs:.4f}")

print("\n=== 3. Field-eq criteria (no coherence premise) ===")
# (a) percolation filling factor sum (r_a,i/R500)^3, m_bar=m_star/0.8 upper, m_star lower
for M14 in (0.3,1,3,10):
    M=M14*1e14*Msun; R=R500(M); fs=fstar_chiu(M14); Mt=fs*M14*1e14
    s=lf_stats(-1.09,1.23e11)
    for label,conv in (("mstar",1.0),("mstar/0.8",1/0.8)):
        # sum r_a^3 = (G/a0)^1.5 * sum m_bar^1.5 ; sum m^1.5 = Mt*sqrt(Mch)*sum_m32_per (Msun^1.5)
        summ32=Mt*math.sqrt(1.23e11)*s["sum_m32_per"]*conv**1.5
        f=(G/a0)**1.5*summ32*Msun**1.5/R**3
        print(f"  M14={M14} {label}: filling f={f:.2e} (percolation ~0.29)")
# (b) two-source dimensionless separation d/r_a,gal for m_eff galaxy
m_eff=st["m_eff_sqrt"]; ra_gal=math.sqrt(G*(m_eff/0.8)*Msun/a0)/Mpc*1000
print(f" r_a(m_eff/0.8={m_eff/0.8:.3g} Msun)={ra_gal:.1f} kpc; sep(N_sqrt) 200-300kpc => d/r_a,gal ~ {250/ra_gal:.0f} >>1 at all M")
# (c) background field
for M14 in (0.3,1,3,10):
    M=M14*1e14*Msun; R=R500(M); gbar=G*0.157*M/R**2
    print(f"  M14={M14}: gbar/a0={gbar/a0:.3f}  N_eff=R/Ra0={R/Ra0(M):.2f}")
# scaling exponents
print("\n scaling: sep ~ M^(1/3-(1-0.37)/3)=M^0.123 (chiu fs), Ra0~M^0.5 => ratio~M^-0.377 smooth, no step")
print(" percolation f ~ Mstar_tot/R500^3 ~ M^-0.37 (chiu) or M^0 (fixed fs): falls/flat with M, wrong sign for merging at high M")
print("\n equivalence: sep=Ra0 <=> N_gal=(R500/Ra0)^3=N_eff^3 <=> 1 galaxy per Ra0^3 cell")
for M14 in (1,3,10):
    sep,N,fs=sep_kpc(M14,-1.09,1.23e11,"chiu","N_sqrt"); M=M14*1e14*Msun
    print(f"  M14={M14}: N_sqrt={N:.1f} N_eff^3={(R500(M)/Ra0(M))**3:.1f}")
p=pathlib.Path(__file__).with_name("PREREG.md")
print("\nPREREG sha256",hashlib.sha256(p.read_bytes()).hexdigest())
