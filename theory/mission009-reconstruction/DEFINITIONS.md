# Definitions

Roots: 240 E8 roots scaled x2 as integer vectors; inner product = scaled
dot/4. Fixed ordering: 112 two-coordinate roots, then 128 even-sign spinor
roots (reconstruct.ROOTS). Encoding of a subsystem: sorted root indices.

Admissible triple: (a,d,e) with a one of 960 A8 subsystems (72 roots), d
one of 135 D8 subsystems (112 roots), e one of 1,120 E6 centralizers
(72 roots; roots orthogonal to an A2 subsystem). Validation checks index
range, duplicates, counts, and exact family membership.

Signature: (|a∩d|, |a∩e|, |d∩e|). Core T=a∩d∩e; triple type from
connected components of the non-orthogonality graph on T. L = sorted
component sizes of that graph on leftover (a∩d)\T (Mission 007).
Bit b = 1 iff max component of L is at least 15 (Mission 008).
Profile: (signature, type, b). Reconstruction map: certified 22-row
table keyed by profile. Canonical representative: lexicographically
smallest encoded triple (A tuple, then D tuple, then E tuple) in the orbit.
