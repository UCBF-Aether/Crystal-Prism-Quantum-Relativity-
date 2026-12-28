#!/usr/bin/env python3
"""Crew6061: derive P-xi-nn kernel-range mechanism?
Prereg 76352d6f frozen before script (scratch disclosed in PREREG.md).
Mechanisms M1 shell, M2 discrete NN, M3 PY hard-sphere freezing,
M4 attractive-tail RPA onset-normalized, M5 bending-stiffness pricing.
Stdlib only, deterministic, rerun byte-identical summary.json.
Units d_nn=1 unless stated. FCC q*d_nn = 2*pi*sqrt(3/2).
"""
import json, math
from fractions import Fraction as Fr

QD = 2 * math.pi * math.sqrt(1.5)          # q * d_nn
LAM_LO, LAM_HI = Fr(24811, 2025), Fr(4187, 225)   # 6028 exact window
LAM_NN = 3 * math.pi**2 / 2
RATIOS = {"ax": 2 / math.sqrt(3), "diff": math.sqrt(8 / 3), "2q": 2.0}

def signs(Dax, Ddiff, D2):
    u = 0.5 - 1 / (2 * Dax) - 1 / (2 * Ddiff)
    v = -0.25 + 1 / (2 * Dax) + 1 / (2 * Ddiff) - 1 / (4 * D2)
    w = 1 - 3 / Dax
    C = 9 - 12 / Dax - 6 / Ddiff - 1 / D2
    a, b, g = 1 / Dax, 1 / Ddiff, 1 / D2
    E = (-48*a*a*b + 96*a*a - 24*a*b*g + 120*a*b + 24*a*g - 72*a
         - 8*b**3 + 48*b*b + 24*b*g - 48*b + 4*g*g - 32*g/3 + 100/9)
    Ac = math.sqrt(-C / (2 * E)) if (C < 0 and E > 0) else None
    return dict(u=u, v=v, w=w, C=C, E=E, Ac=Ac,
                eta_ax_over_A_at_Ac=(2 * Ac / Dax if Ac else None),
                all_signs=bool(w < 0 and v > 0 and C > 0))

def report(name, Dfun, kq=QD):
    """Dfun(k*d_nn). lambda_eff from curvature at kq: lam=kq^2 D''(kq)/8."""
    h = 1e-4
    Dpp = (Dfun(kq + h) - 2 * Dfun(kq) + Dfun(kq - h)) / h**2
    lam = kq**2 * Dpp / 8
    Dh = {nm: Dfun(kq * r) for nm, r in RATIOS.items()}
    s = signs(Dh["ax"], Dh["diff"], Dh["2q"])
    xi_over_d = 2 * math.sqrt(lam) / kq if lam > 0 else float("nan")
    print(f"{name}: D(q)={Dfun(kq):.4f} lambda_eff={lam:.4f} "
          f"xi_eff/d_nn={xi_over_d:.4f} in_window={float(LAM_LO) < lam < float(LAM_HI)}")
    print(f"   D_h ax={Dh['ax']:.4f} diff={Dh['diff']:.4f} 2q={Dh['2q']:.4f} "
          f"maxD_h={max(Dh.values()):.4f}")
    print(f"   u={s['u']:.4f} v={s['v']:.4f} w={s['w']:.4f} C={s['C']:.4f} "
          f"E={s['E']:.3f} Ac={s['Ac']} all_signs={s['all_signs']}")
    return dict(name=name, Dq=Dfun(kq), lambda_eff=lam, xi_over_d=xi_over_d,
                D_h=Dh, **s)

results = {}

# ---- T1/T2/T3 exact sub-theorems ----
print(f"T0 window lambda in ({float(LAM_LO):.4f},{float(LAM_HI):.4f}), "
      f"xi=d_nn lambda=3pi^2/2={LAM_NN:.4f}, qd_nn={QD:.6f}, (qd)^2=6pi^2={6*math.pi**2:.6f}")
assert abs(QD**2 - 6 * math.pi**2) < 1e-12
# T3: D_h<=2 all => 12/Dax>=6, 6/Ddiff>=3, 1/D2>=1/2 => C<=9-9.5=-1/2
print("T3 exact: all D_h<=2 (positive) => C=9-12/Dax-6/Ddiff-1/D2q <= -1/2; "
      "C>0 requires some harmonic D_h>2 (PFC xi=d_nn: Ddiff=41.12)")
Dnn = [LAM_NN / 9, 25 * LAM_NN / 9, 9 * LAM_NN]
print(f"T3 PFC xi=d_nn D_h={tuple(round(x,4) for x in Dnn)} C={signs(*Dnn)['C']:.4f}")
# T1/T2 verified numerically inside M1/M4 by rescaling A (depth) below.

