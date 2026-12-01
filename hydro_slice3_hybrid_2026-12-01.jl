# CPQR 3D superfluid hydrodynamics — Slice 3' (hybrid): live aether, prescribed gas
# The full two-cluster collision (Slice 3) is BLOCKED: central differences
# blow up at the Mach ~2.5 collision. Slice 3' isolates the question the
# Bullet test actually asks -- the AETHER's peak position -- by prescribing
# the gas motion (moving Gaussians, as in the 1D memory model; the gas lag
# D=194/209 kpc is an observed input) and running the AETHER by full hydro
# (two-fluid + gravity + pinning from the prescribed gas). No velocity
# discontinuity, no shock: the central-difference scheme is stable here.
#
# SETUP (per subcluster, in its own frame: x=0 at the BCG/stars, x<0 toward
# the gas, exactly as in the 1D memory model):
#   - Stars: Gaussian, fixed at origin.
#   - Gas: Gaussian, centre moves 0 -> -D over T=150 Myr (velocity -D/T).
#   - Aether: live two-fluid, initialised to the baryonic density at t=0,
#     velocity 0. Evolves under gravity (aether + gas + stars) and pinning
#     (from the prescribed gas density).
#   - At t=T, project rho_s along z, find the peak. Targets: sub -35 kpc,
#     main +32 kpc (in this frame; the main's +32 is the overshoot, beyond
#     the galaxies away from the gas).
#
# CODE UNITS (G=1, box L=1.0): L0=2 Mpc, M0=1e14 M_sun, T0=4217 Myr,
# V0=464 km/s, density unit 1.25e4 M_sun/kpc^3.
#   sub:  M_gas=8.88e12 (0.0888), M_star=1.85e12 (0.0185), D=194 kpc (0.097),
#         sigma_gas=200 kpc (0.10), sigma_star=100 kpc (0.05), T=150 Myr (0.0356)
#   main: M_gas=2.05e14 (2.05), M_star=4.46e12 (0.0446), D=209 kpc (0.1045),
#         sigma_gas=371 kpc (0.1855), sigma_star=268 kpc (0.134), T=150 Myr (0.0356)
# PRE-REGISTERED BARS: peak within 50 kpc (0.025 code units) of the target
# for EACH subcluster, with NO fitted parameters (C_PIN=1, G_MF=2 as validated).
include("hydro_slice2_gravity_2026-12-01.jl")
using Printf

const T_RUN = 0.0356   # 150 Myr in code units

# ---------- prescribed gas density at time t ----------
# Gas centre moves 0 -> -D over T_RUN. Returns the gas density field and
# the (uniform) gas velocity in x.
function prescribed_gas(M_gas, sig_gas, D, t)
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    x_c = -D * (t / T_RUN)
    amp = M_gas / ((2 * pi)^1.5 * sig_gas^3)
    rho = zeros(N, N, N)
    for i in 1:N, j in 1:N, k in 1:N
        r2 = (x[i] - x_c)^2 + x[j]^2 + x[k]^2
        rho[i, j, k] = 0.001 + amp * exp(-r2 / (2 * sig_gas^2))
    end
    v_gas_x = -D / T_RUN
    rho, v_gas_x
end

