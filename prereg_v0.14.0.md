<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.14.0 — corrected recovery-distribution laws (frozen BEFORE measuring)
Toy/metaphor only. v0.13 T10 FAIL stays FAIL forever.
Same arms/methods as prereg_v0.13.0, 192/arm fresh seeds:
primary 3600000-3600191, robustness 3700000-3700191.
T1-T9 bars unchanged. Corrected claim:
- T10 CORRECTED carrier-count-not-weak-placement: corr(actual carrier
  fraction, final) >= 0.10 AND |corr(weak coverage, final)| <= 0.15
  (how many carriers a seed drew predicts holdout; whether they sat
  on weak sites does not, once carriers are removed)
