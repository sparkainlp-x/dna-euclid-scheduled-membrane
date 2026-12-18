<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.6.0 — outside-review stress tests (frozen before measuring)
Reviewer suggestions: ablate schedule (shuffle/reverse/drop phases),
permute coordinates/reflections on held-out seeds, check metric leakage
in allocation-vs-order. Fixed champion ((0,1,2,3),(2,2,2,4),f=0.18),
single long ((0,1,2,3),(6,6,6,6),f=0.11), cross metric, 48/arm,
primary seeds 1200000-1200047, robustness 1300000-1300047 (fresh).
Toy/metaphor only, no DNA claim. Old FAILs stay FAIL.
- K1 shuffle intermediates at champion: |cryst diff| <= 0.03 (scaffold content erased)
- K2 reverse intermediates (2,1,0,3) same allocation: |cryst diff| <= 0.04
- K3 drop intermediates, dose reallocated to final ((3,),(10,),0.18):
  cryst >= champion - 0.02 (schedule not a dependency)
- K4 drop mid-run ((0,3),(2,8),0.18): cryst >= champion - 0.03
- K5 reflection equivariance exact: reflect patterns+final+init+carriers,
  per-seed cryst identical to 1e-12 (operator, not summary metric)
- K6 transpose coordinates (patterns+final transposed): |cryst diff| <= 0.03
- K7 allocation-vs-order leakage: order-permutation cryst range at fixed
  allocation <= 0.04 AND allocation change f 0.11->0.18 (same order/dwell)
  cryst gain >= order range (allocation lever >= order lever)
- K8 alternative scores no leakage: champion beats single on cryst alone
  AND on cryst - 0.05*dose (ranking not created by efficiency formula)
- K9 content matters at long dwell: single shuffle cryst drop >=
  champion shuffle drop + 0.005 (ablation interaction)
- K10 reflect intermediates only (sign flip, final unchanged):
  |cryst diff| <= 0.04 (antisymmetry operator-level, content sign erased)
