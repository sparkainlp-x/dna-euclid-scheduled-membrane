<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.9.0 — crystallize-event boundary stress (prereg frozen first)
**8/10 primary + 9/10 robustness, 96/arm fresh seeds, tests 16/16.**
Toy/metaphor only. Sustained = 2 consecutive steps >=0.55 (verified code).
- Theta sweep champion: 0.50:1.000/1.000, 0.53:1.000/0.990,
  0.55:0.927/0.896, 0.57:0.771/0.802, 0.60:0.292/0.396.
  S1 FAIL both: |rate(0.53)-rate(0.57)|=0.229/0.188 > 0.15 bar —
  boundary IS sharp, jitter/cliff hidden at 0.55-0.60, reviewer right.
- Duration: dur1 1.000/0.990, dur2 0.927/0.896, dur3 0.698/0.760,
  dur5 0.000/0.000 (horizon-censored T=10). S2 FAIL primary:
  dur2-dur3=0.229 > 0.15; robustness 0.135 PASS.
- Dip after event 0.000/0.000, re-entry 0.000/0.000, locked final
  >=0.55 fraction 1.000/1.000: once sustained event fires, stays locked,
  no dip/recover in either set.
- Carrier sweep f: 0:0, 0.05:0, 0.09:0/0.031, 0.11:0.083/0.167,
  0.14:0.552/0.604, 0.18:0.927/0.896. Threshold between 0.11 and 0.18,
  steepest 0.11->0.14. Carriers necessary, allocation buys reliability.
- Goodhart: paired allocation gain +0.068/+0.073 cryst, event gap
  +0.844/+0.729; label-permuted gain +0.004/+0.005 (null);
  bottom-half-baseline gain +0.079/+0.084 > mean; gain-baseline
  corr -0.58/-0.59. Gain largest on seeds NOT already spiking.
- Old FAIL arms sneak past gate: champion-shuffled rate 0.781/0.729
  (>=0.50) but <= champion-0.146/-0.167; single-shuffled 0.292/0.375
  vs single 0.542/0.688. Confirmed eff champion-shuffled
  0.0472/0.0458 vs champion 0.0565/0.0579. Gate alone does not
  separate shuffled content; confirmed efficiency does.
Law (toy): **event is locked once fired (no dip/re-entry), but the
0.55 gate sits on a sharp boundary — theta/duration choice matters;
carrier threshold is steep; allocation gain is anti-Goodhart
(negative seed correlation); shuffled FAIL arms pass gate often,
efficiency separates them.** S1/S2 FAILs stay; corrected -> v0.10.0.
