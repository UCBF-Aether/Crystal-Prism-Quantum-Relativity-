# Crew 6014A preregistration — novel exact E8 projection invariant search

Date frozen: 2026-12-26 (before running crew6014a.py).

## Question
For Cory's exact projection
`p_k=(x_k+phi*x_{k+4})/sqrt(2+phi), k=0,1,2`, with 240 E8 roots
collapsing to 137 positions, 12 shells (origin + 11 nonzero), and fiber
multiplicities m_i in {1,2,4}, is there an exact invariant combining
multiplicity, shells, and chords that is not already in the prior record?

## Prior-art baseline already known / not claimable as new here
- 240 -> 137 positions, 136 nonzero, 11 nonzero shells, multiplicities
  60x1 + 64x2 + 13x4, uniform multiplicity per shell, antipodal closure,
  exact phi shell ladders (Crew 6013A; Cory's July 2026 shelling work).
- Difference vectors of the 137 points: 18,632 ordered nonzero differences
  in 76 norm shells, phi-chains, FCC-signature difference shells
  (Cory Brent, E8 -> A5 -> 3+5 shelling, Zenodo July 2026).
- E8/H4 and E8/H3 cut-and-project geometry, Elser-Sloane quasicrystal,
  Coxeter-plane 8 rings of 30, Gosset polytope chord/inner-product census
  (standard literature).
- 137 is a position count, not an alpha derivation.

## Candidate family frozen before computation
All equality decisions exact in Q(phi)=Q(sqrt5); floats only for display
ordering. Positions p_i, multiplicity m_i, shell s_i.

1. **Multiplicity-weighted chord spectrum:** for unordered i<j, exact
   squared chord d2 in Q(phi); record unweighted pair count, weighted
   count W=sum m_i*m_j, and shell-pair decomposition.
2. **Chord moments:** M_k=sum_{i<j} m_i*m_j*(d2)^k for k=1..4, exact in
   Q(phi), plus normalized ratios; also unweighted moments.
3. **Galois-pair chord invariant:** for each chord, conjugate d2' under
   phi -> 1-phi; record joint (d2,d2') spectrum, trace d2+d2', norm
   d2*d2' (both rational), weighted and unweighted.
4. **Special-chord graphs:** for the smallest nonzero d2 values and for
   d2=2-phi (distance 1/phi), exact graph degree by shell/multiplicity,
   regularity, components, triangles.
5. **Shell tensor checks:** per-shell centroid and covariance isotropy
   (exact Q(phi) matrix entries), cross-shell first chord moment matrix.
6. **Fiber geometry:** roots inside each multiplicity fiber: 8D inner
   products within fibers, dropped-pair (x3,x7) values, by multiplicity.
7. **Projection-choice invariance:** repeat spectrum for each choice of
   which of the 4 coordinate pairs is dropped; compare exact spectra.

## Novelty / success bar
A result counts as a candidate novel invariant only if ALL hold:
- exact (Q(phi)/integer arithmetic, script-asserted, rerun identical);
- not a trivial restatement of pair counting, antipodal symmetry, shell
  counts, or the known 76 difference shells;
- simple closed form or exact regularity (not a long table alone);
- prior-art searches run for this crew find no exact match (absence in
  searched sources is not proof of first; wording must stay conditional);
- controls: shuffled multiplicities and a non-phi weight must break any
  claimed multiplicity/phi identity, or the identity is labelled generic.

If nothing clears the bar, report the exact spectra as computed data and
say plainly that no novel invariant was established. Ledger untouched;
parent/Cory decide any ledger entry. No first/only claim without proof.
