# Crew 6057 report — A5 census theorem

**SOLVED as scoped: exact finite theorem with certificate,
independent verifier, and adversarial suite. 8/8 preregistered
bars pass (B7 as amended, disclosed). Ledger untouched (84);
parent grades. Novelty conditional; classical A5xA2xA1 branching
credited; no physics claim.**

Preregistration frozen before certificate generation
(sha256 dde073a3...; amended 2d1dbecd... after the first generator
run refuted B7's same-census clause — sizes 6 and 12 split into
two intersection types each; amendment recorded in PREREG.md
before any certificate was written). Exploratory scratch
preceded the bars, disclosed in the preregistration.

## Headline

Inside E8, the A5 on Bourbaki nodes {4,5,6,7,8} has orthogonal
complement exactly A2+A1 (8 roots), and
240 = 30 + 6 + 2 + 72 + 90 + 40. The three mixed sectors have
projection norm^2 triples (10/3,8/3,2), (16/3,8/3,0), (6,0,2);
A5 weights 12/30/20 with fibers 6/3/2; joint Dynkin labels
bijective per sector; chirality locked as
(6,3,2)+(6bar,3bar,2), (15,3bar,1)+(15bar,3,1), (20,1,2) — the
root shadow of 248 = (35,1,1)+(1,8,1)+(1,1,3)+(6,3,2)+
(6bar,3bar,2)+(15,3bar,1)+(15bar,3,1)+(20,1,2).

Globally: 58,060,800 ordered A5 simple chains (241,920 from each
root), canonical bases 1,440 (48 from each root), Weyl orbit
40,320, and 40,320 x 1,440 = 58,060,800, so the orbit is ALL
A5 subsystems, transitive, 5,040 through each root, each with
A2+A1 complement: exactly 40,320 A5xA2xA1 decompositions with no
imported conjugacy lemma. Pair intersections against a fixed
subsystem: sizes {0:2400, 2:17280, 4:9450, 6:7650, 8:2520,
12:920, 14:45, 20:54, 30:1}, typed empty/A1/A1xA1, size 6 =
A2 x7,560 + 3A1 x90, size 8 = A2+A1, size 12 = A3 x870 +
A2xA2 x50, size 14 = A3+A1, size 20 = A4.

## Verification

- Certificate 74,690 bytes, sha256 45d378c9..., regeneration
  byte-identical, manifest verifies.
- Independent verifier shares no code with the generator
  (lattice-definition roots by bounded enumeration,
  Gaussian-elimination projections, brute chain count from a
  fixed root + root transitivity, orbit from verifier-derived
  reflection permutations): **31/31 PASS**, ~10 s.
- Adversarial **19/19**: positive control accepted; 18
  corruptions (dropped/altered roots, simples, labels, weights,
  fibers, fake censuses, branching, chain/subsystem counts,
  orbit hash, intersection distribution/split/type) rejected
  mathematically. Verifier is fail-fast, so the suite runs in
  about a minute.

## Files

PREREG.md, THEOREM.md, REPORT.md, README.md, certificate.json,
manifest.sha256, generate_certificate.py, verify_independent.py,
test_adversarial.py, generator.log, verifier.log,
adversarial.log. Python 3 stdlib only.

Standing rule (Cory, 2026-12-27): push to GitHub every solve,
same session, then a post. Pushed to theory/a5-theorem; varied
post + fresh poster made (see parent report for commit/post).
