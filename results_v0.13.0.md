<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.13.0 — recovery-ceiling distribution audit (prereg frozen first)
**9/10 primary + 9/10 robustness, 192/arm fresh seeds, tests 18/18.**
Toy/metaphor only. T10 FAIL kept forever.
Direct answer: **tight unimodal band straddling the gate, NOT bimodal
collapse-vs-holdout.** Post-removal final cryst (pre-event runs
n=180/181): mean 0.519/0.522, SD 0.042/0.044, IQR 0.052/0.057,
median 0.517/0.514, q05-q95 0.457-0.583 / 0.457-0.606.
- Fractions: collapse (<0.50) 0.361/0.331, middle [0.50,0.55)
  0.422/0.431, holdout/recovered (>=0.55) 0.217/0.238. The largest
  group sits in the middle, just under the gate — the 0.28 recovery
  ceiling is a threshold-crossing fraction of one band, not a
  separate holdout regime. Histogram counts primary
  [0,8,57,37,39,21,10,8] over bins [0,.40,.45,.50,.525,.55,.575,.60,1]:
  single peak at 0.45-0.50, monotone-ish shoulder, no second peak.
- Bimodality coefficient 0.361/0.427, both <= 0.555 unimodal
  threshold. GMM BIC: 1-comp -621.3 vs 2-comp -609.0 primary
  (1-comp wins); -607.1 vs -610.1 robustness (2-comp by 3.0, not
  decisive vs bar 10). No clean two-regime split.
- Predictors: corr(pre_cryst, final) +0.653/+0.668 — pre-shock
  strength is the main predictor (recovered pre mean 0.632/0.634 vs
  collapse 0.594/0.599). corr(carrier fraction, final) +0.212/+0.348.
- **T10 FAIL both**: corr(weak-site carrier coverage, final)
  -0.088/-0.001 vs bar >=0.10. Once carriers are removed, whether
  they sat on weak sites predicts nothing.
Law (toy): **recovery ceiling = one tight band straddling 0.55;
pre-shock strength and carrier count predict which side of the gate
a seed lands on; weak-site placement does not.**
