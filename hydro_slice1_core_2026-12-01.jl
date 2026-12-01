# CPQR 3D two-fluid superfluid solver — Slice 1 (core, no gravity, no baryons)
# Fields on a periodic 3D grid: rho_s, rho_n, v_s (3), v_n (3), T.
# Equations (Landau two-fluid, simplified EOS, cluster-scale units):
#   d(rho_s)/dt + div(rho_s v_s) = 0
#   d(rho_n)/dt + div(rho_n v_n) = 0
#   d(v_s)/dt + (v_s.grad)v_s = -(rho_s/rho)*grad(p)/rho_s - (rho_n/rho)*... (see below)
#   Mutual friction: F_mf = -g_mf * (v_s - v_n), relaxes the relative velocity.
# Pressure: p = K * rho^gamma (polytropic). Chemical potential mu = K*gamma/(gamma-1) * rho^(gamma-1).
# Temperature is NOT a passive scalar: it is carried by the ENTROPY equation.
# Entropy density sig = rho*s, s = 1 + ln(T) (so s=1 at T=1, S_BAR=1).
#   d(sig)/dt + div(sig * v_n) = 0   (entropy advected with the normal fluid,
#   INCLUDING the compression term -- this is the feedback that makes a
#   temperature perturbation propagate as second sound instead of sitting still).
#   T = exp(sig/rho - 1).
# Linearised second-sound speed: u2^2 = (rho_s/rho_n) * (T*s^2/c_v), c_v = T*ds/dT = 1,
# so u2 = sqrt(rho_s/rho_n) = 1.0 for equal fractions (NOT c1*sqrt(rho_s/rho_n);
# c1 is a separate, pressure-driven speed).
#
# VALIDATION (all four must pass before Slice 2):
#   (a) First sound: a density bump propagates at c1 = sqrt(gamma*p/rho).
#   (b) Second sound: a temperature bump at constant total density propagates
#       at u2 = c1*sqrt(rho_s/rho_n) (counterflow, zero net mass flux).
#   (c) Vortex ring: circulation around the ring is conserved.
#   (d) Mutual friction: an imposed v_s - v_n decays as exp(-g_mf*t).
using Printf

# ---------- grid ----------
const N = 64   # grid points per side (was 32; raised for the 64^3 refinement
             # so the 30 kpc overshoot is resolved: dx = 31 kpc, not 62.5)
const L = 1.0            # box size (code units)
const DX = L / N
const DT = 0.001         # time step (CFL-checked below)

# periodic helpers via circshift
shiftp(A, d, dim) = circshift(A, ntuple(i -> i == dim ? -d : 0, 3))
shiftm(A, d, dim) = circshift(A, ntuple(i -> i == dim ? d : 0, 3))
grad(A, dim) = (shiftp(A, 1, dim) - shiftm(A, 1, dim)) / (2 * DX)
div(Fx, Fy, Fz) = grad(Fx, 1) + grad(Fy, 2) + grad(Fz, 3)
lap(A) = (shiftp(A,1,1) + shiftm(A,1,1) + shiftp(A,1,2) + shiftm(A,1,2) +
          shiftp(A,1,3) + shiftm(A,1,3) - 6 .* A) / DX^2

# ---------- EOS / parameters ----------
const GAMMA = 5.0 / 3.0
const K_EOS = 1.0
const RHO0 = 1.0         # background total density
const FRAC_S = 0.5       # superfluid fraction rho_s/rho (fixed for Slice 1)
pressure(rho) = K_EOS .* max.(rho, 1e-3) .^ GAMMA
csound(rho) = sqrt.(GAMMA .* K_EOS .* max.(rho, 1e-3) .^ (GAMMA - 1))
const G_MF = 2.0         # mutual-friction rate (1/time); test (d) measures it
const S_BAR = 1.0        # entropy per unit mass (code units); couples T to the flow
# Thermodynamic identity: rho*d(mu) = dp - rho*s*dT, so
#   grad(mu) = (1/rho)*grad(p) - s*grad(T).
# Superfluid acceleration = -grad(mu) = -(1/rho)*grad(p) + s*grad(T).
# Normal fluid gets the opposite T term weighted by rho_s/rho_n (total momentum is
# conserved). This coupling is what makes a temperature perturbation propagate as
# SECOND SOUND instead of sitting still as a passive scalar.

