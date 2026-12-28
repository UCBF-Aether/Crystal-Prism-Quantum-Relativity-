# Mission 008 report (Crew 6077, 2026-12-28)

Grade recommendation: SOLVED as scoped. Ledger 84 untouched pending
Cory grading. Track A frozen packages untouched.

Verdict in one line: the refinement is minimal, the information bound
is exact, one bit suffices, and raw L is therefore NOT
information-minimal. That honesty is the theorem.

Results:
- Refinement: any separating W-invariant refinement of 20 joint
  classes has ≥22 blocks; orbit partition coarsest such. [Proof]
- Entropy: H(orbit|joint)=(9/20)(log2 3−2/3)≈0.4132331253 bits
  uniform triples; (1/10)(log2 3−2/3)≈0.0918295834 uniform classes;
  worst-case exactly 1 bit. [Proof + exact arithmetic]
- Compression: b=[max L≥15], exceptional values 0,1,1,0;
  signature+type+b exhaustive fixed-A8 block = 22 values matching
  orbit block counts; lift ×960. [Certified]
- Boolean: 4 separators of 16, 2 up to complement (1010-class and
  0110 threshold class). No unique canonical one-bit separator.
- Statistics: size/component-count/degree-max fail; max/min/range/
  edges/orthogonal pairs/degree-min/degree sequence separate.
  Simplest by stated tiers: Tier 1 extremal thresholds.
- Pairwise leftovers: only AD separates (Mission 007 scope).
  Universal canonicity open (Q1).

Remaining: Mission 009 canonical reconstruction algorithm, Mission
010 independent verification at scale. Novelty conditional (Crew
6074); no physics claim.
