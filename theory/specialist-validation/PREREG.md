# Preregistration — Crew 6073 specialist validation package (2026-12-28)
Bars fixed before running validate.py:
V1 Both certificates parse; orbit tables agree as multisets on
   (signature,type,invariant,global size,stabilizer).
V2 22 orbits; global sizes sum 145,152,000; block sizes sum 151,200;
   global = 960 x block for every orbit.
V3 |W(E8)| = 696,729,600 = global size x stabilizer for every orbit.
V4 Exactly 20 (signature,type) classes; exactly two split, both at
   (32,22,32): A2+A1 invariants (14,10)/(18,6), A2+A1+A1 (16,6)/(12,10);
   (signature,type,invariant) takes 22 distinct values (no two orbits share).
V5 Flattenings: 30 entries; AD/DE ranks all 85; AE rank 785 except
   A3+A1 rank 85; eigenvalue multiplicities sum to row dimension;
   trace = sum lambda*mult; rank = sum mult over lambda>0.
V6 Adversarial corruptions of the validation certificate are rejected.
Grade if all pass: VERIFIED package (formal theorem + assumptions ledger +
scrutiny guide), novelty conditional, no physics claim, ledger untouched.