# ---- M1 NN delta-shell kernel, onset-normalized ----
j0 = lambda x: math.sin(x) / x
A_shell = 1.0 / j0(QD)                      # D(q)=1-A j0(qd)=0
print(f"M1 shell: j0(qd)={j0(QD):.6f} onset A={A_shell:.6f}")
results["M1_shell"] = report("M1 NN shell onset", lambda x: 1 - A_shell * j0(x))
# true extremum of j0 near qd: tan x = x root in (7,8)
lo, hi = 7.0, 8.0
for _ in range(80):
    mid = (lo + hi) / 2
    if math.tan(mid) - mid > 0: hi = mid
    else: lo = mid
xext = (lo + hi) / 2
print(f"M1 shell j0 extremum x*={xext:.6f} vs qd={QD:.6f} "
      f"({100*(xext/QD-1):+.2f}%); lambda at extremum=x*^2/8={xext**2/8:.4f} "
      f"(exact: j0''=-j0 there, onset A=1/j0)")
assert abs(xext**2 / 8 - 7.46) < 0.01
# T1 depth scaling check: A -> sA scales D-1 and curvature lambda by s, q fixed
for s_ in (0.5, 2.0):
    h = 1e-4
    Dpp = ((1 - s_*A_shell*j0(QD+h)) - 2*(1 - s_*A_shell*j0(QD))
           + (1 - s_*A_shell*j0(QD-h))) / h**2
    print(f"T1 depth x{s_}: lambda_eff={QD**2*Dpp/8:.4f} "
          f"(ratio to s=1: {QD**2*Dpp/8/results['M1_shell']['lambda_eff']:.4f})")

# ---- M2 discrete FCC NN coupling ----
# NN deltas (a/2)(+-1,+-1,0) permutations; d_nn=a/sqrt2=1 => a=sqrt2, deltas
# components in {+-1/sqrt2,0}. Q=(2pi/a)(1,1,1), |Q|=QD (d=1 units).
NN = []
for zero in range(3):
    for s1 in (1, -1):
        for s2 in (1, -1):
            d = [0.0, 0.0, 0.0]
            idx = [i for i in range(3) if i != zero]
            d[idx[0]] = s1 / math.sqrt(2); d[idx[1]] = s2 / math.sqrt(2)
            NN.append(tuple(d))
assert len(NN) == 12
def D_disc(kvec):
    return 1 - sum(math.cos(sum(k*c for k, c in zip(kvec, d))) for d in NN) / 12
a_lat = math.sqrt(2)
Q = tuple(2 * math.pi / a_lat for _ in range(3))
Qa = [Q, (Q[0], -Q[1], -Q[2]), (-Q[0], Q[1], -Q[2]), (-Q[0], -Q[1], Q[2])]
harm_vecs = {
    "ax": tuple(Qa[0][i] + Qa[1][i] for i in range(3)),
    "diff": tuple(Qa[0][i] - Qa[1][i] for i in range(3)),
    "2q": tuple(2 * Q[i] for i in range(3)),
}
print(f"M2 discrete NN: D(Q)={D_disc(Q):.2e} " +
      " ".join(f"D_{nm}={D_disc(v):.2e}" for nm, v in harm_vecs.items()) +
      "  (exact aliasing: harmonics are reciprocal-lattice vectors)")
assert abs(D_disc(Q)) < 1e-12 and all(abs(D_disc(v)) < 1e-12 for v in harm_vecs.values())
lam_disc = QD**2 / 24
print(f"M2 curvature: D(Q+p) ~ p^2 d_nn^2/6 => lambda_eff=(qd)^2/24={lam_disc:.4f}, "
      f"xi_eff/d_nn={2*math.sqrt(lam_disc)/QD:.4f}; harmonic slaving singular (D_h=0)")
results["M2_discrete"] = dict(lambda_eff=lam_disc, xi_over_d=2*math.sqrt(lam_disc)/QD,
                              D_h={nm: D_disc(v) for nm, v in harm_vecs.items()})

# ---- M3 Percus-Yevick hard-sphere liquid at freezing ----
def rho_c_hat(K, eta):
    """Wertheim PY rho*c_hat(K), K=k*sigma. Valid K>~0.5 here."""
    al = (1 + 2*eta)**2 / (1 - eta)**4
    be = -6*eta*(1 + eta/2)**2 / (1 - eta)**4
    ga = eta * al / 2
    t1 = al * (math.sin(K) - K*math.cos(K)) / K**3
    t2 = be * (2*K*math.sin(K) + (2 - K*K)*math.cos(K) - 2) / K**4
    t3 = ga * (-K**4*math.cos(K)
               + 4*((3*K*K - 6)*math.cos(K) + (K**3 - 6*K)*math.sin(K) + 6)) / K**6
    return -24 * eta * (t1 + t2 + t3)
