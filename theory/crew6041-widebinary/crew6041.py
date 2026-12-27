#!/usr/bin/env python3
"""Crew 6041: frozen wide-binary discriminator packet, tidal vs Debye.
Stdlib only. Imports frozen inputs from 6012B/6026/6033/6036; no data scored.
"""
import json, math

G = 6.67430e-11; MSUN = 1.98847e30; AU = 1.495978707e11
A0 = 1.043442e-10; GE = 1.9e-10; N = math.pi/2
CHI_E = 7e5; LAM = 1e4*AU; TC = 1.85e-25; CHI_GEN = 43.7
checks = []
def chk(name, ok, detail=""):
    checks.append((name, bool(ok), detail)); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

def mu(x): return x/(1+x**N)**(1.0/N)

def boost(s_au, m_tot, chi=0.0, efe=True):
    """B=g/g_N solving mu(sqrt(g^2+ge^2)/a0eff)*g=g_N (bisection)."""
    s = s_au*AU; gN = G*m_tot*MSUN/s**2; a0e = A0/(1+chi)
    ge = GE if efe else 0.0
    lo, hi = 1e-14, 1e3
    for _ in range(200):
        g = 0.5*(lo+hi)*gN
        if mu(math.hypot(g, ge)/a0e)*g < gN: lo = 0.5*(lo+hi)
        else: hi = 0.5*(lo+hi)
    return 0.5*(lo+hi)

def chi_debye(s_au):
    r = 0.5*s_au*AU
    return 2*CHI_E*(AU/r)*math.exp(-(r-AU)/LAM)

def r_tidal_au(m_tot):  # per star, equal mass
    return (2*G*0.5*m_tot*MSUN/TC)**(1/3)/AU

def chi_tidal(s_au, m_tot):
    return CHI_GEN*(r_tidal_au(m_tot)/(0.5*s_au))**6

def s_transition(chi_fn):
    lo, hi = 100.0, 5e5
    for _ in range(200):
        mid = math.sqrt(lo*hi)
        if chi_fn(mid) > CHI_GEN: lo = mid
        else: hi = mid
    return math.sqrt(lo*hi)

grid_s = [1000,2000,5000,10000,15000,20000,30000,50000]
table = {}
print("s_kAU M  B_U(EFE) B_iso  B_debye  B_tidal  chi_deb   chi_tid")
for m in (0.5,1.0,2.0):
    for s in grid_s:
        bu = boost(s,m); bi = boost(s,m,efe=False)
        cd, ct = chi_debye(s), chi_tidal(s,m)
        bd, bt = boost(s,m,cd), boost(s,m,ct)
        table[f"M{m}_s{s}"] = dict(B_U=bu,B_iso=bi,B_debye=bd,B_tidal=bt,chi_debye=cd,chi_tidal=ct)
        print(f"{s/1000:5.0f} {m:3}  {bu:.4f}  {bi:.4f}  {bd:.4f}  {bt:.4f}  {cd:.3e} {ct:.3e}")

str_d = {m: s_transition(lambda s: chi_debye(s)) for m in (0.5,1.0,2.0)}
str_t = {m: s_transition(lambda s,m=m: chi_tidal(s,m)) for m in (0.5,1.0,2.0)}
print("s_tr Debye AU:", str_d); print("s_tr tidal AU:", str_t)
print("R_T per star AU:", {m: r_tidal_au(m) for m in (0.5,1.0,2.0)})

# B1 separation at 5,10 kAU M=1
for s in (5000,10000):
    t = table[f"M1.0_s{s}"]
    chk(f"B1 sep s={s}", t["B_U"]-t["B_debye"]>=0.08 and t["B_U"]-t["B_tidal"]>=0.08,
        f"BU={t['B_U']:.3f} Bd={t['B_debye']:.3f} Bt={t['B_tidal']:.3f}")
# B2 branch split
chk("B2 debye mass-indep", 0.99 <= str_d[2.0]/str_d[0.5] <= 1.01, f"{str_d[2.0]/str_d[0.5]:.4f}")
chk("B2 tidal M^1/3", 1.55 <= str_t[2.0]/str_t[0.5] <= 1.62, f"{str_t[2.0]/str_t[0.5]:.4f} (4^(1/3)={4**(1/3):.4f})")
chk("B2 s_tr differ M=1", abs(str_d[1.0]-str_t[1.0])/str_t[1.0] >= 0.20,
    f"debye={str_d[1.0]:.0f} tidal={str_t[1.0]:.0f} AU")
# B3 sharpness: scan s factor for tidal B 1.02 -> 0.9 B_U (M=1)
def width(branch):
    ss = [2000*1.02**i for i in range(300)]
    lo_s = hi_s = None
    for s in ss:
        chi = chi_tidal(s,1.0) if branch=="tidal" else chi_debye(s)
        b, bu = boost(s,1.0,chi), boost(s,1.0)
        if lo_s is None and b > 1.02: lo_s = s
        if lo_s is not None and b >= 0.9*bu: hi_s = s; break
    return (hi_s/lo_s if lo_s and hi_s else float('inf')), lo_s, hi_s
wt, lt, ht = width("tidal"); wd, ld, hd = width("debye")
chk("B3 tidal sharp", wt <= 2.5, f"factor={wt:.2f} {lt:.0f}->{ht:.0f} AU")
chk("B3 debye broader", wd >= wt, f"debye factor={wd:.2f} {ld:.0f}->{hd:.0f} AU")
# B4 Newtonian control
t5 = table["M1.0_s5000"]
chk("B4 screened~Newton 5kAU", abs(t5["B_debye"]-1)<=0.02 and abs(t5["B_tidal"]-1)<=0.02,
    f"Bd={t5['B_debye']:.4f} Bt={t5['B_tidal']:.4f}")
# sanity: unscreened boost grows with s, EFE below isolated
chk("sanity EFE<iso, BU grows", table["M1.0_s10000"]["B_U"]<table["M1.0_s10000"]["B_iso"]
    and table["M1.0_s30000"]["B_U"]>table["M1.0_s5000"]["B_U"],
    f"BU5={table['M1.0_s5000']['B_U']:.3f} BU30={table['M1.0_s30000']['B_U']:.3f}")
# required precision: half separation at 10kAU /3 sigma
sep = table["M1.0_s10000"]["B_U"]-1.0
print(f"10kAU M=1 separation B_U-1={sep:.4f}; sigma_B for 3sig branch call <= {sep/6:.4f} (midpoint), <= {sep/3:.4f} (vs fixed pred)")

summary = dict(table=table, s_tr_debye=str_d, s_tr_tidal=str_t,
               R_T_au={str(m): r_tidal_au(m) for m in (0.5,1.0,2.0)},
               width_tidal=wt, width_debye=wd,
               checks=[dict(name=n,ok=o,detail=d) for n,o,d in checks])
json.dump(summary, open("summary.json","w"), indent=1)
print(f"\n{sum(o for _,o,_ in checks)}/{len(checks)} checks pass")
