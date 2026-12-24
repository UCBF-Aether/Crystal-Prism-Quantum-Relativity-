# Crew 5983 prereg — Weyl-orbit selection / one-bit boundary
2026-12-24. Exact integer/Fraction arithmetic only. No push/contact.

Question: can any intrinsic Lie/Weyl invariant distinguish the P-visible
(unique 19-position) D5/weight line among the 27, without hand-picking
projection P / A2 frame / coordinates? Context: stabilizer 192 (BERPC shell
stabilizer), Schlaefli graph, 36 E6 reflections each fixing 15 of 27 D5s
(Crew 5980).

Bars:
- C1 Transitivity/order: W(E6) reflection action on 27 D5s is one orbit;
  permutation group order computed exactly; point stabilizer order derived.
  PASS if orbit=27.
- C2 Intrinsic invariants: for every D5 compute (i) intersection-size
  multiset to other 26, (ii) cubic-triple count + triple-intersection
  profile, (iii) Schlaefli degrees in both classes, (iv) number of 36
  reflections fixing it, (v) complement weight norm/pairing profile.
  Selection PASS only if unique 19-pos D5 is uniquely extremal/unique in
  >=1 invariant. If all 27 identical on all: intrinsic selection FAILS.
- C3 Reflection incidence: 36 reflections, fixed counts; each D5 fixed by
  how many? Unique if distribution nonconstant.
- C4 P-relative control: positions under fixed P give 19x1 etc. Conjugate
  frame by W(E6) elements moving unique D5: show distinguished element moves
  with frame (i.e. selection is frame data). Quantify: orbit of unique under
  group = all 27; frames needed / stabilizer counts.
- C5 Stabilizer-192 relation: determine whether 192 shell stabilizer can
  select intrinsically: it is stabilizer OF a chosen shell signature/P, so
  test its action/orbit structure on 27 if definable via coordinate
  symmetries preserving shells+ E6 set; report if not canonically acting.
  At minimum distinguish 192 (P/shell stabilizer in W(E8) context) from
  W(E6) point stabilizer order from C1.

Grade: SOLVED only if intrinsic invariant uniquely selects P-visible line
with no frame input and survives independent verify. PARTIAL if exact no-go
+ frame-relative quantification sharpens one-bit boundary. NOT SOLVED if
inconclusive. Ledger unchanged unless SOLVED/DERIVED/VERIFIED/CONSTRUCTED.
