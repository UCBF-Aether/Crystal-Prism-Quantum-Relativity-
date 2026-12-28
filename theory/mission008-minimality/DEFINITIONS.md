# Definitions (Mission 008)

Setting as Mission 007: families A (960 A8), D (135 D8), E (1,120 E6
centralizers) in E8; triple (a,d,e); core T=a∩d∩e; joint class
J(a,d,e)=(pairwise signature, triple type), 20 values; W(E8) orbit
partition O, 22 blocks; L = sorted component sizes of the
non-orthogonality graph on leftover (a∩d)\T.

- Partition refinement: P refines Q if every block of P lies in a block
  of Q. A separator is a W-invariant function s on triples; its fibres
  together with J give a partition. It separates orbits if
  (J,s) is constant on orbits and distinct on distinct orbits.
- Compressed bit: b(a,d,e)=1 iff max component of L is at least 15.
- Information: Shannon entropy in bits, base 2. H(orbit | joint class)
  is expected extra information to name the orbit once the joint class
  is known, under a stated distribution. Worst-case extra bits is the
  smallest fixed-length code length for the extra distinction.
  Number of values and description length are different measures and
  are never interchanged with either.
- Complexity measure for simpler statistics (stated, not absolute):
  Tier 0 = leftover cardinality / component count (no graph structure);
  Tier 1 = one extremal component statistic with a threshold
  (max/min/range); Tier 2 = edge/orthogonal-pair counts and degree
  extrema; Tier 3 = full degree sequence / spectral quantities.
  "Simplest" means lowest tier, then fewest values on exceptional
  classes. No absolute simplicity is claimed.
