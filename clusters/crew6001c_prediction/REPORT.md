# Crew 6001C — Timestamped Prediction Packet

**Grade: CONSTRUCTED candidate prediction packet. NOT SOLVED. Ledger untouched (84).**

Frozen 2026-12-26 12:46 EST. Packet at `~/workspace/theory/prediction/`:
README.md, prediction.json, GRADING.md, verify_prediction.py, SHA256SUMS.txt.
Crew script `crew6001c.py` (copy of verifier) + run.log, stdlib only, ALL PASS.

## Frozen predictions (conditional on P-frame-dyn / P-LI, a named setting, Crews 5994–5998)

- **P1 pure TT:** extra GW polarization power fraction = 0 exactly.
  Kill: ≥5σ replicated extra mode, fraction > 0.001.
  Survive: qualifying 95% upper limit < 0.01, no detection.
- **P2 zero birefringence:** dk = 0 exactly.
  Kill: ≥5σ replicated vacuum birefringence, systematics excluded.
  Survive: improved upper limit, no detection.
- **P3 kappa conditional:** κ = 2 exactly (γ = 1, Sun limb 1.7496 arcsec,
  ξ = c_g/c_EM = 1). Kill: γ−1 ≠ 0 at ≥5σ with |γ−1| > 1e-6, or
  |ξ−1| > 0 at ≥5σ, or Sun-limb inconsistency ≥5σ. Already bounded by
  Cassini/GW170817 — consistency commitment, no novelty claimed.

## Honest boundaries

- P1/P2 also predicted by standard GR/QED; not unique to CPQR. Value is
  branch discrimination vs composite (ξ=0.866025, extra modes), disformal
  (ξ=1.154701), generic A≠0 (κ=2+2A/7, dk≠0) countermodels.
- Exact zeros can be falsified/bounded, never proven. Grades:
  SURVIVED / FALSIFIED / INCONCLUSIVE, bars preregistered in GRADING.md.
- Hash proves integrity, not public priority. Timestamp counts publicly
  only once the frozen hash is published (e.g. GitHub commit of
  `prediction/`) before grading data are examined. Not pushed by this crew;
  parent/Cory decision.

## Hashes (SHA-256, as frozen)

- prediction.json `0ad0282e98b0a96040819ae357fed27a750dafedf7e8043152f0bc0431399619`
- README.md `a1f5ece112f894e1651a526dccb8e0eac94201525cb331032d2d0287df317ec5`
- GRADING.md `7571ded8c40a9e5f28856f1c305fa17f3342bbb00b6c377e7d2dfe97988ae210`

Verifier recomputes κ=1+γ, Sun-limb 1.7496 arcsec, countermodel cones,
hashes, and grading logic on synthetic kill/survive/inconclusive cases.
