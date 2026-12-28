# Mission 016 (child B) — Prior art update

Citations from memory, standard references; novelty conditional
throughout, no first/only/physics claim. Literature check pending —
the packaged claims below are candidate-new only as assembled for this
programme, and the counterexamples CE1/CE2 are elementary enough that
equivalent examples may exist in the phase-retrieval/contingency
literature under other names.

## Classical machinery (unchanged from M015, summarized)
- Weisfeiler–Leman / color refinement, equitable partitions, quotient
  matrices: Weisfeiler–Leman (1968); Godsil–Royle, *Algebraic Graph
  Theory* (2001) Ch. 6; Cai–Fürer–Immerman (1992); Grohe (2017);
  Kiefer (2020). 1-WL equivalence = fractional isomorphism; stable
  partition = coarsest equitable refinement.
- Coherent configurations / Bose–Mesner / orbitals: Bose–Mesner (1959);
  Delsarte (1973); Higman (1970/1975); Bannai–Ito; Zieschang;
  Muzychuk–Ponomarenko; Evdokimov–Ponomarenko (Schurian vs
  non-Schurian); Cameron, *Permutation Groups* (1999).
- Cospectral/energy-equal non-isomorphic graphs: Schwenk (1973);
  Godsil–McKay switching (1982); Shrikhande (1959) vs rook graph
  SRG(16,6,2,2). Used for abstract sharpness of E and H.
- Trace words / invariant theory: Specht (1940), Procesi (1973);
  Chevalley (1955). Separating invariants exist abstractly; E/H being
  separating was the question, now answered negatively in generality.
- Subsystems: Borel–de Siebenthal (1949) maximal-rank subsystems via
  extended Dynkin diagram; Dynkin (1952) maximal semisimple
  subalgebras (rank r-1 cases); Bourbaki Ch. VI (Aut(Φ)/W(Φ) = diagram
  automorphisms); Humphreys; Carter. Conjugacy tables: de Graaf;
  Douglass–Pfeiffer–Röhrle (2013); Oshima (2007); Chenevier–Taïbi.
  Maximal subgroups of exceptional groups: Lawther–Testerman;
  Liebeck–Seitz. None classify ordered tuples/relative positions of
  maximal subsystems jointly — the double-coset problem addressed
  empirically by M012–M015 and theoretically here.

## Newly relevant classical areas (M016)
- **Phase retrieval / bispectrum / homometry.** Autocorrelation
  determines Fourier magnitudes; triple correlations determine the
  bispectrum x̂(χ)x̂(ψ)x̂(χ+ψ), which generically determines a signal
  up to translation, with ambiguities when Fourier coefficients vanish.
  Classical in crystallography (Patterson function, homometric sets),
  signal processing (bispectral analysis), and turnpike-type problems.
  Lemma 4 identifies B in partition families with exactly this
  bispectrum data and E with autocorrelation+cubic correlation; CE2 is
  a sparse-support sign ambiguity of the standard kind, CE1 a
  homometric-type pair for (A_d,T_d). No novelty claimed for the
  bispectrum mechanism itself.
- **Contingency tables / margins.** Pattern tables x with fixed margins
  are multiway contingency tables; orbit counts, Markov bases
  (Diaconis–Sturmfels), and margin-preserving moves are classical.
  CE1's two tables differ by a margin-preserving move; the new content
  is only that this move preserves (A_d,T_d) hence E.
- **Equitable partitions and quotient-matrix non-injectivity.**
  Quotient matrices of equitable partitions need not determine the
  partition (Godsil–McKay switching is the standard source); §4.3 of
  THEORY_NOTES is an elementary instance showing E_quot many-to-one.

## Novelty boundary (conditional)
Classical: all machinery above. Candidate-new as packaged, pending
literature search: (i) hybrid invariant H=(B,E)⇔(B,V) and its exact
Gram-trace/covariance characterization for ordered maximal-subsystem
configurations (Theorem 1–2, building on M015 Lemmas 1–4);
(ii) partition-family formulas E^D=8E^A, B^D=4B^A and factorization
through (A_d,T_d)/bispectrum (Lemma 4); (iii) explicit counterexamples
CE1 (E fails, k=4, A11/D12) and CE2 (H and B fail, k=3, A15/D16) with
infinite padding families, falsifying the refined k<=4 conjecture in
both MAX and MR readings; (iv) antipode congruences E_b divisible by 4,
B_{b,c} even (elementary, likely known in substance). Finite separation
certificates remain M012–M015's. No first/only claim is made for any
item; if prior equivalents are found, credit transfers and the
mathematical boundary is unchanged.
