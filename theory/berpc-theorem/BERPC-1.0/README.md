# BERPC-1.0 — Exact Arithmetic Classification of A2 and D5 Structures in E8

**Layer 1: theorem, definitions, proof audit.** Standalone mathematics.
No physical assumption of Crystal Prism Quantum Relativity (CPQR) is needed
to state, check, or use anything in this layer.

Author: Cory Brent (independent researcher). Exact scripts audited
2026-12-27 from `~/workspace/theory/falsification-packet/exact/`
(originals in `~/workspace/theory/staircase-data/`).

## What this is

A finite, exact, reproducible census of how A2 subsystems, their E6
centralizers, D5 subsystems of a fixed E6, and the shell structure of a
specified golden-ratio projection sit inside the E8 root system.
Every count is computed in integer arithmetic (roots scaled x2) and exact
Q(phi) / Q(sqrt5) keys. No floats, no RNG, no tolerances, no fitted
parameters.

## Headline results (all script-verified, rerun 2026-12-27)

- 240 E8 roots project to 137 positions (136 nonzero + origin) in
  12 shells (11 nonzero + origin). Shell root counts:
  [4, 16, 6, 24, 48, 12, 24, 48, 24, 16, 12, 6].
- Exactly 1,120 A2 subsystems (6-root sets). Their E6 centralizers
  (72 roots each) take 45 distinct shell signatures; projected-position
  distribution {35: 80, 51: 512, 64: 120, 72: 408}. Minimum 35,
  attained 80 times; representative occupancy
  (4,4,0,0,12,0,24,12,0,4,12,0) occurs 4 times.
- Branching arithmetic: 240 = 72 + 6 + 81 + 81 (E6 roots + A2 roots +
  (27,3) + (27bar,3bar) root weights; standard representation theory,
  see PROOF/BRANCHING.md for what is and is not computed here).
- Inside a fixed E6 centralizer, the reflection orbit of a D5 subsystem
  has 27 members; position distribution {17: 6, 19: 1, 27: 16, 34: 4};
  exactly one member occupies 19 projected positions, signature
  (4,0,0,0,0,0,24,0,0,0,12,0), occurring once among 8 signatures.
- The group of shell-preserving linear automorphisms of the projected
  root configuration has order 192.
- Corollary census (Crew 6018A/B, exact): the projected set contains
  exactly two tetrahedral reciprocal stars (body-diagonal {111}, radii
  ratio phi^3), one FCC orientation; no other shell contains even one
  tetrahedral pair. See PROOF/A2_EMBEDDINGS.md §5.

## Honest scope

- E8, its root system, E6 x A2 branching, and the classical
  E8 to H4 icosahedral projection and quasicrystal geometry are
  established mathematics (Elser-Sloane; Moody-Patera; Dechant;
  standard Lie theory). The projection pi used here is the
  coordinate-pair golden-ratio projection (octahedral symmetry),
  distinct from that classical E8 to H4 icosahedral projection.
  This package claims no priority for the established mathematics.
- The candidate contribution is the exact census package itself: the
  45-signature classification, position distributions, unique
  19-position D5 signature (scope: within the stated E6 orbit), and
  stabilizer 192, packaged with an independent verifier.
  Absence of an exact match in searched literature is not proof of first.
- 137 is a position count. It does not derive the fine-structure
  constant. Nothing here derives masses, couplings, or a lattice scale.
- Physical interpretation (CPQR) is a separate, optional layer and is
  not used anywhere in the proofs.

## Layout (Layer 1)

- THEOREM.md — precise statements T1-T6 with status labels.
- DEFINITIONS.md — every term, equivalence relation, counting convention.
- PROOF/E8_ROOT_SYSTEM.md, A2_EMBEDDINGS.md, BRANCHING.md,
  D5_UNIQUENESS.md, STABILIZERS.md — proof audits: what is proved by
  hand, what is computationally certified, what is imported.
- Source scripts (existing, not rewritten here):
  `theory/falsification-packet/exact/{exact_common,exact_e6,exact_d5,
  exact_stabilizer,exact_verify}.py`. `exact_verify.py` imports nothing
  from `exact_common.py` and re-derives every headline number with
  different keys/orderings: ALL EXACT CHECKS PASS (2026-12-27).

Layers 2-3 (certificates, adversarial verifier, DOI release) are not in
this layer and are not claimed done.

## Classical sources credited

- A. Borel and J. de Siebenthal, *Les sous-groupes fermés de rang
  maximum des groupes de Lie clos*, Comment. Math. Helv. 23 (1949),
  200–221.
- Dynkin (1952), classification of regular and maximal semisimple
  subalgebras.
- R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio
  Math. 25 (1972), 1–59.
- J. M. Douglass, G. Pfeiffer and G. Röhrle, *On reflection
  subgroups of finite Coxeter groups*, Communications in Algebra 41
  (2013), no. 7, 2574–2592. DOI 10.1080/00927872.2012.661005;
  arXiv:1101.5893. Table 5.
- R. Lawther, M. W. Liebeck and G. M. Seitz, *Fixed point spaces in
  actions of exceptional algebraic groups*, Pacific J. Math. 205(2)
  (2002).
- M. W. Liebeck and G. M. Seitz, *The maximal subgroups of positive
  dimension in exceptional algebraic groups*, Mem. Amer. Math. Soc.
  169, no. 802 (2004).
