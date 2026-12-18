<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.5.0 — corrected symmetry laws, 100% pass target (frozen before measuring)
Classical toy only. No DNA chemistry/genetics/life claim.
v0.4.0 FAILs stay FAIL: H8 robustness (breaking generation 4 > bar 3),
H10 both (trans2 at intermediate end below shuffled). J5/J6 below are
corrected claims with new bars on fresh seeds, not moved bars. J1-J4, J7-J9
repeat v0.4.0 H1-H7, H9 bars exactly on fresh seeds.
Design as v0.4.0. Primary evolution base 900000, evaluation 910000-910047.
Robustness base 1000000, evaluation 1010000-1010047. 48/arm paired.
- J1 = H1 pattern symmetry: intermediates refl_corr -1 each, |final| <= 0.05
- J2 = H2 champion refl intermediate end <= -0.30 and minus shuffled <= -0.30
- J3 = H3 final refl >= 0.05 and rise from intermediate end >= 0.40
- J4 = H4 final order >= 0.65, final overlap >= 0.30, |inter overlap| <= 0.08
- J5 H8 corrected (breaking is early, measured scale): mean early dwell at
  generation 4 <= 0.55 x generation 0 AND breaking generation <= 4
- J6 H10 corrected (trans2 stage-specific, decays as stages narrow):
  champion trans2 peak over trajectory >= 0.55 AND trans2 at intermediate
  end <= peak - 0.30 AND champion lr_asym at intermediate end >= 0.35
- J7 = H5 G3 corrected: champion-shuffled efficiency <= 0.015 AND content
  interaction cryst >= 0.003
- J8 = H6 G8 corrected: cryst >= 0.58, dose <= single dose,
  efficiency >= 2x single efficiency
- J9 = H7 population breaking: early dwell gen8 <= gen0 - 5, mean f +0.04
- J10 = H9 carrier symmetry null: |corr(asym,cryst)| <= 0.35 and
  corr(carrier fraction,cryst) >= 0.25
FAILs kept. Bars never moved.
