# Release manifest — Crew 6075 wording corrections

Mathematical results invariant; presentation/attribution corrected only. Editorial corrections must not silently become mathematical changes.

Track A: Atlas 1.0 correction/synchronization (this package). Track B: Mission 007 theorem work — NOT started in this run; Atlas 1.0 is not complete until Mission 007 has its own explicit status. Corrected Atlas and proven reconstruction theorem are related, not interchangeable. A successful verifier establishes computational reproducibility; the theorem requires proofs of invariance, separation, minimality.

Numerical results before/after: unchanged — every count, orbit assignment, spectrum and mathematical certificate field identical; 16 certificates byte-identical, crew6063/e8-e6 W06-regenerated source wording only; verifiers rerun (see VERIFICATION_LOG.md)

PDF limit: GitHub snapshot route accepts UTF-8 only; PDFs are not pushed. Rebuild scripts and PDF SHA-256 hashes are pushed/recorded instead.

## Certificates (16 byte-identical; 2 W06-regenerated, source wording only)

| Path | SHA-256 before = after, except W06 rows before -> after |
|---|---|
| BERPC-paper/certificate.json | 01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18 |
| e8-e6-association-scheme/certificate.json | 836a39976871138e6b2b32a4ca86197e140f7c2647d8b44c4a245f88c9c1d0a7 -> 9aa4d84ca4cdfcc7ae946d63e9fc797e3f4ed1b578658553bf15766531865057 (W06 source_credit only) |
| vortex_mechanics/crew6023_berpc_theorem/certificate.json | 01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18 |
| vortex_mechanics/crew6029_galois/certificate.json | e73899f5610cae19709c9ad3edddb5306571497818b68057100d309c16c08947 |
| vortex_mechanics/crew6031_fiber/certificate.json | 81bb66328110e85a219e71aae23a01bebda8043c453dc581ea00820dc949752e |
| vortex_mechanics/crew6035_moments/certificate.json | 91eaf176f2146fa56350bc60b1a20082cd857b079efbe8cff4bd0071f04c0f2b |
| vortex_mechanics/crew6037_overlay/certificate.json | 76ee9b273515c3f01b8f7c5c19e743e846a0d16b73851f4018ee341151063f64 |
| vortex_mechanics/crew6063_scheme/certificate.json | 7d5bdab4ee31771d61b8e30e7ad483d44647938f43fb26d6bb5800790a0fc5a9 -> e6e57892cd78fa93b0cf39cfb0556feca3a1feae80a97921157aab8ca6b68898 (W06 source only) |
| vortex_mechanics/crew6064_d8/certificate.json | eb4097e001caad3d66d75bbb8f1565c7b24a2803ac8da4cd73be471c9e0fbdcb |
| vortex_mechanics/crew6065_a8/certificate.json | 386ebdc6ed4febd7cd3686196ff0edeaee85210a6ed43e799defb8668b60226c |
| vortex_mechanics/crew6066_a8d8/certificate.json | b16c333b107f13ca59612a58858a173c4a45dd0485c055cde63094e22a1ae1ec |
| vortex_mechanics/crew6067_a8e6/certificate.json | 5bf38dbcf4e35885204f4014a705c45adccad1118a8e318be932377599a8687c |
| vortex_mechanics/crew6068_d8e6/certificate.json | f6cb8c7ce583536fdeee1d1d570a9f5f5e3356d56611e8825cfea55637744538 |
| vortex_mechanics/crew6069_triple/certificate.json | 64de4e68bcb599abd475fe48972a9d88a76abacb3cf85c20ba037a78209f9f7d |
| vortex_mechanics/crew6070_unified/certificate.json | 7393dc32a940e7f1b4afc3c8be6931d650304bf52130af130a1f0d79a04ff581 |
| vortex_mechanics/crew6071_higher/certificate.json | 4b96bb1e070a9c21dcdca73f462e95120dc3f5cc76570c7855010ed432791e72 |
| vortex_mechanics/crew6072_mission006_audit/audit_certificate.json | e2a9869f3e862f0ea98be19e61eb104349db190d222ec0fb6604853b538c5c13 |
| vortex_mechanics/crew6073_specialist_validation/validation_certificate.json | 4dfaffd314d0a0d4c0b10f4a81a3c286bd0a1fcfea9f378c2d6175fa09e40463 |

## Verifiers