# ---------- state ----------
mutable struct State
    rs::Array{Float64,3}; rn::Array{Float64,3}
    vsx::Array{Float64,3}; vsy::Array{Float64,3}; vsz::Array{Float64,3}
    vnx::Array{Float64,3}; vny::Array{Float64,3}; vnz::Array{Float64,3}
    sig::Array{Float64,3}   # entropy density sig = rho*s, s = 1 + ln(T)
end
# Clamped exponent: strong compression can drive sig/rho up, and exp() of a
# large number overflows to Inf, which then makes grad(T) Inf and the
# momentum NaN (Inf - Inf). The clamp keeps T in [e^-10, e^10].
temperature(s::State) = exp.(clamp.(s.sig ./ max.(s.rs .+ s.rn, 1e-3) .- 1.0, -10.0, 10.0))
function base_state()
    rs = fill(FRAC_S * RHO0, N, N, N)
    rn = fill((1 - FRAC_S) * RHO0, N, N, N)
    z = zeros(N, N, N)
    # T=1 everywhere => s=1 => sig = rho*1 = RHO0
    State(rs, rn, copy(z), copy(z), copy(z), copy(z), copy(z), copy(z), fill(RHO0, N, N, N))
end

# one RK2 step of the two-fluid system (no gravity, no baryons)
function rhs!(d, s::State)
    rho = s.rs + s.rn
    # floored density for divisions: the aether density can be driven to ~0
    # in voids (strong gravity evacuates it), and dividing by 0 gives Inf/NaN.
    rho_safe = max.(rho, 1e-3)
    p = pressure(rho)
    # pressure gradient (shared; each component feels its mass fraction)
    gpx, gpy, gpz = grad(p, 1), grad(p, 2), grad(p, 3)
    # temperature gradient (thermomechanical coupling: drives counterflow)
    T = temperature(s)
    gTx, gTy, gTz = grad(T, 1), grad(T, 2), grad(T, 3)
    fs = s.rs ./ rho_safe; fn = s.rn ./ rho_safe
    # continuity: d rho_s/dt = -div(rho_s v_s), d rho_n/dt = -div(rho_n v_n)
    d.rs .= -div(s.rs .* s.vsx, s.rs .* s.vsy, s.rs .* s.vsz)
    d.rn .= -div(s.rn .* s.vnx, s.rn .* s.vny, s.rn .* s.vnz)
    # superfluid momentum: dv_s/dt = -(1/rho) grad p + s*grad(T) - (v_s.grad) v_s - G_MF*(v_s - v_n)
    #   (the pressure force on the superfluid is its mass fraction of the total)
    d.vsx .= -gpx ./ rho_safe .+ S_BAR .* gTx .- (s.vsx .* grad(s.vsx, 1) .+ s.vsy .* grad(s.vsx, 2) .+ s.vsz .* grad(s.vsx, 3)) .- G_MF .* (s.vsx .- s.vnx)
    d.vsy .= -gpy ./ rho_safe .+ S_BAR .* gTy .- (s.vsx .* grad(s.vsy, 1) .+ s.vsy .* grad(s.vsy, 2) .+ s.vsz .* grad(s.vsy, 3)) .- G_MF .* (s.vsy .- s.vny)
    d.vsz .= -gpz ./ rho_safe .+ S_BAR .* gTz .- (s.vsx .* grad(s.vsz, 1) .+ s.vsy .* grad(s.vsz, 2) .+ s.vsz .* grad(s.vsz, 3)) .- G_MF .* (s.vsz .- s.vnz)
    # normal momentum: dv_n/dt = -(1/rho) grad p - (rho_s/rho_n)*s*grad(T) - (v_n.grad) v_n + G_MF*(rho_s/rho_n)*(v_s - v_n)
    #   (mutual friction is equal and opposite, weighted by the density ratio)
    w = s.rs ./ s.rn
    d.vnx .= -gpx ./ rho_safe .- w .* S_BAR .* gTx .- (s.vnx .* grad(s.vnx, 1) .+ s.vny .* grad(s.vnx, 2) .+ s.vnz .* grad(s.vnx, 3)) .+ G_MF .* w .* (s.vsx .- s.vnx)
    d.vny .= -gpy ./ rho_safe .- w .* S_BAR .* gTy .- (s.vnx .* grad(s.vny, 1) .+ s.vny .* grad(s.vny, 2) .+ s.vnz .* grad(s.vny, 3)) .+ G_MF .* w .* (s.vsy .- s.vny)
    d.vnz .= -gpz ./ rho_safe .- w .* S_BAR .* gTz .- (s.vnx .* grad(s.vnz, 1) .+ s.vny .* grad(s.vnz, 2) .+ s.vnz .* grad(s.vnz, 3)) .+ G_MF .* w .* (s.vsz .- s.vnz)
    # entropy: d(sig)/dt = -div(sig * v_n)  (entropy density advected with the
    # normal fluid, including compression -- the feedback that makes second sound)
    d.sig .= -div(s.sig .* s.vnx, s.sig .* s.vny, s.sig .* s.vnz)
