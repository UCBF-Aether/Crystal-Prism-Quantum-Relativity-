# Crew 5968 prereg — OBSERVER BOUNDARY DYNAMICS
Date 2026-12-23, before compute. Context given, not re-derived:
P-BC persistence codim-3 superselection; leakage joint 36.4x->0.95x
at 20%; measurement relocates bit (5955 static dephasing vs collective
P); unique D5 only relative P. Closed 5918-5965 not repeated: no
static dephasing/rho/Born rerun, no pinning/winner/leakage rerun.
Fresh angle ONLY: dynamics in time — steady state under competing
intrinsic mixing vs measurement back-action, quantum-Zeno persistence
vs setting, environment monitoring of minority support.

Novelty grep BEFORE compute (substring counts, CPQR-SOLVED.md /
STATUS.md): "quantum Zeno" 0/0, "observer boundary" 0/0,
"environment monitoring" 0/0, "back-action" 0/0,
"decoherence setting" 0/0. (Zeno alone 40/31 = unrelated names;
5955/5965 hits are the closed context above.)

## Model fixed in advance
Gradient g in R^8, intrinsic OU mixing to isotropic (rate k=1):
dg = -(I+M)g dt + sqrt(2) dW. Steady Sigma solves Lyapunov
(I+M)Sigma + Sigma(I+M) = 2I. M = measurement back-action damping,
trace(M)=3*gamma for every model (matched total monitoring strength):
 COLL   M=gamma*P^T P          (monitor 3 collective Px modes only)
 COORDW M=gamma*diag(w), w_i=||P e_i||^2 (monitor coords, majority-
        weighted strength; trace diag(w)=3 automatically)
 REV    M=gamma*(3/5)diag(1-w) (minority-weighted, sign control)
 UNIF   M=gamma*(3/8)I         (isotropic control)
 MIX_a  M=gamma*[a P^T P+(1-a)diag(w)], a in {0,.25,.5,.75,1}
gamma in {0,0.3,1,3,10,30,100}; MIX grid gamma {3,10,30}.
Score: E4 strict-win D5/A2/joint as 5955 (baselines 1/27, 4/1120,
product), g~N(0,Sigma), N=200000/model, seed 5968.
P-BC leakage: normal fraction tr(P Sigma P^T)/tr(Sigma) (codim-3:
3 normal modes); persistence bar leakage_frac<0.05.
Zeno sector: 2-state coherent hopping Omega=1 + symmetric dephasing
gamma_z in {0,0.3,1,3,10,30,100}, Bloch ODE exact integration,
p_minority(0) in {0,0.5,1}, T=5; record p(T) and steady state.
Asymmetry accounting: steady p needs rate ratio p/(1-p); symmetric
monitoring ratio=1 by construction.

## Hypothesis
H1 persistence!=setting: COLL pins P-BC (leakage->0 as gamma grows,
superselection) but steady state is ker-dominated, joint<2x at all
gamma. Symmetric Zeno freezes initial sector (p(T)->p(0) as
gamma_z grows) with steady state 0.5 always: it preserves a bit,
never sets it.
H2 COORDW: majority coords damped more, minority (C+U) support
survives dynamically; joint>=10x in a finite gamma window, then
U-collapse at gamma->inf (w_U=0 undamped) kills it. REV/UNIF joint
~<=2x. MIX may or may not open a joint>=10x AND leakage<0.05 window;
either result reported as found.
Bit relocates to: pointer basis (collective vs coordinate) +
monitoring-weight assignment w + initial sector/asymmetry. No
observer mechanism with only P as input sets the minority bit.

## Bars
SOLVED: COLL joint>=10x at any gamma (collective observation alone
sets bit), OR symmetric Zeno steady p != 0.5 (beyond 1e-6).
PARTIAL: COLL joint<2x all gamma AND COORDW joint>=10x some gamma
AND REV,UNIF joint<2x AND Zeno freezing + steady 0.5 quantified
AND persistence gamma for leakage<0.05 (COLL) quantified.
NOT SOLVED: COORDW joint<10x all gamma, or controls also >=10x.
Ledger 84 (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
unchanged unless SOLVED-grade; ledger/STATUS not edited.
Independent rerun: fresh seed, direct root-sum A2/D5 scoring on
headline models (COLL/COORDW at best gamma, UNIF).
