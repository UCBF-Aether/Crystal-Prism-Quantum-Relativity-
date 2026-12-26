#!/usr/bin/env python3
"""
Crew 5987B -- Can coefficient 2 in n(r) = 1 + 2GM/(r c^2) be derived
from aether vortex/flow premises only?

PREREGISTRATION (stated before running):
  SUCCESS (SOLVED): coefficient exactly 2 from CPQR vortex/flow premises
    alone, no fitted constants, units balance, no imported GR/Newtonian
    potential, no C44/stiffness/crystal/E8 premises.
  PARTIAL: exact 2 conditional on an explicitly named extra premise
    (then the coefficient is derived-given-premise, premise is a setting/
    import), or correct form n = 1 + k GM/(r c^2) with k a setting.
  NOT SOLVED: coefficient imported from GR weak-field result, or fitted.

Premises explored (flow only):
  P1  Stationary spherically symmetric medium flow v(r), inward.
  P2  Light moves at c relative to the local medium (tilted null cone,
      Fermat / Gordon optical metric / river model).
  P3  Bernoulli / free-fall energy: (1/2) v^2 + Phi = const,
      Phi = -GM/r, v -> 0 at infinity  =>  v^2 = 2GM/r.
  Alternatives: scalar clock-only index, tangential vortex flow,
  density (Gladstone-Dale) index.

Units G = M = c = 1 in numerics; dimensions restored in REPORT.md.
Pure standard library. No RNG.
"""
import math

# ----------------------------------------------------------------------
# 1. Deflection from an isotropic index n(r) = 1 + k/r  (G=M=c=1)
#    theta = integral |grad_perp ln n| dz  along straight ray y=b.
#    grad_perp ln n ~ -k b / r^3 to first order; integral = 2k/b.
#    k=1 -> 2/b (Soldner half), k=2 -> 4/b (full measured value).
# ----------------------------------------------------------------------
def deflection_isotropic(k, b):
    # substitute z = b tan t ; integrand k b/(b^2+z^2)^(3/2) dz = (k/b) cos t dt
    N = 200000
    a, bb = -math.pi / 2, math.pi / 2
    h = (bb - a) / N
    s = 0.0
    for i in range(N + 1):
        t = a + i * h
        w = 1 if i in (0, N) else (4 if i % 2 else 2)
        s += w * (k / b) * math.cos(t)
    return s * h / 3.0

# ----------------------------------------------------------------------
# 2. Inflow (river / Painleve-Gullstrand form) ray tracing.
#    Metric implied by P1+P2:  ds^2 = -dt^2 + |dx - v_vec dt|^2,
#    v_vec = -sqrt(2/r) e_r   (P3, G=M=c=1).
#    Null Hamiltonian H = 1/2[-1 + 2 v.p + p^2 - (v.p)^2] = 0  (p_t=-1)
#    dx/dlam = p + v - (v.p) v
#    dp/dlam = -(1 - v.p) J^T p ,  J_ij = dv_i/dx_j (symmetric)
#    Integrate a ray from x=-L, y=b to x=+L; deflection = change in
#    propagation direction. Extract leading coefficient in
#    theta = C * (1/b) + O(1/b^2)  [GM/(b c^2) = 1/b in these units].
# ----------------------------------------------------------------------
def flow(x, y):
    r = math.hypot(x, y)
    s = -math.sqrt(2.0) / r ** 1.5     # v_i = s * x_i
    return s * x, s * y, r, s

def deriv(state):
    x, y, px, py = state
    vx, vy, r, s = flow(x, y)
    vp = vx * px + vy * py
    dx = px + vx - vp * vx
    dy = py + vy - vp * vy
    # J_ij = s*delta_ij - (3s/(2 r^2)) x_i x_j   [since s = -sqrt2 r^-3/2]
    q = -1.5 * s / (r * r)
    jxx = s + q * x * x
    jxy = q * x * y
    jyy = s + q * y * y
    gx = jxx * px + jxy * py          # (J^T p)_x, J symmetric
    gy = jxy * px + jyy * py
    dpx = -(1.0 - vp) * gx
    dpy = -(1.0 - vp) * gy
    return (dx, dy, dpx, dpy)

