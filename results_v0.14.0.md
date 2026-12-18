<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.14.0 — corrected recovery-distribution laws (prereg frozen first)
**10/10 primary + 10/10 robustness (100%), 192/arm fresh seeds,
tests 18/18, reproduction byte-identical.** Toy/metaphor only.
v0.13 T10 FAIL stays FAIL forever.
- Recovery 0.278/0.242, collapse 0.333/0.315, middle 0.389/0.444,
  holdout 0.278/0.242; final mean 0.520/0.519 SD 0.042/0.044
  IQR 0.063/0.059 median 0.516/0.518 vs control 0.642/0.643.
- BC 0.431/0.357 <= 0.555; GMM BIC 1-comp wins both
  (-620.5 vs -612.3; -595.3 vs -582.4). Unimodal tight band confirmed.
- corr(pre_cryst, final) +0.562/+0.724.
- T10 corrected: corr(carrier fraction, final) +0.224/+0.205 and
  |corr(weak coverage, final)| 0.020/0.008 <= 0.15.
  **Carrier count, not weak-site placement, predicts holdout.**
Law (toy): **the 0.28 recovery is a gate-crossing fraction of one
unimodal band centred just under 0.55 — not bimodal collapse vs
holdout; pre-shock strength first, carrier count second.**
Gate honesty: separation champion-vs-shuffled is **paired** (same-seed
margin +21%, CI [0.0069,0.0138]); unpaired AUC is weak (0.58-0.60).
**0.0601 is a measured mean, NOT a hard cutoff** — it does not
separate arbitrary unlabeled runs.
