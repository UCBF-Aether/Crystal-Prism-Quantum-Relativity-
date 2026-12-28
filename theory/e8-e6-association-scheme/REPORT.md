# Report — E8–E6 association scheme package

Grade: **SOLVED as scoped** — exact finite theorem with
certificate, independent verifier (28/28), adversarial suite
(31/31 including positive control), all preregistered bars B1–B10
pass. Ledger untouched (84; parent grades). Novelty conditional
and explicitly not claimed as priority; no physics claim.
Terminology: an E6 centralizer = roots orthogonal to an A2 subsystem; the scheme is a rank-5 association scheme (4-class in Bannai–Ito convention).
Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. Push to
GitHub under the standing solve rule at
`theory/e8-e6-association-scheme/`.

## What was built

Standalone package (15 directive files + PAPER.md): PREREG.md
(with prior-exploration disclosure), DEFINITIONS.md, THEOREM.md,
PROOF.md, REPORT.md, generate_certificate.py,
verify_independent.py, test_adversarial.py, certificate.json
(57,250 bytes), manifest.sha256, generator.log, verifier.log,
adversarial.log, literature_review.md, README.md, PAPER.md.
Python standard library only; exact integer/rational arithmetic;
no floats in decisions; exhaustive verification, no sampling.
Runtimes: generator ≈70 s, verifier ≈16 s, adversarial ≈70 s.
Certificate regenerates byte-identically (verified by rerun and
SHA-256 comparison before push).

## Results beyond Crew 6063

Crew 6063 verified the pasted claim's core (relations, matrices,
eigenmatrix, orbitals). This package adds, all exact:

- type classification of **every distinct intersection set** by
  components (1,120 / 7,560 / 3,150 / 24,192 / 67,200 sets), with
  representative rank + reflection closure; cardinality alone
  never used as type criterion;
- D5 incidence from R1 alone: 7,560 D5, 27 per E6, 4 E6 per D5,
  30,240 flags (two counting routes);
- eigenmatrix **derived** from Bose–Mesner multiplication
  operators (exact charpoly/nullspaces), not copied;
- second eigenmatrix Q and all Krein parameters exact,
  nonnegative, zero pattern
  q¹¹₃ = q¹²₄ = q¹³₁ = q¹⁴₂ = q²⁴₁ = 0 (+ symmetric);
- fusion classification: exactly one nontrivial fusion,
  {R1, R3} | {R2, R4}, rank-3, valencies (1, 729, 390),
  multiplicities (1, 819, 300);
- primitivity (all relation graphs connected; no equivalence
  union), hence point stabilizer maximal in W(E8);
- automorphism scope stated honestly: W(E8) image proved,
  stabilizer order 622,080, kernel contains {±I}, **full
  Aut(scheme) open**;
- repeated A1 eigenvalue −3 analysed: 700 ⊕ 300 eigenspaces
  separated by other relations, not a scheme decomposition;
- Crystal Prism bridge assessed **negatively**: canonical
  projectors/channels/state space exist, but no canonical
  dynamics, scale, or Hamiltonian; coefficients would be unnamed
  settings. No α derivation, no CPQR proof claimed.

## Literature audit outcomes (corrections preserved)

1. **Totaro attribution was wrong.** Earlier packages (Crew 6063
   theorem/post) credited Totaro's E8-torsor work with an
   index-1,120 subgroup. Totaro's theorem is splitting degree
   dividing 2880; no index-1120 statement exists there. Correct
   citation for 1,120: Douglass–Pfeiffer–Röhrle (2013) Table 5;
   folklore status per Chenevier–Taïbi (2026). The Crew 6063
   files were corrected in place on 2026-12-28 (prior-art audit
   wording corrections); this package supersedes the attribution.
2. **Prior public statement exists.** TFPT Knowledge Atlas
   (source path dated 2026-10-24) states the five orbitals,
   intersection types/sizes, commutativity, and idempotent ranks
   exactly. It is non-peer-reviewed and its full text was not
   retrieved, but it blocks any "first/new scheme" language.
   None is used.
3. **Terminology fixed:** rank-5 association scheme (4-class in Bannai–Ito convention);
   "E6 centralizer" = root-system orthogonal complement of A2;
   point stabilizer is the normalizer (622,080), not W(E6) or
   W(E6)×W(A2).
4. An early draft of the literature audit asserted the stabilizer
   was non-maximal / scheme imprimitive; the connectivity
   computation refutes that. Corrected in literature_review.md
   with the error noted.
5. No peer-reviewed exact eigenmatrix/intersection/Krein table
   was located in the recorded searches — reported as a search
   result, not proof of firstness; the tables are in principle
   routine from the known W(E8) character table.

## Audit history during the build

- Generator eigenvector normalisation initially conflated
  idempotent coefficients Q with eigenmatrix rows P; caught by
  assertion, fixed with the conversion P[i][t] = v_t·valency_t
  documented in code.
- One intersection-number identity was initially misstated
  (sum over k instead of j); caught by assertion, corrected.
- Adversarial suite caught a real verifier gap: the
  `d5_per_e6` certificate field was unchecked, so that corruption
  initially passed (30/31). Fixed in the verifier (field now
  compared against direct containment counting); suite then
  31/31. This is the hostile-auditor process working as intended
  and is preserved here rather than hidden.
- Eigenspace ordering set to decreasing A1 eigenvalue (ties by
  A4) to match the directive's multiplicity order
  (1, 35, 84, 700, 300).

## Open problems

Full automorphism group; Carter-notation identification of the
five irreducibles and GAP/CHEVIE third-route recomputation; TFPT
full-text retrieval/comparison; MathSciNet/zbMATH search;
representation-theoretic explanation of fusion/Krein zeros;
any physical interpretation (currently negative).
