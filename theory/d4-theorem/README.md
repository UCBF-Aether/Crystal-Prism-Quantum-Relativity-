# D4 Triality Census Theorem — Crew 6048

Finite exact theorem: D4xD4 inside E8, 240 = 24+24+64+64+64, the
three mixed sectors projecting bijectively onto 8v x 8v, 8s x 8s,
8c x 8c weight pairs; explicit triality matrix T (order 3) cycling
the three 8-dimensional representations and the three sectors
diagonally in E8 (TxI fails, TxT works); full S3 outer action;
weight/incidence/sector censuses; 3,150 D4 subsystems of E8, 315
through each root. Certificate + independent verifier + adversarial
tests. No physics claim; novelty conditional; classical triality
theory credited in THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 33/33 PASS, no shared code
python3 test_adversarial.py       # corruptions rejected
sha256sum -c manifest.sha256
```
