<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.10.0 — corrected boundary laws (frozen before measuring)
Toy/metaphor only. v0.9 S1 (both) / S2-primary FAILs stay FAIL forever.
Same arms/definitions as prereg_v0.9.0, 96/arm fresh seeds:
primary 2000000-2000095, robustness 2100000-2100095.
Corrected claims replace only S1/S2 forms; S3-S10 bars unchanged.
- S1 CORRECTED sharp boundary: theta rates monotone nonincreasing,
  rate(0.53)-rate(0.57)>=0.10 AND rate(0.57)-rate(0.60)>=0.20
  (cliff is at/above the gate, disclosed not hidden)
- S2 CORRECTED duration matters: duration rates monotone,
  rate(dur2)-rate(dur3)>=0.05 AND rate(dur5)<=0.05
  (5-step sustain horizon-censored at T=10)
- S3 dip-after-event fraction <=0.25
- S4 locked final>=0.55 fraction >=0.90
- S5 carrier sweep monotone (tol 0.03), rate(0.18)-rate(0.09)>=0.40
- S6 rate(f=0)=0, rate(0.11)<=0.35, rate(0.18)>=0.85
- S7 paired allocation gain >=0.05, event gap >=0.50
- S8 |permuted gain|<=0.03, bottom-half gain >=0.03
- S9 champion-shuffled rate >=0.50 and <=champion-0.10;
  single-shuffled <=single-0.15
- S10 champion-shuffled conf eff <=champion-0.003, no-carrier rate=0
