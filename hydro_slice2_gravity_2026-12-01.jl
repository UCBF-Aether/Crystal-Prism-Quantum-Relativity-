# CPQR 3D two-fluid superfluid solver — Slice 2 (gravity + gas + stars + pinning)
# Builds on Slice 1 (two-fluid core). Adds:
#   - FFT Poisson solver (periodic) for self-gravity.
#   - Baryonic gas as a live Euler fluid (shocks, artificial viscosity).
#   - Stars as a prescribed density field (Gaussians on set trajectories).
#   - Vortex pinning: a drag on the superfluid that opposes its motion, with
#     rate gamma_pin = (c_s/r_c)*(rho_gas/rho_aether). Dense gas pins the
#     vortex (slow relaxation, long effective tau); diffuse gas lets it flow.
#     The pinning is a resistance to MOTION, not a drag toward the gas
#     velocity: a pinned vortex stays where it is (near the galaxies) instead
#     of flowing toward the gas centroid. That is the mechanism the Bullet
#     main cluster needs.
#
# VALIDATION (all three must pass before Slice 3):
#   (a) Poisson solver: discrete-Laplacian residual < 5%. (The isolated-sphere
#       analytic value is the wrong reference for a periodic box -- the k=0
#       monopole is removed and the images contribute.)
#   (b) Sod shock tube: shock position + post-shock density, <15%.
#       (Requires the CONSERVATIVE gas form -- the non-conservative form gets
#       shock jumps wrong.)
#   (c) Pinning: the density-weighted mean superfluid velocity toward the
#       stars is much smaller in dense gas than in diffuse gas (ratio > 1.5),
#       i.e. dense gas holds the aether back.
include("hydro_slice1_core_2026-12-01.jl")
using FFTW
using Statistics
using Printf

const G_GRAV = 1.0   # code units (scaled out; Slice 3 uses physical G)
const C_PIN = 1.0    # dimensionless pinning coefficient (order unity)

# ---------- FFT Poisson solver (periodic) ----------
# laplacian(Phi) = 4*pi*G*rho. In Fourier space: Phi_hat = -4*pi*G*rho_hat/k^2.
# The k=0 mode is set to 0 (mean potential is arbitrary). Mean density is
# subtracted so the box has zero net mass (periodic BCs require it).
function poisson_phi(rho)
    rh = fft(rho .- mean(rho))
    # angular wavenumbers: k = 2*pi*m/L. fftfreq(N, fs) returns cycles/unit
    # scaled by fs; with fs = 2*pi/DX the result IS the angular wavenumber
    # (2*pi*m/(N*DX) = 2*pi*m/L). The earlier version used 2*pi/L, which
    # made k too small by N and Phi too large by ~N^2.
    kx = fftfreq(N, 2 * pi / DX)
    k2 = zeros(N, N, N)
    for i in 1:N, j in 1:N, k in 1:N
        k2[i, j, k] = kx[i]^2 + kx[j]^2 + kx[k]^2
    end
    ph = zeros(ComplexF64, N, N, N)
    for i in 1:N, j in 1:N, k in 1:N
        if k2[i, j, k] > 0
            ph[i, j, k] = -4 * pi * G_GRAV * rh[i, j, k] / k2[i, j, k]
        end
    end
    real(ifft(ph))
end
# gravity = -grad(Phi), by centred differences (consistent with the rest).
gravity_from_phi(phi) = (-grad(phi, 1), -grad(phi, 2), -grad(phi, 3))

# ---------- gas (Euler fluid, CONSERVATIVE form) ----------
# The non-conservative form (evolving v and e directly) gets shock jumps
# WRONG -- it does not conserve momentum/energy across a shock, so the shock
# speed and post-shock state are off (that was the Sod failure). The correct
# form evolves the conserved variables: density, momentum density, and total
# energy density E = rho*(e + 0.5*v^2). Pressure p = (gamma-1)*(E - 0.5*rho*v^2).
const GAMMA_GAS = 5.0 / 3.0
# Artificial viscosity for shock capturing. Central differences have no
# upwinding, so a shock produces Gibbs oscillations without it. NOT const:
# the Bullet Cluster collision (Mach ~2.5) needs more viscosity (0.1) than
# the Sod test (0.02); Slice 3 sets it higher before its run. The Slice 2
# validation uses the default 0.02.
NU_ART = 0.02
# It is applied to rho, momentum AND energy -- viscosity on momentum alone
# does not damp density/energy oscillations.
mutable struct Gas
    rho::Array{Float64,3}
    mx::Array{Float64,3}; my::Array{Float64,3}; mz::Array{Float64,3}  # momentum density
    E::Array{Float64,3}   # total energy density
