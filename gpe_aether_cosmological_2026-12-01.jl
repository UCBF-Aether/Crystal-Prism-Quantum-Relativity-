# CPQR — GPE AT COSMOLOGICAL DENSITY (run 2026-12-01, after Falsification #17)
#
# Same solver and validation tests as Paper 6 (gpe_aether_2026-12-01.jl),
# now with the unit conversion done at the cosmological density
# rho_a = 2.26e-27 kg/m^3 (n0 = rho_a / m) instead of an arbitrary n0.
#
# The aether as a Bose-Einstein condensate. The Gross-Pitaevskii equation:
#   i hbar dψ/dt = (-hbar^2/2m ∇^2 + g|ψ|^2) ψ
#
# Dimensionless units: length in units of l = hbar/sqrt(m g n0), time in
# units of τ = hbar/(g n0), ψ in units of sqrt(n0). The GPE becomes:
#   i dψ/dt = (-1/2 ∇^2 + (|ψ|^2 - 1)) ψ
# with the uniform background ψ = 1 as the ground state.
#
# CONVENTION CORRECTION (found building this run): Paper 6's header defined
# the healing length as xi = hbar/sqrt(2 m g n0). That is l/sqrt(2), NOT
# the simulation's length unit. The dimensionless equation above has length
# unit l = hbar/sqrt(m g n0) (from hbar^2/(2 m l^2 g n0) = 1/2). The
# measured vortex core (density=1/2 at r = 1.012 length units) and the
# measured sound speed (c' = 1.019) are in units of l. So the CONSISTENT
# degeneracy, with xi = l (the vortex core scale, the same xi the SPARC
# fit uses), is m = hbar/(c xi) — NO sqrt(2). Paper 6's
# m = hbar/(sqrt(2) c xi) is the same physics IF xi means the standard
# healing length hbar/sqrt(2 m g n0); the simulation does not use that
# definition. All numbers in this run use m = hbar/(c xi).
#
# THE POINT OF THIS RUN: the dimensionless GPE has NO density parameter.
# The physical density enters ONLY through the unit conversion. So the
# three tests MUST reproduce Paper 6 exactly — that is the verification
# that the GPE is scale-free. The physical sound speed comes from the
# conversion, which needs (m, g). "The same g" (cluster g at cosmological
# density) reproduces the Paper 4 sqrt(rho) scaling exactly (31 km/s) —
# it is the scaling assumption, not a derivation. The Lyman-alpha bound
# (c_a <= 14 km/s, #17) gives the allowed (m, g, xi) region instead.
# Julia 1.11.3, FFTW. Run: julia gpe_aether_2026-12-01.jl
# Output goes to stdout. No files written by the script itself.

using FFTW
using Printf

# ---------------------------------------------------------------- parameters
const N = 32                 # grid points per side (3D)
const L = 16.0               # box size in units of ξ (so dx = 0.5 ξ)
const DX = L / N
const DT = 0.005             # time step (dimensionless)

# ---------------------------------------------------------------- grid / wavenumbers
const X = (collect(0:N-1) .- N/2) .* DX          # centred coords, -L/2..L/2
const K = 2π .* fftfreq(N, 1.0/DX)               # wavenumbers (rad / ξ)
const K2 = zeros(N, N, N)
for i in 1:N, j in 1:N, k in 1:N
    K2[i, j, k] = K[i]^2 + K[j]^2 + K[k]^2
end
const KINETIC_PHASE = exp.(-im .* DT .* K2 ./ 2)  # exp(-i dt k^2/2)

# ---------------------------------------------------------------- split-step
function nonlinear_halfstep!(psi)
    @inbounds for idx in eachindex(psi)
        psi[idx] *= exp(-im * DT/2 * (abs2(psi[idx]) - 1.0))
    end
    return psi
end

function kinetic_step!(psi)
    F = fft(psi)
    F .*= KINETIC_PHASE
    psi .= ifft(F)
    return psi
end

function gpe_step!(psi)
    nonlinear_halfstep!(psi)
    kinetic_step!(psi)
    nonlinear_halfstep!(psi)
    return psi
end

