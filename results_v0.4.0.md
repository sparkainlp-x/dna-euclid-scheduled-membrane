<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.4.0 — symmetry tracking (prereg frozen first)
**9/10 primary + 8/10 robustness, 48/arm fresh seeds, tests 11/11.**
Toy/metaphor only, no DNA/genetics/life claim. Champion both sets
((0,1,2,3),(2,2,2,4),f=0.18): cryst 0.609/0.609, efficiency 0.0608/0.0607.
Note: first run exposed an off-by-one in the inter_end snapshot index
(pointed at first final-stage step); fixed in code+test, bars untouched,
re-run on same seeds. Numbers below are the corrected-index run.
- H1 PASS intermediate patterns refl_corr -1 each; final pattern refl_corr 0.0.
- H2 PASS champion refl at intermediate end -0.420/-0.447 (bar <=-0.30);
  shuffled +0.149/+0.130. Antisymmetry is imposed by schedule content.
- H3 PASS final refl +0.162/+0.126; rise +0.581/+0.573 (bar >=0.40).
  Symmetry-breaking crossing happens in the final stage.
- H4 PASS final order 0.768/0.770, final overlap 0.415/0.407,
  |intermediate overlap| 0.027/0.014. Overlap appears only in final stage.
- H5 PASS G3 corrected: champion-shuffled efficiency +0.004/+0.005
  (<=0.015, content barely matters at champion) AND content interaction
  cryst +0.013/+0.008 (>=0.003, content matters more at long dwell).
- H6 PASS G8 corrected: cryst 0.609>=0.58, dose 1.80<=2.64 single dose,
  efficiency 0.0608>=2x single 0.0272 (robust 0.0607 vs 2x0.0221).
- H7 PASS early dwell gen0->gen8 15.5->6.67 / 16.5->6.46; mean f
  0.107->0.175 / 0.111->0.177. Population symmetry breaking.
- H8 PASS primary breaking generation 3 / FAIL robustness generation 4
  (bar <=3). FAIL kept.
- H9 PASS corr(carrier half-asymmetry,cryst) +0.024/+0.107 (|.|<=0.35);
  corr(carrier fraction,cryst) +0.474/+0.354 (>=0.25).
  Placement symmetry null; allocation matters.
- H10 FAIL both: champion trans2 at intermediate end 0.088/0.092
  (<0.30 bar, below shuffled 0.302/0.312). Translation symmetry is
  stage-specific: champion ends intermediates on medium stripes
  (pattern trans2 -0.333), so state trans2 decays from 0.706 peak.
  Reflection antisymmetry is universal across intermediates; trans2 is not.
Law (toy): **schedule imposes reflection antisymmetry, final pattern breaks
it; competition breaks population symmetry early (dwell collapse, carrier
rise); content erasure and efficiency-not-dose corrected laws hold.**