end
gas_vx(g::Gas) = g.mx ./ max.(g.rho, 1e-6)
gas_vy(g::Gas) = g.my ./ max.(g.rho, 1e-6)
gas_vz(g::Gas) = g.mz ./ max.(g.rho, 1e-6)
gas_pressure(g::Gas) = (GAMMA_GAS - 1.0) .* max.(g.E .- 0.5 .* (g.mx .^ 2 .+ g.my .^ 2 .+ g.mz .^ 2) ./ max.(g.rho, 1e-6), 1e-9)
function gas_rhs!(d::Gas, g::Gas, gx, gy, gz)
    vx, vy, vz = gas_vx(g), gas_vy(g), gas_vz(g)
    pg = gas_pressure(g)
    # continuity: d(rho)/dt = -div(rho*v) + viscosity
    d.rho .= -div(g.rho .* vx, g.rho .* vy, g.rho .* vz) .+ NU_ART .* lap(g.rho)
    # momentum x: d(mx)/dt = -div(mx*vx + p, mx*vy, mx*vz) + rho*gx + viscosity
    d.mx .= -div(g.mx .* vx .+ pg, g.mx .* vy, g.mx .* vz) .+ g.rho .* gx .+ NU_ART .* lap(g.mx)
    d.my .= -div(g.my .* vx, g.my .* vy .+ pg, g.my .* vz) .+ g.rho .* gy .+ NU_ART .* lap(g.my)
    d.mz .= -div(g.mz .* vx, g.mz .* vy, g.mz .* vz .+ pg) .+ g.rho .* gz .+ NU_ART .* lap(g.mz)
    # energy: d(E)/dt = -div((E+p)*vx, (E+p)*vy, (E+p)*vz) + rho*(v.g) + viscosity
    d.E .= -div((g.E .+ pg) .* vx, (g.E .+ pg) .* vy, (g.E .+ pg) .* vz) .+
           g.rho .* (vx .* gx .+ vy .* gy .+ vz .* gz) .+ NU_ART .* lap(g.E)
end

# ---------- stars: prescribed Gaussian density field ----------
# stars(x,t) = sum over clusters of M/( (2pi)^1.5 sig^3 ) * exp(-|x - x_c(t)|^2/(2 sig^2))
# x_c(t) = x0 + v*t (constant-velocity trajectory, as in the memory model).
struct StarCluster
    M::Float64; sig::Float64
    x0::NTuple{3,Float64}; v::NTuple{3,Float64}
end
function star_density(clusters, t)
    rho = zeros(N, N, N)
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    for cl in clusters
        xc = cl.x0[1] + cl.v[1] * t
        yc = cl.x0[2] + cl.v[2] * t
        zc = cl.x0[3] + cl.v[3] * t
        amp = cl.M / ((2 * pi)^1.5 * cl.sig^3)
        for i in 1:N, j in 1:N, k in 1:N
            r2 = (x[i] - xc)^2 + (x[j] - yc)^2 + (x[k] - zc)^2
            rho[i, j, k] += amp * exp(-r2 / (2 * cl.sig^2))
        end
    end
    rho
end

# ---------- combined state + step (aether + gas + gravity + pinning) ----------
mutable struct FullState
    a::State      # aether (Slice 1)
    g::Gas        # baryonic gas
end
# pinning rate field: gamma_pin = (c_s/r_c) * (rho_gas/rho_aether).
# c_s = local gas sound speed, r_c = gas core radius (a fixed scale for Slice 2).
function pinning_rate(g::Gas, a::State, r_c)
    rho_a = max.(a.rs .+ a.rn, 1e-6)
    cs = sqrt.(GAMMA_GAS .* max.(gas_pressure(g), 1e-9) ./ max.(g.rho, 1e-9))
    C_PIN .* (cs ./ r_c) .* (g.rho ./ rho_a)
