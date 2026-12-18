<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.10.0 — corrected boundary laws (prereg frozen first)
**10/10 primary + 10/10 robustness (100%), 96/arm fresh seeds, tests 16/16.**
Toy/metaphor only. Sustained = 2 consecutive steps >=0.55.
- Sharp boundary confirmed: theta 0.53:0.990/0.990, 0.55:0.948/0.958,
  0.57:0.802/0.802, 0.60:0.375/0.375. Gate sits above cliff start;
  0.55 choice is disclosed sensitivity, not hidden jitter-free zone.
- Duration: dur1 0.990, dur2 0.948/0.958, dur3 0.729/0.667, dur5 0.
- Dip 0.000, re-entry 0.000, locked 1.000 both sets.
- Carrier sweep: f0.11 0.125/0.094, f0.14 0.479/0.510, f0.18 0.948/0.958.
- Goodhart: paired gain +0.072/+0.077, permuted +0.005/+0.006,
  bottom-half gain +0.083/+0.087, corr -0.53/-0.53.
- Old FAIL arms: champion-shuffled rate 0.813/0.781 (sneaks past gate)
  vs champion 0.948/0.958; conf eff 0.0501/0.0493 vs 0.0601/0.0605.
  Single-shuffled 0.354/0.302 vs single 0.625/0.563. No-carrier 0.
Law (toy): **locked once fired, sharp gate boundary, steep carrier
threshold, anti-Goodhart allocation, shuffled arms pass gate but
lose confirmed efficiency.** v0.9 S1/S2 FAILs stay FAIL forever.
