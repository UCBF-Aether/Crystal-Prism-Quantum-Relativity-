import math, statistics, hashlib, pathlib
# Crew 6007A reservoir suppression low fgas/group. Diagnostic seen+XXL.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB=0.157; FS=0.015/0.8
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
SEEN=[("RX-J1347",0.451,22.20,0.100),("ABELL-1763",0.228,16.01,0.212),
("CL-J1226",0.890,15.30,0.040),("ABELL-1689",0.183,15.03,0.156),
("MACS-J0717",0.548,14.84,0.170),("ABELL-773",0.217,10.14,0.116),
("ABELL-209",0.206,9.61,0.146),("ABELL-2142",0.091,8.78,0.158),
("RXC-J0532",0.275,6.55,0.141),("ABELL-383",0.187,5.87,0.121),
("ABELL-2034",0.113,5.17,0.073),("RXC-J0232",0.284,4.44,0.123)]
XXL_RAW=[("XLSSC001",0.614,2.68,0.106),("XLSSC003",0.836,1.09,0.059),
("XLSSC006",0.429,4.09,0.099),("XLSSC010",0.330,0.725,0.044),
("XLSSC011",0.054,0.165,0.010),("XLSSC022",0.293,0.663,0.058),
("XLSSC023",0.328,0.520,0.047),("XLSSC025",0.265,0.969,0.062),
("XLSSC027",0.295,0.810,0.047),("XLSSC029",1.050,2.14,0.098),
("XLSSC036",0.492,2.02,0.083),("XLSSC041",0.142,0.486,0.050),
("XLSSC050",0.140,1.75,0.075),("XLSSC052",0.056,0.0619,0.036),
("XLSSC054",0.054,0.452,0.040),("XLSSC055",0.232,0.960,0.045),
("XLSSC056",0.348,1.45,0.065),("XLSSC057",0.153,0.705,0.054),
("XLSSC060",0.139,3.69,0.078),("XLSSC061",0.259,0.715,0.063)]
XXL=[(n,z,mg/(10*fg),fg) for n,z,mg,fg in XXL_RAW]
def weight(kind,M14,fg):
    fb=fg+FS; fret=min(1.0,fb/FB)
    return {"w1":1.0,"A_kernel":0.31,"B_retained":0.31*fret,
      "C_mass":0.31*min(1.0,M14/3.0),
      "D_shell":1-math.sqrt(max(0.0,1-fret*fret)),
      "E_dyn0":0.0,
      "F_retained2":0.31*fret*fret}[kind]
def predict(z,M14,fg,kind):
    M=M14*1e14*Msun; fb=fg+FS; w=weight(kind,M14,fg)
    fg_src=fg+w*max(0.0,FB-FS-fg); fb_src=fg_src+FS; Mbar=fb_src*M
    R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3); a0e=a0*E(z)
    gbar=G*Mbar/R**2; excess=math.sqrt(a0e/gbar)
    Ra0=math.sqrt(G*Mbar/a0e); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*FS))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0e/gbar); mon=conv*(1+2*(nu-1))
    return 1/fb,scr,mon,w
def fmt(e): return f"{statistics.median(e):.1f}/{statistics.mean(e):.1f}/{max(e):.1f}"
for kind in ("w1","A_kernel","B_retained","C_mass","D_shell","E_dyn0","F_retained2"):
    print(f"\n{kind}")
    for label,sample in (("seen12",SEEN),("XXL20",XXL)):
        rows=[predict(z,m,fg,kind) for _,z,m,fg in sample]
        for nm,idx in (("screened",1),("mondx2",2)):
            e=[abs(r[idx]-r[0])/r[0]*100 for r in rows]
            s=[(r[idx]/r[0]-1)*100 for r in rows]
            print(f" {label} {nm:8s} med/mean/worst={fmt(e)} signed_med={statistics.median(s):+.1f}")
        print("  w range",f"{min(r[3] for r in rows):.3f}-{max(r[3] for r in rows):.3f}")
print("\nPREREG sha256",hashlib.sha256(pathlib.Path(__file__).with_name('PREREG.md').read_bytes()).hexdigest())
print("Diagnostic only: both samples seen. Freeze for future blind, no blind claim.")