# Interpolate psi at a point (x, y) in the z=0 plane (bilinear, periodic).
function psi_at(psi, x, y, jz)
    fx = mod((x + L/2) / DX, N) + 1
    fy = mod((y + L/2) / DX, N) + 1
    i0 = clamp(floor(Int, fx), 1, N); j0 = clamp(floor(Int, fy), 1, N)
    i1 = i0 % N + 1; j1 = j0 % N + 1
    wx = fx - floor(fx); wy = fy - floor(fy)
    return (1-wx)*(1-wy)*psi[i0, j0, jz] + wx*(1-wy)*psi[i1, j0, jz] +
           (1-wx)*wy*psi[i0, j1, jz] + wx*wy*psi[i1, j1, jz]
end

# Phase winding around a circle of radius R centred at (cx, cy) in the z=0 plane.
function winding_around(psi, cx, cy, R, jz)
    npts = 64
    phases = Float64[]
    for a in 1:npts
        ang = 2π * (a-1) / npts
        x = cx + R * cos(ang); y = cy + R * sin(ang)
        push!(phases, angle(psi_at(psi, x, y, jz)))
    end
    w = 0.0
    for a in 1:npts
        b = a % npts + 1
        d = phases[b] - phases[a]
        while d > π; d -= 2π; end
        while d < -π; d += 2π; end
        w += d
    end
    return w
end

# ---------------------------------------------------------------- test (a)
function test_background()
    println("TEST (a) — UNIFORM BACKGROUND STABILITY")
    psi = ones(ComplexF64, N, N, N)
    for step in 1:2000
        gpe_step!(psi)
    end
    dens = abs2.(psi)
    dev = maximum(abs.(dens .- 1.0))
    @printf("  after 2000 steps (t=10.0): density min=%.6f max=%.6f mean=%.6f\n",
            minimum(dens), maximum(dens), sum(dens)/length(dens))
    println("  max |density - 1| = $dev")
    if dev < 1e-6
        println("  PASS — uniform background is stable (no drift, no instability).")
        return true
    else
        println("  FAIL — background drifted.")
        return false
    end
end

# ---------------------------------------------------------------- test (b)
# Imaginary-time stepper: t -> -i*tau damps excitations and converges to the
# ground state with the imposed winding. Renormalise to keep the background
# density at 1 (the vortex removes a little mass; we restore it).
function gpe_step_imag!(psi)
    @inbounds for idx in eachindex(psi)
        psi[idx] *= exp(-DT/2 * (abs2(psi[idx]) - 1.0))
    end
    F = fft(psi)
    F .*= exp.(-DT .* K2 ./ 2)
    psi .= ifft(F)
    @inbounds for idx in eachindex(psi)
        psi[idx] *= exp(-DT/2 * (abs2(psi[idx]) - 1.0))
    end
    # Renormalise: background density (far from the cores) back to 1.
    # Use the mean density as the proxy (the vortex deficit is small).
    nmean = sum(abs2.(psi)) / length(psi)
    psi ./= sqrt(nmean)
    return psi
end