for eta in (0.40, 0.45, 0.494):
    Dpy = lambda K, e=eta: 1 - rho_c_hat(K, e)
    # peak of S=1/D on K grid + parabolic refine
    Ks = [4 + i*0.001 for i in range(6001)]
    Kpk = max(Ks, key=lambda K: 1 / Dpy(K))
    print(f"M3 PY eta={eta}: S_peak={1/Dpy(Kpk):.4f} at Kpk={Kpk:.3f} "
          f"(Hansen-Verlet freezing S~2.85; S(0)={(1-eta)**4/(1+2*eta)**2:.4f})")
    # curvature lambda at peak (sigma units) and signs at peak-q harmonics
    r = report(f"M3 PY eta={eta} at peak q (sigma=d_nn ident.)", Dpy, kq=Kpk)
    results[f"M3_PY_eta{eta}_peak"] = r
    if eta == 0.494:
        # FCC-q identification sigma=d_nn: evaluate at QD
        results["M3_PY_freeze_FCCq"] = report(
            "M3 PY eta=0.494 at FCC q (sigma=d_nn)", Dpy, kq=QD)
        # density-consistent: rho=6eta/(pi sigma^3)=4/a^3, d_nn=a/sqrt2
        d_over_sig = (4 / (6*eta/math.pi))**(1/3) / math.sqrt(2)
        print(f"M3 density-consistent d_nn/sigma={d_over_sig:.4f}; "
              f"xi_eff/d_nn={(r['xi_over_d'])/d_over_sig:.4f} "
              f"(xi_eff/sigma={r['xi_over_d']:.4f} from peak curvature)")

# ---- M4 attractive-tail RPA, onset-normalized ----
def vhat(k, V, rmax=8.0, n=40000):
    dr = rmax / n; s = 0.0
    for i in range(1, n):
        r = i * dr
        s += V(r) * math.sin(k*r) / (k*r) * r*r
    return 4 * math.pi * s * dr
sig = 2**(-1/6)
pots = [("LJattr", lambda r: -1.0 if r < 1 else 4*((sig/r)**12 - (sig/r)**6))]
for al_ in (3, 6, 9):
    pots.append((f"MorseAttr{al_}",
                 lambda r, a=al_: -1.0 if r < 1 else (1 - math.exp(-a*(r-1)))**2 - 1))
for name, V in pots:
    fq = vhat(QD, V)
    assert fq < 0, (name, fq)
    A = -1.0 / fq
    print(f"M4 {name}: Vhat(q)={fq:.5f} onset A={A:.4f}")
    results[f"M4_{name}"] = report(f"M4 {name} onset",
                                   lambda x, V=V, A=A: 1 + A * vhat(x, V, n=20000))

# ---- M5 bending-stiffness pricing (exact) ----
# lambda = kappa_b q^4 / B ; (q d_nn)^4 = 36 pi^4
den = 36 * math.pi**4
print(f"M5 lambda=kappa_b q^4/B; kappa_b/(B d_nn^4)=lambda/(36pi^4): "
      f"window=({float(LAM_LO)/den:.6f},{float(LAM_HI)/den:.6f}), "
      f"xi=d_nn value={LAM_NN/den:.6f} (=1/(24 pi^2)={1/(24*math.pi**2):.6f})")
assert abs(LAM_NN / den - 1 / (24 * math.pi**2)) < 1e-15
results["M5_bending"] = dict(window=[float(LAM_LO)/den, float(LAM_HI)/den],
                             xi_nn=LAM_NN/den)

# ---- verdict checks ----
mech = [results[k] for k in results if k.startswith(("M1", "M3", "M4"))]
assert not any(r["all_signs"] for r in mech), "a mechanism passed signs?!"
assert all(max(r["D_h"].values()) <= 2 for r in mech)
assert all(r["C"] <= -0.5 for r in mech)   # T3 bound realized
print("VERDICT: no preregistered range/onset mechanism reaches lambda window "
      "+ signs; all D_h<=2 hence C<=-1/2 by T3. P-xi-nn NOT derived; "
      "missing input priced as bending ratio kappa_b/(B d_nn^4) in M5 window.")
json.dump(results, open("summary.json", "w"), indent=1, default=str)
print("ALL CHECKS DONE")
