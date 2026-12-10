# Distances — CF4 adopted as the canonical baseline

Adopted 2026-12-06 by Cory's order ("adopt and next"), on Crew 103's
SOLVED measurement (crew103_prereg.md, crew103_cf4.py, STATUS.md).
The laws are untouched and frozen; only the distances changed.

## What changed

Every benchmark galaxy with a Cosmicflows-4 distance on disk now uses
it. The swap is Crew 30's rebuild convention, exactly as Crew 103
applied it:

- s = D_CF4 / D_old; R *= s; Vbar *= sqrt(s); Rdisk *= s; RHI *= s;
  MHI *= s^2; L36 *= s^2; Mbar *= s^2; gasfrac and Vobs unchanged.
- Match: nearest CF4 table2 row within 60 arcsec (KD-tree on unit
  vectors), D from the ADOPTED DM column. Review-drop (not swapped):
  sep > 30 arcsec or D ratio outside [0.5, 2] (Crew 30's rule) —
  17 matches dropped (incl. NGC1385 at 0.33).
- SPARC uses the vetted 49 Hubble-flow galaxies from the Crew 30 file
  (D_ind), not the table match. Apertif is already CF4 flow-model
  distances — no swap. LITTLE THINGS has no coordinates on disk —
  cannot match CF4 from this VM (gap, 23 galaxies).
- Total swapped: 1361 galaxies (SPARC 49, PROBES 1126, WALLABY 69,
  GHASP 90, PHANGS 23, THINGS 4). 400/1700 OOS galaxies have no CF4
  distance on disk.

## Frozen SA-v3 flags

Crew 103 froze the SA-v3 flags at the pre-CF4 baseline so the distance
comparison isolates the distance effect. The adoption freezes them too:
`sa3_frozen_flags.csv` (273 PROBES galaxies, identical to the crew's
own flag list — symmetric difference 0). The scorer recomputes the
flags only on the catalog baseline; on the CF4 baseline it uses the
frozen list (`score_benchmark.py --cf4`).

## New canonical numbers (SA-v3, pure mode)

| set | Gas | zero-knob | MOND cosmic |
|---|---|---|---|
| pooled OOS (n=1700) | 16.10 / 25.50 | 15.63 / 25.76 | 16.23 / 26.85 |
| SPARC (n=171) | 11.92 / 18.30 | 11.08 / 18.24 | 11.83 / 19.21 |
| PROBES (n=1333) | 15.51 / 23.71 | 15.13 / 24.17 | 15.77 / 25.46 |

Before (catalog distances): pooled OOS Gas 17.38 / 26.73, zero-knob
16.90 / 27.12, MOND 17.27 / 28.22. The gain is +1.28 / +1.28 /
+1.04 pp, all three laws passing the dual bar. Almost all of it is
PROBES CF3→CF4 plus GHASP; SPARC is dead (CF4's own errors already
exceed the catalog's deconvolved true error, k_D = 0.6582).

## What did not change

- The laws (Gas Law, zero-knob, MOND, RAR) are frozen and unchanged.
- Apertif scores are identical (already CF4).
- `--validate` still checks the pre-CF4 locked SPARC numbers by
  design (it uses the default catalog distances). The pre-CF4
  scoreboard is preserved as `scoreboard_pre_cf4.csv`.

## Reproduce

- `python3 score_benchmark.py --cf4` regenerates `scoreboard.csv`
  on the CF4 baseline.
- `python3 adopt_cf4.py` re-derives the match table from Crew 103's
  own code (truncated before PART 3), rebuilds `cf4_matches.csv` and
  `sa3_frozen_flags.csv`, and verifies the pooled OOS + SPARC numbers
  reproduce Crew 103 exactly before any scorer edit. (It passed:
  all six headline rows exact.)

## Remaining headroom

A full round from the same CF4 table could add at most ~+0.32 pp
more on pooled OOS. The 2.38 pp perfect-distance ceiling on SPARC
stays entirely open — it needs better-than-CF4 distances (TRGB /
Cepheid / SNe), not more CF4 coverage.

## Files

- `cf4_matches.csv` — (galaxy, survey) → D_old, D_new, ratio, method,
  sep, D_grp (1361 rows).
- `sa3_frozen_flags.csv` — (galaxy, survey) → sin(i) (273 rows).
- `scoreboard_pre_cf4.csv` — the pre-adoption scoreboard.
- `adopt_cf4.py` — the adoption script (match re-derivation +
  verification). `DISTANCES.md` — this file.