| Package | Verifier | SHA-256 |
|---|---|---|
| BERPC-paper | verify_independent.py | 9dba3edc9378325c67491f74208ec907e39dcee54616d66111a71ec9a7a25a3c |
| vortex_mechanics/crew6023_berpc_theorem | verify_independent.py | 9dba3edc9378325c67491f74208ec907e39dcee54616d66111a71ec9a7a25a3c |
| vortex_mechanics/crew6029_galois | verify_independent.py | 3e6db3e0a680854e7217f47c27c1ba38b47141abf6016b53471ef0807addcf7d |
| vortex_mechanics/crew6031_fiber | verify_independent.py | 37ecdf44bf99d76a1eb2a771f339420d54d19326cff5610ba7323e8a2a1d14cb |
| vortex_mechanics/crew6035_moments | verify_independent.py | 86e41958c71fda28ef5a9b17b97c09fa613c1f747decde361a31fb771036a6c2 |
| vortex_mechanics/crew6037_overlay | verify_independent.py | e0283eb974fb55525eb761f44b59217aa88744dc7dcfcedc5a96029afa37f23d |
| vortex_mechanics/crew6063_scheme | verify_independent.py | 5e9e0e7c3bff5d8c990b574b13a2ccb869c72a30893942fce2f434c7c749ae1a |
| e8-e6-association-scheme | verify_independent.py | 4b02ea2dd9b977fc4416a44241d18228944562f1728b998dd7eb1854aec9acb0 |
| vortex_mechanics/crew6064_d8 | verify_independent.py | 2af07661849b02490ba9c21c6622222360d75312466fd246b3eb587b6feb053e |
| vortex_mechanics/crew6065_a8 | verify_independent.py | 4460ba1a6a671ccda6446cae5dea6a7de3baf15f61e0db390b28bf1ba5cddf70 |
| vortex_mechanics/crew6066_a8d8 | verify_independent.py | e773e39529099847ba91f4f654ec7d65794e369eb84ab2f33650eecf07c6e4f3 |
| vortex_mechanics/crew6067_a8e6 | verify_independent.py | 71a61e74cfee4f0cf991f7bdc3099dc6b65a35831f6ab066c341af5cce726a57 |
| vortex_mechanics/crew6068_d8e6 | verify_independent.py | ed91285c5f65d7db84fa8b27b1d2560bfff7f1c75e5214b2999fd300ab6bb602 |
| vortex_mechanics/crew6069_triple | verify_independent.py | 8b436a58abea2afd7a9df38b2eb5e50de2f9b42d96cdea0d4ec305b5d128761f |
| vortex_mechanics/crew6070_unified | verify_independent.py | 29e213460b77442cae7e77035d6c7b09f8be1c0a0ed2a16fab900b3a41be9b7c |
| vortex_mechanics/crew6071_higher | verify_independent.py | 87f151badc526ed330ae1a17dfdb5d97927e9836ce9f5910faa5646502632e1c |
| vortex_mechanics/crew6072_mission006_audit | audit.py | aec8b1e2288e99c712b5ef9df5f6b8f70b9c6bdc25422d73e5f6f0cfc1f03d1e |
| vortex_mechanics/crew6073_specialist_validation | validate.py | 6377bb9afafdd783a9d2fab3bb0071bc9a8693bc3a9bc5f88c909cf40051f363 |

## Rebuilt PDFs (hashes; PDFs not pushed, UTF-8 route only)

| PDF | SHA-256 |
|---|---|
| BERPC-paper/Paper-11-BERPC-Signature-Census-Theorem.pdf | 13dcfe680055773f73b790295272af876888ba5e35acfdcee064c02972947e1e |
| e8-e6-association-scheme/PAPER.pdf | 62835efd1094d307166f0938a56cadaaa411c69cc702cfec0fb9206a3ba3540f |
| vortex_mechanics/crew6064_d8/PAPER.pdf | 44a990990d4659ca446d024aa1bd655308dbf21901625d89d356764496fa86d6 |
| vortex_mechanics/crew6065_a8/PAPER.pdf | bf2353e9c47fd2e35aaba8c3ddc7e121178e016d703be45151282b04bb29efc8 |
| vortex_mechanics/crew6066_a8d8/PAPER.pdf | 3df6881f2133c814d1a1286f1c822869b5df231abf11a9dccecdc86b71b89351 |
| vortex_mechanics/crew6067_a8e6/PAPER.pdf | 2bea4e61d09a1e3affee59f7570767ce42feafa59a758b225413b02e26fe4c66 |
| vortex_mechanics/crew6068_d8e6/PAPER.pdf | 6137a83770fcc73271412565532bf5cb1a7b69856c17927d6a98efea5a74cd99 |
| vortex_mechanics/crew6069_triple/PAPER.pdf | 72538c4ffc680d417d5f1ede90f16d1de03a2f1880d74bd8ff00246c92e8c912 |
| vortex_mechanics/crew6070_unified/PAPER.pdf | 53fed74e4a8d7dce70adfcd0af5fa064cd95fa4724629f76aeebe007674ad676 |
| vortex_mechanics/crew6071_higher/PAPER.pdf | e178fe4212a1b794a78c151dec4320020bedc0ae376330656ba6989211de0ee2 |
| vortex_mechanics/crew6072_mission006_audit/PAPER.pdf | 0bb2662cda11ad72d51223af53fcf427de3d679dd1c7957d4daf21bf5cce6f83 |
| vortex_mechanics/crew6073_specialist_validation/PAPER.pdf | a08a655ba8235d4ca95abead43bb436f6f47dee8d198da8a9fbe424b67221cf5 |

