import math, statistics, hashlib, pathlib
# Crew 6006A: frozen combined model, XXL-100-GC Eckert+2016 Table A.1
# WL-calibrated M-T masses (not direct WL per cluster) - disclosed deviation.
# First 20 clusters sorted by name per PREREG; M500 = Mgas/fgas from table.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB=0.157
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
# name,z,Mgas(1e13 Msun),fgas  Eckert+2016 XXL XIII Table A.1
SAMPLE=[("XLSSC001",0.614,2.68,0.106),("XLSSC003",0.836,1.09,0.059),
("XLSSC006",0.429,4.09,0.099),("XLSSC010",0.330,0.725,0.044),
("XLSSC011",0.054,0.165,0.010),("XLSSC022",0.293,0.663,0.058),
("XLSSC023",0.328,0.520,0.047),("XLSSC025",0.265,0.969,0.062),
("XLSSC027",0.295,0.810,0.047),("XLSSC029",1.050,2.14,0.098),
("XLSSC036",0.492,2.02,0.083),("XLSSC041",0.142,0.486,0.050),
("XLSSC050",0.140,1.75,0.075),("XLSSC052",0.056,0.0619,0.036),
("XLSSC054",0.054,0.452,0.040),("XLSSC055",0.232,0.960,0.045),
("XLSSC056",0.348,1.45,0.065),("XLSSC057",0.153,0.705,0.054),
("XLSSC060",0.139,3.69,0.078),("XLSSC061",0.259,0.715,0.063)]
def predict(z,M14,fg,fs):
    M=M14*1e14*Msun; fb=fg+fs; fg_src=max(fg,FB-fs); fb_src=fg_src+fs
    Mbar=fb_src*M; R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3)
    a0eff=a0*E(z); gbar=G*Mbar/R**2; excess=math.sqrt(a0eff/gbar)
    Ra0=math.sqrt(G*Mbar/a0eff); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*fs))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0eff/gbar); mon=conv*(1+2*(nu-1))
    return 1/fb,scr,mon,N
def run(mode):
    rows=[]
    for name,z,mg13,fg in SAMPLE:
        M14=(mg13*10)/fg/10  # Mgas(1e13)/fgas -> 1e13 units; /10 -> 1e14
        M14=mg13/(10*fg)
        fs=0.015/0.8 if mode=="frozen" else (0.011*(M14/6)**-0.37*((1+z)/1.9)**0.26)/0.8
        obs,scr,mon,N=predict(z,M14,fg,fs); rows.append((name,z,M14,fg,fs,obs,scr,mon,N))
    return rows
for mode in ("frozen","measured_fstar_sensitivity"):
    rows=run(mode); print(f"\n{mode} n={len(rows)} z={min(r[1] for r in rows)}-{max(r[1] for r in rows)}")
    for label,idx in (("combined",6),("mondx2_same",7)):
        e=[abs(r[idx]-r[5])/r[5]*100 for r in rows]
        print(f" {label:12s} median={statistics.median(e):.1f}% mean={statistics.mean(e):.1f}% worst={max(e):.1f}%")
        print("  signed% "+", ".join(f"{r[0]}:{(r[idx]/r[5]-1)*100:+.1f}" for r in rows))
    print(" wins_vs_control",sum(1 for r in rows if abs(r[6]-r[5])<abs(r[7]-r[5])),"/",len(rows))
    for r in rows: print(f" {r[0]:9s} z={r[1]:.3f} M14={r[2]:.3f} fg={r[3]:.3f} obs={r[5]:.2f} comb={r[6]:.2f} mondx2={r[7]:.2f} N={r[8]:.2f}")
p=pathlib.Path(__file__).with_name("PREREG.md")
print("\nPREREG sha256",hashlib.sha256(p.read_bytes()).hexdigest())
print("Bar median<=15 mean<=15 worst<=25 and beat control median+mean")