def rk4(state, h):
    k1 = deriv(state)
    s2 = tuple(state[i] + 0.5 * h * k1[i] for i in range(4))
    k2 = deriv(s2)
    s3 = tuple(state[i] + 0.5 * h * k2[i] for i in range(4))
    k3 = deriv(s3)
    s4 = tuple(state[i] + h * k3[i] for i in range(4))
    k4 = deriv(s4)
    return tuple(state[i] + h * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6.0
                 for i in range(4))

def deflection_inflow(b, Lfac=60.0):
    L = Lfac * b
    x, y = -L, b
    vx, vy, r, s = flow(x, y)
    # solve H=0 for px with py=0: (1-vx^2) px^2 + 2 vx px - 1 = 0
    A, B, C = 1.0 - vx * vx, 2.0 * vx, -1.0
    px = (-B + math.sqrt(B * B - 4 * A * C)) / (2 * A)
    state = (x, y, px, 0.0)
    d0 = deriv(state)
    ang_in = math.atan2(d0[1], d0[0])
    steps = 0
    while state[0] < L:
        rr = math.hypot(state[0], state[1])
        h = 0.004 * math.sqrt(rr * b)          # small near periapsis
        state = rk4(state, h)
        steps += 1
        if steps > 5_000_000:
            raise RuntimeError("runaway integration")
    d1 = deriv(state)
    ang_out = math.atan2(d1[1], d1[0])
    return ang_in - ang_out, steps   # positive: bent toward the mass

# ----------------------------------------------------------------------
# 2b. Perturbative Fermat integral (exact leading coefficient).
#     Travel-time element for flow v (G=M=c=1), ray along x at y=b:
#       F = [-v.dx + sqrt(|dx|^2 - |v x dx|^2)] / (1 - v^2)
#         ~ 1 - vx + vx^2 + vy^2/2        (per unit length, to O(v^2))
#     Bending theta = -integral (dF/dy) dx along the unperturbed ray.
#     Linear drag term is odd in x and integrates to zero; the
#     quadratic flow terms give the full deflection.
# ----------------------------------------------------------------------
def fermat_pieces(b):
    N = 200000
    a, bb = -math.pi / 2, math.pi / 2
    h = (bb - a) / N
    totals = [0.0, 0.0, 0.0]   # linear drag, vx^2, vy^2/2
    for i in range(N + 1):
        t = a + i * h
        x = b * math.tan(t)
        y = b
        r2 = x * x + y * y
        r = math.sqrt(r2)
        # d(-vx)/dy, vx = -sqrt(2) x r^-3/2
        dlin = -(3.0 / math.sqrt(2.0)) * x * y * r ** -3.5
        # d(vx^2)/dy, vx^2 = 2x^2/r^3
        da = -6.0 * x * x * y * r ** -5
        # d(vy^2/2)/dy, vy^2/2 = y^2/r^3
        db = 2.0 * y * r ** -3 - 3.0 * y ** 3 * r ** -5
        w = 1 if i in (0, N) else (4 if i % 2 else 2)
        jac = b / math.cos(t) ** 2
        for j, val in enumerate((dlin, da, db)):
            totals[j] += w * val * jac
    return [-(tot * h / 3.0) for tot in totals]   # theta contributions

# ----------------------------------------------------------------------
# 3. Series coefficients (weak field, epsilon = GM/(r c^2) << 1)
# ----------------------------------------------------------------------
def series_coeff(f, eps=1e-6):
    """First-order coefficient of f(eps)-1 in eps, by symmetric difference."""
    return (f(eps) - f(-eps)) / (2 * eps)