# ---------- hybrid step: live aether + prescribed gas + prescribed stars ----------
# Mirrors Slice 2's full_step! but the gas is a prescribed field (not evolved).
# a: the aether State (mutated in place). gas_rho: prescribed gas density.
# v_gas_x: the gas velocity in x. c_s: the gas sound speed (constant per
# subcluster; the pinning rate is gamma = C_PIN*(c_s/r_c)*(rho_gas/rho_a)).
# clusters: prescribed stars. r_c: gas core radius for the pinning rate.
function hybrid_step!(a::State, gas_rho, v_gas_x, c_s, clusters, t, dt, r_c)
    # --- gravity: Poisson from aether + gas + stars ---
    star_rho = star_density(clusters, t)
    rho_tot = (a.rs .+ a.rn) .+ gas_rho .+ star_rho
    phi = poisson_phi(rho_tot)
    gx = -grad(phi, 1); gy = -grad(phi, 2); gz = -grad(phi, 3)
    # --- RK2 for the aether, with gravity added to the velocity RHS ---
    d1 = State(zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N),
               zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N),
               zeros(N, N, N))
    rhs!(d1, a)
    d1.vsx .+= gx; d1.vsy .+= gy; d1.vsz .+= gz
    d1.vnx .+= gx; d1.vny .+= gy; d1.vnz .+= gz
    a1 = State(a.rs .+ dt .* d1.rs, a.rn .+ dt .* d1.rn,
               a.vsx .+ dt .* d1.vsx, a.vsy .+ dt .* d1.vsy, a.vsz .+ dt .* d1.vsz,
               a.vnx .+ dt .* d1.vnx, a.vny .+ dt .* d1.vny, a.vnz .+ dt .* d1.vnz,
               a.sig .+ dt .* d1.sig)
    d2 = State(zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N),
               zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N),
               zeros(N, N, N))
    rhs!(d2, a1)
    d2.vsx .+= gx; d2.vsy .+= gy; d2.vsz .+= gz
    d2.vnx .+= gx; d2.vny .+= gy; d2.vnz .+= gz
    a.rs .= a.rs .+ 0.5 .* dt .* (d1.rs .+ d2.rs)
    a.rn .= a.rn .+ 0.5 .* dt .* (d1.rn .+ d2.rn)
    a.rs .= max.(a.rs, 1e-3)
    a.rn .= max.(a.rn, 1e-3)
    a.vsx .= a.vsx .+ 0.5 .* dt .* (d1.vsx .+ d2.vsx)
    a.vsy .= a.vsy .+ 0.5 .* dt .* (d1.vsy .+ d2.vsy)
    a.vsz .= a.vsz .+ 0.5 .* dt .* (d1.vsz .+ d2.vsz)
    a.vnx .= a.vnx .+ 0.5 .* dt .* (d1.vnx .+ d2.vnx)
    a.vny .= a.vny .+ 0.5 .* dt .* (d1.vny .+ d2.vny)
    a.vnz .= a.vnz .+ 0.5 .* dt .* (d1.vnz .+ d2.vnz)
    a.sig .= a.sig .+ 0.5 .* dt .* (d1.sig .+ d2.sig)
    # --- pinning sub-step (implicit): v_s -> v_gas + (v_s - v_gas)*exp(-g*dt) ---
    # gamma_pin = C_PIN*(c_s/r_c)*(rho_gas/rho_aether), as in Slice 2.
    rho_a = max.(a.rs .+ a.rn, 1e-6)
    gp = C_PIN .* (c_s / r_c) .* (gas_rho ./ rho_a)
    decay = exp.(-gp .* dt)
    a.vsx .= v_gas_x .+ (a.vsx .- v_gas_x) .* decay
    a.vsy .= 0.0 .+ (a.vsy .- 0.0) .* decay
    a.vsz .= 0.0 .+ (a.vsz .- 0.0) .* decay
end

# ---------- run one subcluster ----------
# c_s: the gas sound speed (code units) -- main 4.16 (14 keV), sub 2.72 (6 keV).
function run_subcluster(name, M_gas, sig_gas, M_star, sig_star, D, x_target, c_s)
    a = base_state()
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    # initial aether: matches the baryonic density at t=0 (gas at centre).
    gas0, _ = prescribed_gas(M_gas, sig_gas, D, 0.0)
    amp_s = M_star / ((2 * pi)^1.5 * sig_star^3)
    for i in 1:N, j in 1:N, k in 1:N
        r2 = x[i]^2 + x[j]^2 + x[k]^2
        rho_star = amp_s * exp(-r2 / (2 * sig_star^2))
        rho_bar = gas0[i, j, k] + rho_star
        a.rs[i, j, k] = 0.5 * rho_bar
        a.rn[i, j, k] = 0.5 * rho_bar
        a.sig[i, j, k] = rho_bar
    end
    clusters = [StarCluster(M_star, sig_star, (0.0, 0.0, 0.0), (0.0, 0.0, 0.0))]
    r_c = sig_gas
    dt = 0.0005
    t = 0.0
    nsteps = round(Int, T_RUN / dt)
    for n in 1:nsteps
        gas_rho, v_gas_x = prescribed_gas(M_gas, sig_gas, D, t)
        hybrid_step!(a, gas_rho, v_gas_x, c_s, clusters, t, dt, r_c)
        t += dt
    end
    # --- peak: project rho_s along z, centroid above half-max in |x|<0.08 ---
    sig2 = dropdims(sum(a.rs, dims=3), dims=3)
    idx = [i for i in 1:N if abs(x[i]) < 0.08]
    sub = sig2[idx, :]
    mx = maximum(sub)
    num = 0.0; den = 0.0
    for (ii, i) in enumerate(idx), j in 1:N
        w = max(sub[ii, j] - 0.5 * mx, 0.0)
        num += x[i] * w; den += w
    end
    x_peak = den > 0 ? num / den : NaN
    off_kpc = x_peak * 2000
    target_kpc = x_target * 2000
    pass = abs(x_peak - x_target) < 0.025
    @printf("  %s: peak x=%.4f (%.0f kpc), target %.4f (%.0f kpc)  %s\n",
            name, x_peak, off_kpc, x_target, target_kpc, pass ? "PASS" : "FAIL")
    (x_peak, pass)
end

function run_hybrid()
    println("=== Slice 3' hybrid: live aether + prescribed gas (Bullet Cluster) ===")
    println("  N=$N, dx=$DX (62.5 kpc), dt=0.0005, steps=$(round(Int, T_RUN/0.0005))")
    run_subcluster("subcluster", 0.0888, 0.10, 0.0185, 0.05, 0.097, -0.0175, 2.72)
    run_subcluster("main", 2.05, 0.1855, 0.0446, 0.134, 0.1045, +0.016, 4.16)
end

if abspath(PROGRAM_FILE) == @__FILE__
    run_hybrid()
end
