# Mission 012 theorem: algebra behind the eight-integer key (scoped)

Hypotheses H1-H3 as Mission 011; Atlas 1.0 frozen, DOI
10.5281/zenodo.25718183. New result is separately versioned.

1. Identity: E_b=sum_c ||P_b A 1_c||^2 = tr(P_b A D A)
   = ||D^(1/2) A P_b||_F^2. E_b is the second moment (energy) of the
   one-step Weisfeiler-Leman/color-refinement histograms of roots in
   color b in the plus-graph, and a colored wedge count.
2. Generators: P_b are Boolean products of four diagonal subsystem
   projections; A_+ has five distinct eigenvalues 56,28,8,-2,-4
   (multiplicities 1,8,35,112,84), hence generates the 5-dimensional
   Bose-Mesner algebra of E8 root relations. Thus every E_b is a trace
   of a word in five generators: D_a,D_d,D_e,D_x,A_+.
3. Variance decomposition: if e_bc=||P_b A P_c||_F^2 and |b|>0,
   E_b=sum_c e_bc^2/|b| + sum_{r in b,c}(n(r,c)-e_bc/|b|)^2.
   Key = quotient/block-count energy + within-color WL variance.
   Census: sizes outside x 2,844 distinct; block counts 4,452;
   quotient energy 4,451; scaled variance alone 4,437; pair inner-product
   counts inside outside-x colors 4,408; full key 4,453.
4. Completeness/collision: under H1-H3 equal K implies same W(E8) orbit,
   by invariance plus exhaustive 4,453-orbit census. This is a finite
   completeness theorem, not a structural proof for other types,
   tuple lengths, or root systems.
5. Minimality is false for eight entries: deleting any entry except E_6
   still separates; deleting E_6 leaves one collision (4166/4168).
   No 1-3 entries separate; exactly two 4-entry subsets inside key do:
   (1,2,4,6) and (1,3,4,6). Eight is a principled block, not entry-minimal.
6. Affine independence: K values affinely span R^8 (rank 9 with constant;
   explicit nonzero 9x9 minor in certificate); all 16 energies affinely
   span R^16. No affine relation exists globally. Finite-domain algebraic
   dependence is automatic and is not claimed as independence.
7. Generation/completeness distinct: separation does not prove E_b generate
   invariant ring, ordinary algebra equals coherent/WL closure, or WL
   fibres equal stabilizer root orbits. Those remain open/conjectural.
8. Canonical only weakly: no choices beyond ordered roles/bit order;
   plus/minus choice irrelevant by antipode symmetry. K is complete
   invariant on finite set, not canonical form/representative selector.
