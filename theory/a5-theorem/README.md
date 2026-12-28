# A5 Census Theorem — Crew 6057

Finite exact theorem: A5 subsystems inside E8, realized as an
A5 x A2 x A1 decomposition, 240 = 30+6+2+72+90+40, the mixed
sectors bijecting onto joint Dynkin labels with chirality locked
as (6,3,2)+(6bar,3bar,2), (15,3bar,1)+(15bar,3,1), (20,1,2)
(root shadow of the classical 248 branching); weight and sector
censuses; global census 58,060,800 ordered chains, exactly
40,320 A5 subsystems (one Weyl orbit, no imported conjugacy
lemma), 5,040 through each root, typed pair-intersection
distribution with size-6 (A2/3A1) and size-12 (A3/A2xA2) splits.
Certificate + independent verifier + adversarial tests. No
physics claim; novelty conditional; classical A5xA2xA1 branching
theory credited in THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 31/31 PASS, no shared code
python3 test_adversarial.py       # 19/19, corruptions rejected
sha256sum -c manifest.sha256
```
