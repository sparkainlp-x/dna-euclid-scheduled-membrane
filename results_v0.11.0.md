<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.11.0 — ROC / CI / ratchet-vs-artifact (prereg frozen first)
**8/10 primary + 8/10 robustness, 192/arm fresh seeds, tests 17/17.**
Toy/metaphor only. R1/R9 FAILs kept forever.
- AUC gate 0.581/0.589, AUC confirmed-efficiency 0.595/0.584.
  **R1 FAIL both**: efficiency AUC does NOT beat gate AUC by 0.05;
  unpaired distributions overlap heavily (shuffled SD 0.028 vs champion
  0.018/0.016). Separation is paired, not unpaired.
- Joint ROC: gate TP 0.948/0.969 FP 0.786/0.792; joint eff>=0.055
  TP 0.635/0.635 FP 0.500/0.526; joint eff>=0.0601 TP 0.516/0.484
  FP 0.380/0.385. Two-stage filter trades recall for FP, as reviewer said.
- Margin champion-shuffled +0.0103/+0.0105, paired bootstrap 95% CI
  [0.0069,0.0138]/[0.0075,0.0137], relative +21.1%/+21.5%,
  paired win rate 0.646/0.625. Margin real paired; multiple comparisons
  across versions disclosed — CI is per-version, not family-wise.
- Decay exists, not absorbing: flip30 dip 0.495/0.500 recovery 1.000;
  common-mode dip 1.000 recovery 0.753/0.769 final 0.569 vs control
  0.645; carrier removal dip 0.863/0.914 recovery 0.280/0.210 final
  0.520/0.514; control dip 0.000; noise sigma1 dip 0.000/0.005.
  Ratchet re-locks under carriers; remove carriers and it decays.
- **R9 FAIL both**: cryst-decrease step fraction 0.329/0.324 > 0.20 bar —
  trajectory is NOT monotone; zero dip-after-event is lock-in under
  continued carrier pinning, not a monotone update artifact.
- Shuffled joint-passers (n=96/101) vs failers: latency 8.34/8.32 vs
  11.41/11.53, cryst 0.624/0.622 vs 0.578/0.576, actual carrier
  fraction 0.186/0.187 vs 0.172/0.174, weak coverage 0.181/0.185 vs
  0.175/0.175, asymmetry ~equal. Passers are luckier-carrier seeds.
- Hard-threshold answer: 0.0601 appears NOWHERE in test_euclid.py
  (16 tests at v0.10, now 17). Tests assert only inequalities
  (confirmed<=unconfirmed; confirmed>0 iff event and cryst>0.5;
  event definition/duration/re-entry). 0.0601 was a measured mean,
  and S10 bar was margin >=0.003 vs shuffled, not a hard 0.0601 gate.
Law (toy): **paired margin strong, unpaired AUC weak; gate+efficiency
trades recall for false positives; lock-in needs carriers, decay is
real under shock/removal; shuffled passers are carrier-lucky seeds.**
