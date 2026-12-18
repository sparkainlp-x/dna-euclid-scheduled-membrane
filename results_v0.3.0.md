<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.3.0 — competing schedule programs (prereg frozen first)
**7/8 primary + 6/8 robustness, 48/arm fresh evaluation seeds, tests 8/8.**
Toy/metaphor only, no DNA/genetics/life claim. Efficiency = max(0,cryst-0.50)/dose,
dose = f x total dwell. See results_v0.3.0.json for full arms.

Primary champion ((0,2,1,3),(2,2,2,4),f=0.18): cryst 0.610, efficiency 0.0609.
Robustness champion ((0,1,2,3),(2,2,2,6),f=0.18): cryst 0.631, efficiency 0.0605.
- G1 PASS champion - single scheduled efficiency +0.038 / +0.033 (bar 0.02)
- G2 PASS champion - static final +0.024 / +0.022 (bar 0.01)
- G3 FAIL both: champion - shuffled-target null only +0.006 / +0.001 (bar 0.02).
  Once competition minimises early dwell, intermediate pattern content barely matters;
  efficiency comes from dose allocation + carrier fraction, not schedule content.
- G4 PASS champion - gen0 best unevolved +0.026 / +0.021 (bar 0.01): evolution, not selection only.
- G5 PASS diversity preserved unique 1.000 vs plain 0.500 / 0.708, preserved champion
  efficiency equal / higher (0.0609 / 0.0634): diversity kept at no efficiency cost here.
- G6 PASS weak repair - random (sham) repair +0.012 / +0.011 (bar 0.008)
- G7 PASS cross - euclid champion +0.030 / +0.031 (bar 0.015): locality still wins.
- G8 PASS primary (cryst 0.610, dose 1.80 <= 2.11) / FAIL robustness dose 2.16 > 2.11
  despite cryst 0.631. FAIL kept.

Law (toy): **competing schedule programs evolve to minimise early dwell and maximise
carriers — efficiency is allocation, not order content; diversity preservation is free
here; weak repair and locality still pay.** Schedule content is scaffold; dose is the lever.
