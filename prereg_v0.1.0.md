<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.1.0 — DNA-Euclid scheduled patterns (frozen before measuring)
Classical toy only. No DNA chemistry/genetics/life claim. Euclid = neighbourhood geometry.
Pilot seeds 1-32 used only to fix parameters (f=0.11, steps_per=6, hybrid final pattern,
weak=same-bit 4-neighbours <=2, weak beta 1.1 vs 1.8); pilot not scored.
Primary seeds 10000-10047, robustness 20000-20047, 48/arm, paired seeds.
Metric cryst = fraction sign matches final target and |x|>0.5.
- E1 locality: cross - euclid(r3) >= 0.02
- E2 radius ordering: cross >= euclid_r1 >= euclid_r2 >= euclid(r3), each step >= -0.005
- E3 scheduled - random_order >= 0.01 (euclid)
- E4 scheduled - abrupt >= 0.01 (euclid)
- E5 scheduled - shuffled_target >= 0.02 (euclid, null control)
- E6 weak repair - random repair (dose-matched count) >= 0.01 (euclid)
- E7 carriers f0.11 - f0 >= 0.03 (euclid scheduled)
- E8 static_final >= scheduled - 0.01 (pre-programming does not beat direct final)
FAILs kept. Bars never moved; corrected claims need new prereg + fresh seeds.
