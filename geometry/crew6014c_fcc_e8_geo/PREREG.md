# Crew 6014C preregistration (written before run)

Task: FCC/E8 joint geometry — projection crystal alignment, exact search.
Builds on Crew 6013A (E8 phi-projection: 240 roots -> 137 positions,
12 shells, exact Q(phi)) and Crew 6013C (FCC shells, cuboctahedron NN,
BCC dual). Same conventions: E8 roots x2 integers; projection
p_k = (x_k + phi*x_{k+4})/sqrt(2+phi), k=0,1,2, x=root/2 (direction
work uses unnormalized exact Q(phi) numerators); FCC points (i,j,k)/2,
i+j+k even, a=1.

Questions (answers not assumed; script computes, exact arithmetic for
every equality/count/coincidence claim; floats only as candidate
prefilter with stated gap, every claimed coincidence exact-verified):

1. SECTION: FCC inside E8 before projection. For each choice of 3 of 8
   coordinates, roots supported inside the triple: count, dot spectrum
   (cuboctahedron test), incidence census over all 56 triples by root
   type (112 D8-type vs 128 spinor). Two methods: direct enumeration
   and incidence counting.
2. COORDINATE PROJECTION: project all 240 roots onto each coordinate
   3-plane (56 choices, verify census identical). Image points,
   multiplicities, classification of scaled image points by parity
   (FCC sublattice even-sum vs odd coset), split by root type.
   Two methods: direct enumeration and closed-form type census.
3. SHELL SPECTRA: exact cos^2 pair spectrum within each phi-projection
   shell (Q(phi) values), compared by exact spectrum equality against
   reference direction sets: octahedron 6, cube 8, cuboctahedron 12
   (FCC NN), icosahedron 12, dodecahedron 20, FCC (2,1,1) 24,
   FCC axes+diagonals 14. Identification claimed only on exact match.
4. ALIGNMENT SEARCH (axis frames): exhaustive over unordered triples of
   the 68 antipodal E8 direction lines pairwise exactly orthogonal
   (cubic frames with axes on E8 directions). For each frame, count
   exact coincidences with FCC direction lines of primitive types
   norm^2<=6: (1,0,0) axes, (1,1,0) NN, (1,1,1) diagonals,
   (2,1,0), (2,1,1). Report frame count, score distribution, maximum,
   and the float cos^2 gap certifying no missed coincidence.
   Scope stated: not a continuous SO(3) optimization.
5. IDENTITY FRAME: in the CPQR projection coordinates as-is, count
   E8 positions/lines whose direction is rational (FCC-lattice
   direction in identity cubic frame), by shell; exact collinearity
   with FCC axes/NN/diagonal directions.
6. POLYHEDRAL SUBSET SEARCH: exact backtracking search for direction-
   line subsets with prescribed exact cos^2 patterns — cuboctahedron
   (6 lines: 3 disjoint orthogonal pairs, other 12 pairs cos^2=1/4),
   icosahedron axes (6 lines, all pairs cos^2=1/5), cube diagonals
   (4 lines, all pairs cos^2=1/3) — inside (a) the 68 E8 lines,
   (b) FCC primitive direction lines norm^2<=6, (c) norm^2<=10.
   Counts and examples; bounded FCC search stated as bounded.

Bar: one stdlib script, rerun identical, internal asserts on all
structural claims (240 roots, 137 positions, 68 lines, incidence and
census totals, exact verification of every coincidence/subset found,
best-frame full exact rescore with no float prefilter).
Honest label: known mathematics (D3=A3=FCC, A3 in E8 with orthogonal
D5, E8/H4 folding, crystallographic restriction) credited as prior
art; CPQR content is the joint census/alignment search in CPQR
conventions and any exact counts it produces. No coefficient derived,
no setting removed, ledger untouched (84) unless parent grades.
137 remains a position count, not an alpha derivation.

Amendment (after first run, disclosed): cube-diagonal pair cos^2 is 1/9
(cos=1/3), prereg text above erroneously said cos^2=1/3; corrected in
script. First run also showed duplicate direction lines across shells
(same direction, different radius); a unique-direction dedupe analysis
(frames, alignment, subsets, identity) was added post-run. Exact counts
either way; not preregistered, labelled as refinement in REPORT.md.
