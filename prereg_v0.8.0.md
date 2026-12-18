<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.8.0 — corrected event laws (frozen before measuring)
Toy/metaphor only. v0.7 FAILs E7-primary/E9-robustness stay FAIL forever.
Same event definition/arms as prereg_v0.7.0. Larger n: 96/arm,
primary seeds 1600000-1600095, robustness 1700000-1700095 (fresh).
Corrected claims replace only E7/E9 forms; E1-E6,E8,E10 bars unchanged.
- E1 champion event rate >= 0.85
- E2 champion rate >= single rate + 0.15
- E3 champion censored latency <= single latency - 5
- E4 drop rate >= 0.95 and drop latency <= champion latency - 3
- E5 alloc-low rate <= champion rate - 0.40
- E6 no-carrier rate <= 0.05
- E7 CORRECTED: single shuffle event-rate drop >= 0.15 AND champion
  shuffle event-rate drop <= 0.30 (content hits long-dwell single hard;
  champion confirmation bounded-loss, no difference-of-differences)
- E8 champion confirmed efficiency >= 2x single confirmed efficiency
- E9 CORRECTED: champion confirmed efficiency >= champion-shuffled
  confirmed efficiency + 0.003
- E10 confirmed final gap >= 0.02 and gate never inflates
