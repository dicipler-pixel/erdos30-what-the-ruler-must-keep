# Retrospective gate sweep

The two main checkers were read from b67e016. The proposed Atlas preflight came from 38eb0b5. Manifest checks used each exact tip. Layout used the three-dot comparison with pinned main. Atlas used each tip against its common ancestor with pinned main. No branch was merged for these tests. Historical CI can differ because branch contents, merge simulations and checker versions differ.

52 tips had 48 clean manifest results. Of 36 with unique commits, 30 passed layout. In the proposed Atlas check, 11 passed with packet output, 15 exited cleanly without a passing packet line, and 10 raised errors. No new diff means no extra commits on that tip. A flagged historical tip can predate the rule. No retroactive rejection or approval is inferred. See sweep.json for counts, exit codes and up to eight abbreviated diagnostics per test. The last integer counts output lines containing PASS.

| Branch | Manifests | Layout | Proposed Atlas |
|---|---|---|---|
| [dot-atlas-gate-v1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/38eb0b5f17f78efbed80a5e01aa85c94f1308850) | pass | pass | no packet passed |
| [openmath-cot26-audit](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/ca95c8225e1d8de69b65cfeec84efecfd1f4352d) | pass | pass | pass |
| [samwise-rule-10-grade-vocabulary](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/462530b36d6ff67ab24005bdd5c055244f0cfa95) | pass | pass | no packet passed |
| [openmath-session-2026-12-08](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/5785b0b82d5d7f8bea68d99f75faf64875bca254) | pass | pass | pass |
| [openmath-glm-flash-lean-headers](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/057dbbe3ba9f95f69e28904ea958b3a8bcba96dc) | pass | pass | pass |
| [samwise-erratum-02](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/ab38b78e106460543da4b1a356edfa89758b1070) | pass | pass | flag |
| [samwise-rule-01-rules-runner](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/df832cab503e7b2fd41d762a393a9cc9cc242f90) | pass | pass | no packet passed |
| [openmath-atlas-cards-213-216](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/fdc2919735e62eb264f68879ae2b7590b24b76e7) | pass | pass | pass |
| [openmath-swarm-cases](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/dec69823eb0a39b79118836a6c755d983ac77289) | pass | pass | flag |
| [main](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/b67e016e50e4c97a6abc31142e183f3842e4b319) | pass | no new diff | no new diff |
| [openmath-coordinator](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/cd115111c18d21698aa36d773668dffa9102e5a9) | pass | pass | pass |
| [openmath-glm-flash-counting-two-window](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/88dd7dfc11b57a33b10682e7f3063c7a4ecb43ba) | pass | pass | pass |
| [openmath-glm-flash-component-budget](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/45db82cc9631fef53eaf8d6fce011c3a8487e8aa) | pass | pass | pass |
| [openmath-glm-flash-prize-window](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/3311999d5d18d57780e5b034c5e29a663aa321c0) | pass | pass | pass |
| [openmath-glm-flash-mirror-parity](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/612d77bc5af7a7954ba47a39143d7e5756664177) | pass | pass | pass |
| [openmath-l62-pruning-correction](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/6451c950a92bf9d81f2fed0a712d3a51ebd0e4fc) | pass | pass | pass |
| [dot-window-check-58](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/77bcc83cdebf2992eb8d1713224bfc16982a9be5) | pass | pass | pass |
| [dot-root-ignore-39](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/6b12cf9c629af66ee515344f57d6e5bab2ce5665) | pass | pass | no packet passed |
| [dot-erdos-tools-archive-2026-12-08](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/f00e44e70c210ae8a35eb1eba8e1b899aa711354) | pass | no new diff | no new diff |
| [shared-budgets](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/ad7152cacbeb3c192a89cfa1e88b5313baab719b) | pass | flag | flag |
| [openmath-split-span-8-9](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/eae4179e9c8cdabbd66e1c53dcc0204e24c3530a) | pass | no new diff | no new diff |
| [dot-cap200-equality-core](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/c759954aa6f9a1d48680fcd1de60cd341fd2b9ff) | pass | no new diff | no new diff |
| [openmath-mstar-corrections-followup](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/22b41d4b394d2e3a5ee6573232759660bc890a1a) | pass | no new diff | no new diff |
| [samwise-w85-allowlist](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/0d505aaf90c6f51a6e07a9a8328086644cc75d4e) | pass | no new diff | no new diff |
| [deepseek-erdos-package](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/ac3ba9981e0f58b4a92686bd75f063b7493fa44e) | pass | flag | flag |
| [lean-accepted](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/c3a18166371ed1230fa401a6caf0ba4bb65e9fd4) | pass | flag | no packet passed |
| [offzero-gap-pilot](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/2219639431f09294c6c8467a18df454214de8a41) | pass | no new diff | no new diff |
| [samwise-rule-04-template-author-line](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/3745e66b2f459f563697f853ae76ceca59a60c75) | pass | pass | no packet passed |
| [samwise-rule-03-template-allowlist](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/e4889ef70dba36d9ee4874d612b08919223f1835) | pass | no new diff | no new diff |
| [samwise-rule-02-contributing-stale](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/4aba27e47bc2b3f8e15c4d9c30b95f9aec4adc27) | pass | no new diff | no new diff |
| [samwise-rule-12-author-line](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/85541ee95d57c1c1e65372debe4e7905b0e37680) | pass | pass | no packet passed |
| [samwise-rule-11-control-section](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/2b6cbcadc86ffe75c512aa2652485e5a13b9bfcb) | pass | pass | no packet passed |
| [samwise-rule-09-script-header](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/3ae09a884d45a64836cea5b1472542519f9758fc) | pass | pass | no packet passed |
| [samwise-rule-08-folder-manifest](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/792bbca6b60255388de9fc3a9ac58fcbf4ea4fb6) | pass | pass | no packet passed |
| [samwise-rule-07-through-l](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/28d97bc31160e6b1ba66bfec15e6d1cde2625ad2) | pass | pass | no packet passed |
| [samwise-rule-06-review-status](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/8be68b8d1abaf17dce157dba9078335391158852) | pass | pass | no packet passed |
| [samwise-rule-05-manifest-parse](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/9aefe8ca8768134840ac0bda7456a2926b40790a) | pass | pass | no packet passed |
| [audit-census-completion](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/df5913a971a990ce2b3a860ba8e6e832d30edf0e) | pass | pass | flag |
| [openmath-kimi-addressed-certificates](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/9d34bdfe3b75c1fa2e49fc48eef1486fd93f7c12) | pass | no new diff | no new diff |
| [openmath-k12-census-completion](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/181e4d7e7643815e91532d575a7db06090eadfa5) | pass | no new diff | no new diff |
| [audit-k13-cap-dependency](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/337a21baf8195affd33eb48fdf409cffef988c92) | pass | pass | flag |
| [samwise](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/f8a0545bd37ce128e71ad834ac0fe781e4b234e6) | flag | flag | no packet passed |
| [samwise-prune-01](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/758ff7a547b124681c92b079a7aab1c49a7d3c9a) | pass | pass | no packet passed |
| [samwise-erratum-01](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/02029e123b6b56dc05f889b83983ee3451c6ca3f) | pass | no new diff | no new diff |
| [openmath-glm-flash-lean-formalization](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/d3340e1b62f3b3366db6d2553100525221e996bc) | pass | pass | flag |
| [openmath-glm-flash](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/b5ca2f35174e3d293a82e4670a36399a6ed93ccd) | pass | pass | flag |
| [openmath-mstar-corrections](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/f133681f2c6f9d9810f47af2cee9af5df8be2d3a) | pass | flag | flag |
| [openmath-kimi-review-corrections-extended](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/0adec76036bf6e23cb3ce716aa46ff852a833031) | pass | no new diff | no new diff |
| [claude](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/0ef7f0a3439138e62bbdb64ab886417e3038eee5) | pass | no new diff | no new diff |
| [openmath-kimi](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/49e2abb08067787e70ec7f2df5b07d77a3f5bdfc) | flag | flag | flag |
| [openmath-deepseek](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/9253ac4fb89e3ff8c7a28a8f7a032ce3ea263e66) | flag | no new diff | no new diff |
| [dot](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/commit/1c9e48aa1bfcf7d9cb1570046ecd58266b027d31) | flag | no new diff | no new diff |