def main():
    print("=== 1. Isotropic index n = 1 + k GM/(r c^2): deflection ===")
    for k in (0.5, 1.0, 2.0):
        th = deflection_isotropic(k, b=100.0)
        print(f"  k={k:4.1f}  theta*b = {th*100.0:.10f}   (analytic 2k = {2*k})")

    print("\n=== 2. Inflow river model (P1+P2+P3), ray-traced deflection ===")
    print("  theta = C/b + O(1/b^2);  full value C=4, half value C=2")
    rows = []
    for b in (100.0, 200.0, 400.0, 800.0):
        th, steps = deflection_inflow(b)
        rows.append((b, th))
        print(f"  b={b:6.0f}  theta={th:.8e} rad  theta*b={th*b:.6f}  steps={steps}")
    # Richardson-style extrapolation in 1/b using two largest b
    (b1, t1), (b2, t2) = rows[-2], rows[-1]
    C1, C2 = t1 * b1, t2 * b2
    C_inf = C2 + (C2 - C1) / (b2 / b1 - 1.0)   # linear in 1/b
    print(f"  extrapolated leading coefficient C -> {C_inf:.6f}  (target 4)")
    print("  (finite-baseline flow tilt decays as L^-1/2; ray trace is")
    print("   corroboration, the Fermat integral below is the exact check)")

    print("\n=== 2b. Perturbative Fermat integral, theta contributions x b ===")
    pieces = fermat_pieces(b=100.0)
    names = ("linear drag -vx (odd in x)", "vx^2 term", "vy^2/2 term")
    for name, val in zip(names, pieces):
        print(f"  {name:32s} theta*b = {val*100.0:+.10f}")
    print(f"  {'TOTAL':32s} theta*b = {sum(pieces)*100.0:+.10f}  (analytic 4)")

    print("\n=== 3. Where the 2 splits: 1 (clock) + 1 (ruler), isotropic slicing ===")
    # n(eps) with x = eps/2: (1+x)^3/(1-x); spatial (1+x)^2, clock 1/sqrt(1-2eps_areal)
    n_iso   = lambda e: (1 + e / 2) ** 3 / (1 - e / 2)
    n_space = lambda e: (1 + e / 2) ** 2
    n_clock = lambda e: 1.0 / math.sqrt(1 - 2 * e)   # areal eps; = (1+x)/(1-x) in iso x
    print(f"  spatial conformal factor coeff : {series_coeff(n_space):.6f}  (=1)")
    print(f"  clock factor 1/sqrt(1-2eps)    : {series_coeff(n_clock):.6f}  (=1)")
    print(f"  full isotropic n coeff         : {series_coeff(n_iso):.6f}  (=2)")

    print("\n=== 4. Flow-only transverse index (PG slicing, spatial part flat) ===")
    # transverse ray: coordinate speed sqrt(c^2-v^2), v^2=2eps c^2
    n_perp = lambda e: 1.0 / math.sqrt(1 - 2 * e)
    print(f"  n_perp = 1/sqrt(1-v^2/c^2), v^2=2GM/r : coeff {series_coeff(n_perp):.6f} (=1)")
    print("  -> transverse index alone gives k=1; the second 1 in the")
    print("     deflection comes from flow drag / anisotropy of the")
    print("     Fermat functional (shift), not from an isotropic n.")
    # radial outward index: c/(c-|v|) -- first order in sqrt(eps), anisotropic
    e = 1e-4
    print(f"  radial outward n at eps=1e-4: {1/(1-math.sqrt(2*e)):.6f}"
          f"  (order sqrt(eps)={math.sqrt(e):.4f}, not eps: no isotropic n in PG slicing)")

    print("\n=== 5. Alternatives that do NOT give 2 ===")
    # scalar clock-only: c(r)=c(1-eps) -> n=1/(1-eps) coeff 1 -> theta=2/b
    print(f"  scalar wave-speed only  n=1/(1-eps)      : coeff "
          f"{series_coeff(lambda e: 1/(1-e)):.6f} -> half deflection")
    # tangential vortex, circular speed v^2 = GM/r = eps c^2
    print(f"  tangential vortex v^2=GM/r, n_perp        : coeff "
          f"{series_coeff(lambda e: 1/math.sqrt(1-e)):.6f} (=1/2), plus sign-"
          f"dependent drag: not symmetric lensing")
    # density index n = 1 + K * rho_medium perturbation: K is a material setting
    print("  density index n=1+K*d(rho): K (Gladstone-Dale type) is a")
    print("     material setting; k=2 would be fitted, not derived.")

    print("\n=== 6. Bernoulli premise audit ===")
    print("  (1/2)v^2 = GM/r  =>  v^2 = 2GM/r. The 2 in v^2 is the 1/2")
    print("  of kinetic energy. No fitted constant -- but Phi=-GM/r and")
    print("  free-fall energy are imported Newtonian premises, and the")
    print("  resulting metric is exactly Schwarzschild in PG form")
    print("  (river model). CPQR galaxy vortex law (tangential, a0-set")
    print("  V_f^4 = G M a0) does not by itself give radial inflow")
    print("  v^2 = 2GM/r around a point mass.")

if __name__ == "__main__":
    main()
