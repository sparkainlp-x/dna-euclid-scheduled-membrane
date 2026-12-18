<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.12.0 — corrected ROC/ratchet laws (prereg frozen first)
**10/10 primary + 10/10 robustness (100%), 192/arm fresh seeds,
tests 17/17, reproduction byte-identical md5 894e18ee…**
Toy/metaphor only. v0.11 R1/R9 FAILs stay FAIL forever.
- AUC gate 0.594/0.578, AUC eff 0.620/0.608 (diff 0.026/0.030):
  unpaired separation weak, paired margin +0.0126/+0.0110,
  bootstrap 95% CI [0.0087,0.0164]/[0.0076,0.0147], relative
  +27.3%/+23.0%, paired win 0.641/0.672. Champ eff 0.0587/0.0590
  (SD 0.018/0.019) vs shuffled 0.0461/0.0479 (SD 0.028/0.027).
- Joint ROC eff>=0.055: TP 0.651/0.656 FP 0.500/0.484;
  eff>=0.0601: TP 0.542/0.563 FP 0.380/0.401. Filter trades
  recall for FP; 0.0601 is not a clean separator.
- Decay: flip30 dip 0.497/0.442 recovery 1.000; common-mode dip
  1.000 recovery 0.740/0.718; carrier removal dip 0.890/~0.91
  recovery 0.221/~0.21 final 0.517 vs control 0.642; control dip 0.
- Cryst-decrease step fraction 0.315/~0.32: non-monotone trajectory,
  lock-in is carrier pinning, not absorbing update.
- Shuffled passers latency 8.29/8.24 vs failers 11.88/11.37,
  carrier fraction 0.185/0.188 vs 0.172/0.173: carrier-lucky seeds.
Law (toy): **paired margin strong, unpaired AUC weak; two-stage
filter trades recall for FP; ratchet needs carriers and decays
without them; shuffled passers are carrier-lucky, not content-clean.**
