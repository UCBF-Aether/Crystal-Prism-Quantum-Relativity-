# Crew 6005B — a0(z)=a0·E(z) vs high-z galaxy BTFR/RAR

**Grade: PARTIAL — direction supported by RAR, exact E(z) rate NOT established by BTFR. Ledger untouched (84).**
Script `crew6005b.py`, `run.log`. Retrospective scoring of published
offsets, frozen prediction from 6004C, no fitting. Om=0.315 for E(z).

## Frozen prediction
Vf(z)/Vf(0) = E(z)^1/4 at fixed Mbar (+14.0% z=0.9, +15.7% z=1,
+36.4% z=2.3); BTFR zero point at fixed V: Δb = −log10 E(z) dex
(−0.227 z=0.9, −0.540 z=2.3). Constant a0 predicts Δb=0.

## BTFR leg: KMOS3D (Übler+2017, ApJ 842:121)
bTFR fixed slope 3.75 vs local Lelli+2016: Δb = −0.44±0.04 dex at
z~0.9 (N=65), −0.27±0.05 at z~2.3 (N=46).
- z=0.9: sign matches E(z), magnitude ~2× prediction
  (residual −0.213 dex, 5.3σ statistical; constant-a0 residual −0.44).
  E(z) is closer than constant, not exact.
- z=2.3: observed −0.27 vs predicted −0.540 (residual +0.270);
  constant-a0 residual −0.27 — equal miss, opposite sides.
- Internal trend z0.9→2.3: observed **+0.17±0.064 dex** (zero point
  rises), predicted −0.313. Wrong sign. This is the hardest BTFR fact
  against monotonic a0∝E(z) in this sample.
Caveats (real, not excuses): Vcirc is inner/maximum circular velocity,
not asymptotic Vf; massive baryon-dominated disks (high-acceleration
regime, weak a0 leverage); gas masses from scaling relations, not
direct; fixed local slope; selection for rotation-dominated systems
moves zero points by ~0.3 dex between studies (Übler §3.4: Miller+2011
and Di Teodoro+2016 disagree by Δb≈−0.31/−0.34 on overlapping
populations). Statistical σ above excludes these systematics.

## Counterpoints (no evolution)
Di Teodoro+2016 z~1 stellar TFR: no evolution (predicted Δb −0.253).
Abril-Melgarejo+2021 z~0.65 BTFR: no evolution vs local
(predicted −0.161 dex, Vf +9.7%). FUDS z≤0.42: no significant
evolution (predicted −0.100 dex). Sharma+2024 z0.6–2.5: marginal
evolution, shallower slope 3.21±0.28 — slope/zero-point degeneracy,
not a clean Δb. BTFR literature as a whole does not confirm E(z) rate.

## RAR leg: MUSE-DARK III (Ciocan+2026, A&A 709:L16)
79 galaxies 0.33<z<1.44, 3D forward modelling: a0(z~1) =
2.38±0.11×10⁻¹⁰ m/s², linear a1=1.59±0.11×10⁻¹⁰ per unit z,
systematic rise across bins. Predicted a0(1)=base·E(1)=base·1.790:
canonical base 1.20 → 2.148 (obs/pred 1.108); CPQR local 1.1375 →
2.036 (1.169); CPQR cosmic 1.043442 → 1.868 (1.274). Constant a0
misses by ~2×. Direction and rough rate support a0 growth; exact
E(z) with CPQR cosmic base underpredicts by 27%. Alcock 2026
reanalysis of same bins: a0∝(1+z)^γ, γ=0.78±0.15, γ=0 excluded
5.3σ, H(z) tracking (γ_eff≈1.10) consistent within 2.1σ,
amplitude A=1.40±0.03×10⁻¹⁰ (17% above SPARC canonical).
Caveats: RAR a0 from disk-halo decomposition (halo profile, pressure
support, stellar M/L systematics); ΛCDM simulations also predict
RAR evolution qualitatively (Ciocan), so evolution ≠ unique to
a0∝H(z); single survey, needs independent replication.

## Verdict
a0 growth with z: supported (MUSE-DARK RAR, KMOS3D z0.9 sign).
Exact frozen law a0(z)=a0·E(z) with CPQR base: **not established** —
BTFR internal trend wrong sign, no-evolution studies tension,
RAR amplitude 11–27% above prediction depending on base.
6004C cluster leg using a0(z) therefore remains a candidate
mechanism, not a galaxy-confirmed law. Upgrade: low-acceleration
(gas-rich dwarf) BTFR/RAR at z≥1 with direct gas masses and
asymptotic Vf; independent MUSE-DARK replication; joint fit of
γ with systematics floor, preregistered.
