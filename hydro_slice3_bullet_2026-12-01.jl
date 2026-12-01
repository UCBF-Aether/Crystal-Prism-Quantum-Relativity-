# CPQR 3D superfluid hydrodynamics — Slice 3: Bullet Cluster merger run
# Builds on Slice 2 (gravity + gas + stars + pinning). Runs the actual
# Bullet Cluster collision in full 3D two-fluid hydrodynamics and extracts
# the lensing peaks.
#
# CODE UNITS (G = 1, as in Slices 1-2; the box is L = 1.0 code units):
#   L0 = 2 Mpc (the box is 2 Mpc across, N=32, dx = 62.5 kpc)
#   M0 = 1e14 M_sun
#   T0 = sqrt(L0^3/(G*M0)) = 4217 Myr
#   V0 = L0/T0 = 464 km/s
#   density unit = M0/L0^3 = 1.25e4 M_sun/kpc^3
# NOTE: dx = 62.5 kpc and the target offsets are ~30-35 kpc (~0.5 cell), so
# this is an EXPLORATORY run: the peak centroid gives sub-cell precision,
# but the pass/fail at this resolution is marginal. A 64^3 refinement
# (dx = 31 kpc) follows if the exploratory run is in the right ballpark.
#
# GEOMETRY (simulation frame, +x = direction of the subcluster's motion):
#   - Main cluster BCG at x = 0 (fixed). Subcluster BCG moves +x at 10.13
#     (4700 km/s), passing through x = 0 at t = 0 (closest approach).
#   - Run from t = -0.0178 (75 Myr before closest approach, subcluster BCG
#     at x = -0.180) to t = +0.0356 (150 Myr after, subcluster BCG at
#     x = +0.361, separation 0.72 Mpc, the observed state).
#   - Observed lensing peaks at t = 0.0356 (code units, from the BCG):
#       sub:  x = 0.361 - 0.0175 = +0.3435 (gas-side, toward its gas)
#       main: x = 0 - 0.016 = -0.016 (beyond the galaxies, away from its
#       gas -- the ~30 kpc overshoot).
#     Both peaks are WEST of their BCGs in this frame.
#
# PRE-REGISTERED BARS (from the design spec):
#   - Main peak within 50 kpc (0.025 code units) of -0.016.
#   - Sub peak within 50 kpc of +0.3435.
#   - No fitted parameters: every number comes from the Clowe et al. data
#     or from CPQR constants already fixed. C_PIN=1 and G_MF=2 are the
#     Slice 1-2 validated values.
include("hydro_slice2_gravity_2026-12-01.jl")
using Printf

# ---------- Bullet Cluster inputs (Clowe et al. 2006; MOND totals) ----------
# masses in 1e14 M_sun (= code mass units); lengths in 2 Mpc (= code units)
const M_GAS_MAIN = 2.05     # 2.05e14 M_sun
const M_STAR_MAIN = 0.0446  # 4.46e12 M_sun
const SIG_GAS_MAIN = 0.15   # 300 kpc
const SIG_STAR_MAIN = 0.05  # 100 kpc
const M_GAS_SUB = 0.0888    # 8.88e12 M_sun
const M_STAR_SUB = 0.0185   # 1.85e12 M_sun
const SIG_GAS_SUB = 0.075   # 150 kpc
const SIG_STAR_SUB = 0.025  # 50 kpc
const V_REL = 10.13         # 4700 km/s
const T_START = -0.0178     # 75 Myr before closest approach
const T_END = 0.0356        # 150 Myr after (the observed state)
# gas specific internal energy (code units, v^2): main 14 keV -> 15.6,
# sub 6 keV -> 6.67. e = c_s^2/(gamma*(gamma-1)), V0 = 464 km/s.
const E_GAS_MAIN = 15.6
const E_GAS_SUB = 6.67