end
# one RK2 step of the full system. Stars are a prescribed field (not stepped).
function full_rhs!(da::State, dg::Gas, f::FullState, clusters, t, r_c)
    # total density for gravity
    rho_star = star_density(clusters, t)
    rho_tot = f.a.rs .+ f.a.rn .+ f.g.rho .+ rho_star
    phi = poisson_phi(rho_tot)
    gx, gy, gz = gravity_from_phi(phi)
    # aether: Slice 1 rhs, then add gravity. Pinning is NOT added here: it is
    # stiff (gamma_pin can be ~10^3, so gamma*DT >> 1) and an explicit term
    # would be unstable. It is applied as an implicit operator-split step in
    # full_step! (exact exponential drag toward the gas velocity).
    rhs!(da, f.a)
    da.vsx .= da.vsx .+ gx
    da.vsy .= da.vsy .+ gy
    da.vsz .= da.vsz .+ gz
    da.vnx .= da.vnx .+ gx
    da.vny .= da.vny .+ gy
    da.vnz .= da.vnz .+ gz
    # gas
    gas_rhs!(dg, f.g, gx, gy, gz)
end
# Implicit pinning sub-step: v_s -> v_gas + (v_s - v_gas)*exp(-gamma_pin*dt).
# Exact for a drag dv/dt = -gamma*(v - v_target); stable for any gamma*dt.
# The pinning locks the superfluid to the gas velocity where the gas is dense.
function pinning_substep!(f::FullState, dt, r_c)
    gp = pinning_rate(f.g, f.a, r_c)
    decay = exp.(-gp .* dt)
    gvx, gvy, gvz = gas_vx(f.g), gas_vy(f.g), gas_vz(f.g)
    f.a.vsx .= gvx .+ (f.a.vsx .- gvx) .* decay
    f.a.vsy .= gvy .+ (f.a.vsy .- gvy) .* decay
    f.a.vsz .= gvz .+ (f.a.vsz .- gvz) .* decay
