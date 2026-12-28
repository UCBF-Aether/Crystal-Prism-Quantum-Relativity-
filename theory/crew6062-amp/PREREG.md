# Crew 6062 preregistration — cluster amplitude offset mechanism
Frozen 2026-12-27 before compute. Target: Crew 6058 clusters>=3e14
stacked A=0.913 (SGD) / 0.908 (B), mu=-0.091+-0.034, n=43, seen
sample, so grade ceiling CONSTRUCTED candidate / PARTIAL, never
SOLVED on this sample alone. Ledger 84 untouched.
Method: deterministic q (Crew 6058 predict/q_all verbatim, model B
since gate=0 at cluster scale) on the 43 cluster rows; analytic/
numeric elasticities dlnq/dln(knob) for a0, FS, FB, reservoir w,
Mgas scale, M_WL scale, H0; exact required knob change to move
median lnq by +0.091; signature splits of per-system lnq residual
by z, m14, fgas, aperture_ratio, sig_lnM, pool; estimator Jensen
simulation (truth q=1 synthetic, same sig_lnM, Crew 6052 MC stack)
to price estimator bias. No retune is adopted; any mechanism is a
frozen candidate for a new blind.
Bars for a mechanism candidate: (1) correct sign; (2) required
change inside an independently named plausible range; (3) its
signature split not contradicted at >2 sigma; (4) side effect on
transition/groups bins reported, not hidden. WALLABY loss stands.
Addendum (disclosed, after first run splits seen): test three
mechanism families the splits point to — a0(z) exponent p in
a0*E(z)^p (z split), Eddington mass-function prior in estimator
(mass/fgas/aperture splits share WL-noise axis), mass-growing
stellar+ICL fraction FS(M) (mass split). All seen-sample
diagnostics; candidate must be frozen for new blind.
