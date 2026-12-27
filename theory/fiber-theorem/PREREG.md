# Crew 6031 preregistration — fiber / shell incidence / association-scheme verdict

Frozen before certificate generation (exploratory counts from Crews
6014A/6015B/6029 are prior art inputs, re-derived exactly here).

Projection as Crew 6029: E8 roots (norm^2=2), P(x)_k=(x_k+phi x_{k+4})/sqrt(2+phi),
k=0,1,2, dropped pair (3,7). Exact arithmetic only; floats display/order only.

## Bars (all must pass for SOLVED as scoped)
B1 Census: 240 roots -> 137 positions, fibers 60x1+64x2+13x4, 12 shells,
   multiplicity constant on each shell, shell table exact.
B2 Fiber classification: every fiber classified by size, within-fiber 8D
   inner-product multiset, dropped-pair multiset, and root-kind (D8/spinor)
   multiset; counts sum to 137 / 240.
B3 Octahedral mechanism: 48 signed permutations act, lift to roots,
   orbits = shells exactly, orbit-stabilizer per shell.
B4 Incidence tensor: A[d2][s][t] constant per source position for all
   76 nonzero d2 (+diagonal), reciprocity, row sums 136 (+1 diagonal),
   reconstruction of 9,316 / 28,538 pair counts.
B5 Association-scheme verdict: decide exactly whether the 77 d2 relations
   (incl. diagonal) form an association scheme; if not, explicit
   counterexample triple with differing intersection counts, verified.
B6 Correct structure: ordered pair orbitals of the octahedral action
   enumerated; intersection numbers constant for every orbital relation
   (coherent configuration), diagonal orbitals = 12 shells; relation of
   orbitals to (shell pair, d2) classes counted exactly.
B7 Certificate + independent verifier (no shared code, different root
   construction and arithmetic) + adversarial corruptions rejected.
B8 Honest scope: known group-action/coherent-configuration theory credited;
   novelty conditional; no physics / alpha claim; ledger untouched.

Grade SOLVED only as the scoped finite theorem (fiber classification +
shell incidence + AS verdict + orbital coherent configuration).
