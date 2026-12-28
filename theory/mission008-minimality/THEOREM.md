# Mission 008 theorem: minimality, in three senses (Crew 6077)

Hypotheses imported (named, not reproved): H1 family completeness
960/135/1,120; H2 census 20 joint classes, 22 orbits, two splits at
signature (32,22,32) (Mission 006 + audit + specialist validation);
H3 Mission 007 invariance/separation of L; H4 fixed-A8 block ×960 lift.

Theorem.
1. Refinement minimality [Proof]. Any W-invariant separator refining
   the 20-class joint partition and distinguishing all 22 orbits must
   split each exceptional joint class into at least two subclasses;
   hence at least 22 classes. The orbit partition itself attains 22
   and is the coarsest W-invariant partition separating all orbits.
2. Information lower bound [Proof + exact arithmetic]. Both
   exceptional classes split 2:1 by orbit size. Under uniform triples,
   H(orbit | joint class) = (9/20)(log2 3 − 2/3) ≈ 0.4132331253 bits.
   Under uniform joint classes, H = (1/10)(log2 3 − 2/3)
   ≈ 0.0918295834 bits. Worst-case extra information is exactly
   1 bit. No separator can use less expected information than the
   conditional entropy; the orbit indicator attains the partition
   bound, and any separating (J,s) determines the orbit, so its
   conditional entropy given J equals H(orbit | J) exactly.
3. Raw L is NOT information-minimal [Certified]. The one-bit
   compression b=[max L ≥ 15] is W-invariant, orbit-constant, takes
   values 0,1,1,0 on the four exceptional orbits in certificate
   order, and (signature,type,b) takes exactly 22 values on the
   exhaustive fixed-A8 block, coinciding with the 22 orbits. One bit
   is the smallest nontrivial separator size, so the induced
   refinement is minimal while the raw pattern is not.
4. Boolean classification [Exact enumeration]. On exceptional values
   (14,10),(18,6),(16,6),(12,10), exactly 4 of 16 Boolean functions
   separate both pairs: 1010, 0110, 1001, 0101 — exactly 2 up to
   complement: the orbit-size-correlated class and the
   max-threshold class (b=0110).
5. Simpler statistics [Certified audit]. Leftover size (24,24,22,22),
   component count (2,2,2,2), and degree maximum (13,13,11,9) fail.
   Max component, min component, range, edge count (104,120,95,79),
   orthogonal pairs, degree minimum (7,5,5,7), and degree sequence
   separate both pairs as statistics. By the stated tier measure the
   simplest separators are Tier 1 extremal thresholds; b is one.
6. Pairwise-leftover scope [Mission 007]. Among the three
   pairwise-leftover patterns only L_AD separates. Universal
   canonicity is NOT proved: at least two inequivalent one-bit
   compressions exist up to complement, so no unique canonical
   one-bit separator is claimed. Specialist Q1 remains open.

Scope: novelty conditional on searched literature (Crew 6074);
classical partition/entropy theory credited; no first claim; no
physics claim; ledger 84 untouched pending Cory grading.
