import math, statistics, hashlib, pathlib
# Crew 6008B frozen model B blind score, LoCuSS Mulroy+2019 direct WL.
# PREREG hashed before Table2 extraction. Score once, no tuning.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; a0=1.043442e-10
H0=70e3/Mpc; Om=0.3; FB=0.157; FS=0.01875
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
# name, z, MWL M500 [1e14 Msun] Table1, Mgas(<r500,WL) [1e14] Table2
# Excluded seen overlap: Abell0209, Abell0773, Abell1689, Abell1763.
DATA=[("Abell2697",0.2320,6.61,0.90),("Abell0068",0.2546,6.82,0.80),
("Abell0115",0.1971,5.39,0.87),("Abell0141",0.2300,4.56,0.60),
("Abell0267",0.2300,5.60,0.70),("Abell0291",0.1960,4.46,0.47),
("Abell0521",0.2475,5.39,1.08),("Abell0586",0.1710,7.21,0.73),
("Abell0611",0.2880,9.11,0.69),("Abell0697",0.2820,7.71,1.22),
("ZwCl0857",0.2347,2.07,0.34),("Abell0750",0.1630,6.15,0.55),
("Abell0781",0.2984,4.75,0.74),("ZwCl0949",0.2140,4.97,0.40),
("Abell0907",0.1669,11.52,0.93),("Abell0963",0.2050,6.96,0.80),
("ZwCl1021",0.2906,5.32,0.95),("Abell1423",0.2130,4.44,0.62),
("Abell1451",0.1992,8.17,1.02),("ZwCl1231",0.2290,4.61,0.69),
("Abell1682",0.2260,8.52,0.84),("Abell1835",0.2528,10.97,1.43),
("Abell1914",0.1712,7.83,1.11),("ZwCl1454",0.2578,3.74,0.54),
("Abell2009",0.1530,6.39,0.69),("RXCJ1504",0.2153,6.54,1.06),
("Abell2111",0.2290,5.09,0.68),("Abell2204",0.1524,9.92,1.23),
("Abell2219",0.2281,8.65,1.68),("RXJ1720",0.1640,4.94,0.71),
("Abell2261",0.2240,10.75,1.23),("RXCJ2102",0.1880,3.71,0.46),
("RXJ2129",0.2350,3.46,0.67),("Abell2390",0.2329,10.53,1.66),
("Abell2537",0.2966,8.57,0.83),("Abell2552",0.2998,7.16,1.00),
("Abell2631",0.2779,5.61,0.97)]
def predict(z,M14,fg):
    M=M14*1e14*Msun; fb=fg+FS
    w=0.31*min(1.0,fb/FB)  # model B frozen
    fg_src=fg+w*max(0.0,FB-FS-fg); fb_src=fg_src+FS; Mbar=fb_src*M
    R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3); a0e=a0*E(z)
    gbar=G*Mbar/R**2; excess=math.sqrt(a0e/gbar)
    Ra0=math.sqrt(G*Mbar/a0e); N=max(1.0,R/Ra0); conv=fb_src/fb
    scr=conv*(1+excess*(math.sqrt(fg_src)+math.sqrt(N*FS))/math.sqrt(fb_src))
    nu=0.5+math.sqrt(0.25+a0e/gbar); mon=conv*(1+2*(nu-1))
    return 1/fb,scr,mon,w
rows=[]
for name,z,m14,mgas in DATA:
    fg=mgas/m14; obs,scr,mon,w=predict(z,m14,fg)
    rows.append(dict(name=name,z=z,m14=m14,fg=fg,obs=obs,scr=scr,mon=mon,w=w,
        e_scr=abs(scr-obs)/obs*100, e_mon=abs(mon-obs)/obs*100,
        s_scr=(scr/obs-1)*100))
def fmt(v): return f"{statistics.median(v):.1f}/{statistics.mean(v):.1f}/{max(v):.1f}"
for label,sub in [("all",rows),("M<3e14",[r for r in rows if r['m14']<3]),
                  ("3-8e14",[r for r in rows if 3<=r['m14']<8]),
                  (">=8e14",[r for r in rows if r['m14']>=8])]:
    if not sub: print(label,"n=0"); continue
    print(f"{label} n={len(sub)} screened med/mean/worst={fmt([r['e_scr'] for r in sub])} "
          f"MONDx2={fmt([r['e_mon'] for r in sub])} "
          f"signed_med={statistics.median([r['s_scr'] for r in sub]):+.1f} "
          f"wins={sum(r['e_scr']<r['e_mon'] for r in sub)}/{len(sub)}")
worst=max(rows,key=lambda r:r['e_scr'])
print(f"worst screened: {worst['name']} M14={worst['m14']} fgas={worst['fg']:.3f} "
      f"err={worst['e_scr']:.1f}% signed={worst['s_scr']:+.1f}%")
print(f"fgas range {min(r['fg'] for r in rows):.3f}-{max(r['fg'] for r in rows):.3f} "
      f"w range {min(r['w'] for r in rows):.3f}-{max(r['w'] for r in rows):.3f} "
      f"M14 range {min(r['m14'] for r in rows)}-{max(r['m14'] for r in rows)}")
med=statistics.median([r['e_scr'] for r in rows]); mean=statistics.mean([r['e_scr'] for r in rows])
mx=max(r['e_scr'] for r in rows)
cmed=statistics.median([r['e_mon'] for r in rows]); cmean=statistics.mean([r['e_mon'] for r in rows])
bar = med<=15 and mean<=15 and mx<=40 and med<cmed and mean<cmean
print(f"BAR median<=15 mean<=15 worst<=40 beat-control: {'PASS' if bar else 'FAIL'} "
      f"({med:.1f}/{mean:.1f}/{mx:.1f} vs control {cmed:.1f}/{cmean:.1f})")
print("PREREG sha256",hashlib.sha256(pathlib.Path(__file__).with_name('PREREG.md').read_bytes()).hexdigest())
