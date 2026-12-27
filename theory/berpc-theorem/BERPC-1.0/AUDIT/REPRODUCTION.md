# BERPC-1.0 — Reproduction audit (2026-12-27)

Auditor re-ran the current public exact package from
`theory/falsification-packet/` on Python 3.12.3 (package requires
Python ≥ 3.10, standard library only, no network, no RNG).

## Commands and observed output

```
cd theory/falsification-packet
python3 exact/exact_verify.py        # ~2.9 s, exit 0
```
```
verify shells/positions: 12 137 shell counts: [4, 16, 6, 24, 48, 12, 24, 48, 24, 16, 12, 6]
verify E6: 1120 A2, 45 signatures, posdist {35: 80, 51: 512, 64: 120, 72: 408}
verify D5: 27, posdist {17: 6, 19: 1, 27: 16, 34: 4} 8 signatures, unique 19 signature count 1
verify stabilizer: 192
ALL EXACT CHECKS PASS
```
Matches `REPRODUCE.md` expected output exactly.

Individual generators (run from `exact/`, all exit 0, total ~3 s):
```
python3 exact_e6.py
# shells 12 A2 1120 signatures 45
# position distribution {35: 80, 51: 512, 64: 120, 72: 408}
# minimum 35 at minimum 80 representative (4, 4, 0, 0, 12, 0, 24, 12, 0, 4, 12, 0) pos35 count 4

python3 exact_d5.py
# D5 in E6 27 positions {17: 6, 19: 1, 27: 16, 34: 4}
# signatures 8 counts [1, 2, 2, 3, 3, 4, 6, 6]
# unique 19-pos D5 1 (4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0) sig count 1

python3 exact_stabilizer.py
# basis shells [7, 5, 5, 5, 3, 6, 10, 10] EXACT stabilizer order 192
```

## Source hashes at audit time (sha256)

```
4a2422ef0afd9f2cec94b428f05ba94703f6cfa39fde09720440fb465af12c1a  exact_common.py
0b5d3cbbb0575eb1de1a611b21e1b6ea384d209794d953a5f64878bee9499a22  exact_d5.py
d3f20a065d4e2a70ae85c4ddb9fbcb568194d60d17a1a29d50813419bbfcdbb4  exact_e6.py
ca3ea3723fc9db1af19faf1d73d68892ae7ed114699418ad9ecc4e3393d271ca  exact_stabilizer.py
c98224125b191564895e3174d74626973a90b97ed5889531c326adba309d14c9  exact_verify.py
```
Note: identical copies also live in `theory/staircase-data/` — BERPC-1.0
must ship one canonical copy and hash it in the manifest, or the two
copies will drift.

## Independence properties actually present

- `exact_verify.py` imports nothing from `exact_common.py`.
- Root construction order reversed; projection keys in Q(√5) vs Q(φ);
  r² normalisation derived independently ((5−√5)/10 factor).
- D5 seed search in reversed candidate order; stabilizer recursion in
  natural basis order vs shell-size order; coordinates by generic exact
  solve vs precomputed Gram inverse.
- Same enumeration strategy and same author — see CLAIMS_REGISTER gate 4.

## Adversarial spot checks performed by auditor (not shipped)

Copies of `exact_verify.py` with single corrupted expectations:
- `1120 → 1121`: AssertionError at the E6 assert, exit 1.
- `192 → 191`: AssertionError at the stabilizer assert, exit 1.
The hard-coded asserts reject wrong counts. Corrupted-certificate
rejection is untestable until certificates exist (gap G4/G5).

## Reproduction gaps

- No BERPC-1.0-local README/THEOREM/DEFINITIONS yet at audit time;
  reproduction currently depends on the falsification-packet docs.
- No expected-output files or manifest hashes shipped with the scripts;
  expected output exists only as prose in REPRODUCE.md.
- No negative-control tests shipped.
- Branching claim 81/81/6/72 has no reproducing script (gap G1).
