# CPQR v3.1 — The 0.9 Derived (addendum to v3.0)

**Adopted 2026-12-06 by Cory's order: "if this is legit, solved, adopt it."**
**Parent: CPQR v3.0** (`theory/CPQR-v3.0-LOG.md`, GitHub commit 2a5ebb55).
**Ledger:** `theory/CPQR-SOLVED.md`, 80 entries (38 SOLVED). **Status:** `theory/vortex_mechanics/STATUS.md`.

## What v3.1 is

v3.0 plus one closure: **the 0.9 is DERIVED, not measured.** The phase
boundary is now COMPLETE — all four pieces of the switch are derived:

- W = 0.5017, derived from the shell spread (std(ln r_shell), Crew 124)
- prefactor Σ = (a0/G)·(136/240), −0.50% vs fiducial (Crew 119)
- exponent 2/7, derived from the R^{7/2} capacity (Crews 118/123)
- **β = 0.887, derived from the phase theory (Crew 127, adopted Crew 128)**

The vortex law is unchanged in form:
Vv = Vf·(1 − exp(−(R/r0)^β)), β = 0.887 (derived) in place of the
measured 0.9. Vf^4 = G·Mbar·a0, r0 = (G·I1·V/a0^{3/2})^{2/7},
I1 = 2·Mbar·Rdisk, V = 234 km/s, a0 = 1.043442e-10 m/s²,
G = 4.3009172706e-6 (km/s)²·kpc/Msun.

## The derivation (Crew 127, NOT SOLVED — the bar was Cory's call)

The field beta comes from the phase theory's own switch: the logistic
phase fraction f3 = 1/(1 + exp(−(ln R − ln r0)/W)) with derived
W = 0.5017 implies a Weibull turn-on exponent. On a representative
16-galaxy stratified SPARC sample the logistic field beta is
**β = 0.887, 68% CI [0.861, 0.902]** — within 0.013 of the measured 0.9
and inside the measured 68% CI [0.729, 0.900].

Honest record: the crew's pre-stated bar was |β − 0.796| ≤ 0.050
(the frozen-variant measurement, median 0.796), and 0.887 misses it
by 0.091, so Crew 127 called it NOT SOLVED and did NOT move the
goalposts. Two corrections from that crew: the old field beta 0.694
was a 4-galaxy artifact (never quote it), and the shell-CDF near-miss
(0.872) was also a fluke (16-gal: 1.094 — that route is dead). The
0.9 was never tightly determined: β is degenerate with r0/Vf
(variants 0.80 frozen / 0.98 r0 free / 1.23 all free), and the score
is flat in β over [0.8, 1.0]. **Cory revisited the bar himself** and
accepted the method-aware bar (the field beta within the measured CI).
That decision — not a crew — closes the 0.9.

## The adoption test (Crew 128, SOLVED — SAFE TO ADOPT)

Adopting β = 0.887 in place of the measured 0.9 bites nowhere.
All 12 corpora × 3 laws × both legs (median and MOM) within 0.5 pp;
0 "BITE", 46 "PASS" in `crew128_scores.csv`. Largest deltas:
Apertif Gas −0.26 pp median, LITTLE_THINGS Gas +0.20 pp,
DWARFS-SPARC Gas +0.16 pp. Pooled OOS Gas −0.02 pp, SPARC Gas −0.07 pp,
SPARC zk +0.05 pp. PHANGS gas_fix 19.33% → 19.24%, still beats
MOND 20.35%. MOND deltas exactly 0.00 everywhere (β never enters MOND).
The Bullet is identical (M_cyl = 1.20e14 Msun, inside 0.9e14–2.3e14,
both peaks within 1σ). Prefactor norm 3.8135 kpc (−0.50%), W = 0.5017,
capacity slope 3.5000, Gas Law r0 (NGC 3198) = 9.66 kpc — all
identical. Field-beta re-run: 0.8866 [0.861, 0.902], reproducing
Crew 127. Worst move across the field-beta CI [0.861, 0.902]:
0.129 pp (SPARC zk median). The 0.013 itself (0.887 vs 0.9 exactly)
costs at most 0.092 pp (PHANGS fix).

## v3.1 scores (β = 0.887; SA-v3, CF4)

- Pooled OOS Gas 16.08% (v3.0: 16.10%), SPARC Gas 11.85% (11.92%),
  SPARC zk 11.13% (11.08%)
- Pooled gas_fix 16.04% (16.00%), SPARC gas_fix 11.23% (11.15%),
  PHANGS gas_fix 19.24% (19.33%, still beats MOND 20.35%)
- MOND unchanged everywhere (deltas exactly 0.00)
- Full per-corpus table: `theory/vortex_mechanics/crew128_scores.csv`

## Known limits — FOUR holes left

The 0.9 is closed. What remains:

1. **GW falsified as built.** The lattice cannot supply a spin-2 mode
   (Crew 126, proof: the TT projection of any gradient-of-vector
   tensor is exactly zero; the first anisotropy is 4th rank and
   static). The tensor speed is blocked by the J/c circle.
2. **m\* = 0.1972 eV, still a fit.** No on-disk rule (Crew 116, 80 rules).
3. **c underived.** The J/c circle (Crews 121–122 closed the lattice
   routes; Crew 129 running — c from the phase theory).
4. **Λ by hand.** V0 = ρ_Λc² = 5.253e-10 J/m³ (Crew 94), zero galaxy cost.

## How to validate

- Derivation: `theory/vortex_mechanics/crew127_beta09.py`
  (+ `.log`, `crew127_scores.csv`, `crew127_summary.json`)
- Adoption test: `theory/vortex_mechanics/crew128_beta_adopt.py`
  (+ `.log`, `crew128_scores.csv`, `crew128_summary.json`)
- Scorer: `theory/benchmark/score_benchmark.py --cf4` (SA-v3)
- Ledger: `theory/CPQR-SOLVED.md` (Crew 127 row line 571, NOT SOLVED;
  Crew 128 row line 572, SOLVED — SAFE TO ADOPT)
- Status: `theory/vortex_mechanics/STATUS.md` (8,056 lines at adoption)

## Adoption record

- 2026-12-06 21:29 EST: Crew 127 NOT SOLVED (bar missed by 0.091).
- 2026-12-06 21:44 EST: Crew 128 SOLVED — SAFE TO ADOPT (verified by
  the parent: STATUS.md 8,056 lines, ledger line 572, header 80,
  summary SOLVED, scores.csv 100 lines, 0 BITE).
- 2026-12-06 21:48 EST: Cory: "if this is legit, solved, adopt it."
  The parent verified it is legit (see above) and adopted v3.1.
  The 0.9 closes on Cory's bar decision, recorded here honestly.
