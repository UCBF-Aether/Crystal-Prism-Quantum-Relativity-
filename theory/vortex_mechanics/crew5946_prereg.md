# Crew 5946 prereg — HOOKE'S LAW F=-kx in crystal/supersolid

Date 2026-12-23. Suggestion under test: Hooke's law. Fresh angle only.
Closed, do not repeat: 5918-5944 (quartic selection 5936, canonical
fixed-density pinning ~7x D5 5942, sign/bit 5944), 5929 phonon ratios
O(1) NOT SOLVED (gapless modes, ratios 1..sqrt3, pinning = free knob).
Novelty grep before compute: "hooke" 0 hits in CPQR-SOLVED.md and
STATUS.md; word-boundary "5946" 0 in both; no crew5945/5946 files.
Prior springs on disk are FCC NN-spring calibrations / bond-law audits,
not a Hooke F=-kx mass/alpha/generation test. Ledger 84; report, don't edit.

## Inputs (named in advance, nothing tuned after)
C44 = 4.6205e34 Pa (given; provenance uncertified per MEMORY, property
not derivation target). a primary = sqrt(pi) fm, sensitivity
a = sqrt(3pi/5) fm (both from 5929). Cube-shear cell: U=(1/2)C44*gamma^2
per volume, gamma=x/a, cell volume a^3 => k_cell = C44*a (geometry
factor g=1; O(1) g only rescales omega by sqrt(g), stated not scanned).
Targets: mu/e=206.768, tau/e=3477.44, tau/mu derived, p/e=1836.15,
1/alpha=137.036. Masses MeV: e 0.510999, mu 105.658, tau 1776.86,
p 938.272. Constants CODATA exact-ish: c, hbar, G.

## Tests
T1 Phonon/Einstein mass + C44 cancellation. rho from transverse sound
c_s=sqrt(C44/rho)=c => rho=C44/c^2; m_cell=rho*a^3;
omega_E=sqrt(k_cell/m_cell); E=hbar*omega_E. Check algebraically and
numerically whether C44 cancels (omega_E vs c/a). Also k_cell, rho,
m_cell/m_p, E vs e/mu/tau/p. If rho free instead, omega is a free
scale (1 knob) — stated, not fitted.
T2 Generation splitting by spring constants, three readings, required
k ratios for mu/e and tau/e: (i) fixed oscillator mass, E=hbar sqrt(k/m)
=> k ratio = (mass ratio)^2; (ii) self-consistent phonon mass,
m c^2 = hbar sqrt(k/m) => m=(hbar^2 k/c^4)^(1/3), k ratio =
(mass ratio)^3, and absolute k implied by e/mu/tau vs k_cell;
(iii) fixed displacement strain energy E=(1/2)k x^2 => k ratio =
mass ratio. Eligible lattice spring anisotropy preregistered <=10x
(generous vs 5929's sqrt3 frequency span). Required >10x for mu/e
in a reading kills that reading.
T3 Strain-energy masses: x/a needed for (1/2)k_cell x^2 = m c^2 for
e/mu/tau/p. One tuned x per mass = 1 knob/mass (5929 pinning verdict
applies) unless x/a is a derived universal number (e.g. =1, =x_zp/a)
hitting a target.
T4 Hooke vs quartic (5936-5944 connection), structural: V_H=(1/2)k||g||^2
on S^7 (fixed norm, the quartic crews' arena) — variance over random
directions and Hessian spectrum; pure Hooke k>0 minimum location.
Claim under test: Hooke term is direction-blind on the sphere, so all
D5 selection in 5936-5944 is carried by quartic anisotropy / pinning
ensemble, none by the spring term; k<0 is anti-Hooke and needs the
quartic saturation of 5944. MC N=20000 seed 5946 for variance check.
T5 Alpha, only these preregistered dimensionless Hooke combos (no scan):
alpha_a = hbar*c/(C44*a^4); alpha_b = (x_zp/a)^2, x_zp=sqrt(hbar/(2
m_cell omega_E)) with T1 rho; alpha_c = sqrt(alpha_a) (rhyme-check
only, exponent underived, cannot promote). Both a values.
T6 Harmonic self-consistency (Lindemann): x_zp/a from T5 vs 0.10-0.15
melting band; quartic correction scale ~(x_zp/a)^2. Diagnostic only.

## Bars (fixed before compute)
SOLVED: zero-free-input Hooke mechanism gives mu/e AND tau/e within
1% each, or alpha within 0.1% with derived (not scanned) combo, or a
phonon mass within 1% of a named particle with C44 actually entering
(not cancelling) and a derived, not imported, a. Ledger +1 (report only).
PARTIAL: a conditional mechanism with named extra input(s) hits one
target within 1%, mechanism stated before compute.
NOT SOLVED: everything else, including sharp structural no-go results
(consistent with 5929). Near-misses >1% are rhymes, named as such.
