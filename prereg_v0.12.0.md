<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.12.0 — corrected ROC/ratchet laws (frozen BEFORE measuring)
Toy/metaphor only. v0.11 R1/R9 FAILs stay FAIL forever.
Same arms/methods as prereg_v0.11.0, 192/arm fresh seeds:
primary 3200000-3200191, robustness 3300000-3300191.
R2-R8, R10 bars unchanged. Corrected claims:
- R1 CORRECTED paired-not-unpaired: |AUC(eff)-AUC(gate)|<=0.03 AND
  paired bootstrap CI lower>0.003 (separation lives in pairing)
- R9 CORRECTED non-monotone lock-in: cryst-decrease step fraction
  >=0.20 AND common-mode final differs from control by >=0.02
  (zero dip is carrier-pinned lock-in, not monotone absorbing update)