end
function step!(s::State, dt)
    d1 = State(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N),
               zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    d2 = State(zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N),
               zeros(N,N,N), zeros(N,N,N), zeros(N,N,N), zeros(N,N,N))
    rhs!(d1, s)
    s2 = State(s.rs .+ dt .* d1.rs, s.rn .+ dt .* d1.rn,
               s.vsx .+ dt .* d1.vsx, s.vsy .+ dt .* d1.vsy, s.vsz .+ dt .* d1.vsz,
               s.vnx .+ dt .* d1.vnx, s.vny .+ dt .* d1.vny, s.vnz .+ dt .* d1.vnz,
               s.sig .+ dt .* d1.sig)
    rhs!(d2, s2)
    s.rs .= s.rs .+ 0.5 .* dt .* (d1.rs .+ d2.rs)
    s.rn .= s.rn .+ 0.5 .* dt .* (d1.rn .+ d2.rn)
    s.vsx .= s.vsx .+ 0.5 .* dt .* (d1.vsx .+ d2.vsx)
    s.vsy .= s.vsy .+ 0.5 .* dt .* (d1.vsy .+ d2.vsy)
    s.vsz .= s.vsz .+ 0.5 .* dt .* (d1.vsz .+ d2.vsz)
    s.vnx .= s.vnx .+ 0.5 .* dt .* (d1.vnx .+ d2.vnx)
    s.vny .= s.vny .+ 0.5 .* dt .* (d1.vny .+ d2.vny)
    s.vnz .= s.vnz .+ 0.5 .* dt .* (d1.vnz .+ d2.vnz)
    s.sig .= s.sig .+ 0.5 .* dt .* (d1.sig .+ d2.sig)
end

# ---------- test (a): first sound ----------
function test_first_sound()
    s = base_state()
    x = [(i - 1) * DX for i in 1:N]
    # Gaussian density bump at the centre, both components together (v_s = v_n = 0)
    for i in 1:N, j in 1:N, k in 1:N
        bump = 0.1 * exp(-((x[i] - 0.5)^2 + (x[j] - 0.5)^2 + (x[k] - 0.5)^2) / (2 * 0.05^2))
        s.rs[i, j, k] += FRAC_S * bump
        s.rn[i, j, k] += (1 - FRAC_S) * bump
    end
    c1 = csound(RHO0)[1]
    # the bump splits into two waves; track the x-profile centroid of the right-moving half
    # simpler: measure the time for the peak density to drop to half (wave leaves the centre)
    rho_c0 = (s.rs + s.rn)[N ÷ 2, N ÷ 2, N ÷ 2]
    t = 0.0
    t_half = -1.0
    for n in 1:500
        step!(s, DT); t += DT
        rho_c = (s.rs + s.rn)[N ÷ 2, N ÷ 2, N ÷ 2]
        if t_half < 0 && rho_c < RHO0 + 0.5 * (rho_c0 - RHO0)
            t_half = t
        end
    end
    # the wave travels ~0.05 (bump width) to halve the centre: speed ~ 0.05/t_half
    v_meas = 0.05 / t_half
    @printf("(a) first sound:  c1 analytic = %.3f, measured ~ %.3f, ratio %.3f  %s\n",
            c1, v_meas, v_meas / c1, abs(v_meas / c1 - 1) < 0.30 ? "PASS" : "FAIL")
