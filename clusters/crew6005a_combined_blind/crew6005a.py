import math, statistics, hashlib, pathlib
# Crew 6005A blind-ish new uniform sample, exact 6004C combined frozen.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB=0.157
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
# name,z,M500(1e14),fgas  X-COP: M Ghirardini2019 table via search; fgas Corasaniti2021 Table2/X-COP
SAMPLE=[("A1644",0.0473,3.48,0.128),("A85",0.0555,5.65,0.150),
("A2319",0.0557,7.31,0.189),("A3266",0.0589,8.80,0.132),
("A3158",0.0590,4.26,0.145),("A1795",0.0622,4.63,0.139),
("RXC1825",0.0650,4.08,0.133),("A644",0.0704,5.66,0.132),
("A2029",0.0766,8.65,0.141),("Zw1215",0.0766,7.66,0.106)]
def predict(z,M14,fg,fs):
    M=M14*1e14*Msun; fb=fg+fs; fg_src=max(fg,FB-fs); fb_src=fg_src+fs
    Mbar=fb_src*M; R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3)
    a0eff=a0*E(z); gbar=G*Mbar/R**2; excess=math.sqrt(a0eff/gbar)
    Ra0=math.sqrt(G*Mbar/a0eff); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*fs))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0eff/gbar); mon=conv*(1+2*(nu-1))
    return 1/fb,scr,mon,N
def run(fs_mode):
    rows=[]
    for name,z,M14,fg in SAMPLE:
        if fs_mode=="frozen": fs=0.015/0.8
        else: fs=(0.011*(M14/6)**-0.37*((1+z)/1.9)**0.26)/0.8  # Chiu scaling approx norm at z0.9, /0.8 ICL
        obs,scr,mon,N=predict(z,M14,fg,fs); rows.append((name,z,M14,fg,fs,obs,scr,mon,N))
    return rows
for mode in ("frozen","measured_fstar_sensitivity"):
    rows=run(mode); print(f"\n{mode} n={len(rows)}")
    for label,idx in (("combined",6),("mondx2_same",7)):
        e=[abs(r[idx]-r[5])/r[5]*100 for r in rows]
        print(f" {label:12s} median={statistics.median(e):.1f}% mean={statistics.mean(e):.1f}% worst={max(e):.1f}% wins_vs_control={sum(1 for r in rows if abs(r[6]-r[5])<abs(r[7]-r[5])) if label=='combined' else '-'}")
        print("  signed% "+", ".join(f"{r[0]}:{(r[idx]/r[5]-1)*100:+.1f}" for r in rows))
    for r in rows: print(f" {r[0]:8s} z={r[1]:.3f} M={r[2]:.2f} fg={r[3]:.3f} fs={r[4]:.4f} obs={r[5]:.2f} comb={r[6]:.2f} mondx2={r[7]:.2f} N={r[8]:.2f}")
p=pathlib.Path(__file__).with_name("PREREG.md")
print("\nPREREG sha256",hashlib.sha256(p.read_bytes()).hexdigest())
print("Bar median<=15 mean<=15 worst<=25 and beat control median+mean")
