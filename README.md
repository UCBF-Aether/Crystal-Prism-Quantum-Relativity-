# Crystal Prism Quantum Relativity (CPQR)

The vacuum is a quantum-coherent FCC supersolid plasma crystal. Galaxies do
not sit in dark-matter halos. They sit in a vortex of that crystal, and the
vortex is pushed, not pulled.

This repository is the updated theory as of 2026-12-03: the SPARC-175
fair-run scripts, the Gas Law (the turn-on, solved), the full solved ledger,
and the open-problems ledger.

## The SPARC-175 fair run

Same 175 galaxies, same mask (Vo > 1, Verr > 0, n >= 4), same error model,
same mass-to-light ratios (0.5 disk / 0.7 bulge), same scoring for every
model. No cherry picking. Mean absolute residual, lower is better:

| Model | Knobs | Mean |resid| |
|---|---|---|
| **CPQR 2-knob** | 2 | **6.03%** |
| NFW halo 2-knob | 2 | 8.89% |
| MOND 1-knob | 1 | 12.47% |
| CPQR 1-knob tilt | 1 | 12.99% |
| CPQR 1-knob plain | 1 | 15.60% |
| **CPQR frozen** (Nov 19 — SUPERSEDED 2026-12-03, see Gas Law below) | 0 | **20.60%** |
| MOND frozen | 0 | 23.38% |

CPQR wins at 2 knobs and at 0 knobs. MOND takes the 1-knob round,
12.47% to 12.99%. Fair is fair.

Galaxy by galaxy, CPQR beats the NFW halo on **146 of 175** galaxies.
At every radius bin, CPQR wins. In the inner galaxy the halo is worst,
30.03% error to CPQR's 20.61%. Out past the edge, MOND goes flat near
8% no matter what; CPQR keeps improving, down to 2.62%.

Mean accuracy: CPQR 93.97%, NFW 91.11%, MOND 87.53%.

## The Gas Law (2026-12-03) — the turn-on, solved

The Nov 19 frozen line above (20.60%) had the turn-on fixed at u = 1.
On 2026-12-03 the turn-on was solved: the vortex turn-on radius r0 is
predicted from the gas,

`log10(r0) = -0.015 + 0.682*log10(RHI) + 0.157*log10(Rdisk) - 0.318*gasfrac`
(r0 in kpc; gasfrac = 1.33*MHI / (0.5*L36 + 1.33*MHI)).

SPARC, n = 171 (4 excluded, RHI <= 0). Metric here is the MEDIAN across
galaxies of each galaxy's median |resid| % (median-of-medians), with the
mean across galaxies also shown — do not compare these medians directly
to the mean-of-means table above:

| Model | Knobs | Median | Mean |
|---|---|---|---|
| **Gas Law shape** (Vf from outer points) | 0 | **7.31%** | 10.27% |
| **Gas Law pure prediction** (Vf from BTFR, cosmic a0) | 0 | **11.13%** | 18.29% |
| Run B (r0 fitted per galaxy) | 1 | 3.50% | 4.37% |
| MOND, cosmic a0 (same 171, same metric) | 0 | 11.54% | 19.30% |
| MOND, textbook a0 = 1.2e-10 (same 171) | 0 | 11.95% | 20.13% |

On the same mean metric the Gas Law pure prediction is 18.29% (was
20.60% frozen). The MOND edge — 11.13% vs 11.54% median, 0.41 pp — is
NOT statistically significant (paired bootstrap CIs include 0; Wilcoxon
p = 0.85; better in 85 of 171 galaxies). The honest line is "slightly
better on SPARC in-sample, with more freedom", not "beats MOND".

The next bottleneck is the per-galaxy mass-to-light ratio, not r0:
perfect per-galaxy M/L would take pure prediction to ~4%, but no
observable in the SPARC catalog predicts M/L (no color), so that needs
photometry from outside the catalog.

Run it: `python3 sparc175_gaslaw_fair_run_2026-12-03.py` (needs numpy
only; downloads the SPARC data from Zenodo itself; the catalog
`sparc_catalog_2016.csv` ships with the script).

## What is predicted, what is fitted

The vortex law: `V_vortex = alpha * Vflat * (1 - exp(-R / r_scale))`,
`V_pred = sqrt(Vbar^2 + V_vortex^2)`.

- **Swirl strength A_t = 0.66 x Vflat** — predicted, dead linear across all
  175 galaxies, no fitting.
- **Transition radius r_t = Vflat^2 / a0_eff** — computed from the baryons,
  not fitted.
- **The tilt** — a stronger swirl means an earlier turn-on (Spearman -0.634).
- **Bulge overshoot** — inner bulge share predicts the overshoot
  fraction (+0.582).
- **Age** — older/redder galaxies turn on earlier; high-redshift galaxies
  should turn on later (untested).

The turn-on is now predicted by the Gas Law (2026-12-03, see above) —
r0 from RHI, Rdisk, and gasfrac, nothing fitted per galaxy. The one
number left per galaxy is the mass-to-light ratio. Everything else is
predicted, computed, or measured input.

## Run it yourself

```bash
python3 sparc175_fair_run_2026-11-18.py            # numbers + 7 real graphs
python3 sparc175_fair_run_numbers_2026-11-18.py    # numbers only, no files
python3 sparc175_gaslaw_fair_run_2026-12-03.py     # Gas Law: numbers only
```

Each script is self-contained: it downloads the SPARC data from Zenodo
itself, runs all 175 galaxies through every model, and prints the full
scoreboard, the per-galaxy table, the residual-vs-radius table, the
reproduction gates, the predictions block, and the verdict. About 20 seconds.

`sparc175_post_script_2026-11-17.py` is the earlier single-script version
Cory ran on his phone (175/175 x 3 models, 5/5 win).

## The ledger

- `CPQR-SOLVED.md` — the solved index: every graded result, with the
  script that produced it and the date. Gas Law row added 2026-12-03.
- `OPEN_PROBLEMS.md` — the grind ledger: what is still open, including
  the turn-on hunt and every failed route, so nothing gets re-run blind.

## Honest limits

- The turn-on is solved (Gas Law, 2026-12-03): the full curve for a new
  galaxy IS predictable now — pure prediction 11.13% median. The
  remaining unknown per galaxy is the mass-to-light ratio, which no
  SPARC-catalog observable predicts.
- Even fitted, CPQR is 6.03%, not perfect: inner points, overshoot points,
  and three problem galaxies are still off.
- The lattice itself (density, shear modulus, spacing) is a property
  statement of the field, not a lab measurement. No lab has seen the
  lattice; the Casimir bridge inside the lattice is dead.
- Cosmology: 5 inputs give back 4/4 Planck numbers. That sector is
  complete.

## Author

Cory Stephen Brent. Theory derived live from a single axiom; computed
end to end, 1,100+ scripts. The vacuum is a crystal. The push, not the
pull.
