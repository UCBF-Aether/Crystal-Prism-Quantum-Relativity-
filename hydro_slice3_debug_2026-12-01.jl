# Debug Slice 3: find where NaN first appears in the Bullet run.
include("hydro_slice3_bullet_2026-12-01.jl")

function has_bad(A, name)
    if any(isnan, A)
        println("  NaN in $name"); return true
    end
    if any(isinf, A)
        println("  Inf in $name"); return true
    end
    false
end

function debug_bullet()
    global NU_ART = 0.5   # same as run_bullet: the collision needs it
    f, clusters = bullet_initial_state()
    r_c = 0.075
    dt = 0.0005
    t = T_START
    nsteps = round(Int, (T_END - T_START) / dt)
    for n in 1:nsteps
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
            println("first bad at step $n, t=$t ($(t*4217) Myr)")
            println("  max|a.vsx| = $(maximum(abs.(f.a.vsx)))  max|g.mx| = $(maximum(abs.(f.g.mx)))")
            println("  min a.rs = $(minimum(f.a.rs)), max a.rs = $(maximum(f.a.rs))")
            println("  min g.rho = $(minimum(f.g.rho)), max g.rho = $(maximum(f.g.rho))")
            println("  min g.E = $(minimum(f.g.E)), max g.E = $(maximum(f.g.E))")
            return
        end
        if n % 25 == 0
            println("step $n t=$t ok: max|a.vsx|=$(maximum(abs.(f.a.vsx))) max|g.rho|=$(maximum(f.g.rho)) max g.E=$(maximum(f.g.E))")
        end
    end
    println("no NaN/Inf in $nsteps steps")
end
debug_bullet()
