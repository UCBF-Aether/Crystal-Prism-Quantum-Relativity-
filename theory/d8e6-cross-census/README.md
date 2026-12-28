# D8 x E6 cross-incidence census in E8 (Mission 003, Crew 6068)

Exact finite census of how the 135 D8 subsystems of E8 meet the
1,120 E6 centralizers: 151,200 pairs, intersections only D5
(40 roots, 30,240 pairs) or A5+A1' (32 roots, 120,960 pairs;
40,320 of the 161,280 A5+A1 subsystems of E8, the other class
A5+A1'' having 120,960),
incidence operator rank 85. Third bridge of the E8 Structural
Atlas (after A8xD8 and A8xE6). See THEOREM.md for the statement
and REPORT.md for scope and honest labels.

Reproduce (Python 3.10+, standard library only):

    python3 generate_certificate.py   # rebuilds certificate.json
    python3 verify_independent.py     # 35/35 PASS, no shared code
    python3 test_adversarial.py       # 26/26 corruptions rejected

Files: PREREG.md (frozen bars), THEOREM.md, REPORT.md, PAPER.md /
PAPER.pdf (Academia paper; rebuild with build_paper_pdf.py,
requires reportlab), certificate.json, manifest.sha256, logs.
