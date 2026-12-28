#!/usr/bin/env python3
"""Crew 6060: cooperative neighbour-feedback beta mechanism.

Mechanism (P-coop-Z, named premise): m = mu1(x(1+12 m^2)),
mu1(z)=z/(1+z), x=g/a0, 12=FCC coordination, p=2 amplitude-squared
coupling. Inverse x(m)=m/((1-m)(1+12 m^2)).
Bars in PREREG.md (sha256 85d8874a..., frozen before this compute;
exploratory scratch disclosed there). Stdlib + numpy (benchmark only).
"""
import math, os, sys, json
import numpy as np
sys.path.insert(0, os.path.expanduser('~/workspace/theory/benchmark'))
import score_benchmark as sb

A0 = 1.043442e-10            # cosmic a0 m/s^2
GM_SUN = 6.67430e-11 * 1.98847e30
AU = 1.495978707e11
KPC = 3.08567758e19
US = [10 ** (-1 + 2 * i / 160) for i in range(161)]   # u=0.1..10 log-uniform

def brentq(f, a, b, tol=1e-14):
    fa, fb = f(a), f(b)
    for _ in range(300):
        m = 0.5 * (a + b); fm = f(m)
        if fa * fm <= 0: b, fb = m, fm
        else: a, fa = m, fm
        if b - a < tol: break
    return 0.5 * (a + b)

# ---- cooperative family: m = xe/(1+xe), xe = x(1+g m^p) ----
def x_of_m(m, g, p):
    return m / ((1 - m) * (1 + g * m ** p))

def mu_coop(x, g=12.0, p=2):
    # Newton on F(m)=m-x(1+g m^p)/(1+x(1+g m^p)), safeguarded bisection bracket
    lo, hi = 0.0, 1.0 - 1e-15
    m = x / (1 + x)
    for _ in range(60):
        xe = x * (1 + g * m ** p)
        F = m - xe / (1 + xe)
        if F > 0: hi = m
        else: lo = m
        dF = 1 - x * g * p * m ** (p-1) / (1 + xe) ** 2 if p >= 1 else 1.0
        mn = m - F / dF if dF > 1e-9 else 0.5 * (lo + hi)
        if not (lo < mn < hi): mn = 0.5 * (lo + hi)
        if abs(mn - m) < 1e-15: m = mn; break
        m = mn
    return m

def mu_n(x, n):
    return x / (1 + x ** n) ** (1.0 / n)

def profile_f(mu):
    fs = []
    for u in US:
        t = 1 / u ** 2; hi = 1.0
        while mu(hi) * hi < t: hi *= 2
        x = brentq(lambda x: mu(x) * x - t, 1e-14, hi)
        fs.append(math.sqrt(max(u * x - 1 / u, 0.0)))
    return fs

def beta_fit(mu):
    fs = profile_f(mu)
    best = None
    sub = list(range(0, len(US), 4))
    b = 0.2
    while b < 2.5:
        lk = -2.0
        while lk < 2.5:
            k = math.exp(lk)
            s = sum((1 - math.exp(-(US[i] / k) ** b) - fs[i]) ** 2 for i in sub)
            if best is None or s < best[0]: best = (s, b, k)
            lk += 0.05
        b += 0.02
    s, b, k = best
    s = sum((1 - math.exp(-(u / k) ** b) - f) ** 2 for u, f in zip(US, fs))
    best = (s, b, k)
    s, b, k = best
    for scale in (0.002, 0.0005, 0.0001, 0.00002):
        improved = True
        while improved:
            improved = False
            for db, dk in [(scale,0),(-scale,0),(0,scale),(0,-scale)]:
                bb, kk = b + db, k * math.exp(dk)
                ss = sum((1 - math.exp(-(u/kk)**bb) - f) ** 2 for u, f in zip(US, fs))
                if ss < s: s, b, k = ss, bb, kk; improved = True
    pred = [1 - math.exp(-(u/k)**b) for u in US]
    return b, k, math.sqrt(s/len(US)), max(abs(f-p) for f, p in zip(fs, pred))

def dg_earth(mu):
    gN = GM_SUN / AU**2; y = gN / A0; hi = 1.0
    while mu(hi) * hi < y: hi *= 2
    x = brentq(lambda x: mu(x) * x - y, 1e-14, hi)
    return x * A0 - gN

