# CPQR Timestamped Prediction Packet — Crew 6001C

Frozen: 2026-12-26, 12:46 EST (America/New_York).

**Honest label: CONSTRUCTED candidate prediction packet. NOT SOLVED.**
Ledger unchanged: 84 (42 SOLVED, 18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED).
Nothing in this packet moves the ledger. A prediction packet is a commitment
device, not a result.

## What is predicted

Conditional on one named premise — **P-frame-dyn / P-LI**: an independent
dynamical massless spin-2 frame sector with reparameterization gauge
invariance and exact local Lorentz invariance, no disformal foliation
coupling, traceless constitutive coefficient A = 0. Crews 5994–5998 proved
this premise is a setting relative to CPQR architecture premises, not
derived from them. This packet freezes what that branch commits to, so
future data can grade it without moving the goalposts.

- **P1 — Pure TT.** Gravitational waves carry exactly two
  transverse-traceless helicity ±2 polarizations. Extra scalar/vector
  polarization power fraction = **0 exactly**.
- **P2 — Zero vacuum birefringence.** Refractive-index split **dk = 0
  exactly**; no energy-dependent vacuum polarization rotation from
  propagation.
- **P3 — Kappa conditional.** **κ = 2 exactly** in n(r) = 1 + κGM/(rc²),
  equivalently PPN γ = 1, Sun-limb deflection **1.7496 arcsec**, and
  c_g/c_EM = **1 exactly**.

## What this does and does not claim

- P1 and P2 are also predicted by standard GR/QED. They are **not unique
  to CPQR** and surviving them is not evidence for CPQR over GR.
- Their discriminating power here is internal and real: they separate the
  independent-frame branch from CPQR's own composite/defect branch
  (ξ = 0.866025, extra polarizations, generic dk ≠ 0; Crews 5995C, 5996C)
  and the disformal branch (ξ = 1.154701).
- P3's quantities are already measured (Cassini γ, GW170817 ξ). P3 is a
  conditional consistency commitment with preregistered future kill bars,
  not a novel first prediction.
- Exact zeros can be falsified or bounded, never proven by finite data.
  Grades are SURVIVED / FALSIFIED / INCONCLUSIVE (see GRADING.md).

## Files

- `prediction.json` — canonical frozen prediction, values, kill/survive bars.
- `GRADING.md` — grading protocol: qualifying data, bars, who grades, no
  post-hoc bar changes.
- `verify_prediction.py` — stdlib-only checker: validates the JSON,
  recomputes κ = 1 + γ and the Sun-limb deflection, checks SHA-256 hashes,
  and exercises the grading logic on synthetic cases.
- `SHA256SUMS.txt` — SHA-256 of prediction.json, README.md, GRADING.md as
  frozen.

## Timestamp rule

The hash proves integrity. Public priority requires publishing the frozen
hash (e.g. a GitHub commit of this folder) **before** examining grading
data. Any edit to a hashed file creates a new packet version and must be
re-hashed and re-published; silent edits void the packet.
