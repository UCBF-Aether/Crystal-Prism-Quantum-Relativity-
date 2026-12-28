# Mission 011: Unified E8 Quadruple Reconstruction

Standalone package. Python 3.10+ stdlib (sympy only if regenerating
stabilizers in the core; reconstruction/verification are stdlib).

- `python3 reconstruct.py --demo 3064` reconstruct a representative.
- `python3 reconstruct.py input.json` with
  {A_roots,D_roots,E_roots,X_roots,fourth_family}; no parent label needed.
- `python3 generate_certificate.py` regenerates certificate/table
  (reads Mission 010 certificate as hypothesis H3 input).
- `python3 verify_independent.py` independent exhaustive verification.
- `python3 test_adversarial.py` adversarial + cross-parent suite.
