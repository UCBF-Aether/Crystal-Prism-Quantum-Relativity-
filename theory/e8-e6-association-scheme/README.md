# E8–E6 association scheme — reproducible package

The rank-5 association scheme (4-class in Bannai–Ito convention) of the 1,120 E6
centralizers in E8 (an E6 centralizer = roots orthogonal to an A2 subsystem): relations by intersection type
(E6 / D5 / D4 / A4 / A2 ⊕ A2), valencies (1, 81, 270, 648, 120),
complete intersection matrices, eigenmatrices, Krein parameters,
unique nontrivial fusion {R1, R3} | {R2, R4}, primitivity, and
W(E8) orbital (Schurian) structure. Author of the research
programme: Cory Brent. Construction and initial tables: pasted
external claim (ChatGPT collaboration relayed by Cory Brent,
2026-12-27), first reproduced by Crew 6063. No priority claim —
see literature_review.md. Totaro's theorem concerns a splitting degree dividing 2880; the 1,120 count is Douglass–Pfeiffer–Röhrle, Table 5. The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them.
Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. See PAPER.md §14.

## Reproduce

Python 3.10+ standard library only. No dependencies, no floats in
mathematical decisions, no sampling.

    python3 generate_certificate.py   # ~70 s, rewrites certificate.json + manifest.sha256
    python3 verify_independent.py     # ~16 s, 28/28 checks, shares no code with generator
    python3 test_adversarial.py       # ~70 s, positive control + 30 corruptions rejected

Expected final lines:

    ALL GENERATOR ASSERTIONS PASS
    ALL CHECKS PASS (28/28)
    31/31 adversarial PASS

Certificate regeneration is byte-identical; `manifest.sha256`
holds its SHA-256. The verifier never reads the manifest, so
adversarial rejection is mathematical, not hash-based.

## Files

- PAPER.md — standalone paper (abstract through conclusion,
  literature comparison, negative Crystal Prism bridge).
- THEOREM.md — exact statement, tables, established/imported/
  conjectural separation.
- PROOF.md — proof structure and what is not proved
  (full automorphism group open).
- DEFINITIONS.md — conventions (class count, centralizer,
  spectral/Krein/fusion/primitivity/orbital definitions).
- PREREG.md — bars B1–B10 with prior-exploration disclosure.
- REPORT.md — grade, results beyond Crew 6063, literature
  corrections, build audit history, open problems.
- literature_review.md — mandatory novelty audit with search log.
- generate_certificate.py / verify_independent.py /
  test_adversarial.py — complete runnable programs.
- certificate.json / manifest.sha256 — exact certificate.
- generator.log / verifier.log / adversarial.log — run logs.

## Challenge it

Corrupt any table entry, drop a vertex, merge or split a relation,
alter an orbital size, and rerun the verifier: it must reject.
Find a sixth intersection type, a second nontrivial fusion, a
negative Krein parameter, or a relation splitting into two
W(E8) orbitals, and the theorem as scoped falls. Determine the
full automorphism group, or locate the tables in prior print, and
the open problems in REPORT.md close. That is the intended use.
