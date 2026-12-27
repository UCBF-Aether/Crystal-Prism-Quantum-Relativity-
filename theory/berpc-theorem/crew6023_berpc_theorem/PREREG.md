# Crew 6023 preregistration (frozen before this crew's compute, 2026-12-27)

## Question
Can the Crew 6021 BERPC extension be promoted from a certified
computation to a stated theorem with (a) a finite proof certificate
whose witnesses a stranger can check without trusting the generator,
and (b) an independent verifier that reaches the same census by a
different enumeration route and different exact arithmetic?

## Frozen definitions
BERPC-1.0 DEFINITIONS.md conventions: E8 roots scaled x2 (integers),
scaled Gram G=4(alpha.beta), projection
pi(x)=(x1+phi x5, x2+phi x6, x3+phi x7)/sqrt(2+phi) on unscaled x,
signature = (12-shell occupancy tuple, #distinct projected positions).
A2 = 6-root set {+-a,+-b,+-(a+b)}, a.b=-1. E6 = A2 centralizer
(72 roots). D5 = 40-root subsystem with a D5-Gram simple system.
Canonical root order for the certificate: lexicographic sort of the
240 scaled roots.

## Bars (all must pass for SOLVED grade)
1. Certificate lists every E6 centralizer and every D5 in scope as
   explicit root-index witnesses, with a simple-system witness per D5
   and an A2 witness per E6; manifest SHA-256 matches.
2. Independent verifier (different root construction order, Q(phi)
   keys vs generator Q(sqrt5), A3-orthogonal-complement enumeration
   vs generator E6-orbit BFS) reproduces the identical E6 set and
   D5 set and every aggregate in the theorem.
3. Global unique occupancy: sigma*=(4,0,0,0,0,0,24,0,0,0,12,0)
   belongs to exactly one distinct D5 in the census.
4. Adversarial corruptions (manifest refreshed, so rejection is
   mathematical) are all rejected.
5. Scope stated exactly; known counts/classification credited as
   imported lemmas; novelty conditional; no physics claim.

Expected values are those certified by Crew 6021; any deviation is a
failure of this crew's bars, to be reported, not tuned around.
