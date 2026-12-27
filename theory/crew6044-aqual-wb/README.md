# Crew 6044 — AQUAL wide-binary PDE anisotropy refinement
CONSTRUCTED refined frozen packet: full AQUAL PDE replaces Crew 6041
algebraic EFE proxy. Angle-averaged unscreened boost saturates at
<B>=1.134 (proxy 1.233, −8% at large s); B(10 kAU,M=1)=1.133 vs
screened 1.000, fork survives, sigma_B<=0.022/bin for 3sigma midpoint.
Anisotropy at 30 kAU: B=1.088–1.256 by orientation, B_t rms 0.097.
Bins/kill-survive in prediction_v2.json. Reproduce:
python3 crew6044.py (numpy+scipy>=1.14 for numpy2; 13/13, ~40s).
