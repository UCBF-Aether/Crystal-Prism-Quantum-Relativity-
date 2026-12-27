# Crew 6013C preregistration (written before run)

Task: FCC crystal geometry — coordination shells + Fourier dual, exact.
Convention: conventional cubic cell side a=1. FCC points are integer
triples (i,j,k) in units a/2 with i+j+k even. Nearest-neighbour (NN)
distance a/sqrt(2). Reciprocal vectors G=(2pi/a)(h,k,l).

Bar for EXACT (all must pass in one stdlib script, integer arithmetic
wherever the claim is integer):
1. Coordination shells: counts by m=i^2+j^2+k^2 for first 12 occupied
   shells, obtained by TWO independent constructions (parity triples
   and primitive-basis integer combinations) agreeing exactly.
2. NN shell: 12 neighbours, cuboctahedron combinatorics (degree 4 per
   vertex, 24 edges, angle census between NN vectors), packing
   fraction pi/(3 sqrt2) from NN-touching spheres.
3. Fourier dual: structure factor of the 4-atom conventional basis is
   4 iff h,k,l unmixed (all even or all odd), 0 otherwise, checked
   exactly over a bounded hkl cube; reciprocal lattice is BCC;
   reciprocal shells by h^2+k^2+l^2 enumerated exactly.
4. Brillouin zone: volume (2pi)^3/V_prim with V_prim=a^3/4; face
   distances for {111} (L) and {200} (X) from |G|/2.
5. Poisson/theta duality checked numerically: theta_FCC(t) =
   theta_{L*}(1/t)/(V_prim t^{3/2}) to truncation tolerance, L* the
   mathematical dual (dot in Z), G=2pi L*.
6. Honest label: known crystallography. CPQR content is only the
   identification of this lattice as the crystal substrate; no new
   physics claimed, no coefficient derived, ledger untouched unless
   parent grades otherwise.