def efe(mu):
    xe = 1.9e-10 / A0; h = 1e-6
    L = (math.log(mu(xe*math.exp(h))) - math.log(mu(xe*math.exp(-h)))) / (2*h)
    return xe, mu(xe), L

out = {}
print("=== validation: anchors (6010C/6011B convention) ===")
for name, mu in [('mu1', lambda x: mu_n(x,1)), ('mu_3/2', lambda x: mu_n(x,1.5)),
                 ('mu_pi/2', lambda x: mu_n(x,math.pi/2)), ('mu2', lambda x: mu_n(x,2))]:
    b,k,rms,mx = beta_fit(mu)
    print(f"{name:9s} beta={b:.4f} k={k:.4f} rms={rms:.4f} max={mx:.4f}")
    out[name] = dict(beta=b,k=k,rms=rms)

print("\n=== B1: cooperative P-coop-Z  m=mu1(x(1+12 m^2)) ===")
mu = lambda x: mu_coop(x,12.0,2)
b,k,rms,mx = beta_fit(mu)
print(f"beta_eff={b:.4f} (target 0.887+-0.02, diff {b-0.887:+.4f}) k=r0/Ra0={k:.4f} rms={rms:.4f} max={mx:.4f}")
out['coop_Z12'] = dict(beta=b,k=k,rms=rms,max=mx)
# local slope beta(u)=dln[-ln(1-f)]/dlnu
fs = profile_f(mu)
for uu in (0.1,0.3,1.0,3.0,10.0):
    i = min(range(len(US)), key=lambda i: abs(math.log(US[i]/uu)))
    i0,i1 = max(i-2,0), min(i+2,len(US)-1)
    sl = (math.log(-math.log(1-fs[i1]))-math.log(-math.log(1-fs[i0]))) / (math.log(US[i1])-math.log(US[i0]))
    print(f" local beta(u={US[i]:.2f})={sl:.3f} f={fs[i]:.4f}")

print("\n=== B2: exact asymptotics / Solar / EFE ===")
# deep: m = x - x^2 + (1+g) x^3 + ... check numeric series ratio
for x in (1e-3,1e-4):
    m = mu(x); print(f" x={x:g} m/x={m/x:.6f} (m-x+x^2)/x^3={(m-x+x*x)/x**3:.4f} -> 1+g=13")
# tail: 1-m ~ 1/((1+g)x)
for x in (1e4,1e6):
    m = mu(x); print(f" x={x:g} (1-m)*x={ (1-m)*x:.6f} -> 1/(1+g)={1/13:.6f}  tail n=1 exact")
print(f" dgEarth={dg_earth(mu):.3e} m/s^2  (mu1 {dg_earth(lambda x:mu_n(x,1)):.3e}, "
      f"mu_pi/2 {dg_earth(lambda x:mu_n(x,math.pi/2)):.3e}, a0/13={A0/13:.3e})")
xe,mue,L = efe(mu)
print(f" EFE x_e={xe:.3f} mu_e={mue:.4f} L_e=dlnmu/dlnx={L:.4f} "
      f"(mu1 L={efe(lambda x:mu_n(x,1))[2]:.4f}, mu_pi/2 L={efe(lambda x:mu_n(x,math.pi/2))[2]:.4f})")
# curvature at x=1: d2lnmu/dlnx2
def curv(mu,x=1.0):
    h=1e-4
    return (math.log(mu(x*math.exp(h)))-2*math.log(mu(x))+math.log(mu(x*math.exp(-h))))/h**2
print(f" curvature d2lnmu/dlnx2 at x=1: coop={curv(mu):.4f} mu1={curv(lambda x:mu_n(x,1)):.4f} "
      f"mu_pi/2={curv(lambda x:mu_n(x,math.pi/2)):.4f} (6012A: -0.250 / -0.393)")
out['coop_tail'] = dict(dg_earth=dg_earth(mu), L_e=L, mu_e=mue, curv1=curv(mu))

print("\n=== B3: stability / spinodal exact ===")
# dlnx/dm = 1/(m(1-m)) - g p m^(p-1)/(1+g m^p); spinodal g(m)=1/[m^p(p(1-m)-1)]
# min at m*=(p-1)/(p+1)
for p in (2,3,4):
    ms_ = (p-1)/(p+1); gc = 1/(ms_**p*(p*(1-ms_)-1))
    print(f" p={p}: g_c={gc:.6f} at m*={ms_:.4f} x_c={x_of_m(ms_,gc,p):.4f}")
    out[f'gc_p{p}'] = gc
