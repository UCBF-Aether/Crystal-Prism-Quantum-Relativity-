"""Crew 6000C: galaxy consistency of cluster memory lag tau=43-98 Myr.
Model: tau dS/dt = B(t) - S(t), S = remembered baryon source.
Stdlib only, deterministic."""
import math

KPC_KM = 3.085677581e16
MYR_S = 3.15576e13
TAUS = [43.0, 98.0]  # Myr, from 5999C (200 kpc at 4500 / 2000 km/s)

print("== 1. tau check (5999C) ==")
for v in (4500, 2000):
    print(f"200 kpc at {v} km/s -> tau = {200*KPC_KM/v/MYR_S:.1f} Myr")

print("\n== 2. Axisymmetric steady disk: m=0 response ==")
# B constant in time at fixed (R,z) for steady axisymmetric disk.
# S solves tau dS/dt = B - S -> S=B exactly in steady state.
for tau in TAUS:
    # numeric integrate 20 tau, B=1, S0=0
    S, dt = 0.0, tau/2000
    for _ in range(40000):
        S += dt/tau*(1.0-S)
    print(f"tau={tau:.0f} Myr: S/B after 20 tau = {S:.12f} (dev {abs(S-1):.2e})")

print("\n== 3. Non-axisymmetric m=2 pattern: suppression + phase lag ==")
print("response amp = 1/sqrt(1+(m*Omega*tau)^2), lag = atan(m*Omega*tau)")
cases = [("inner disk",1,200),("dwarf",2,50),("WALLABY-like low-mass",5,80),
         ("spiral",10,200),("outer disk",30,200)]
for name,R,V in cases:
    T = 2*math.pi*R*KPC_KM/V/MYR_S  # Myr
    for tau in TAUS:
        x = 2*(2*math.pi/T)*tau
        print(f"{name:24s} R={R:2d}kpc V={V:3d} T={T:6.1f}Myr tau={tau:.0f}: "
              f"m2 amp={1/math.sqrt(1+x*x):.3f} lag={math.degrees(math.atan(x)):5.1f}deg")

print("\n== 4. Mass-growth lag -> BTFR ==")
print("remembered M lags: dM/M = -tau*dlnM/dt ; Vf^4=G M a0 -> dVf/Vf = dM/(4M)")
for g in (0.01,0.1,1.0):  # per Gyr, scenarios (labelled, not measured)
    for tau in TAUS:
        dM = tau/1000*g
        print(f"dlnM/dt={g:.2f}/Gyr tau={tau:.0f}: dM/M={dM*100:.2f}% dVf/Vf={dM/4*100:.3f}%")

print("\n== 5. Added scatter in quadrature vs existing medians ==")
for base,label in [(11.85,"SPARC Gas median"),(16.15,"WALLABY Gas median")]:
    for add in (0.25,2.45):
        print(f"{label} {base}% + {add}% memory -> {math.hypot(base,add):.3f}%")

print("\n== 6. Translating galaxy / merger lag displacement ==")
for v in (50,200,500):
    lags=[v*tau*MYR_S/KPC_KM for tau in TAUS]
    print(f"v={v} km/s: centroid lag {lags[0]:.1f}-{lags[1]:.1f} kpc")

print("\n== 7. Offset decay prediction (after pericenter, source stops) ==")
for tau in TAUS:
    print(f"tau={tau:.0f} Myr half-life={tau*math.log(2):.1f} Myr; remaining: " +
          " ".join(f"{t}Myr:{math.exp(-t/tau)*100:.2f}%" for t in (100,200,300,500)))

print("\n== 8. Steady-motion build-up ==")
for tau in TAUS:
    print(f"tau={tau:.0f}: lag fraction of v*tau at t=tau {1-math.exp(-1):.3f}, "
          f"t=3tau {1-math.exp(-3):.3f}")
