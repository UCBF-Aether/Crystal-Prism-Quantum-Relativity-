# E8 Structural Atlas 1.0

**Author:** Cory Brent
**Date:** 2026-12-28
**Status:** Flagship consolidation. This package gathers the foundation censuses, Missions 001–011, the hostile audit, the specialist validation package, and the prior-art audit into one map. The consolidation itself is graded VERIFIED/CONSTRUCTED; it is not a new solve, and it does not change the standing ledger of 84, which remains pending Cory's grading.

## What this is

The E8 Structural Atlas 1.0 is a constructive, independently verifiable classification and reconstruction framework for specified subsystem configurations of the exceptional root system E8 under Weyl-group symmetry. It studies three families of subsystems — the 960 A8 subsystems, the 135 D8 subsystems, and the 1,120 E6 centralizers — first one family at a time, then in pairs, then as triples (one member of each family), and finally as quadruples formed by adjoining a fourth subsystem to a triple. At each level the Atlas records exactly which configurations occur, how often each occurs, which of them the Weyl group W(E8) can carry into one another, and what finite, computable profile is enough to identify a configuration's orbit and reconstruct a canonical representative of that orbit.

The central contribution is the framework itself: a chain of exact censuses in which every count is certified by a regenerable certificate and checked by an independent verifier that shares no code with the generator, together with explicit reconstruction engines that turn a computable profile back into an orbit and a canonical representative. The Atlas makes no physics claim of any kind. Nothing here is asserted about particles, forces, cosmology, or the physical world; the subject is the finite geometry of the E8 root system and nothing else.

Novelty is conditional throughout. The prior-art audit (Crew 6074) examined 194 material claims and found the foundations classical: the subsystem counts already appear in Douglass–Pfeiffer–Roehrle (2013), Table 5, and a prior public orbital statement for the E6 family (TFPT, 2026-10-24) blocks any priority claim for that statement. The same audit corrected an error in the surrounding BERPC material, whose projection is octahedral, not icosahedral. What may be new — explicit cross-incidence tables, the ten triple types with their pairwise ambiguity, the 22 triple orbits and their two splits, and the extension and quadruple censuses — is candidate-new only as stated and only subject to that audit, and the eighteen wording corrections it required were applied and frozen as Track A (Crew 6075) before Missions 007–011 were run. A corrected Atlas is not thereby a proven reconstruction theorem in any broader sense: the reconstruction results are scoped constructive engines whose hypotheses are stated in `ASSUMPTIONS.md`, and they should be read with exactly that scope.

## Quickstart

From this directory, run the consolidated verifier:

```bash
python3 verify_all.py
```

This checks the Atlas-level claims against the mission certificates: the family counts, the pairwise and triple censuses, the 22 triple orbits, the extension census, and the quadruple reconstruction keys. For the exhaustive pass, which additionally re-derives the large censuses rather than checking them against certificates, run:

```bash
python3 verify_all.py --full
```

The default run is the one a reader should start with, because it is fast and it exercises every headline number in this README. The `--full` run is the one a sceptical reader should finish with, because it removes the certificates from the trusted base and recomputes the underlying enumerations. Each mission package listed below also carries its own generator, certificate, independent verifier, and adversarial tests, and those per-package verifiers remain the ground truth for their own claims.

## The story in one page

The foundations fix the three families. There are 960 A8 subsystems (Crew 6065), 135 D8 subsystems (Crew 6064), and 1,120 E6 centralizers (Paper 11 and the BERPC material, with the association scheme developed in `theory/e8-e6-association-scheme`). Each family carries a Schurian association scheme recording how two of its members can meet: the E6 scheme has rank 5 (four nontrivial classes) with valencies 1, 81, 270, 648, 120; the D8 scheme has rank 3 and its nontrivial graph is the strongly regular graph SRG(135, 64, 28, 32); the A8 scheme has rank 4 with valencies 1, 84, 315, 560.

Missions 001–003 then cross the families in pairs. The 129,600 A8×D8 pairs meet only as A7 (56 roots, 8,640 pairs) or A4+A3 (32 roots, 120,960 pairs), and the incidence between the families has rank 85. The 1,075,200 A8×E6 pairs meet only as A5 (30 roots), A4+A1 (22 roots), or A2+A2+A2 (18 roots), with incidence rank 785. The 151,200 D8×E6 pairs meet only as D5 (40 roots) or A5+A1 (32 roots), again with incidence rank 85. Mission 004 censuses all 145,152,000 triples and finds exactly ten triple-intersection types, but it also finds that the three pairwise signatures do not determine the triple type: 6 of the 11 occurring signatures are ambiguous. Mission 005 shows that the 26 relations on the combined 2,215 points form a rank-26 Schurian coherent configuration with a shared 1+84 constituent across all three families and cycle rank 85. Mission 006 refines the triple picture: the 20 joint (signature, type) classes split into 22 W(E8) orbits, the two splits both sitting over the signature (32, 22, 32), and the flattening ranks are 85 on the A8–D8 and D8–E6 sides and 785 on the A8–E6 side, with the single exception of A3+A1 at rank 85. Those results survived a hostile audit (Crew 6072), which rebuilt them independently, and a specialist validation package (Crew 6073), before the prior-art audit (Crew 6074) and the eighteen wording corrections (Crew 6075) froze the corrected Track A text.

