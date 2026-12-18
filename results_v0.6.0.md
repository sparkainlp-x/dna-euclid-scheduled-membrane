<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.6.0 — outside-review stress tests (prereg frozen first)
**10/10 primary + 9/10 robustness, 48/arm fresh seeds, tests 13/13.**
Toy/metaphor only, no DNA claim. Champion ((0,1,2,3),(2,2,2,4),0.18)
cryst 0.610/0.611.
- K1 PASS shuffle intermediates 0.600/0.598, drop 0.010/0.013 (<=0.03)
- K2 PASS reverse intermediates 0.598/0.597, diff 0.012/0.014 (<=0.04)
- K3 PASS drop intermediates dose->final 0.650/0.644 >= champion:
  schedule is scaffold, not dependency; direct final still wins.
- K4 PASS drop mid-run 0.632/0.629 >= champion.
- K5 PASS reflection equivariance EXACT per seed, max diff 0.0:
  antisymmetry is operator-level, not summary-metric artifact.
- K6 PASS transpose coordinates 0.611/0.612, diff 0.001.
- K7 PASS allocation vs order: order-permutation range 0.019/0.022
  (<=0.04), allocation f0.11->0.18 gain +0.075/+0.075 >= range.
  No metric leakage: allocation lever ~3.5x order range in cryst itself.
- K8 PASS champion beats single cryst 0.610>0.564 and cryst-0.05dose;
  ranking not created by efficiency formula.
- K9 PASS primary / FAIL robustness kept: single shuffle drop
  0.027/0.016 vs champion drop 0.010/0.013; interaction
  +0.017 primary, +0.003 robustness (<0.005 bar). Content-at-long-dwell
  interaction is real but seed-set fragile at this size.
- K10 PASS reflect intermediates only (sign flip) 0.581/0.584,
  diff 0.029/0.027 (<=0.04).
Law (toy): **ablating/reversing/shuffling the schedule does not break the
champion — dropping it improves cryst; reflection equivariance is exact;
allocation beats order in raw cryst, not only in the efficiency score.**
Hardest prior FAIL: G3 (v0.3) champion-shuffled efficiency +0.006/+0.001
vs 0.02 bar — competition erased intermediate content, forcing the
allocation-not-order law; corrected in v0.4/v0.5, stress-confirmed here.
