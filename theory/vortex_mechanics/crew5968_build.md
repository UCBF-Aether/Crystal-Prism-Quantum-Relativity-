# Crew 5968 — OBSERVER BOUNDARY DYNAMICS
Date 2026-12-23. Prereg crew5968_prereg.md (bars before compute;
novelty: quantum Zeno / observer boundary / environment monitoring /
back-action 0/0 in CPQR-SOLVED.md and STATUS.md). Scripts
crew5968_check.py (exit 0), crew5968_exploratory.py (labelled
post-prereg), crew5968_verify.py (independent: seed 777, closed-form
Sigma, direct root-sum scoring) PASS. Summaries crew5968_summary.json,
crew5968_exploratory.json, crew5968_verify.json; logs alongside.
Ledger/STATUS untouched. Closed 5918-5965 not repeated.

## Verdict: NOT SOLVED (prereg bars) — persistence != setting, sharp
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged. Dynamical model: OU mixing (k=1) vs
measurement back-action damping M, trace(M)=3*gamma matched across
models, steady Sigma from Lyapunov equation, N=200000/model.

1. Collective monitoring persists P-BC, never sets bit: COLL
   M=gamma*P^T P leakage_frac 0.375 -> 0.130 (g=3) -> 0.052 (g=10)
   -> 0.0059 (g=100); leakage<0.05 needs gamma>10.4 (exact
   3/(1+g)/(3/(1+g)+5)). Joint max 0.42x over gamma in
   {0,0.3,1,3,10,30,100}, 0 at g>=30 (ker-dominated; D5 2.09x but
   A2 0.008x at g=100). Superselection bought, wrong cell.
2. w-weighted coordinate monitoring fails (H2 dead as stated):
   COORDW M=gamma*diag(w) joint max 0.45x (g=3), ~0 at g>=30.
   D5 rises to 14.5x at g=100 but A2 collapses to 0.094x: w_C=0.276
   damping hurts C while w_U=0 leaves U undamped — U-collapse.
   REV/UNIF controls joint <=0.38x. MIX a in {.25,.5,.75} x
   gamma {3,10,30}: no joint>=10x + leakage<0.05 window (joint
   <=0.45x everywhere). Hence NOT SOLVED per prereg, not PARTIAL.
3. Zeno preserves, never sets: symmetric dephasing, p_minority(0)=1,
   T=5: p=0.080 (g_z=0, coherent oscillation), 0.565 (10), 0.909
   (100); p(0)=0 mirrors, p(0)=0.5 stays 0.5; steady state 0.5 at
   every gamma_z. Freezing quantified; setting a steady p needs
   rate asymmetry p/(1-p), which symmetric monitoring cannot supply.
4. EXPLORATORY (post-prereg, does not change grade): Phi-block-only
   monitoring M=gamma*diag(0,0,0,0,1,1,1,0) — equivalently threshold
   weights max(w-1/2,0), support exactly {4,5,6} — joint rises
   0.45/1.13/2.95/6.73/12.70x at gamma=1/3/10/30/100 (verify seed
   777: 14.87x at g=100), approaching exact C+U support. But
   leakage_frac floors at ~0.167 (0.169 at g=100): joint>=10x and
   P-BC persistence leakage<0.05 are mutually exclusive in every
   model tested. Monitoring must spare C despite w_C>0 and damp
   only Phi: the bit relocates again, to which block the
   environment couples to + initial sector/asymmetry.

## Honest scope
Toy dynamics (OU + linear back-action damping; 2-state Zeno), not a
CPQR derivation of an observer/environment coupling. No mechanism
with only P as input sets the minority bit; collective observation
persists the codim-3 boundary in the wrong (ker) cell, coordinate
monitoring works only with Phi-selective coupling as an input, and
that input is incompatible with tight P-BC persistence in this
model. Next pass would need a reason the environment couples to Phi
coordinates specifically, or a persistence mechanism decoupled from
the selection monitoring. No SOLVED-grade claim; nothing to ledger.