# monotonicity at g=12 p=2: min dx/dm
mind = min((x_of_m(m+1e-6,12,2)-x_of_m(m-1e-6,12,2))/2e-6
           for m in [i/2000 for i in range(1,2000)])
print(f" g=12<27: min dx/dm on (0,1) = {mind:.4f} >0 monotone, no hysteresis/jump")
out['min_dxdm'] = mind

print("\n=== B4: menu census p x natural g ===")
hits = []
for p in (1,2,3,4):
    row = []
    for g in (2,3,4,6,8,12):
        bb,kk,rr,_ = beta_fit(lambda x,g=g,p=p: mu_coop(x,float(g),p))
        hit = abs(bb-0.887) <= 0.02
        if hit: hits.append((p,g,bb))
        row.append(f"g{g}:{bb:.3f}{'*' if hit else ''}")
    print(f" p={p} " + " ".join(row))
print(f" hits {len(hits)}/24: {hits}")
out['menu_hits'] = hits

print("\n=== B5: critical-gain (marginal stability) route ===")
for p in (2,3,4):
    ms_ = (p-1)/(p+1); gc = 1/(ms_**p*(p*(1-ms_)-1))
    bb,kk,rr,_ = beta_fit(lambda x,gc=gc,p=p: mu_coop(x,gc,p))
    print(f" p={p} g_c={gc:.3f} beta={bb:.4f} k={kk:.3f} rms={rr:.4f} diff={bb-0.887:+.4f}")
    out[f'beta_crit_p{p}'] = bb

print("\n=== B7: sensitivity ===")
for g in (10,11,12,13,14):
    bb,kk,rr,_ = beta_fit(lambda x,g=g: mu_coop(x,float(g),2))
    print(f" p=2 g={g} beta={bb:.4f} k={kk:.3f} rms={rr:.4f}")
gstar = brentq(lambda g: beta_fit(lambda x: mu_coop(x,g,2))[0]-0.887, 8.0, 16.0, tol=1e-4)
print(f" beta=0.887 crossing gain g*={gstar:.3f} (Z=12 diff {12-gstar:+.3f})")
out['g_star'] = gstar

print("\n=== B6: galaxy diagnostic (algebraic, CF4, cosmic a0, lab-seen NOT blind) ===")
def generic_pred(mu):
    def pred(g):
        vb2 = np.maximum(g['Vbar']**2, 0.0)
        y = np.maximum(vb2*1e6/np.maximum(g['R']*KPC,1e-10)/A0, 1e-30)
        outv = np.empty_like(y)
        for i, yi in enumerate(y):
            hi = 1.0
            while mu(hi)*hi < yi: hi *= 2
            x = brentq(lambda x: mu(x)*x-yi, 1e-14, hi)
            outv[i] = math.sqrt(max(vb2[i]*x/yi, 0.0))
        return outv
    return pred
laws = {}
for lab, muf in [('coopZ12', mu), ('mu1c', lambda x: mu_n(x,1)),
                 ('mupi2c', lambda x: mu_n(x,math.pi/2))]:
    sb.register_law(lab, 0, predict_fn=generic_pred(muf)); laws[lab] = muf
scores = {}
for f in ['sparc171.csv','oos.csv','wallaby188.csv']:
    res = sb.score_file(os.path.expanduser('~/workspace/theory/benchmark/'+f),
                        ['gaslaw','mond_cosmic']+list(laws), modes=('pure',), distances='cf4')
    print(f"-- {f}: " + "  ".join(f"{ln} {res[(ln,'pure')][0]:.2f}/{res[(ln,'pure')][1]:.2f}"
                                  for ln in ['gaslaw','mond_cosmic']+list(laws)))
    scores[f] = {ln: res[(ln,'pure')] for ln in ['gaslaw','mond_cosmic']+list(laws)}
out['scores'] = {f: {ln: list(v) for ln,v in d.items()} for f,d in scores.items()}
print("WALLABY shipped dual-bar loss stands; algebraic medians flattered (6012C PDE caveat).")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'summary.json'),'w') as fh:
    json.dump(out, fh, indent=1, default=float)
print("\nDONE")
