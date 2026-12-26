# Grading Protocol — CPQR Prediction Packet (Crew 6001C)

Frozen with the packet, 2026-12-26. Bars below are preregistered. Changing
a bar after seeing grading data voids that grade; a changed bar requires a
new packet version, re-hashed and re-published before new data are examined.

## Grades

- **SURVIVED** — qualifying data tighten the bound, no kill bar met.
  Survival is never proof of an exact zero or exact κ.
- **FALSIFIED** — a kill bar below is met. The conditional branch as
  stated is falsified. This does not by itself falsify unrelated CPQR
  results (architecture counts, galaxy vortex scoring, bridges).
- **INCONCLUSIVE** — data or analysis does not meet the qualifying bar
  (significance, replication, systematics exclusion, or aperture/regime
  mismatch). Inconclusive is the default when in doubt.

## P1 — Pure TT (extra-polarization power fraction = 0)

- Qualifying data: published null-stream / polarization-separation
  analyses from a detector network with at least three non-aligned
  detectors or an equivalent space-based configuration (e.g. LVK O5-era,
  Einstein Telescope, Cosmic Explorer, LISA), with stated extra-mode
  amplitude/power limits.
- FALSIFIED if: an extra scalar/vector mode is detected at ≥5σ,
  replicated by an independent pipeline or network, with inferred
  extra-polarization power fraction > 0.001.
- SURVIVED if: a qualifying analysis reports a 95% upper limit on
  extra-polarization power fraction < 0.01 with no detection.
- Otherwise INCONCLUSIVE. Single-detector or two-detector claims without
  polarization separation do not qualify.

## P2 — Zero vacuum birefringence (dk = 0)

- Qualifying data: published vacuum-propagation polarization measurements
  (astrophysical polarimetry, laboratory vacuum birefringence, or
  equivalent) that explicitly model and exclude plasma, magnetic-field,
  source-intrinsic, and instrumental polarization effects.
- FALSIFIED if: vacuum birefringence / energy-dependent vacuum
  polarization rotation is confirmed at ≥5σ and replicated independently
  with systematics excluded as above.
- SURVIVED if: a qualifying analysis improves the upper limit on dk or
  vacuum rotation with no detection.
- A detection attributed by its own analysis to plasma, magnetic fields,
  axion-like particles with a stated non-vacuum coupling model, or source
  physics is INCONCLUSIVE for P2 unless vacuum propagation is established.

## P3 — Kappa conditional (κ = 2, γ = 1, ξ = 1, Sun limb 1.7496 arcsec)

- Already-measured status is acknowledged: Cassini γ and GW170817 ξ
  already bound this branch. Those existing bounds grade P3 SURVIVED at
  freeze time, with no novelty claimed.
- FALSIFIED if any one holds in future qualifying data:
  (a) γ − 1 ≠ 0 at ≥5σ with |γ − 1| > 1e-6;
  (b) |ξ − 1| > 0 confirmed at ≥5σ (GW vs EM propagation);
  (c) Sun-limb deflection inconsistent with 1.7496 arcsec beyond stated
      errors at ≥5σ.
- SURVIVED if: tighter qualifying bounds remain consistent with
  γ = 1, ξ = 1, κ = 2.

## Procedure

1. Verify packet integrity first: run `verify_prediction.py`; hashes must
   match SHA256SUMS.txt. A mismatch means the packet under grade is not
   the frozen packet.
2. Grade each prediction separately; report median-style honesty: state
   the exact analysis, significance, limit/detection value, and which bar
   fired. No averaging a falsification away across predictions.
3. Record the grade with date and source in the crew STATUS log. Ledger
   moves only by Cory's grading decision, never automatically from a
   SURVIVED grade.
4. Countermodels stay named in every grade report: composite branch
   (ξ = 0.866025, extra modes), disformal branch (ξ = 1.154701), generic
   A ≠ 0 response (κ = 2 + 2A/7, dk ≠ 0).
