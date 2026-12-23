# Crew 5946 — HOOKE'S LAW F=-kx in crystal/supersolid

Date 2026-12-23. Prereg `crew5946_prereg.md` (bars before compute;
novelty: "hooke" 0 in CPQR-SOLVED.md + STATUS.md, "5946" word-boundary
0 in both). Script `crew5946_check.py` exit 0, log `crew5946_check.log`,
numbers `crew5946_summary.json`. Verify `crew5946_verify.py` seed 777
exit 0. Closed 5918-5944 and 5929 not repeated.

## Verdict: NOT SOLVED
No preregistered bar hit. Ledger 84 unchanged, reported not edited.

## Numbers
- Cell spring k_cell=C44*a=8.190e19 N/m (a=sqrt(pi) fm);
  rho=C44/c^2=5.141e17 kg/m3; m_cell=1.711 m_p.
- T1 phonon/Einstein: omega_E=c/a EXACTLY (1.691e23 rad/s) — C44
  cancels identically when c_s=c fixes rho (verified C44=1e30..1e38).
  E=hbar*c/a=111.33 MeV = 217.87 e, 1.0537 mu (+5.37% vs muon: rhyme,
  outside 1% bar; same imported hbar*c/a scale 5929 ruled ineligible),
  0.1187 p. Sensitivity a=sqrt(3pi/5) fm: E=143.73 MeV. Hooke adds no
  number beyond the length a; if rho is free, omega is a free scale.
- T2 generations by spring constants, required k ratios mu/e (tau/e):
  fixed oscillator mass r^2=42,753 (1.209e7); self-consistent phonon
  mass m=(hbar^2 k/c^4)^(1/3) r^3=8.840e6 (4.205e10); fixed-x strain
  energy r=206.768 (3477.44). All >> preregistered eligible <=10x
  lattice anisotropy. Dead in all three readings. Self-consistent mass
  from k_cell itself: 271.0 MeV, no named particle; implied k for e is
  6.70e-9 k_cell, mu 0.0593 k_cell, tau 281.9 k_cell — one tuned spring
  per generation.
- T3 strain energy (1/2)k x^2=m c^2 needs x/a = 0.0252 (e), 0.3628
  (mu), 1.4876 (tau), 1.0810 (p): one tuned displacement per mass,
  tau/p beyond one lattice spacing where Hooke linear law itself fails.
- T4 quartic connection, structural: V_H=(1/2)k||g||^2 on S^7 is
  constant (MC N=20000 std 6.6e-17; Hessian = k*I_8, fully degenerate).
  Pure Hooke k>0: unique min g=0, no condensation, no direction
  selection. So none of the 5936-5944 D5 selection is carried by the
  spring term — it is all quartic anisotropy + pinning ensemble;
  k<0 would be anti-Hooke and needs 5944's quartic saturation.
- T5 alpha: 1/alpha_a=C44 a^4/(hbar c)=14.424; alpha_b=(x_zp/a)^2
  =alpha_a/2 exactly, 1/alpha_b=28.848; sqrt rhyme 1/alpha_c=3.798.
  Target 137.036. All fail by ~5-36x (a-sensitivity worse: 5.193).
- T6 Lindemann diagnostic: x_zp/a=0.186 (primary), 0.310 (sensitivity),
  above the 0.10-0.15 melting band; quartic correction scale
  (x_zp/a)^2=3.47% (9.63%). Single-Einstein-mode estimate, so
  diagnostic not proof — but it says the harmonic crystal at this
  stiffness/scale is at best marginal, consistent with quartic terms
  being load-bearing rather than decorative.

## Bottom line for the suggestion
Hooke's law is already inside the model (it IS the quadratic term /
elastic energy), and it is structurally inert for the open problems:
C44 cancels out of the phonon frequency, the spring term cannot select
a direction or condense, generation splitting needs spring ratios
207x-4.2e10x (not lattice O(1)), and no alpha combo lands. What Hooke
does give is a self-consistency warning: zero-point motion ~0.19a
means pure harmonic treatment is marginal — the quartic crews were
working on the term that actually does something.
