# E8 Structural Atlas 1.0 — archive index

Compact key tables extracted from the mission source certificates by `../build_archive.py` (deterministic; rerun it against the source tree to regenerate). Verify with `../verify_all.py` (stdlib only, no network).

## Archive tables

| file | contents |
|---|---|
| `triple_orbits.json` | 22 triple orbits: signature, type, L, bit, size, stabilizer, canonical representative root lists |
| `extension_orbits.json` | 4453 extension orbits: id, parent, family, size, quadruple stabilizer, base intersections, P0–P3 profile hashes, 16-entry color-energy vector |
| `collision_hierarchy.json` | P0–P3 collision summary (483 / 306 / 1 / 0 within parent+family) and the sole P2 witness (orbits 3064 / 3066) |
| `ablation.json` | necessary block, minimal eight-integer key, entry-subset ablation |
| `INDEX.md` | this file |

Headline numbers: 22 triple orbits, sizes summing to 145152000; 4453 extension orbits (A 1761 / D 488 / E 2204); collision classes P0 483, P1 306, P2 1, P3 0; minimal key distinct on all 4453.

## Mission packages

GitHub paths are under `theory/`. Certificate SHA-256 values are computed from the local source certificates at archive-build time.

| GitHub path | local source | certificate | SHA-256 |
|---|---|---|---|
| `theory/a8-theorem` | `crew6065_a8` | `certificate.json` | `386ebdc6ed4febd7cd3686196ff0edeaee85210a6ed43e799defb8668b60226c` |
| `theory/d8-theorem` | `crew6064_d8` | `certificate.json` | `eb4097e001caad3d66d75bbb8f1565c7b24a2803ac8da4cd73be471c9e0fbdcb` |
| `theory/e8-e6-association-scheme` | `crew6063_scheme` | `certificate.json` | `e6e57892cd78fa93b0cf39cfb0556feca3a1feae80a97921157aab8ca6b68898` |
| `theory/a8d8-cross-census` | `crew6066_a8d8` | `certificate.json` | `b16c333b107f13ca59612a58858a173c4a45dd0485c055cde63094e22a1ae1ec` |
| `theory/a8e6-cross-census` | `crew6067_a8e6` | `certificate.json` | `5bf38dbcf4e35885204f4014a705c45adccad1118a8e318be932377599a8687c` |
| `theory/d8e6-cross-census` | `crew6068_d8e6` | `certificate.json` | `f6cb8c7ce583536fdeee1d1d570a9f5f5e3356d56611e8825cfea55637744538` |
| `theory/triple-census` | `crew6069_triple` | `certificate.json` | `64de4e68bcb599abd475fe48972a9d88a76abacb3cf85c20ba037a78209f9f7d` |
| `theory/unified-incidence` | `crew6070_unified` | `certificate.json` | `7393dc32a940e7f1b4afc3c8be6931d650304bf52130af130a1f0d79a04ff581` |
| `theory/higher-incidence` | `crew6071_higher` | `certificate.json` | `4b96bb1e070a9c21dcdca73f462e95120dc3f5cc76570c7855010ed432791e72` |
| `theory/mission006-audit` | `crew6072_mission006_audit` | `audit_certificate.json` | `e2a9869f3e862f0ea98be19e61eb104349db190d222ec0fb6604853b538c5c13` |
| `theory/specialist-validation` | `crew6073_specialist_validation` | `validation_certificate.json` | `4dfaffd314d0a0d4c0b10f4a81a3c286bd0a1fcfea9f378c2d6175fa09e40463` |
| `theory/atlas-prior-art-audit` | `crew6074_prior_art_atlas` | `manifest.sha256 (no certificate.json)` | `7b68e27512243c3eead59f42e42a9ec8829eb8a1e8d74cc757de91bb00647d2f` |
| `theory/atlas-wording-corrections` | `crew6075_wording_corrections` | `manifest.sha256 (no certificate.json)` | `65ab401f5178b5c6b6858c1136e97b6e262a01a56978f8174b38755d41fe19c5` |
| `theory/mission007-invariant` | `crew6076_mission007_invariant` | `certificate.json` | `7b6e008be645a23d798fe392be84a10f400c6e760c7dc2e6e011e2bf4511b170` |
| `theory/mission008-minimality` | `crew6077_mission008_minimality` | `certificate.json` | `753ef8f7dade60854affe375ccb18c52c5e27d9b5ddc03e45c81c805533daa8b` |
| `theory/mission009-reconstruction` | `crew6078_mission009_reconstruction` | `certificate.json` | `c666528d58e05886cb5e6c719fc04a192f8630450d94e6a7e8d3963beabbfb6b` |
| `theory/mission010-extension` | `crew6079_mission010_extension` | `certificate.json` | `1856cdddf00aa1a97d9c41b7f7e1311dd93aab67ae29f2a69126a3ffaa1287de` |
| `theory/mission011-quadruple` | `crew6080_mission011_quadruple` | `certificate.json` | `dd80ff5c66b6032475bf54a2190feff92150076b38f77280a23e047eeb9918ff` |
| `theory/berpc-paper` | `../BERPC-paper` | `certificate.json` | `01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18` |