## Corrected files

| Path | Corrections | SHA-256 before | SHA-256 after |
|---|---|---|---|
| BERPC-paper/Paper-11-BERPC-Signature-Census-Theorem.txt | W01,W03,W12 | 069252147c90268a419df383ae9829354ad6f104cc96981914923c1636fc0153 | 20d0aa492caff85a88c8b761c886921d98de3b9a27b28609934f311598465b5e |
| BERPC-paper/README-REPRODUCE.md | W01,W03,W12 | cabec891193a7274dd0a549be2e1199cffa57d5890fc0ce9f80cbddc5d076817 | c2eeecbe4a6d18e9f3759454b8c10e9a6a06bca6eb1cc6b953581ebb00150b01 |
| BERPC-paper/SHA256SUMS | W01,W03,W12 | e3a0e35c3896f269d8b21d62333c8a2def37ffd0e7cf3fa64db5a47830bc949d | 7407eb366f50ae324c0e26b4dc8eb22d73a19d01c4adb39351e474e8c0a302b7 |
| BERPC-paper/THEOREM.md | W01,W03,W12 | abefc5e3ed683bbf2a3ff67f64c53a6522f2c0540c2f7b5d8ed60a4e2bfda278 | 5591b26bf682f04ccd8af82c87635ef0e96082862391040c8387f78d7d32d040 |
| BERPC-1.0/AUDIT/CLAIMS_REGISTER.md | W01,W03,W12 | 7c6ae8dab25cd2b1a0868c04bdc9e97e56745e0fdb0a837329140492f9d1b20f | 9df6750f03913309f96a4b3b9d89d765be63574eec6cc6fe699f2852eddf68c8 |
| BERPC-1.0/AUDIT/LIMITATIONS.md | W01,W03,W12 | 360d7dffe3b722d20284ebd2e7bf0071c615b0087e848319182dcd7c5daa839d | ad7bd27280167130f74b67019e22540de8f4e6207b92f3a9113779084e32ad8f |
| BERPC-1.0/DEFINITIONS.md | W01,W03,W12 | 0e9b1416c81065a9b1ca854bfcb0129591f3b970187e95c2e1f7ab68f17153b2 | c744db544643915c45815446122a20c5e2c9489db74bf9edb33c8c9664ffec7f |
| BERPC-1.0/PROOF/E8_ROOT_SYSTEM.md | W01,W03,W12 | 8d2c31cfddcceb41d22ed9129262ab93b035de2257aba2b9fc0ea564a8885a92 | e6b9c1c27410ba32fa4fef2d0e4e222f65af22f4f2b59bfc12d09d8f16bdc839 |
| BERPC-1.0/README.md | W01,W03,W12 | cdf26d6e9550c3f8b367b16de6edc9e0f3a16f174f688a82168bfb4cc670a4d6 | f223e1c6bd4c8bada22c3e00aad3833393d85cd82afc211651237f4539750f3d |
| BERPC-1.0/THEOREM.md | W01,W03,W12 | 88964e915210ed740e9c2419e670b55fbe6d007d381a6ec24dafb35155fa871a | 9f88929ecc2e44bafaa7d5d8fc6f6f74879496eae4dd17a8a4842d242e73eedc |
| vortex_mechanics/crew6021_berpc_extend/README.md | W01,W12 | not captured | 2069e727f107dd3ed58cb2c108db8f543304bedebef0c61540809a4b0dcae884 |
| vortex_mechanics/crew6023_berpc_theorem/THEOREM.md | W01,W03,W12 | abefc5e3ed683bbf2a3ff67f64c53a6522f2c0540c2f7b5d8ed60a4e2bfda278 | 5591b26bf682f04ccd8af82c87635ef0e96082862391040c8387f78d7d32d040 |
| vortex_mechanics/crew6029_galois/THEOREM.md | W01 | 88993291be11d6364551f755d6001363987f22cf9200fc98ffffac79ae5b1960 | 10e992c7655bb79a42451389f961c899b72d0670f15958881362707da984162d |
| vortex_mechanics/crew6031_fiber/THEOREM.md | W01,W02 | a38876a16b9d588070fb829a2e992f78b04229a58b2b8beedf768f4bcd7501cb | b19465c40e2c5493f3fad94dc4dfffd574739e0c660632f2cb6eae338c726e58 |
| vortex_mechanics/crew6035_moments/THEOREM.md | W01 | 1799340eb6ea0f6b79b2137bef03e0d175d58ba5e5417b48c34458dcc4bdfbd2 | fce25759dce1ae02e33b52a24f0e0aa85316069ff3adf6ce87bfb61e7f48b97f |
| vortex_mechanics/crew6037_overlay/PREREG.md | W03,W05,W12 | 080a6557c7b9e7f204196a0e6f3409ecf56eaa6d168c87e740a05b293a795f6c | bbfbdb6dc7a6e91d0b645fce44c44b0e79223c8d11d513a6f52042a9b9d2b7ec |
| vortex_mechanics/crew6037_overlay/README.md | W03,W05,W12 | f5b52bba1d0e606b2f78b70fe1e9b82f6d0b9d9245d12ee659a81e7c5e652e6e | 62433cb07f7c78393af65003c64f9fa1e67ac766edb0f138ec62cf8ce1a06e88 |
| vortex_mechanics/crew6037_overlay/REPORT.md | W03,W05,W12 | 8828297cce586d7275211a5cc22d7d5e1c064fddd0801e41607639862d5f6d8e | d5c60ecf0b91804ab349ecaf16d95343ffe33f183596d960afef6fc7ed9b7ae1 |
| vortex_mechanics/crew6037_overlay/THEOREM.md | W03,W05,W12 | 84fd310bc0772ae98147ffbe5b0c1097e71e3890a0e766cc5977db9bc2b7d47b | e4a33ce8fc46cfb19caa5529b901c059968933d06a6056a07a8d05f12fa47521 |
| vortex_mechanics/crew6063_scheme/PREREG.md | W06,W07 | e97efa6e512b4b0b3a6e782034de9455c45bb0fa8a7002c631afc42ed730d3b5 | 74dd6b7c3820a16b79161829efc0e1224b5a77387b471db5b0d0a1fb89f1b22e |
| vortex_mechanics/crew6063_scheme/README.md | W06,W07 | 9961540095e32d345b6fb71138bf22b47a46d05b678bb080c1b2d5b6a28b91bd | b704d26145f2b46602251d2ccd4b17a00af3e9c7fd6bfe3c89a94b6c034be95b |
| vortex_mechanics/crew6063_scheme/REPORT.md | W06,W07 | 656004c17a6bf313ac50ee4904d76994e6d574dc4fbb018e60cefda6096dba08 | ec16ca21399f234992aed8c128d550b2232943e87112cf377b04f95f66b7646d |
| vortex_mechanics/crew6063_scheme/THEOREM.md | W06,W07 | dd379f3e460495d8633d5add02cfd8d438b8e902e8e438f0869e28c19fd9182e | 4e7a7523c040331673fadedfbbde55b5d4d33be3e6fcf850f1f5f9d8968915f4 |
| e8-e6-association-scheme/DEFINITIONS.md | W06,W07,W12 | 3e9463dc5581d21e638a3cc8d2ec9689518b736456cc9a301ac218a87ea362d3 | 6ad009be97945ed00706b08aa4349560937b0c8a6132a057ed15fa5a1048abb4 |
| e8-e6-association-scheme/PAPER.md | W06,W07,W12 | 8d2c99446e1d93ed302f14c21d622755142931ffc767bd36da246fe47a0c8728 | bf9fc81fb77c8a73de7aa49faf37f4b63b33a068e63f79d5f9f1ffd4b8bf7812 |
| e8-e6-association-scheme/PREREG.md | W06,W07,W12 | 9d1d5482a3b460a07eacd39cf3becce02f0c787b81bb0a230f2856eaad8a80c4 | 08687f4224d916cabb1190fce35c432e0a9bd8e01cf2aaf662f12b9ef6774023 |
| e8-e6-association-scheme/PROOF.md | W06,W07,W12 | 6a7de4b710f6f0779f5e1f60fa7276349e77f52b253cc277c1fa56a593749cbe | 6f2c5b8e16c77f823477fcf71d9e0cfc332b3b3a9b023bb6d5640e8685919fea |
| e8-e6-association-scheme/README.md | W06,W07,W12 | 5c2c9f80ccc9ef243840acbbaacf57786bba1ef75c3ab20f32bf9d0c882bf2b3 | 51fce190f6c1e09d99b3a415c069799d2ed985239ae68badf06c10f1028d660c |
| e8-e6-association-scheme/REPORT.md | W06,W07,W12 | c9c83a395c1b00880be0bf820d7fd342262812da6c1a32a6c7c914f4f4e853ec | 8427621d35977a651904dea4999caaa4400347f8354158cfff1c40342d694501 |
| e8-e6-association-scheme/THEOREM.md | W06,W07,W12 | b3a0fa0ee264689387718adaf3c75a8cd9ffea7c0b19e2064701fbb100db474b | f4145b4437a91bb524e309c336ce54724a97b225b870242dbc2933865176763f |
| e8-e6-association-scheme/literature_review.md | W06,W07,W12 | 7ce795db483335d1e93918e5eb79180d8d4963962d55cc450328ad347d7d99b9 | 3b1e87f534b12ac92da2ea4f0b89132662cf950e0f7eb1cbef1975df8247174c |
| e8-e6-association-scheme/build_paper_pdf.py | W06,W07,W12 | not captured | 2850fd336d1f31f962801e27ff6456a4e5d6d7f2c46a6acda581b4c0a4ce7a86 |
| vortex_mechanics/crew6064_d8/README.md | W08,W12 | 8352e608808cc496f34ea31eb81f4d3590cf34b6817ca13d06095a54861ed6db | 936ee9b3f6e502c6c4978e7b692027e98697998fb65b8eb2258539191882cbdd |
| vortex_mechanics/crew6064_d8/REPORT.md | W08,W12 | fab232ea8899526b96a5f46321d2f27f7848354fa019f04b12b4621eae31fef7 | 1c05e039e6b1b36ff33a119aab947b2c7d92ddff3b8509895d9e89ec047c2aa8 |
| vortex_mechanics/crew6064_d8/THEOREM.md | W08,W12 | 66b23fc8a61cb901e08239bf84b64461946c3b442e6db6d0abecebb10e09cdd2 | 2ed0fa596c812d75f8a3bfdadb9858253e53a479483cc3924a3572b22cd7660a |
| vortex_mechanics/crew6064_d8/PAPER.md | W08,W12 | not captured | e2ec348f059d7b9b45f7f715a74b024aad261b359d5064a1f0e1da6b3d14a6e8 |
| vortex_mechanics/crew6064_d8/build_paper_pdf.py | W08,W12 | not captured | e1ea59eacc9a212cefcff87d2fc329cba146ebd923ae1db2e46a7575e99e5a78 |
| vortex_mechanics/crew6065_a8/README.md | W09,W12 | c4b3d9e32510e4c118772067828a7021502ba03c001a4ee2a423054bb1cb7711 | 645b91ce7bf12448561c9bb04e7dff581a621bcc01883073ab6bcb23c7c98598 |
| vortex_mechanics/crew6065_a8/REPORT.md | W09,W12 | b16c2e19071ca8f1db47891a6cc5ee1f566b2bf14083046d018a8ef1940f567a | 4868902c0a3e71c1198e86e576f3cd4af0e53580ce7e286ab54423b1fd128bc9 |
| vortex_mechanics/crew6065_a8/THEOREM.md | W09,W12 | df992f05b5d4031a35e370df9b86aaebb6766c3b05a43d73151ea72f950a3ebe | 99efe820c39e62ed1b6bdbe704a04e02b5f52f69c5c84c40482ca5cf55b0f8f9 |
| vortex_mechanics/crew6065_a8/PAPER.md | W09,W12 | not captured | 8a2b39a4876cc5076073899790d43a2f26c7edf7ffc020f79cbcb93076c4336b |
| vortex_mechanics/crew6065_a8/build_paper_pdf.py | W09,W12 | not captured | 7ddb0ec8ee4fdd0fd2d0edab7976d4858264599f09b24d404ced76ebe79ce95d |
| vortex_mechanics/crew6066_a8d8/PAPER.md | W10,W12,W13 | d9a0a2ba61084fb0f93967dfcd80c920ef3ec204045f9d5d97cefae6427ac355 | 1c927e2912b99451a8747c6260b9bdd1e534d61d57ed1fbaa9fd4950a862e62a |
| vortex_mechanics/crew6066_a8d8/README.md | W10,W12,W13 | a8423752619250b56efa95d795f2c9fe9f072f6f51d13f9442c1707be3115c45 | 52892807e71d33e3170844fef80106ca6ce6b5ddf8c485a7f7f3842f62fd3c32 |
| vortex_mechanics/crew6066_a8d8/REPORT.md | W10,W12,W13 | 4371ea6fc8cb8d69cbac21641930bec8eeb6f25b5c83f2f6c74f7b7db4671096 | c154656f545d806d8b322cdfe3fc717ea21bdb73d46ba77ad8d10d7e469fa41e |
| vortex_mechanics/crew6066_a8d8/THEOREM.md | W10,W12,W13 | 555d84567855d4a3a4aad540d7eef5042452ccc4f2c7783552d2846759857cba | 5f7fe685100a043a23d602d625d6a4d8324c922c66ac101f0f0e2c635ca0f404 |
| vortex_mechanics/crew6066_a8d8/manifest.sha256 | W10,W12,W13 | b6bbb35d2c6fee8f351cc5a101883650a8fa9b7f21228205a248e2f0883c7e2e | 885afd53add8cedcddfa568891d8fa79d875b3ff0a19dd014c502c7c2de1f2ae |
| vortex_mechanics/crew6067_a8e6/PAPER.md | W10,W11,W12 | 2b573b53ffc79a55f88b0861d75944f0a878c89e20047f3d1e577e4d7f0918e0 | d6906505b24f2009b81857b002fa89f8b5738af8f4b41263ccaa7dec6231dc19 |
| vortex_mechanics/crew6067_a8e6/README.md | W10,W11,W12 | cfb0c0eb78502c42ed4fd549158493bf1f907a625325415a2ec8047ed1a70498 | a73f7b441db8b8f2d32e3f926a0bc59898c805133cf92bf9ab2a5d2403a56bca |
| vortex_mechanics/crew6067_a8e6/REPORT.md | W10,W11,W12 | 375d4e7a20bbcd2e40fa75d0386edeb6dbb63c6b12153f1004cd4b82935c3bc0 | 07fe556ebdd75b1836386d3213fa90b74d30d71774508e325cf1c6438fed5851 |
| vortex_mechanics/crew6067_a8e6/manifest.sha256 | W10,W11,W12 | 96a7c681fd9018e4fe39df66d94b96bf4d08c69ac841986521dcbca010d0e5e3 | f6a1fe990df581bdfb967859d858eab5cbde6a9bfd17226040b42879dd7d6db5 |
| vortex_mechanics/crew6068_d8e6/PAPER.md | W10,W11,W12,W14 | 638934be500896f85a7aea2599572fe658961cc083e87869132493fdee513e6f | ee612f7aa4239be6b79fed630595a793ba1b34c9e7f1ebfc6162dffe39229437 |
| vortex_mechanics/crew6068_d8e6/README.md | W10,W11,W12,W14 | a7b3ab7e4cbd60c0830b1e61234723fa331577e0afb365d7eed7c1acc209d929 | 0219ee9041b6043955f7f700a94115c9ff4133086e984bd33eb3aa736f96ab20 |
| vortex_mechanics/crew6068_d8e6/REPORT.md | W10,W11,W12,W14 | 1cbf10f095839dabdadb724a40209674013992d67a7c83f8a546e05a318cd370 | 2a4c8f1fc01112d7926b9bd0e887d02f8741638ed3dbd2c584d72e0dd3b8dda1 |
| vortex_mechanics/crew6068_d8e6/THEOREM.md | W10,W11,W12,W14 | 0a6bee836cec92ccbe34b0b09d205f1f55915acbdebf5e7f5a39211f376b1f0e | 0ccb4d4c99ef0ed1702ef736d8f9de6371b50ae5e9e0481ace77ccf58fa64ebf |
| vortex_mechanics/crew6068_d8e6/manifest.sha256 | W10,W11,W12,W14 | 9bcdbb06b060615be8963b823febee001b69be244b30cf3c91aba066b7bc5076 | 005ddf235238973dec2bf5c7eba9940f8ed99c7d7233502da0bbc39cdfdfe199 |
| vortex_mechanics/crew6069_triple/PAPER.md | W12,W15,W16 | 8d5721901bd51232d175713da78bc76f00ba7d1f463a27c4aa802ceb3f44f257 | ed72eb53074aa03734031c7113a12d43f27885b713389ca2eaf4655949ec88de |
| vortex_mechanics/crew6069_triple/REPORT.md | W12,W15,W16 | e208014ad2a2e546ea064b6030be1198aa9b7019ca4d91f70cea445ae3fbd848 | 93c832d7a665948aa51a228c0b8cb1fa72631280323b85cfeca9f7727e1605d2 |
| vortex_mechanics/crew6069_triple/THEOREM.md | W12,W15,W16 | 3c17685c91b9e04e78ea2e91ea63b0f1708679cf9a6718240519d7c68b0d8b38 | 60c9daa5e9615bae0cedea61193fe7569d190e57bd5a7694de752e5521e25b5a |
| vortex_mechanics/crew6069_triple/manifest.sha256 | W12,W15,W16 | e2354ae0b6efbd4658f87387d791129f122cd1e93c791c1ab0bd16a81b1c800d | 599d4ae4b82d528d8aafbe7b50b2710adb3e86e5e7e2e008726bf556a2d81729 |
| vortex_mechanics/crew6070_unified/PAPER.md | W12,W15,W16,W17 | ed800961c3d04867dc8ee9c70803d3f73e707a4ff37b6359d11f1e5278b18927 | 5a7070a109158f8a9f220bdbad3423979ab0dde10dd88d1fb58dacefd7f4939d |
| vortex_mechanics/crew6070_unified/README.md | W12,W15,W16,W17 | 93dd7e16db125df2978ec034492c3389a65120c167db4c281d38ba827c3ea256 | ef4147dd052b5a31e2be337155b464d71c2cc14f1e4fdabadfaf62f3b198a61b |
| vortex_mechanics/crew6070_unified/THEOREM.md | W12,W15,W16,W17 | 52410820d3f2c02f2a2c28ca2c4654c04d92af0b9216b212a0454dea4020de08 | e14297b62c2334304c34d42fb12324cf8f71298c04932eae6122a5ef3e472e11 |
| vortex_mechanics/crew6070_unified/manifest.sha256 | W12,W15,W16,W17 | 499411cf4aa2220e91e5ef53ff885482e8396d72232d193df96b8f827db890d7 | 887c6065b0929d7e55bf3900d7976272add5db6b08d5fade31b379ddf8643877 |
| vortex_mechanics/crew6071_higher/PAPER.md | W15,W18 | 05f497b3269734cdae028795fab163cc8d428ecc2016c625a8238f905f209765 | ac7c7765512efed47098e4285989284b87692418ba21ae7a7dfba094831bd4f6 |
| vortex_mechanics/crew6071_higher/REPORT.md | W15,W18 | eb15e1986c0bdb106a6a7511ce86a0f3963d32f7077852f03cfaac56c200bcf6 | 26d51625103749551509c766902ab994d7d8d8b6a76ed84cf0db1537e9584773 |
| vortex_mechanics/crew6071_higher/THEOREM.md | W15,W18 | f08f7a64377b9b44c0c489fae9defefcbe75f8c23eeedd422e8bc6e1d790a5f0 | bc9ef38aa8dfdffb2f0a40a04046310739d1e543c4f5d811fb857f8c322e3988 |
| vortex_mechanics/crew6071_higher/manifest.sha256 | W15,W18 | ffcc62d6c6737ba180b63a65864917a2c0ea6072084ace7a6c28d7d54a9499be | 8878402c8f2b400622d7e8c68c1cdc3b82f4f385dd08e214fb08abdbcc0f1237 |
| vortex_mechanics/crew6072_mission006_audit/PAPER.md | W15,W18 | 9b8a32c1fea5c1fedcb26d2a2bd1e0315052d132258442062b719dbebdf5bd8c | 73682e853bf89b9da37b431635817bfbc1097826c4a9e32788ec00cae17bd436 |
| vortex_mechanics/crew6072_mission006_audit/REPORT.md | W15,W18 | 2cf0b529e1d4c6e268d4a9a44a961a4264684ef828e145a266c48f17d960752a | 1449926290313a22e4257a58d42cf91676116dd7b3a67218afc4adfc54ce56c4 |
| vortex_mechanics/crew6072_mission006_audit/THEOREM.md | W15,W18 | 6d29540dcdb4c7579151c82310d0faaedbf5ab29d96cc2be27f65039b3a79397 | 650927ef87a072196f0b748a006fe975fea6b0a02df1f5a8efcd2caa212a92dc |
| vortex_mechanics/crew6072_mission006_audit/manifest.sha256 | W15,W18 | 9dfccd09e1dcef2a408302b32202e030cd4762b5caf9da9df3f25be76af42709 | 46852b21edee695d4b32c755a154f1f0f5a92da0f17694ec1a20109aeec94b2c |
| vortex_mechanics/crew6073_specialist_validation/PAPER.md | W15,W18 | 73d24c1ef4ae2cc44a57979c674b87c4c8b13994ef5151abb231e50a6607d0ef | b41093072539b8c615ed1737ca0bc050c7752482b94c10df973943a01ffb1cde |
| vortex_mechanics/crew6073_specialist_validation/REPORT.md | W15,W18 | 42111b2ac12a438749ecad20e74a0bd6a6538893e58fd4970bd904249cad8e2b | 2d4ce10709652b21887143b2f9f75d6c31a3d85950155dbc5a3c46e0000e5b30 |
| vortex_mechanics/crew6073_specialist_validation/SCRUTINY.md | W15,W18 | dc9e89cdb2d0784c37a19385e81f7aaba0b90d295e484ce7f1e9054c77f546d9 | e968853d50d9cef8078d5a5435886e2f815e1c5428f46c98f1c68b725924cc27 |
| vortex_mechanics/crew6073_specialist_validation/THEOREM.md | W15,W18 | fc52c35a684bc99d289aa8d0fa0ddda6c7ecfec23589fc521617210b9c881b10 | 3960b77ffc83045e1601d4c4f7c9a40494fa5777aeb7830272ee648d7b687b6c |
| vortex_mechanics/crew6073_specialist_validation/manifest.sha256 | W15,W18 | dfa04bcc358323514e694505a9f920900cdd8005d1a390cfbe0dbabe51a5db12 | 1af27a29acb9ef8ed030b1804c012d4be3804340e986dc831fadc5dfc77c6ce6 |
| BERPC-Result-001-record-2026-12-22.txt | see CORRECTION_LOG.md | not captured | cf00e2dbcc8d68ba4f902ed125936d8d5cdb302a981c9e77d3df0590f9702e0f |
| BERPC-audit-bundle-for-meta-2026-12-23.txt | see CORRECTION_LOG.md | not captured | c3bbe90a769f29f1827a807d785abbadf9ee1b5f9d063c751b4da9775e8a0552 |
| BERPC-conclusion-2026-12-22.txt | see CORRECTION_LOG.md | not captured | a1e8c45847def72f0fa54d256db20321dfad104dd056170c08538dd8c86693c9 |
| BERPC-paper-2026-12-22.txt | see CORRECTION_LOG.md | not captured | 29c3e283961313649e0405ad0a7b391414d8e291c1df99c5277cd47ff27b81d0 |
| BERPC-4k-explainer-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 74b5790e06cf74e1106af4d6801cb166eb99f8f45971b9c5ebaeecb0878f78b8 |
| BERPC-flagship-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | b380fcbaba8b7f3fb3b20800221514676d75f28615a8306992be1689db185064 |
| BERPC-solved-4k-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 218aa9fc2cf45dd6495596334d2fa72320dd9c5f6880ec6dd95b5fdf600eb335 |
| solves-2026-12-27/BERPC-solved-4k-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 64238517fdb5cb65b789e9c36b38799b58b0d0b784312dc7d4401328835491b5 |
| FIBER-solved-4k-2026-12-27.txt | see CORRECTION_LOG.md | not captured | e9721cf8e18ad0a0622ba0a3e94706aa37caa92e9ea61931f20f677a29c4e95b |
| OVERLAY-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 0587982e9af6b99f86622c1ac6ca5829cbcc3864f5d15eb57326b44f3cde5739 |
| SCHEME-clean-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 12a77674474fd41be1e6c8bb4304f547e64d0550b9b7db8b8ee8991f997dd12f |
| SCHEME-full-package-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 5f2f147087d4e91a4142a391d8c7e1fe367f7257e6e4bc8a0e1d700a224c6379 |
| SCHEME-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 31074dee71b3557f7c3c17b7d7cf1569c7bc925d2b1fb280564a5b270b8d802b |
| SCHEME-we-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | e2862639d49c0f8cd7c7a3f839a20d7aff2c4656c61b370ccb216820b3d3637c |
| D8-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 02c36f5e996cb2e2ecedcff4d11bfd3a22eb1daa74df9ddc983c320b30424c6c |
| A8-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 9282d03faf46bc0b4202e3161a176c6da913e27480afae654422531226f1d84b |
| A8D8-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 7306ed68908ae5dbd51a59eedebbd3ab9f8bcc756c625f59e835ed0ce0092dd0 |
| A8E6-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | e72fe7125e786fccd7a8b78a086f325235e671e0577259fed8b1e5c5f0e1c885 |
| D8E6-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | a0dbe8a9b55372d23583ce52d21ce21bba9ba3d89a2523e72bc0da109ed8b21e |
| TRIPLE-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | ea283a3ad7f22707ea1c8f4d3113a56267b61c3bdc03e2a83f6065c6467f6e8b |
| UNIFIED-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 9a7fd4aeecf9996bd183bcee337cb88adb15d37a684aa79141c3afd9b74af30c |
| HIGHER-solved-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 1a44a13b56a7fc2bc48533352cf8692b6e4ea54987aad7e6ef555b4a55545cd0 |
| MISSION006-AUDIT-post-2026-12-27.txt | see CORRECTION_LOG.md | not captured | 39c0acc9423def48bb7e6420a71160f25ee1474ce6fefc19bb962adb5fe73772 |
| SPECIALIST-VALIDATION-post-2026-12-28.txt | see CORRECTION_LOG.md | not captured | 87072fb5e1071c70d333e32adaf8327d4d2e1481ac5abd5afcd3901ed8a43a45 |
| CPQR-post-berpc-chain-2026-12-22.txt | see CORRECTION_LOG.md | not captured | a1a40addbafbfbb7cd423212963f56ffbcb033b7e6b85330d9824bb84fa89db1 |

Before-hashes from pre-correction push-staging copies where available; local posts/records without a staging copy are marked not captured, honestly, rather than reconstructed.

## W06 certificate regeneration (2026-12-28)
Cory explicit order. Generator source corrected first; certificates regenerated, never hand-edited. Parsed diff: crew6063 only `source` changed, e8-e6 only `source_credit` changed; all mathematical fields identical. Second regeneration byte-identical both. Verifiers fresh 22/22 and 28/28; adversarial fresh 15/15 and 31/31. E8-E6 PAPER.pdf rebuilt sha256 62835efd1094d307166f0938a56cadaaa411c69cc702cfec0fb9206a3ba3540f; parent must replace Academia 185015357 again.

Once this certificate regeneration and the parent's Academia replacements finish, this corrected Atlas release is frozen. No more cosmetic tinkering and no changing successful mathematics for presentation. Successful internal verification is computational reproducibility, not independent mathematical acceptance by outside specialists, which remains open. Mission 007 is a separate Track B theorem deliverable and is not started by this freeze.
