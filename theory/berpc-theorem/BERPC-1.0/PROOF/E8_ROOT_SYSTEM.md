# PROOF AUDIT — E8 root system and projection (T1)

[KNOWN] Root construction 112+128=240, alpha.alpha=2: standard.
Scripts assert len=240, distinct, Gram diagonal 8 (scaled).
[CERTIFIED] Projection: exact Q(phi) keys; 136 nonzero positions,
137 with origin; 12 root shells, counts
[4,16,6,24,48,12,24,48,24,16,12,6] (sum 240, checked).
Verifier: independent Q(sqrt5) keys, roots built in opposite order,
same counts, ALL EXACT CHECKS PASS 2026-12-27.
Hand-proof content: phi^2=phi+1 and 1/(2+phi)=(3-phi)/5 make r^2 an
exact Q(phi) element; sign of A+B*sqrt5 decided by comparing A^2,5B^2.
Gap: no hand derivation of shell counts; they are finite enumeration.
That is acceptable for a census, labelled CERTIFIED not THEOREM-by-hand.
Prior art: classical E8->H4 icosahedral projection, Elser-Sloane
quasicrystals; Moody-Patera; Dechant. Credited, not claimed. The
projection pi used here is the coordinate-pair golden-ratio
projection (octahedral symmetry), distinct from that classical
E8->H4 icosahedral projection.