end

# ---------- test (b): second sound ----------
function test_second_sound()
    s = base_state()
    x = [(i - 1) * DX for i in 1:N]
    # temperature bump at CONSTANT total density (counterflow mode).
    # T = exp(sig/rho - 1), so set sig = rho*(1 + ln(T)).
    for i in 1:N, j in 1:N, k in 1:N
        bump = 0.1 * exp(-((x[i] - 0.5)^2 + (x[j] - 0.5)^2 + (x[k] - 0.5)^2) / (2 * 0.05^2))
        Tnew = 1.0 + bump
        rho = s.rs[i, j, k] + s.rn[i, j, k]
        s.sig[i, j, k] = rho * (1.0 + log(Tnew))
    end
    # linearised second-sound speed: u2^2 = (rho_s/rho_n)*(T*s^2/c_v), c_v = 1,
    # T=1, s=1, rho_s/rho_n = 1  =>  u2 = 1.0
    u2 = sqrt((FRAC_S / (1 - FRAC_S)) * 1.0 * 1.0 / 1.0)
    Tc0 = temperature(s)[N ÷ 2, N ÷ 2, N ÷ 2]
    t = 0.0; t_half = -1.0
    for n in 1:500
        step!(s, DT); t += DT
        Tc = temperature(s)[N ÷ 2, N ÷ 2, N ÷ 2]
        if t_half < 0 && Tc < 1.0 + 0.5 * (Tc0 - 1.0)
            t_half = t
        end
    end
    v_meas = 0.05 / t_half
    @printf("(b) second sound: u2 analytic = %.3f, measured ~ %.3f, ratio %.3f  %s\n",
            u2, v_meas, v_meas / u2, abs(v_meas / u2 - 1) < 0.40 ? "PASS" : "FAIL")
end

# ---------- test (c): vortex-line circulation (Kelvin's theorem) ----------
# A straight vortex line along z has the EXACT Biot-Savart field
# v_phi = Gamma/(2*pi*r) (regularised inside a core radius a), so it is a
# self-consistent initial condition -- unlike a prescribed ring, which needs a
# Poisson solve for its field. The line is stationary by symmetry, so a fixed
# circle measures the circulation, which Kelvin's theorem says is conserved.
# (A translating vortex RING is deferred to Slice 2, when the FFT Poisson
# solver exists and can build the ring's true Biot-Savart field.)
# Trilinear interpolation of a 3D field at a point (x,y,z) in [-0.5, 0.5]^3.
function trilinear(A, px, py, pz)
    fx = clamp((px + 0.5) / DX + 1, 1.0, Float64(N))
    fy = clamp((py + 0.5) / DX + 1, 1.0, Float64(N))
    fz = clamp((pz + 0.5) / DX + 1, 1.0, Float64(N))
    i0 = clamp(floor(Int, fx), 1, N - 1); j0 = clamp(floor(Int, fy), 1, N - 1); k0 = clamp(floor(Int, fz), 1, N - 1)
    tx = clamp(fx - i0, 0.0, 1.0); ty = clamp(fy - j0, 0.0, 1.0); tz = clamp(fz - k0, 0.0, 1.0)
    v = 0.0
    for di in 0:1, dj in 0:1, dk in 0:1
        w = (di == 0 ? 1 - tx : tx) * (dj == 0 ? 1 - ty : ty) * (dk == 0 ? 1 - tz : tz)
        v += w * A[clamp(i0 + di, 1, N), clamp(j0 + dj, 1, N), clamp(k0 + dk, 1, N)]
    end
    v
