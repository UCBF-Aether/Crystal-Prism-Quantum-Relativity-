# Crew 5999C — Cluster no-go: vortex offset mechanism

Date: 2026-12-26. Grade: **PARTIAL — no-go proven relative to stated premises;
cluster offset NOT SOLVED. Ledger untouched (84).**

## Question
Can the vortex term, as an instantaneous functional of the current baryonic
distribution (frozen galaxy law, same values, no new knobs), put the lensing
peak on the galaxies while the dominant baryons — the gas — sit elsewhere
(Bullet-type offset), at the observed amplitude?

## Result: no, two independent legs

### Leg 1 — position (script `crew5999c.py`, run.log)
Generous 1D toy: gas Gaussian at x=0 carrying f_gas=0.85 of baryons,
galaxies at x=200 kpc, lensing density κ = baryons + α(K∗baryons), K a
symmetric Gaussian kernel, α and kernel width w left **free** (more freedom
than the frozen law allows).

- Peak position vs α: 15 kpc (α=0) → 36 kpc (α→∞). Never approaches the
  galaxies at 200 kpc, at any amplitude.
- Peak vs w (α=5): 15–32 kpc for w=0–800 kpc.
- Peak vs f_gas: only when gas stops dominating (f_gas ≤ 0.7) does the peak
  move galaxy-ward — the opposite regime from real clusters (f_gas≈0.85–0.9).
- **Centroid theorem (exact):** for any α and any symmetric K, the κ centroid
  equals the baryon centroid identically (script: 30.00 kpc = 30.00 kpc in
  all cases). An instantaneous symmetric functional of current baryons
  cannot displace the centroid at all, and displaces the peak only toward
  the dominant, narrower baryon component — i.e. gas-side, wrong direction
  and wrong magnitude for the Bullet offset.

This is a theorem about the premise class, not a tuning failure: translation
covariance + symmetric kernel + current-baryon source ⇒ no offset mechanism.

### Leg 2 — amplitude (Crew 107 recorded numbers, ratios recomputed)
Even ignoring position, frozen-law amplitude falls short: aperture cosmic-a0
2.44e13 Msun (3.69× short of JWST 0.9e14, 9.43× of HST 2.3e14); best
defensible 7.26e13 (1.24× / 3.17× short); full collision run sub-peak
2.89e13 (3.11× / 7.96× short). Raising α to fix amplitude is a new knob and,
per Leg 1, still cannot fix position.

## Countermodels — what an offset actually costs (each = new premise)
1. **Memory / pinning lag:** vortex centroid remembers where baryons were.
   Price: memory time τ ≈ 43–98 Myr for a 200 kpc lag at 4500–2000 km/s
   (script §7). This is the hydro pinning route; Crew 107 found pinning
   over-lags the sub peak by 76–91 kpc (4.06σ) and Crew 109 found pinning
   inputs hand-set, not derived from the action. τ is currently a setting.
2. **Galaxy-only coupling:** vortex couples to stars, not gas. Price:
   α_star ≳ 15 to put the peak within ~15 kpc of the galaxies (script §5),
   contradicting the frozen law itself — r0 is gas-law driven and the BTFR
   uses total baryons; gas-rich galaxies score with gas included. New knob,
   breaks galaxy leg.
3. **Asymmetric / nonlocal kernel:** kernel with a preferred direction
   (velocity-aligned). Price: breaks translation/rotation covariance of the
   static law; needs a dynamical field equation, not yet supplied.
4. **Separate halo component** (e.g. NFW): works by construction, is dark
   matter in all but name; lab law allows it only for the 19 red low-gas
   galaxies, not clusters generally.
5. **Modified inertia / external-field-type terms:** outside current premises;
   would need re-scoring the full galaxy set, not a cluster-only patch.

## Prediction (falsifiable, from the surviving countermodel class)
If memory/pinning is the mechanism, offset magnitude should scale with
merger velocity × τ and decay on timescale τ after pericenter: fast, recent
mergers show the largest galaxy–gas lensing offsets; slow or old mergers
show offsets shrinking toward the baryon centroid, with τ in the
~40–100 Myr range implied above. A sample of merging clusters showing
velocity-independent offsets, or large offsets ≫100 Myr after pericenter,
kills the memory route and leaves the offset unexplained in CPQR premises.
Conversely the static law predicts offset ≈ 0 toward galaxies in all cases —
already falsified by Bullet-type systems (Falsification #11 stands, Crew 107).

## Honest bottom line
Static/instantaneous vortex offset: **disproven** (centroid theorem + peak
scan + amplitude shortfall). Cluster lensing offset remains open frontier;
the only CPQR-internal route left standing is dynamical memory/pinning with
τ derived, not set — currently a setting, with Crew 107's over-lag tension
unresolved. No ledger change.
