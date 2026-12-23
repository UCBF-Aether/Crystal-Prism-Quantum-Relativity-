# Crew 5962 — CHARGE FROM DRIVEN ALTERNATIVES
Date 2026-12-23. Prereg crew5962_prereg.md (before compute).
Scripts crew5962_check.py + crew5962_verify.py (independent: lattice-
condition roots, numeric Fourier, bisection) both exit 0, verify PASS.
Summary crew5962_summary.json, log crew5962_build.log.
Novelty 0/0 both ledgers (see prereg). Ledger/STATUS untouched.

## Verdict: PARTIAL (exact no-go + bounds) — NOT SOLVED for sin2/alpha
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
unchanged. Driven alternation among the four Weyl-equivalent w_R frames
cannot derive charge/sin2/alpha; it destroys exact charge assignment
unless it is essentially single-state. Quantified:

1. Linearity: Y linear in w_R, B-L fixed under drive (421), so Floquet
   zero-harmonic charge = <f,wbar>+B-L exactly; Kapitza 1/Omega^2
   correction to charge identically 0 (5954 term needed nonlinear sin x).
   Waveform (square/sinusoid) changes only sidebands, never Ybar.
2. Geometry exact: w_i pairwise orthogonal, |w_i|^2=2 (Gram=2I);
   root covariance sum f f^T=60I over 240 roots; mean t_i^2=1/2,
   mean t1t2=0, mean (t1-t2)^2=1. Pair p=1/2: r=|wbar|^2/2=1/2,
   RMS dY=0.500 (dQ=0.250), 65% of roots have Var(t)>0, 53.3% have
   tbar outside SM t-set {-1,0,1} (single frame: 0.83%, the 2 roots
   t=+-2, non-fermion). All-4: r=1/4, RMS dY=0.612, 89.2% Var>0.
   Any interior duty p not in {0,1/2,1}: 65% roots tbar non-SM.
   Exact SM charge assignment only at p=0 or 1 (single alternative).
3. sin2: Tr(Ybar^2)=8r+16/3 per 16 (A-trace Tr(t_i t_j)=0 from root
   covariance; sensitivity c=Tr(t1t2) in [-8,8] gives sin2 in
   [0.375,0.600] — exclusion robust even at impossible c=8).
   sin2(GUT)=3/(5+3r): single 3/8=0.375, pair 6/13=0.4615,
   triple 1/2, all-4 12/23=0.5217. Convex reachable [0.375,0.5217];
   target 0.23122 needs r=2.658>1, impossible. Drive moves sin2 away
   from target, wrong direction before any running. NOT reachable.
4. Alpha: fixed alpha2, Wyler baseline 137.03608245 (PARTIAL, given):
   pair alpha^-1=111.342 (-18.75%), all-4 98.495 (-28.13%), both far
   outside 1% of 137.036. Alpha within 1% requires minority duty
   p<=0.01352 (bisection-verified) — and even then RMS dY~0.115,
   charge still not exact. Quadratic control: instantaneous Tr Y^2
   SM-exact each tick, total power unchanged, but sideband fraction
   of hypercharge power pair 30%, all-4 45%, at odd tick harmonics,
   first-harmonic dY amplitude (2/pi)|dt|, sideband quantum
   hbar Omega=pi hbar c/a=451.5 MeV (a postulated). Per-root charge
   universality broken by Var(t); low-energy charge is Ybar, not SM.

## Honest scope
Assumes drive alternates w_R frame itself (the only alternative linear
states in context); a drive acting elsewhere (coupling-only modulation)
is a different model, not tested. A-trace flagged + sensitivity shown.
Wyler alpha used as baseline only, why-D5 remains open; sin2 running
not invoked (GUT value already wrong direction / target unreachable
in convex hull). No SOLVED-grade claim; nothing added to ledger.