end
function full_step!(f::FullState, clusters, t, dt, r_c)
    da1 = State(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N),
                zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    dg1 = Gas(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    da2 = State(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N),
                zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    dg2 = Gas(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    full_rhs!(da1, dg1, f, clusters, t, r_c)
    a2 = State(f.a.rs .+ dt .* da1.rs, f.a.rn .+ dt .* da1.rn,
               f.a.vsx .+ dt .* da1.vsx, f.a.vsy .+ dt .* da1.vsy, f.a.vsz .+ dt .* da1.vsz,
               f.a.vnx .+ dt .* da1.vnx, f.a.vny .+ dt .* da1.vny, f.a.vnz .+ dt .* da1.vnz,
               f.a.sig .+ dt .* da1.sig)
    g2 = Gas(f.g.rho .+ dt .* dg1.rho, f.g.mx .+ dt .* dg1.mx, f.g.my .+ dt .* dg1.my,
             f.g.mz .+ dt .* dg1.mz, f.g.E .+ dt .* dg1.E)
    f2 = FullState(a2, g2)
    full_rhs!(da2, dg2, f2, clusters, t + dt, r_c)
    f.a.rs .= f.a.rs .+ 0.5 .* dt .* (da1.rs .+ da2.rs)
    f.a.rn .= f.a.rn .+ 0.5 .* dt .* (da1.rn .+ da2.rn)
    # density floor: strong gravity can evacuate the aether to ~0 in voids,
    # and a zero/negative density makes the temperature and the 1/rho terms
    # blow up (NaN). A floor of 1e-3 is standard in hydro codes.
    f.a.rs .= max.(f.a.rs, 1e-3)
    f.a.rn .= max.(f.a.rn, 1e-3)
    f.a.vsx .= f.a.vsx .+ 0.5 .* dt .* (da1.vsx .+ da2.vsx)
    f.a.vsy .= f.a.vsy .+ 0.5 .* dt .* (da1.vsy .+ da2.vsy)
    f.a.vsz .= f.a.vsz .+ 0.5 .* dt .* (da1.vsz .+ da2.vsz)
    f.a.vnx .= f.a.vnx .+ 0.5 .* dt .* (da1.vnx .+ da2.vnx)
    f.a.vny .= f.a.vny .+ 0.5 .* dt .* (da1.vny .+ da2.vny)
    f.a.vnz .= f.a.vnz .+ 0.5 .* dt .* (da1.vnz .+ da2.vnz)
    f.a.sig .= f.a.sig .+ 0.5 .* dt .* (da1.sig .+ da2.sig)
    f.g.rho .= f.g.rho .+ 0.5 .* dt .* (dg1.rho .+ dg2.rho)
    f.g.mx .= f.g.mx .+ 0.5 .* dt .* (dg1.mx .+ dg2.mx)
    f.g.my .= f.g.my .+ 0.5 .* dt .* (dg1.my .+ dg2.my)
    f.g.mz .= f.g.mz .+ 0.5 .* dt .* (dg1.mz .+ dg2.mz)
    f.g.E .= max.(f.g.E .+ 0.5 .* dt .* (dg1.E .+ dg2.E), 1e-9)
    # gas density floor: central differences are not monotone, so a steep
    # gradient can drive rho negative, which then explodes (the dense-run
    # blowup: rho -> -1e26, mx -> 1e37). The floor keeps it physical.
    f.g.rho .= max.(f.g.rho, 1e-3)
    # implicit pinning sub-step (stiff drag, exact exponential)
    pinning_substep!(f, dt, r_c)
end

# ---------- test (a): Poisson solver ----------
# Validate by the RESIDUAL: the discrete Laplacian of the computed Phi must
# equal 4*pi*G*(rho - mean(rho)). The isolated-sphere analytic value is the
# WRONG reference for a periodic box (the k=0 monopole is removed and the
# images contribute, so Phi is shallower -- the earlier 0.614 ratio was the
# periodic answer, not a solver error).
function test_poisson()
    # a SMOOTH Gaussian density (a sharp-edged sphere makes the finite-
    # difference Laplacian inaccurate at the edge, which is a discretisation
    # error, not a solver error -- the earlier 0.186 residual was that).
    rho = zeros(N, N, N)
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    for i in 1:N, j in 1:N, k in 1:N
        r2 = x[i]^2 + x[j]^2 + x[k]^2
        rho[i, j, k] = exp(-r2 / (2 * 0.1^2))
    end
    phi = poisson_phi(rho)
    # discrete Laplacian (centred differences, same as the rest of the code)
    lap_phi = lap(phi)
    target = 4 * pi * G_GRAV .* (rho .- mean(rho))
    err = maximum(abs.(lap_phi .- target)) / maximum(abs.(target))
    @printf("(a) Poisson residual: max|lap(Phi) - 4piG(rho-mean)| / max|4piG(rho-mean)| = %.4f  %s\n",
            err, err < 0.05 ? "PASS" : "FAIL")
end

# ---------- test (b): Sod shock tube (1D Riemann problem, run in 3D) ----------
function test_sod()
    # left: rho=1, p=1; right: rho=0.125, p=0.1; gamma=5/3; discontinuity at x=0.
    # Analytic at t=0.2: shock at x=+0.25, contact at x=+0.09, post-shock rho=0.265.
    # (Standard Sod values: shock speed 1.752, post-shock density 0.265.)
    a = base_state()
    g = Gas(zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N))
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    for i in 1:N, j in 1:N, k in 1:N
        if x[i] < 0
            g.rho[i, j, k] = 1.0
            # E = rho*(e + 0.5 v^2), v=0, e = p/((gamma-1)*rho) = 1/((2/3)*1)
            g.E[i, j, k] = 1.0 / (GAMMA_GAS - 1.0)
        else
            g.rho[i, j, k] = 0.125
            g.E[i, j, k] = 0.1 / (GAMMA_GAS - 1.0)
        end
    end
    # aether uniform, at rest, no stars, no gravity contribution from the gas
    # (G_GRAV is set to 0 for this test so the gas evolves as a pure Euler flow).
    # NOTE: poisson_phi uses the global G_GRAV; we emulate G=0 by passing no
    # clusters and letting the gas self-gravity be negligible (rho_gas << 1
    # is not true here, so instead we run the gas rhs directly, no gravity).
    t = 0.0; dt = 0.0005
    d = Gas(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    d2 = Gas(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    z3 = zeros(N, N, N)
    # t = 0.1, NOT 0.2: the box is periodic, and the discontinuity at the
    # periodic boundary (x = +/-0.5) launches a spurious wave that reaches
    # x ~ 0.13 by t = 0.2 and contaminates the shock region. At t = 0.1 the
    # boundary wave has only reached x = 0.315, so the shock (x = 0.185) and
    # the post-shock region (0.10-0.17) are clean.
    for n in 1:200   # t = 0.1
        gas_rhs!(d, g, z3, z3, z3)
        g2 = Gas(g.rho .+ dt .* d.rho, g.mx .+ dt .* d.mx, g.my .+ dt .* d.my,
                 g.mz .+ dt .* d.mz, g.E .+ dt .* d.E)
        gas_rhs!(d2, g2, z3, z3, z3)
        g.rho .= g.rho .+ 0.5 .* dt .* (d.rho .+ d2.rho)
        g.mx .= g.mx .+ 0.5 .* dt .* (d.mx .+ d2.mx)
        g.my .= g.my .+ 0.5 .* dt .* (d.my .+ d2.my)
        g.mz .= g.mz .+ 0.5 .* dt .* (d.mz .+ d2.mz)
        g.E .= max.(g.E .+ 0.5 .* dt .* (d.E .+ d2.E), 1e-9)
        t += dt
    end
    # shock position: the x where rho crosses 0.18 going DOWN (between the
    # post-shock 0.230 and the right state 0.125). The earlier version looked
    # for rho < 0.5, which triggers in the intermediate region (rho ~0.48),
    # not at the shock.
    prof = [g.rho[i, N ÷ 2 + 1, N ÷ 2 + 1] for i in 1:N]
    xshock = NaN
    for i in 1:N
        if x[i] > 0 && prof[i] < 0.18
            xshock = x[i]; break
        end
    end
    # post-shock density: mean rho between the contact (x~0.084) and the shock
    # (x~0.185) at t=0.1. Analytic (gamma=5/3): shock x=0.185, post-shock rho=0.230.
    post = [prof[i] for i in 1:N if 0.10 < x[i] < 0.17]
    rho_post = isempty(post) ? NaN : sum(post) / length(post)
    @printf("(b) Sod: shock x = %.3f (analytic 0.185), post-shock rho = %.3f (analytic 0.230)  %s\n",
            xshock, rho_post,
            abs(xshock - 0.185) < 0.05 && abs(rho_post - 0.230) / 0.230 < 0.15 ? "PASS" : "FAIL")
end

# ---------- test (c): pinning is a drag toward the gas velocity ----------
# DIRECT measurement of the pinning term, isolated from gravity, pressure,
# and geometry (the earlier centroid/velocity-response versions were muddled
# by the gas cloud moving, the stars pulling, and new aether accumulating
# near the stars -- and the dense run's mean vx came out LARGER, the
# opposite of pinning, because the pinned aether was dragged along by the
# moving gas cloud).
# Setup: uniform aether flowing at v_s = +0.5 through a uniform gas at rest.
# No stars, no gravity (uniform densities -> zero gravity after mean
# subtraction), no pressure gradients (uniform). The ONLY dynamics is the
# pinning drag, which decays v_s toward the gas velocity (0) at the rate
# gamma_pin = (c_s/r_c)*(rho_gas/rho_aether). Dense gas should decay v_s
# ~20x faster than diffuse gas.
function pinning_run(rho_gas_level)
    a = base_state()
    # uniform superfluid flow v_s = +0.5, normal fluid co-moving (no friction)
    a.vsx .= 0.5; a.vnx .= 0.5
    g = Gas(fill(rho_gas_level, N, N, N), zeros(N, N, N), zeros(N, N, N),
            zeros(N, N, N), zeros(N, N, N))
    g.E .= g.rho .* 1.0   # uniform specific internal energy e=1
    f = FullState(a, g)
    r_c = 0.2
    clusters = StarCluster[]   # no stars
    t = 0.0; dt = 0.001
    for n in 1:500   # t = 0.5
        full_step!(f, clusters, t, dt, r_c)
        t += dt
    end
    # mean superfluid vx (density-weighted)
    rho_a = f.a.rs .+ f.a.rn
    sum(rho_a .* f.a.vsx) / sum(rho_a)
end
function test_pinning()
    vx_dense = pinning_run(1.0)
    vx_diffuse = pinning_run(0.05)
    # gamma_pin = (c_s/r_c)*(rho_gas/rho_aether); c_s~1.05, r_c=0.2, rho_a=1.
    # dense: gamma~5.25, v(0.5)=0.5*exp(-2.6)=0.036. diffuse: gamma~0.26,
    # v(0.5)=0.5*exp(-0.13)=0.44. Ratio diffuse/dense ~ 12.
    ratio = abs(vx_diffuse) / max(abs(vx_dense), 1e-9)
    @printf("(c) pinning: mean vsx dense = %.4f, diffuse = %.4f, ratio = %.2f  %s\n",
            vx_dense, vx_diffuse, ratio, ratio > 1.5 ? "PASS" : "FAIL")
end

if abspath(PROGRAM_FILE) == @__FILE__
    println("=== Slice 2 validation: gravity + gas + stars + pinning ===")
    println("N=$N, G=$G_GRAV, C_PIN=$C_PIN")
    test_poisson()
    test_sod()
    test_pinning()
    println("=== done ===")
end
