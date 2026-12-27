# Crew 6035 — Preregistration (bars frozen before certificate computation)

Task: solve the moment-integrality mechanism for the E8 golden-ratio
projection (Crew 6029 moments, Crew 6031 fibers): why are the
multiplicity-weighted moments M_k integral at k=1,2,3,5, denominator 5
at k=4, denominator 2 at k=6, denominator 5 at k=7?
Exploratory arithmetic in this session identified the candidate
mechanism before these bars were frozen; this is therefore a
mechanism-identification + exact-certificate package, not a blind
prediction. No physics claim.

## Fixed conventions
- E8 roots norm^2=2 (112 D8 + 128 spinor, even minus), stored x2.
- P(x)_k=(x_k+phi x_{k+4})/sqrt(2+phi), k=0,1,2; pair (3,7) dropped.
- Positions = distinct P-values (137), multiplicity m = fiber size.
- M_k = sum_{p<q} m_p m_q d2(p,q)^k, d2=|p-q|^2, k=1..7.
- U(p,q) = retained squared difference norm
  sum_{k=0..2} (da_k^2+db_k^2), (da,db) retained coordinate diffs.
- s(p,q) = sum_{k=0..2} (-da_k^2 + 4 da_k db_k + db_k^2).
- A_{a,b} = sum_{p<q} m_p m_q U^a s^b.
- Iso_k = S_k * prod_{i=0}^{k-1} (3+2i)/(8+2i), S_k = sum_{r<s roots}
  |r-s|^{2k} (rank-3 isotropic/design prediction).
- Delta_k = M_k - Iso_k.

## Bars (exact, no floats in any decision)
B1 Fiber-root identity: M_k = sum_{r<s roots} |P(r-s)|^{2k}, k=1..7.
B2 Galois parametrization: d2=(U+s/sqrt5)/2 for every pair, s integer,
   U half-integer, trace=U, norm=(5U^2-s^2)/20; weighted (U,s) type
   counts symmetric under s->-s; exactly 76 types.
B3 Expansion: M_k = 2^{-k} sum_m binom(k,2m) 5^{-m} A_{k-2m,2m}
   exactly, with every needed A_{a,2m} an integer; term denominators
   and total denominators for k=1..7 are [1,1,1,5,1,2,5].
B4 Design isotropy: Delta_1=Delta_2=Delta_3=0 exactly;
   Delta_4=4536/5, Delta_5=16632, Delta_6=382041/2,
   Delta_7=8915454/5.
B5 Degree-8 mechanism relation: Delta_5 = (55/3) Delta_4 exactly, so
   M_5 integral although Delta_4 has denominator 5; also verified for
   the independent coordinate rank-3 projector (first 3 coordinates).
B6 Fiber weighting is essential: unweighted position moments have
   denominators [1,5,5,100,16,8000,32000] for k=1..7 (no isotropy).
B7 Certificate regeneration byte-identical; independent verifier
   (lattice-definition roots, Q(sqrt5) arithmetic, root-pair route,
   no shared code) re-derives everything and compares exactly.
B8 Adversarial: >=10 manifest-refreshed corruptions rejected
   mathematically; unrefreshed tamper rejected by manifest.

## Honest scope
- Spherical 7-design / E8 Weyl-invariant degrees (2,8,12,...) are
  known theory, credited, not re-derived here; the finite identities
  for this projection are certified exactly.
- Novelty conditional; absence of prior match != first.
- No physics claim; 137 is a position count, not an alpha derivation.
- Ledger untouched; parent decides grading. Push to GitHub if solved
  (Cory's standing rule, 2026-12-27).