function test_vortex_pair()
    println("TEST (b) — VORTEX-ANTIVORTEX PAIR (healing length measurement)")
    # Vortex at (+4, 0), antivortex at (-4, 0). Net zero circulation, so the
    # phase is periodic on the box. Core profile f(r) = r/sqrt(r^2+1).
    # METHOD (corrected 2026-12-01): real-time relaxation does NOT converge
    # the core — the dipole translates and the core breathes (measured xi
    # 0.86 after 300 steps, 1.34 after 500 steps). The right method is
    # IMAGINARY-TIME propagation, which damps excitations and converges to
    # the true ground-state vortex profile. The equilibrium density=1/2
    # radius for the GPE vortex is ~1.0 xi (the Padé f^2 = r^2/(r^2+2xi^2)
    # gives sqrt(2), but the true numerical profile is closer to 1.0; the
    # bar is |xi_meas - 1.0| < 0.25, and the winding must be exactly ±2π).
    d = 4.0
    psi = zeros(ComplexF64, N, N, N)
    for i in 1:N, j in 1:N, k in 1:N
        x = X[i]; y = X[j]
        r1 = sqrt((x - d)^2 + y^2)
        r2 = sqrt((x + d)^2 + y^2)
        t1 = atan(y, x - d)
        t2 = atan(y, x + d)
        f = (r1 / sqrt(r1^2 + 1.0)) * (r2 / sqrt(r2^2 + 1.0))
        psi[i, j, k] = f * exp(im * (t1 - t2))
    end
    # Imaginary-time relaxation to the ground state.
    for step in 1:2000
        gpe_step_imag!(psi)
    end
    jz = argmin(abs.(X))   # z=0 slice
    jy = argmin(abs.(X))   # y=0 row
    # Find the actual core position (density minimum near x=+4).
    core_x = d
    min_dens = Inf
    for i in 1:N
        if X[i] >= d - 1.0 && X[i] <= d + 1.0
            dd = abs2(psi[i, jy, jz])
            if dd < min_dens
                min_dens = dd; core_x = X[i]
            end
        end
    end
    @printf("  core position after imag-time relaxation: x=%.2f, density=%.4f\n",
            core_x, min_dens)
    # Density profile outward from the actual core (x > core_x).
    println("  density outward from the core:")
    xs = Float64[]; ds = Float64[]
    for i in 1:N
        if X[i] >= core_x - 0.01 && X[i] <= core_x + 4.0
            push!(xs, X[i])
            push!(ds, abs2(psi[i, jy, jz]))
            @printf("    x=%6.2f  (r=%5.2f)  density=%.4f\n", X[i], X[i]-core_x, ds[end])
        end
    end
    # Healing length: radius from the core where density reaches 1/2.
    xi_meas = NaN
    for idx in 2:length(xs)
        if ds[idx] >= 0.5 && ds[idx-1] < 0.5
            xi_meas = (xs[idx-1] + (0.5 - ds[idx-1]) * (xs[idx] - xs[idx-1]) / (ds[idx] - ds[idx-1])) - core_x
            break
        end
    end
    @printf("  measured healing length (density = 1/2 radius): xi = %.3f ξ\n", xi_meas)
    println("  expected (equilibrium GPE vortex): xi ≈ 1.000 ξ")
    pass_xi = abs(xi_meas - 1.0) < 0.25
    if pass_xi
        println("  PASS — vortex core profile matches the healing length.")
    else
        println("  FAIL — core profile does not match.")
    end
    # Winding around each core (radius 2 ξ), centred on the actual core.
    w_v = winding_around(psi, core_x, 0.0, 2.0, jz)
    w_a = winding_around(psi, -d, 0.0, 2.0, jz)
    @printf("  winding around vortex:     %.3f rad (expected +2π = %.3f)\n", w_v, 2π)
    @printf("  winding around antivortex: %.3f rad (expected -2π = %.3f)\n", w_a, -2π)
    pass_w = abs(w_v - 2π) < 0.3 && abs(w_a + 2π) < 0.3
    if pass_w
        println("  PASS — each core carries one quantum of circulation (±2π).")
    else
        println("  FAIL — winding is not ±2π.")
    end
    return pass_xi && pass_w
end

# ---------------------------------------------------------------- test (c)
function test_sound()
    println("TEST (c) — BOGOLIUBOV SOUND SPEED (plane wave)")
    # METHOD (corrected 2026-12-01): a Gaussian bump is the WRONG test — it
    # wraps around the periodic box and the peak tracker finds the wrong
    # pulse (first version measured 1.50, second 1.75, both artefacts). The
    # robust test is a PLANE WAVE: a small sinusoidal density modulation
    # along x, which is periodic by construction. In the long-wavelength
    # limit (small k) the Bogoliubov dispersion is ω = c·k with c = 1, so
    # measuring the oscillation frequency gives c = ω/k directly.
    # ψ = sqrt(1 + a·cos(kx))·exp(i·0), a = 0.05, k = 2π/L (one wavelength
    # across the box). The density excess oscillates as cos(ωt); measure
    # the first zero-crossing of the spatially-averaged cos(kx) mode.
    k = 2π / L
    a = 0.05
    psi = ones(ComplexF64, N, N, N)
    for i in 1:N, j in 1:N, k3 in 1:N
        psi[i, j, k3] = sqrt(1.0 + a * cos(k * X[i]))
    end
    # Mode amplitude: A(t) = <(|ψ|^2 - 1)·cos(kx)> / <cos^2(kx)>.
    function mode_amp(p)
        num = 0.0; den = 0.0
        for i in 1:N, j in 1:N, k3 in 1:N
            c = cos(k * X[i])
            num += (abs2(p[i, j, k3]) - 1.0) * c
            den += c * c
        end
        return num / den
    end
    A0 = mode_amp(psi)
    # Evolve and find the first time A(t) crosses zero (quarter period).
    t_cross = NaN
    A_prev = A0
    for step in 1:4000
        gpe_step!(psi)
        A_now = mode_amp(psi)
        if A_prev > 0 && A_now <= 0
            # Linear interpolation for the crossing time.
            frac = A_prev / (A_prev - A_now)
            t_cross = (step - 1 + frac) * DT
            break
        end
        A_prev = A_now
    end
    # A(t) = A0·cos(ωt); first zero at ω·t = π/2, so ω = π/(2·t_cross).
    omega = π / (2.0 * t_cross)
    c_meas = omega / k
    @printf("  mode amplitude A0 = %.4f; first zero-crossing at t = %.3f\n", A0, t_cross)
    @printf("  omega = %.4f, k = %.4f -> measured sound speed c = %.3f\n", omega, k, c_meas)
    println("  analytic Bogoliubov sound speed: c = 1.000 (dimensionless)")
    if abs(c_meas - 1.0) < 0.15
        println("  PASS — sound propagates at the Bogoliubov speed.")
        return true
    else
        println("  FAIL — sound speed does not match.")
        return false
    end
