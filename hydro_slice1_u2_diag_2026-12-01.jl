# Focused second-sound plane-wave diagnostic at 64^3.
# The full plane-wave script found only 1 upward zero-crossing in 2000 steps.
# Hypothesis: mutual friction (G_MF=2.0) damps the counterflow wave, so the
# amplitude decays before the second crossing. If the FIRST crossing is at
# t ~= 0.75, that confirms u2 = 1.0 (period 1.0) and the missing second
# crossing is damping, not a wrong speed. Print crossing times + amplitude.
include("hydro_slice1_core_2026-12-01.jl")

function second_sound_diag()
    s = base_state()
    x = [(i - 1) * DX for i in 1:N]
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
    amp_max = 0.0
    amp_at_1000 = 0.0
    for n in 1:1200
        step!(s, DT); t += DT
        T_now = temperature(s)[N ÷ 4, N ÷ 2, N ÷ 2] - 1.0
        amp_max = max(amp_max, abs(T_now))
        if n == 1000
            amp_at_1000 = abs(T_now)
        end
        if T_prev < 0 && T_now >= 0
            push!(crossings, t)
        end
        T_prev = T_now
    end
    @printf("second sound diag: u2 analytic = %.3f\n", u2)
    @printf("  upward crossings at t = %s\n", join([@sprintf("%.3f", c) for c in crossings], ", "))
    @printf("  expected first crossing at t = 0.750 if u2 = 1.0 (period 1.0)\n")
    @printf("  max |T-1| over run = %.5f (started 0.05), |T-1| at t=1.0 = %.5f\n", amp_max, amp_at_1000)
    if length(crossings) >= 1
        # upward crossing at 3/4 of the period: t_cross = 0.75*T, so T = t_cross/0.75, u2 = L/T
        T_period = crossings[1] / 0.75
        u2_meas = L / T_period
        @printf("  inferred u2 from first crossing = %.3f, ratio %.3f  %s\n",
                u2_meas, u2_meas / u2, abs(u2_meas / u2 - 1) < 0.15 ? "PASS" : "FAIL")
    end
end

println("=== second-sound plane-wave diagnostic at N=$N ===")
second_sound_diag()
println("=== done ===")
