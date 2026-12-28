# Proof (Mission 008)

1. Refinement. Let P be a W-invariant partition refining the joint
partition J and separating orbits: triples in distinct orbits lie in
distinct P-blocks. Each exceptional J-block contains exactly two
orbits (H2), so P restricts to at least two blocks there. The other
18 J-blocks contain one orbit each and contribute at least one block.
Hence |P| ≥ 18 + 2 + 2 = 22. The orbit partition O refines J (J is
W-invariant, hence constant on orbits), separates orbits by
definition, and has 22 blocks. Any separating W-invariant P must
refine O, since distinct orbits cannot share a P-block; so O is the
coarsest such partition. ∎

2. Entropy. Conditional on a deterministic joint class the orbit is
known: entropy 0. Conditional on either exceptional class, orbit
probabilities are 2/3 and 1/3 (sizes 29,030,400:14,515,200 and
14,515,200:7,257,600), binary entropy h(2/3)=log2 3 − 2/3
≈0.9182958341 bits. Exceptional masses under uniform triples are
43,545,600/145,152,000=3/10 and 21,772,800/145,152,000=3/20, so
H(orbit|J)=(3/10+3/20)h(2/3)=(9/20)(log2 3−2/3)≈0.4132331253 bits.
Under uniform classes the exceptional weight is 2/20, giving
(1/10)(log2 3−2/3)≈0.0918295834 bits. For any separator s, (J,s)
determines the orbit, so H(orbit|J) ≤ H(s|J) by data processing, with
equality for the orbit indicator; no separator beats the bound.
Worst case: some class needs a binary distinction, so fixed-length
extra code needs ≥1 bit, and 1 bit suffices by part 3. Expected
bits, worst-case bits, value count, and description length are
distinct measures. ∎

3. Compression. b is a function of L, hence W-invariant by Mission
007, hence orbit-constant. Exhaustive fixed-A8 census (certificate):
(signature,type,b) takes 22 values with block counts matching the 22
orbit sizes; lift ×960 (H4) gives all triples. Exceptional values
0,1,1,0 separate both pairs. A separator with zero extra values is
constant and cannot split either exceptional class, so one bit is
minimal nontrivial. Raw L takes four exceptional values where one
bit suffices: L is not information-minimal. ∎

4. Boolean functions. A Boolean f on the four exceptional values
separates iff f differs within each pair: 2 choices per pair, 4
functions; complementation pairs them into 2 classes. ∎

5. Statistics. Values are recomputed from representative root sets
and checked exhaustively for the bit; table in certificate. A
statistic separates a pair iff its two values differ. Tier measure
as in DEFINITIONS.md; no absolute simplicity claimed. ∎

6. Canonicity. Two inequivalent one-bit classes exist, and many
Tier 1 thresholds realize the threshold class (max≥15, max≥16,
min≤6, range≥8 agree on exceptional values). Hence uniqueness/
canonicity of a one-bit separator is false in this class and open
universally. ∎