# ---------- initial conditions ----------
function bullet_initial_state()
    a = base_state()
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    g = Gas(zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N),
            zeros(N, N, N))
    # positions at t = T_START: main at x=0; sub at x = V_REL*T_START = -0.180
    x_sub = V_REL * T_START
    amp_g_main = M_GAS_MAIN / ((2 * pi)^1.5 * SIG_GAS_MAIN^3)
    amp_g_sub = M_GAS_SUB / ((2 * pi)^1.5 * SIG_GAS_SUB^3)
    amp_s_main = M_STAR_MAIN / ((2 * pi)^1.5 * SIG_STAR_MAIN^3)
    amp_s_sub = M_STAR_SUB / ((2 * pi)^1.5 * SIG_STAR_SUB^3)
    for i in 1:N, j in 1:N, k in 1:N
        r2_main = x[i]^2 + x[j]^2 + x[k]^2
        r2_sub = (x[i] - x_sub)^2 + x[j]^2 + x[k]^2
        rho_g_main = amp_g_main * exp(-r2_main / (2 * SIG_GAS_MAIN^2))
        rho_g_sub = amp_g_sub * exp(-r2_sub / (2 * SIG_GAS_SUB^2))
        g.rho[i, j, k] = 0.001 + rho_g_main + rho_g_sub
        # gas velocity: mass-weighted (sub gas moves at V_REL, main at rest)
        w_sub = rho_g_sub / max(rho_g_main + rho_g_sub, 1e-9)
        vx_gas = w_sub * V_REL
        g.mx[i, j, k] = g.rho[i, j, k] * vx_gas
        # internal energy: mass-weighted by subcluster
        e_gas = (rho_g_main * E_GAS_MAIN + rho_g_sub * E_GAS_SUB) /
                max(rho_g_main + rho_g_sub, 1e-9)
        g.E[i, j, k] = g.rho[i, j, k] * (e_gas + 0.5 * vx_gas^2)
        # --- aether: density matches the baryonic density (gas + stars) ---
        rho_s_main = amp_s_main * exp(-r2_main / (2 * SIG_STAR_MAIN^2))
        rho_s_sub = amp_s_sub * exp(-r2_sub / (2 * SIG_STAR_SUB^2))
        rho_bar = g.rho[i, j, k] + rho_s_main + rho_s_sub
        a.rs[i, j, k] = 0.5 * rho_bar
        a.rn[i, j, k] = 0.5 * rho_bar
        a.sig[i, j, k] = rho_bar   # T=1, s=1 => sig = rho*1
        # aether velocity: mass-weighted (sub aether moves at V_REL)
        w_a_sub = (rho_g_sub + rho_s_sub) / max(rho_bar, 1e-9)
        vx_a = w_a_sub * V_REL
        a.vsx[i, j, k] = vx_a
        a.vnx[i, j, k] = vx_a
    end
    # --- stars: prescribed trajectories (x0 = position at t=0) ---
    clusters = [
        StarCluster(M_STAR_MAIN, SIG_STAR_MAIN, (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        StarCluster(M_STAR_SUB, SIG_STAR_SUB, (0.0, 0.0, 0.0), (V_REL, 0.0, 0.0)),
    ]
    FullState(a, g), clusters
end

# ---------- peak extraction ----------
# Project the superfluid density rho_s along z (line of sight) to a 2D map,
# then find the peak (centroid of the map above half its maximum) in a window
# around a given x-centre. Returns the x-coordinate of the peak.
function projected_peak(f::FullState, x_centre, half_width)
    sig2 = dropdims(sum(f.a.rs, dims=3), dims=3)
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    idx = [i for i in 1:N if abs(x[i] - x_centre) < half_width]
    isempty(idx) && return NaN
    sub = sig2[idx, :]
    mx = maximum(sub)
    num = 0.0; den = 0.0
    for (ii, i) in enumerate(idx), j in 1:N
        w = max(sub[ii, j] - 0.5 * mx, 0.0)
        num += x[i] * w; den += w
    end
    den > 0 ? num / den : NaN
end

# ---------- run ----------
function run_bullet()
    # The Bullet collision (Mach ~2.5) needs more artificial viscosity than
    # the Sod test: NU_ART=0.02 blows up at the collision (NaN at step 40),
    # and 0.1 still blows up there -- the velocity discontinuity (subcluster
    # at 10.13 vs main at 0) is too sharp for central differences.
    global NU_ART = 0.5
    f, clusters = bullet_initial_state()
    r_c = 0.075   # gas core radius (code units; ~ the subcluster gas sigma)
    dt = 0.0005
    t = T_START
    nsteps = round(Int, (T_END - T_START) / dt)
    println("Bullet Cluster hydro run: N=$N, L=$L, dx=$DX, dt=$dt, steps=$nsteps")
    println("  t from $T_START to $T_END code units (1.0 = 4217 Myr)")
    println("  V_REL=$V_REL (4700 km/s), box = 2 Mpc, dx = 62.5 kpc")
    for n in 1:nsteps
        full_step!(f, clusters, t, dt, r_c)
        t += dt
        if n % 25 == 0
            x_sub_bcg = V_REL * t
            @printf("  t=%.4f (%.0f Myr)  sub BCG x=%.3f\n", t, t * 4217, x_sub_bcg)
        end
    end
    x_sub_bcg = V_REL * T_END   # +0.361
    x_main_bcg = 0.0
    x_peak_sub = projected_peak(f, x_sub_bcg, 0.08)
    x_peak_main = projected_peak(f, x_main_bcg, 0.08)
    off_sub = x_peak_sub - x_sub_bcg    # target -0.0175 (-35 kpc)
    off_main = x_peak_main - x_main_bcg  # target -0.016 (-32 kpc)
    println("=== Bullet Cluster hydro result (t = $T_END, 150 Myr after closest approach) ===")
    @printf("  subcluster peak: x=%.4f, BCG x=%.4f, offset=%.4f code units (%.0f kpc), target -0.0175 (-35 kpc)\n",
            x_peak_sub, x_sub_bcg, off_sub, off_sub * 2000)
    @printf("  main peak:       x=%.4f, BCG x=%.4f, offset=%.4f code units (%.0f kpc), target -0.016 (-32 kpc)\n",
            x_peak_main, x_main_bcg, off_main, off_main * 2000)
    pass_sub = abs(off_sub - (-0.0175)) < 0.025
    pass_main = abs(off_main - (-0.016)) < 0.025
    @printf("  sub within 50 kpc of target: %s\n", pass_sub ? "PASS" : "FAIL")
    @printf("  main within 50 kpc of target: %s\n", pass_main ? "PASS" : "FAIL")
    (off_sub, off_main, pass_sub, pass_main)
end

if abspath(PROGRAM_FILE) == @__FILE__
    run_bullet()
end
