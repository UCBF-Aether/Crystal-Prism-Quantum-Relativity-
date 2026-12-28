# Hostile audit preregistration — Mission 006 (Crew 6072)
Post-hoc audit: Mission 006 claims are known; bars frozen before audit code runs.
Independent route: roots rebuilt from lattice definition (scaled x2 integers);
families rebuilt from seeds (coordinate D8, A2-centralizer E6, A8 chain closure)
and orbited under all 240 root reflections; NO code or data imported from
crew6071. Completeness of the three families (no non-conjugate extras) is the
one imported classical lemma, as in Mission 006 itself; everything else is
recomputed. Fixed-A8 block: all 135x1120=151,200 triples directly.
Stabilizer generators: 8 A8 simple reflections + antipode; generation proved
by order count in the audit (subgroup order 725,760 = |W(E8)|/960).
Bars:
A1 family orbit sizes 960/135/1120, member sizes 72/112/72, reflection-closed.
A2 joint (signature,type) classes exactly 20; type from component sizes
   (simply-laced component root-count determines type here; checked).
A3 stabilizer-orbit BFS on fixed block gives exactly 22 orbits; global sizes
   = block size x960 sum to 145,152,000; stabilizers = |W|/global size.
A4 exactly two joint classes split, both signature (32,22,32), types A2+A1
   (29,030,400+14,515,200; stab 24/48) and A2+A1+A1
   (14,515,200+7,257,600; stab 48/96); other 18 single.
A5 invariant (component pattern of (A cap D) minus triple) is constant on
   orbits, takes exactly 22 values jointly with class, separates both splits
   with values (14,10)/(18,6) and (12,10)/(16,6); no orbit merged/split
   relative to invariant classes (partition equality checked both ways).
A6 flattening coefficients recomputed on fixed blocks (AD/AE from fixed A,
   DE from fixed D) match certificate; certificate Gram spectra pass
   trace/Frobenius/rank arithmetic; A3+A1 AE 700-eigenvalue zero, others
   nonzero; AD/DE rank 85, AE 785 except A3+A1 85.
A7 adversarial: corrupted orbit count / invariant value / coefficient /
   eigenvalue rejected by audit checks.
ADDENDUM (disclosed): first audit run showed A2+A1+A1 pairing is
(16,6)->14,515,200/stab48 and (12,10)->7,257,600/stab96, matching the
Mission 006 certificate; the prereg pairing guess was reversed. Bar A5
values unchanged; pairing corrected to certificate/audit agreement.
