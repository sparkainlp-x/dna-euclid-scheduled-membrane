<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.5.0 — corrected symmetry laws (prereg frozen first)
**10/10 primary + 10/10 robustness, 48/arm fresh seeds, tests 11/11.**
Toy/metaphor only, no DNA/genetics/life claim. v0.4.0 FAILs (H8 robustness,
H10 both) and v0.3.0 FAILs (G3, G8) stay FAIL forever; J5-J8 are corrected
claims. Champions ((0,1,2,3),(2,2,2,4),0.18) cryst 0.614 eff 0.0633 /
((0,1,2,3),(2,2,2,5),0.18) cryst 0.619 eff 0.0600.
- J1 PASS intermediates refl_corr -1 each, final 0.0.
- J2 PASS refl intermediate end -0.421/-0.435, shuffled +0.142/+0.136.
- J3 PASS final refl +0.135/+0.158, rise +0.556/+0.593.
- J4 PASS order 0.772/0.774, overlap final 0.414/0.423, inter 0.020/0.023.
- J5 PASS H8 corrected: early-dwell gen4/gen0 ratio 0.511/0.527 (<=0.55),
  breaking generation 3/3 (<=4).
- J6 PASS H10 corrected: trans2 peak 0.711/0.708, decays to 0.090/0.087 at
  intermediate end, lr_asym there 0.489/0.471. Trans2 stage-specific.
- J7 PASS G3 corrected: content eff diff +0.007/+0.004 (<=0.015),
  interaction cryst +0.011/+0.021 (>=0.003).
- J8 PASS G8 corrected: cryst>=0.58, dose 1.80/1.98 <= 2.64,
  efficiency >=2x single (0.0633 vs 0.0252; 0.0600 vs 0.0250).
- J9 PASS early dwell 14.75->6.58 / 14.08->6.62, mean f 0.092->0.177 /
  0.105->0.180.
- J10 PASS corr(asym,cryst) +0.068/+0.139, corr(carrier frac,cryst)
  +0.433/+0.614.
Law (toy): **reflection antisymmetry is the schedule's universal symmetry,
imposed in intermediates and broken by the final pattern; translation
symmetry is stage-specific and decays; competition breaks population
symmetry by generation ~3-4 (dwell collapse, carrier rise); carrier
placement symmetry is null, allocation is the lever.**
