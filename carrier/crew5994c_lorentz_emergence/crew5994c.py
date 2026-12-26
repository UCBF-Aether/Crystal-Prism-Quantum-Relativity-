#!/usr/bin/env python3
"""Crew 5994C: emergent Lorentz invariance / disformal alpha suppression.
Stdlib only, deterministic. alpha: xi=c_EM/c_GW=sqrt(1+alpha) (5993C R5),
GW170817 |xi-1|<1e-15 anchored => alpha <~ 2e-15."""
import math

print("== target ==")
xi_bound = 1e-15
alpha_bound = (1 + xi_bound) ** 2 - 1
print(f"alpha bound from GW170817: {alpha_bound:.3e}")
print(f"naive alpha=1/3, xi={math.sqrt(4/3):.6f} (+{(math.sqrt(4/3)-1)*100:.2f}%)")

print("\n== R1 FCC lattice dispersion anisotropy (within one sector) ==")
# Scalar nearest-neighbour FCC: omega^2 = (4 w0^2) * sum over 12 NN of
# sin^2(k.d/2)/... use standard form: f(k)= 1 - (1/3)[cos(kx a/2)cos(ky a/2)
# + cos(ky a/2)cos(kz a/2) + cos(kz a/2)cos(kx a/2)] ; omega^2 ~ f, c from k->0.
def omega2(kvec, a=1.0):
    kx, ky, kz = [k * a / 2 for k in kvec]
    return 1 - (math.cos(kx)*math.cos(ky) + math.cos(ky)*math.cos(kz)
                + math.cos(kz)*math.cos(kx)) / 3
dirs = {"[100]": (1,0,0), "[110]": (1/math.sqrt(2),)*2+(0,),
        "[111]": (1/math.sqrt(3),)*3}
# c^2 proportional to omega2/k^2 as k->0; check anisotropy scaling in (ka)^2
for ka in (0.4, 0.2, 0.1, 0.05):
    cs = {}
    for name, d in dirs.items():
        kv = tuple(ka * x for x in d)  # a=1
        cs[name] = math.sqrt(omega2(kv)) / ka
    spread = (max(cs.values()) - min(cs.values())) / cs["[100]"]
    print(f"ka={ka:5.2f}  c100={cs['[100]']:.6f} c110={cs['[110]']:.6f} "
          f"c111={cs['[111]']:.6f}  spread={spread:.3e}  spread/(ka)^2={spread/ka**2:.4f}")
# photon/GW ka for candidate lattice spacings a (a is a setting, seam 2 open)
hbar_c = 1.97327e-7  # eV*m
for label, E_eV in (("GW 100 Hz", 4.136e-13), ("photon 1 keV", 1e3),
                    ("photon 1 MeV", 1e6)):
    k = E_eV / hbar_c
    for a in (1.616e-35, 1e-26, 1e-19):
        print(f"{label:12s} a={a:.0e} m  ka={k*a:.2e}  (ka)^2={(k*a)**2:.2e}")
print("Anisotropy within a sector ~0.0035*(ka)^2: far below 1e-15 for any")
print("a <= 1e-19 m at MeV. BUT sector split alpha is k->0 quantity:")
for ka in (0.1, 0.01, 0.001):
    print(f"  ka={ka}: alpha(ka)=1/3 exactly (modulus ratio, no k) "
          f"xi-1={math.sqrt(4/3)-1:.4f}  suppression factor 1.0")

print("\n== R2 orientation/disorder averaging (Voigt-Reuss-Hill) ==")
C11, C12, C44 = 2.0, 1.0, 1.0
K = (C11 + 2*C12) / 3
mu_V = (C11 - C12 + 3*C44) / 5
mu_R = 5 / (4/(C11 - C12) + 3/C44)
mu_H = (mu_V + mu_R) / 2
print(f"K={K:.4f} mu_V={mu_V:.4f} mu_R={mu_R:.4f} mu_H={mu_H:.4f}")
for name, mu in (("Voigt", mu_V), ("Reuss", mu_R), ("Hill", mu_H)):
    ratio = math.sqrt((K + 4*mu/3) / mu)  # c_L/c_T isotropic average
    print(f"{name}: c_L/c_T={ratio:.4f}  alpha_eff={ratio**2-1:.4f}")
print("Averaging isotropizes but leaves TWO speeds; alpha_eff O(1),")
print("worse than naive 1/3. Statistical vacuum does not equalize cones.")

print("\n== R3 RG velocity flow ==")
alpha0 = 1/3
need = math.log(alpha0 / alpha_bound)
print(f"ln(alpha0/alpha_bound) = {need:.1f} e-folds of suppression needed")
E_Planck_eV, E_GW_eV = 1.221e28, 4.136e-13
efolds = math.log(E_Planck_eV / E_GW_eV)
print(f"Planck->GW100Hz lever arm: ln(E_P/E_GW)={efolds:.1f}")
print(f"gamma needed if flow over full lever: {need/efolds:.3f}")
for gamma in (0.0, 0.1, 0.35, 1.0):
    print(f"  gamma={gamma:4.2f}: alpha_IR={alpha0*math.exp(-gamma*efolds):.3e}"
          f"  {'PASS' if alpha0*math.exp(-gamma*efolds)<alpha_bound else 'FAIL'}")
print("Free harmonic statistical vacuum (thermo step 2): gamma=0 exactly,")
print("speeds do not run. gamma>0.35 requires interactions + coupling")
print("setting; no bridge premise supplies gamma or its sign.")

print("\n== R4 countermodels / per-sector LI ==")
for alpha in (0.0, 1e-16, 1e-10, 1/3, 1.0):
    print(f"  alpha={alpha:.0e}: xi={math.sqrt(1+alpha):.12f} "
          f"satisfies all bridge premises: YES (5993C R5)")
print("Each sector can be exactly Lorentz invariant with its own cone;")
print("emergent LI per sector does not imply one cone. alpha is a")
print("dimension-4 (marginal) splitting: no (ka)^2 IR suppression.")
print("\nVERDICT: anisotropy suppression derived conditional on a;")
print("alpha suppression NOT derived. alpha=0 remains a setting unless")
print("5993C R6 spin-2-frame identity is derived (then alpha=0 exact).")
