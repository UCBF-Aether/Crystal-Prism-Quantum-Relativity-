# Crew 6000C — Galaxy consistency of cluster memory lag

Date: 2026-12-26. Grade: **PARTIAL — tau passes galaxy consistency
(rotation/BTFR/WALLABY magnitude), cluster offset still NOT SOLVED,
tau still a setting. Ledger untouched (84).**
Script `crew6000c.py`, `run.log`, prereg `PREREG.md`.
Model: exponential memory source, tau dS/dt = B(t) - S(t),
tau = 43-98 Myr taken from 5999C (200 kpc at 4500-2000 km/s), not refit.

## Rotation curves: untouched, exactly
Steady axisymmetric disk is time-constant at fixed (R,z), so S = B
exactly (numeric dev 2e-9 after 20 tau). Azimuthally averaged rotation
curves — the scored quantity — see zero change at any tau. Bar 1 pass.

## BTFR: negligible lag
Remembered mass lags growth: dM/M = -tau * dlnM/dt, and
Vf^4 = G M a0 gives dVf/Vf = dM/(4M).
- dlnM/dt = 0.1/Gyr (scenario): dVf/Vf = 0.11-0.25%. Bar 2 pass.
- Extreme bursty 1.0/Gyr sustained: 1.08-2.45%.
Added in quadrature to SPARC Gas median 11.85%: 11.853% (typical) to
12.10% (extreme-everywhere). No BTFR break.

## WALLABY: neither broken nor rescued
WALLABY Gas 16.15/25.88 vs MOND 15.41/24.33 (n=188, dual-bar loss
stands). Typical memory shift 0.11-0.25% in Vf is well under the
0.74pp median gap, and its sign depends on each galaxy's accretion
history (recent accretion -> static law overpredicts; recent stripping
-> underpredicts), which was not scored here — no accretion-history
data in hand. Claiming tau explains the WALLABY loss would need the
whole sample bursty at ~1/Gyr with aligned sign: post-hoc, no evidence.
Bar 3: no rescue claimed. Equally, tau does not worsen WALLABY at
typical growth rates (16.15 -> 16.152% quadrature).

## Real side effects (predictions / tension, unscored)
1. **Non-axisymmetric structure washed out.** m=2 pattern response
   1/sqrt(1+(2 Omega tau)^2): spiral R=10 kpc amp 0.49-0.24, lag
   60-76 deg; dwarf 0.41-0.20; inner disk 0.06-0.03. The vortex part
   of the potential would barely follow bars/spiral arms and would lag
   them hugely. Benchmark rotation curves (m=0) cannot see this;
   bar/spiral dynamics could. Untested here — named tension.
2. **Translating/merging galaxies:** centroid lag v*tau =
   8.8-20.0 kpc at 200 km/s, 22-50 kpc at 500 km/s. Interacting-galaxy
   lensing/kinematic offsets of this size, aligned opposite motion,
   are a sharp test; absence at this scale in galaxy mergers would
   pressure a universal tau (cluster-only tau would be a new knob).
3. **Stripped galaxies:** vortex remembers removed gas, decaying with
   tau after ram-pressure stripping — excess gravity for ~1 tau.

## Decay prediction (cluster offset)
Offset builds to v*tau with 63% at t=tau, 95% at 3 tau; after the
source stops/decelerates it decays exp(-t/tau): half-life 30-68 Myr,
remaining at 300 Myr only 0.09-4.7%, at 500 Myr <=0.6%.
Large galaxy-gas lensing offsets >>300 Myr after pericenter, or
velocity-independent offsets, kill the memory route (5999C prediction,
now quantified).

## Honest bottom line
Tau = 43-98 Myr is galaxy-safe where CPQR is scored (m=0 rotation,
BTFR, WALLABY magnitude) because galaxies are near-steady and slow
compared with cluster merger speeds. It is not free: m=2 washout and
9-20 kpc merger lags are falsifiable side predictions, and tau itself
remains a setting, not derived. Cluster amplitude shortfall (5999A/B)
is untouched by memory — position only.