Missions 007–011, run after that freeze, turn classification into reconstruction. Mission 007 defines the invariant L, the component pattern of the non-orthogonality graph on (a∩d)∖T for a triple with intersection T, proves its W(E8)-invariance, and shows it separates both split pairs, while the analogous leftovers L_AE and L_DE do not; whether some separator is canonical beyond the three pairwise leftovers remains open question Q1. Mission 008 proves that any invariant refinement separating the 22 orbits has at least 22 blocks, so the orbit partition is the coarsest such refinement, and it measures the missing information exactly: the conditional entropy is (9/20)(log₂3 − 2/3) = 0.4132331253 bits for a uniform triple, the worst case is exactly 1 bit, the raw invariant L is not information-minimal, and the single bit b = [max L ≥ 15] suffices, with four Boolean separators in total, two up to complement, and no unique canonical choice among them. Mission 009 builds the triple reconstruction engine: the 22 profiles (signature, type, bit) are in bijection with the 22 orbits, each orbit has a lexicographically minimal canonical representative, and an optional Weyl-word witness can be produced and checked by application, while the ambiguity of recovering the original triple from its orbit ranges from 241,920 to 29,030,400. Mission 010, redefined by Cory from verification-at-scale to extension orbits, censuses the 66 extension problems obtained by adjoining a fourth subsystem to each of the 22 triple orbits in each of the three families, finding 4,453 extension orbits in total (1,761 with an A8 fourth member, 488 with D8, and 2,204 with E6), and it stratifies the collisions of successively richer profiles: P0 leaves 483 collision classes covering 1,119 orbits, P1 leaves 306 classes covering 658 orbits, P2 leaves exactly one collision — the parent-11 E6 extension orbits 3064 and 3066, each of size 2 with stabilizer order 48 — and P3 leaves none. Mission 011 unifies quadruple reconstruction into one engine that needs no parent label, passes the cross-parent test on all 66 representatives and all 66 Weyl transforms, and ablates its own profile: the degree-sequence block is the only individually necessary block, the eight-integer `color_energy_nox` key is sufficient alone and globally, with 4,453 distinct values at an average of 42.2 bytes, no three of its entries suffice, fourteen four-entry subsets do, and that minimality is scoped relative to the tested components rather than a claim of global optimality.

## How to read this package

`THEOREM_MAP.md` is the index: every foundation and mission result, with its hypotheses, dependencies, status, and Academia identifier where one is known. `ASSUMPTIONS.md` states the definitions, the imported hypotheses H1–H3, and the exact boundaries of what is proved, what is certified by computation, and what remains open. `COLLISION_HIERARCHY.md` follows a single thread through the whole Atlas — where identification fails, and what extra information repairs it — from pairwise ambiguity through the triple splits to the P0/P1/P2/P3 ladder and the ablation results. `SCRUTINY.md` gives 30-minute, two-hour, and full checking paths, the falsifiable predictions a checker can test, and the questions we invite. `FREEZE.md` states the freeze rule for Atlas 1.0, how corrections are handled as revisions, and the release gates that must pass before this package is published as 1.0.

## Package map

This consolidation lives at `theory/e8-structural-atlas-1.0` in the repository. The mission packages it consolidates live at the following paths, and each is self-contained with its own theorem statement, proof, certificate, generator, independent verifier, and adversarial tests:

- Foundations: `theory/a8-theorem` (960 A8 subsystems), `theory/d8-theorem` (135 D8 subsystems), and `theory/e8-e6-association-scheme` (1,120 E6 centralizers and their rank-5 scheme).
- Mission 001 (A8×D8 cross-incidence): `theory/a8d8-cross-census`.
- Mission 002 (A8×E6 cross-incidence): `theory/a8e6-cross-census`.
- Mission 003 (D8×E6 cross-incidence): `theory/d8e6-cross-census`.
- Mission 004 (triple-intersection census): `theory/triple-census`.
- Mission 005 (unified incidence algebra): `theory/unified-incidence`.
- Mission 006 (higher-order incidence and the 22 orbits): `theory/higher-incidence`.
- Mission 006 hostile audit: `theory/mission006-audit`.
- Specialist validation package: `theory/specialist-validation`.
- Prior-art audit: `theory/atlas-prior-art-audit`.
- Wording corrections (Track A freeze): `theory/atlas-wording-corrections`.
- Mission 007 (connectivity invariant L): `theory/mission007-invariant`.
- Mission 008 (minimality and the one-bit separator): `theory/mission008-minimality`.
- Mission 009 (triple reconstruction): `theory/mission009-reconstruction`.
- Mission 010 (extension orbits): `theory/mission010-extension`.
- Mission 011 (unified quadruple reconstruction): `theory/mission011-quadruple`.

## Citation

If you use this work, please cite it as follows, and please cite the individual mission package for any specific number you rely on, since the certificates live there:

```text
Cory Brent, E8 Structural Atlas 1.0: a constructive classification and
reconstruction framework for A8, D8, and E6 subsystem configurations of E8
under Weyl symmetry, 2026-12-28. Repository path:
theory/e8-structural-atlas-1.0. Consolidation of Missions 001-011 with
hostile audit, specialist validation, and prior-art audit; novelty
conditional on the prior-art audit; no physics claim.
```

The classical foundations should be cited to their sources rather than to this Atlas: in particular, the subsystem counts are in Douglass–Pfeiffer–Roehrle (2013), Table 5, and the E6 orbital statement has a prior public source (TFPT, 2026-10-24) that takes precedence for priority. Where this README and a mission package disagree, the mission package's certificate and verifier govern, and the disagreement should be reported as a correction under the rules in `FREEZE.md`.
