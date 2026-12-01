# Debug: find where NaN first appears in the dense pinning run.
include("hydro_slice2_gravity_2026-12-01.jl")

function has_bad(A, name)
    if any(isnan, A)
        println("  NaN in $name"); return true
    end
    if any(isinf, A)
        println("  Inf in $name"); return true
    end
    false
end

function debug_dense()
    a = base_state()
    x = [(i - 1) * DX - 0.5 for i in 1:N]
    g = Gas(zeros(N, N, N), zeros(N, N, N), zeros(N, N, N), zeros(N, N, N),
            zeros(N, N, N))
    amp_g = 2.0 / ((2 * pi)^1.5 * 0.1^3)
    for i in 1:N, j in 1:N, k in 1:N
        r2 = (x[i] + 0.2)^2 + x[j]^2 + x[k]^2
        g.rho[i, j, k] = 0.01 + amp_g * exp(-r2 / (2 * 0.1^2))
    end
    g.E .= g.rho .* 1.0
    for i in 1:N, j in 1:N, k in 1:N
        bump = 0.5 * exp(-((x[i] + 0.2)^2 + x[j]^2 + x[k]^2) / (2 * 0.05^2))
        a.rs[i, j, k] += bump
    end
    clusters = [StarCluster(1.0, 0.3, (0.2, 0.0, 0.0), (0.0, 0.0, 0.0))]
    f = FullState(a, g)
    r_c = 0.1
    t = 0.0; dt = 0.002
    for n in 1:250
        full_step!(f, clusters, t, dt, r_c)
        t += dt
        bad = false
        bad |= has_bad(f.a.rs, "a.rs"); bad |= has_bad(f.a.rn, "a.rn")
        bad |= has_bad(f.a.vsx, "a.vsx"); bad |= has_bad(f.a.vsy, "a.vsy"); bad |= has_bad(f.a.vsz, "a.vsz")
        bad |= has_bad(f.a.vnx, "a.vnx"); bad |= has_bad(f.a.vny, "a.vny"); bad |= has_bad(f.a.vnz, "a.vnz")
        bad |= has_bad(f.a.sig, "a.sig")
        bad |= has_bad(f.g.rho, "g.rho"); bad |= has_bad(f.g.mx, "g.mx")
        bad |= has_bad(f.g.my, "g.my"); bad |= has_bad(f.g.mz, "g.mz"); bad |= has_bad(f.g.E, "g.E")
        if bad
            println("first bad at step $n, t=$t")
            println("  max|a.vsx| = $(maximum(abs.(f.a.vsx)))")
            println("  max|g.mx| = $(maximum(abs.(f.g.mx)))")
            println("  min a.rs = $(minimum(f.a.rs)), max a.rs = $(maximum(f.a.rs))")
            println("  min g.rho = $(minimum(f.g.rho)), max g.rho = $(maximum(f.g.rho))")
            println("  min g.E = $(minimum(f.g.E)), max g.E = $(maximum(f.g.E))")
            return
        end
    end
    println("no NaN/Inf in 250 steps")
end
debug_dense()
