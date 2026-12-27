# Crew 6047 — equal-mass two-body AQUAL wide-binary correction
CONSTRUCTED refined packet: two-body self-field suppresses <B> by
4.1% at 5 kAU, 1.1% at 10 kAU, ~0% >=15 kAU (Mtot=1); fork survives
<B_two>(10kAU)=1.120 vs screened 1.000, sigma_B<=0.020/bin 3sigma.
Reproduce: python3 crew6047.py (cc+OpenMP, stdlib driver; cases cached
in cases.jsonl, delete cache for full recompute ~9 min parallel).
