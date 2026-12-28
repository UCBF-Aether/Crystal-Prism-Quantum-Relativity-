# A8×D8 Cross-Incidence Census in E8 — Mission 001 (E8 Structural Atlas)

Exact, independently reproducible census of how every A8 subsystem of
E8 (960 of them, 72 roots each) meets every D8 subsystem (135 of
them, 112 roots each). Every one of the 129,600 cross pairs
intersects in A7'' (56 roots; 8,640 pairs; 8,640 of the 12,960 A7
subsystems of E8, the other class A7' having 4,320) or A4+A3 (32 roots;
120,960 pairs), both rank 7. Degrees 9/126 and 64/896, all
intersection sets distinct, each type a single W(E8) orbit, common
A7-neighbour counts 3/1/0 and 8/0, incidence operator rank 85 with
Gram eigenvalues 576 and 96 (multiplicities 1 and 84).

## Reproduce

Python 3.10+ standard library only.

    python3 generate_certificate.py   # writes certificate.json
    python3 verify_independent.py     # 27/27 PASS, ~22 s
    python3 test_adversarial.py       # 24 corruptions rejected + control
    sha256sum -c manifest.sha256

The verifier shares no code with the generator and never reads the
manifest. Family completeness imports the Crew 6064/6065 chain
identities as named lemmas (see THEOREM.md); classical A8/D8 theory
is credited and novelty of the assembled package is conditional. No
physical claim is made.

Files: PREREG.md, THEOREM.md, REPORT.md, PAPER.md/PAPER.pdf,
generate_certificate.py, verify_independent.py, test_adversarial.py,
certificate.json, manifest.sha256, logs.
