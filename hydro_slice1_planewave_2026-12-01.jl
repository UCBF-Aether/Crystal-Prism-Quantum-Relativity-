# Plane-wave sound-speed test at 64^3 (diagnostic for the Slice 1 failure).
# The Slice 1 bump test measures v = sigma/t_half for a 3D spherical Gaussian.
# Geometric spreading makes the centre drop faster than 1D wave propagation,
# so it OVERESTIMATES the speed. At 32^3 the bump (1.6 cells wide) was
# under-resolved, and numerical diffusion slowed the drop, accidentally
# cancelling the geometric overestimate (ratio 1.14). At 64^3 (3.2 cells)
# the bump is resolved, the geometric overestimate shows (ratio 1.43).
# This script uses a 1D plane wave instead: a sinusoidal perturbation along x,
# uniform in y and z, wavenumber k = 2*pi/L (one wavelength in the box).
# The density at a fixed point oscillates as cos(omega*t) with omega = c*k,
# so c = L / T_period. Clean, no geometric spreading, no bump-width ambiguity.
include("hydro_slice1_core_2026-12-01.jl")

function plane_wave_first_sound()
    s = base_state()
    x = [(i - 1) * DX for i in 1:N]
    # sinusoidal density perturbation, one wavelength, amplitude 0.05, both components
    for i in 1:N, j in 1:N, k in 1:N
        bump = 0.05 * sin(2 * pi * x[i] / L)
        s.rs[i, j, k] += FRAC_S * bump
        s.rn[i, j, k] += (1 - FRAC_S) * bump
    end
    c1 = csound(RHO0)[1]
    # track density at a fixed point; find the first two upward zero-crossings
    # (density returns to RHO0) to get the period. Sample every step.
    rho_prev = (s.rs + s.rn)[N ÷ 4, N ÷ 2, N ÷ 2] - RHO0
    t = 0.0
    crossings = Float64[]
    for n in 1:2000
        step!(s, DT); t += DT
        rho_now = (s.rs + s.rn)[N ÷ 4, N ÷ 2, N ÷ 2] - RHO0
        if rho_prev < 0 && rho_now >= 0
            push!(crossings, t)
            if length(crossings) >= 2
                break
            end
        end
        rho_prev = rho_now
    end
    if length(crossings) < 2
        @printf("first sound plane wave: NO PERIOD FOUND (crossings=%d)\n", length(crossings))
        return
    end
    T_period = crossings[2] - crossings[1]
    c_meas = L / T_period
    @printf("first sound plane wave: c1 analytic = %.3f, measured = %.3f, ratio %.3f  %s\n",
            c1, c_meas, c_meas / c1, abs(c_meas / c1 - 1) < 0.15 ? "PASS" : "FAIL")
end

function plane_wave_second_sound()
    s = base_state()
    x = [(i - 1) * DX for i in 1:N]
    # sinusoidal temperature perturbation at constant total density.
    for i in 1:N, j in 1:N, k in 1:N
        bump = 0.05 * sin(2 * pi * x[i] / L)
        Tnew = 1.0 + bump
        rho = s.rs[i, j, k] + s.rn[i, j, k]
        s.sig[i, j, k] = rho * (1.0 + log(Tnew))
    end
    u2 = sqrt((FRAC_S / (1 - FRAC_S)) * 1.0 * 1.0 / 1.0)
    T_prev = temperature(s)[N ÷ 4, N ÷ 2, N ÷ 2] - 1.0
    t = 0.0
    crossings = Float64[]
    for n in 1:2000
        step!(s, DT); t += DT
        T_now = temperature(s)[N ÷ 4, N ÷ 2, N ÷ 2] - 1.0
        if T_prev < 0 && T_now >= 0
            push!(crossings, t)
            if length(crossings) >= 2
                break
            end
        end
        T_prev = T_now
    end
    if length(crossings) < 2
        @printf("second sound plane wave: NO PERIOD FOUND (crossings=%d)\n", length(crossings))
        return
    end
    T_period = crossings[2] - crossings[1]
    u2_meas = L / T_period
    @printf("second sound plane wave: u2 analytic = %.3f, measured = %.3f, ratio %.3f  %s\n",
            u2, u2_meas, u2_meas / u2, abs(u2_meas / u2 - 1) < 0.15 ? "PASS" : "FAIL")
end

println("=== plane-wave sound speeds at N=$N ===")
plane_wave_first_sound()
plane_wave_second_sound()
println("=== done ===")
