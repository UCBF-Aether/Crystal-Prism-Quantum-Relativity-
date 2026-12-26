# Crew 6000A — Derive cluster memory lag τ

Date: 2026-12-26. Grade: **PARTIAL — strong pre-existing candidate, identification not derived. Ledger untouched (84).**

## Question
5999C: memory/pinning route needs τ ≈ 43–98 Myr (200 kpc lag at
4500–2000 km/s), currently a setting. Derive τ from a0, V, cluster
scales, no fitting, census controls.

## Result
**τ = V/a0 = 71.06 Myr**, inside the band, 1.095× its geometric centre
(64.9 Myr). Local a0 gives 65.19 Myr, also in band.

Why this is not a fit:
- V = 234 km/s is the frozen lattice velocity; a0 = 1.043442e-10 m/s²
  cosmic. Neither was chosen for clusters.
- τ = V/a0 = 2.2426e15 s already existed in the record as scaffold τ
  (Ω0 = a0/V = 4.4592e-16 Hz; 5989C provenance audit: {κ,V,τ,Ω0,Σ}
  reduce to {a0,V} + crystal) **before** the cluster lag target existed.
- Physical reading: time for acceleration a0 to change velocity by the
  saturation velocity V; inverse of the scaffold mode frequency Ω0.
  A first-order relaxation equation τ d(field)/dt + field = source
  with τ = 1/Ω0 is the natural memory form — but that equation, and
  the identification memory rate = Ω0, are **assumed, not derived**
  from a CPQR field equation. That is the remaining gap.

Predicted lag distances v·τ: 145 kpc (2000 km/s), 218 kpc (3000),
327 kpc (4500). Note tension direction: at Bullet shock speed the
predicted lag exceeds 200 kpc; Crew 107 over-lag (76–91 kpc, 4.06σ)
is not resolved by this τ and may worsen at high v. Falsifiable:
offset ∝ v with slope 71 Myr, decay τ after pericenter.

## Candidate menu (declared, script)
Only hits: V/a0 (71.06) and offset/vmerge (65.19, circular — it is the
target definition). Misses: V/(2πa0)=11.31, 2πV/a0=446.5, σ/a0=303.7,
v_merge/a0=911, Vf,cluster/a0=391.8, R/σ=488.9, R/v=163.0,
√(R/a0)=385.3, √(offset/a0)=243.7, c/a0=91043 Myr. Prefactor matters:
2π either way kills it, so the claim is specifically τ=1/Ω0, not
period 2π/Ω0.

## Census controls (honesty)
47 dimensionally-valid monomial times from {V,c,σ,v_merge,Vf} ×
{R,offset,V²/a0,c²/a0} × {a0,σ²/R,v²/R} × 7 prefactors = 329 trials,
36 hits (10.9%). Random controls (scales shuffled ±1 dex, 2000 sets):
median hit-rate 9.1%, 17.8% of controls match/beat observed rate.
P(V/a0 in band | V log-uniform 10–1000 km/s) = 17.9%.
**Band membership alone is weak evidence.** The strength is provenance:
τ pre-existed with a named physical reading, it was not scanned for.
That upgrades τ from free setting to anchored candidate, not derived.

## Countermodels / gaps
1. Relaxation identification assumed; no dynamical equation supplied
   (5999C countermodel 3, asymmetric kernel, still needs field eq.).
2. Amplitude leg untouched: τ fixes position lag, not the factor
   ~1.24–3.69 amplitude shortfall (5999A/B/C).
3. Crew 107 over-lag tension unresolved; τ=71 Myr at 4500 km/s
   predicts 327 kpc lag vs ~200 observed scale.
4. a0/V provenance: a0 is anchored/setting-side, V lattice-derived;
   τ inherits that status.

## Upgrade path
Derive first-order memory equation with rate Ω0=a0/V from vortex
dynamics; then blind-test offset = v·71 Myr + decay across merging
sample (5999B clusters) with amplitude leg included. Any sample
showing velocity-independent offsets kills it.

Files: crew6000a.py, run.log (stdlib, deterministic).