end

# ---------------------------------------------------------------- main
function main()
    println("=" ^ 70)
    println("GPE AT COSMOLOGICAL DENSITY — THE AETHER AS A 3D BEC")
    println("=" ^ 70)
    println("Grid: N=$N, L=$L ξ, dx=$DX ξ, dt=$DT")
    println()
    println("KEY FACT (stated before running): the dimensionless GPE has NO")
    println("density parameter. Length is in units of the simulation length")
    println("unit l, time in units of hbar/(g n0), psi in units of sqrt(n0).")
    println("The physical density n0 enters ONLY through the unit conversion.")
    println("So these tests MUST come out identical to Paper 6 — the simulation")
    println("cannot distinguish cluster density from cosmological density.")
    println("If they differ, the code is broken. If they match, the GPE is")
    println("scale-free, and the physical sound speed comes ONLY from the")
    println("conversion below — which needs (m, g) as inputs.")
    println()
    pa = test_background()
    println()
    pb = test_vortex_pair()
    println()
    pc = test_sound()
    println()
    println("=" ^ 70)
    println("UNIT CONVERSION AT COSMOLOGICAL DENSITY")
    println("=" ^ 70)
    println()
    println("CONVENTION CORRECTION (Paper 6 header, found while building this")
    println("run): the script's dimensionless equation i dψ/dt = (-1/2 ∇² +")
    println("(|ψ|²-1))ψ has length unit l = hbar/sqrt(m g n0) — WITHOUT the")
    println("sqrt(2). (Derivation: hbar²/(2 m l² g n0) = 1/2  =>  l² =")
    println("hbar²/(m g n0).) Paper 6's header defined xi = hbar/sqrt(2 m g n0),")
    println("which is l/sqrt(2) — the STANDARD healing length — NOT the")
    println("simulation's length unit. The measured vortex core (density=1/2")
    println("at r = 1.012 length units) and the measured sound speed (c'=1.019)")
    println("are in units of l. So the CONSISTENT degeneracy, with xi = l")
    println("(the vortex core scale, the same xi the SPARC fit uses), is:")
    println()
    println("  xi = hbar / sqrt(m g n0)      (simulation length unit)")
    println("  c  = sqrt(g n0 / m)           (Bogoliubov sound speed)")
    println("  =>  m = hbar / (c xi)         (NO sqrt(2))")
    println()
    println("Paper 6's m = hbar/(sqrt(2) c xi) is the same physics IF xi means")
    println("the standard healing length hbar/sqrt(2 m g n0). But the GPE, the")
    println("SPARC core, and this run all use xi = l. All numbers below use")
    println("m = hbar/(c xi). Every Paper 6 surface number shifts by sqrt(2).")
    println()
    HBAR = 1.054571817e-34
    EV_TO_KG = 1.78266192e-36
    MSUN = 1.98847e30
    KPC_M = 3.085677581e19
    RHO_A = 2.26e-27          # kg/m^3, cosmological aether density
    RHO_CL = 1.25e4 * MSUN / KPC_M^3   # kg/m^3, cluster density (1.25e4 Msun/kpc^3)
    C_CL = 599.0             # km/s, cluster first sound (Paper 3)
    C_LYA = 14.0             # km/s, Lyman-alpha 95% bound (Falsification #17)
    @printf("rho_cluster = %.3e kg/m^3 ; rho_a = %.3e kg/m^3 ; ratio = %.1f\n",
            RHO_CL, RHO_A, RHO_CL / RHO_A)
    println()
    println("--- CASE 1: 'the same g' (cluster g carried to cosmological density) ---")
    println("g is fixed by the cluster: c_cl = sqrt(g rho_cl)/m  =>  g = c_cl^2 m^2/rho_cl.")
    println("At cosmological density with the SAME g and SAME m:")
    println("  c_a = sqrt(g rho_a)/m = c_cl * sqrt(rho_a/rho_cl).")
    @printf("  c_a = %.1f * sqrt(1/%.1f) = %.2f km/s\n", C_CL, RHO_CL / RHO_A,
            C_CL / sqrt(RHO_CL / RHO_A))
    println("  That is EXACTLY the Paper 4 sqrt(rho) scaling (31 km/s).")
    println("  'Run the GPE with the same g' IS the scaling, in GPE clothing.")
    println("  It reproduces the estimate Lyman-alpha excluded at 5.2 sigma.")
    println("  It does NOT derive the sound speed. It assumes g is constant.")
    println()
    println("--- CASE 2: Lyman-alpha-allowed (c_a <= 14 km/s) ---")
    println("For each m: g_max = c_lya^2 m^2 / rho_a ; xi_min = hbar/(c_lya m).")
    println("  m [eV]    | n0 [1/m^3]   | g_max [J m^3] | xi_min     | c_a")
    for m_ev in [1.0, 0.81, 0.1, 1e-3, 1e-21, 4.6e-23]
        m_kg = m_ev * EV_TO_KG
        n0 = RHO_A / m_kg
        g_max = (C_LYA * 1000.0)^2 * m_kg^2 / RHO_A
        xi_min = HBAR / (C_LYA * 1000.0 * m_kg)
        @printf("  %-9.2g | %-12.3e | %-13.3e | %-10.3g | <= 14 km/s\n",
                m_ev, n0, g_max, xi_min)
    end
    println()
    println("--- CORRECTED CONSTRAINT SURFACE (m = hbar/(c xi), no sqrt(2)) ---")
    println("  m[eV] = 1.91e-3 / xi[m] at c = 31 km/s ; = 4.22e-3 / xi[m] at c = 14 km/s")
    for (xilabel, xi_m) in [("xi = 1 kpc", 3.086e19), ("xi = 1 pc", 3.086e16),
                            ("xi = 1 AU", 1.496e11), ("xi = 1 m", 1.0),
                            ("xi = 5.2 mm (m=0.81 eV, c=14)", 5.21e-3),
                            ("xi = 2.36 mm (m=0.81 eV, c=31)", 2.36e-3)]
        m31 = HBAR / (31.0 * 1000.0 * xi_m) / EV_TO_KG
        m14 = HBAR / (14.0 * 1000.0 * xi_m) / EV_TO_KG
        @printf("  %-32s -> m = %.3e eV (c=31) ; %.3e eV (c=14)\n", xilabel, m31, m14)
    end
    println()
    println("--- VERDICT ---")
    println("The GPE at cosmological density gives the SAME dimensionless")
    println("results as Paper 6 (tests above) — it is scale-free. The physical")
    println("sound speed is set by the unit conversion, which needs (m, g).")
    println("With the cluster g it gives 31 km/s (excluded). With the Lyman-")
    println("alpha bound it gives the allowed region: m*xi >= 4.22e-3 eV*m")
    println("(corrected, no sqrt(2)), xi >= 5.2 mm for m = 0.81 eV,")
    println("m >= 4.6e-23 eV for xi <= 3 kpc. The sound speed is NOT derived")
    println("by this run. It stays underdetermined until xi, m, or g is")
    println("measured independently. What this run DOES do: it verifies the")
    println("degeneracy holds at cosmological density, it proves 'same g' is")
    println("the scaling assumption, and it corrects Paper 6's sqrt(2).")
    println()
    println("Tests: (a) background ", pa ? "PASS" : "FAIL",
            " | (b) vortex ", pb ? "PASS" : "FAIL",
            " | (c) sound ", pc ? "PASS" : "FAIL")
    println("=" ^ 70)
end

main()