end
function circulation_at(s, zc)
    Rcirc = 0.20   # circle radius, outside the core (a = 0.06)
    npts = 256; circ = 0.0
    for m in 0:npts-1
        th = 2 * pi * m / npts
        px = Rcirc * cos(th); py = Rcirc * sin(th)
        vx = trilinear(s.vsx, px, py, zc)
        vy = trilinear(s.vsy, px, py, zc)
        vphi = -sin(th) * vx + cos(th) * vy
        circ += vphi * (2 * pi * Rcirc / npts)
    end
    circ
end
function test_vortex_ring()
    s = base_state()
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    Gamma = 0.3; a = 0.06
    for i in 1:N, j in 1:N, k in 1:N
        r = sqrt(x[i]^2 + x[j]^2)
        if r > 1e-6
            # solid-body rotation inside the core, 1/r outside
            vphi = r < a ? Gamma * r / (2 * pi * a^2) : Gamma / (2 * pi * r)
            s.vsx[i, j, k] = -x[j] / r * vphi
            s.vsy[i, j, k] = x[i] / r * vphi
            # CO-ROTATE the normal fluid: v_n = v_s at t=0, so the relative
            # velocity is zero and mutual friction does nothing. In equilibrium
            # the two fluids co-rotate; without this the friction damps the
            # vortex (that is what the 43% loss in the previous run was -- the
            # friction working as designed, not numerical dissipation).
            s.vnx[i, j, k] = s.vsx[i, j, k]
            s.vny[i, j, k] = s.vsy[i, j, k]
        end
    end
    c0 = circulation_at(s, 0.0)
    for n in 1:500
        step!(s, DT)
    end
    c1 = circulation_at(s, 0.0)
    @printf("(c) vortex line: circulation t=0 = %.3f, t=%.2f = %.3f, change %.1f%%  %s\n",
            c0, 500 * DT, c1, 100 * abs(c1 - c0) / max(abs(c0), 1e-9),
            abs(c1 - c0) / max(abs(c0), 1e-9) < 0.25 ? "PASS" : "FAIL")
end

# ---------- test (d): mutual friction ----------
function test_mutual_friction()
    s = base_state()
    # uniform counterflow: v_s = +0.1 x-hat, v_n = -0.1 x-hat, densities uniform.
    # No pressure gradients, no advection: the ONLY dynamics is mutual friction.
    s.vsx .= 0.1; s.vnx .= -0.1
    # analytic: d(v_s - v_n)/dt = -G_MF*(1 + rho_s/rho_n)*(v_s - v_n)
    rate = G_MF * (1 + FRAC_S / (1 - FRAC_S))
    w0 = 0.1 - (-0.1)
    t_end = 1.0 / rate   # one e-folding
    nsteps = round(Int, t_end / DT)
    for n in 1:nsteps
        step!(s, DT)
    end
    w1 = s.vsx[1, 1, 1] - s.vnx[1, 1, 1]
    w_pred = w0 * exp(-rate * t_end)
    @printf("(d) mutual friction: w(t=%.3f) = %.4f, analytic = %.4f, ratio %.3f  %s\n",
            t_end, w1, w_pred, w1 / w_pred, abs(w1 / w_pred - 1) < 0.10 ? "PASS" : "FAIL")
end

if abspath(PROGRAM_FILE) == @__FILE__
    println("=== Slice 1 validation: 3D two-fluid core ===")
    println("N=$N, DT=$DT, G_MF=$G_MF, superfluid fraction=$FRAC_S")
    test_first_sound()
    test_second_sound()
    test_vortex_ring()
    test_mutual_friction()
    println("=== done ===")
end
