<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.4.0 — symmetry tracking + corrected G3/G8 laws (frozen before measuring)
Classical toy only. No DNA chemistry/genetics/life claim. Symmetry = measurable
structure of patterns/state/carriers/schedule-population in this testbed only.
Pilot (design only, not scored): tracked runs seeds 1000-1047, population history
bases 5000/7000/9000. v0.3.0 FAILs G3/G8 stay FAIL forever; H5/H6 are corrected
claims with new bars, not moved bars.
Definitions: refl(x) = mean(x*fliplr(x))/mean(x^2) (reflection symmetry of state;
-1 = perfect antisymmetry, +1 = perfect symmetry). trans2(x) likewise for
2-site horizontal translation. order = mean|x|. overlap = mean(x*FINAL).
Carrier half-asymmetry = |carrier fraction left half - right half|.
Schedule dwell-symmetry of a program = 1 - std(dwell)/mean(dwell), tracked per
generation (reported, no claim). Population history tracked every generation:
mean early dwell (stages 0-2), mean final dwell, mean f, unique fraction,
mean dwell-symmetry, modal stage-order share. Breaking generation = first
generation with mean early dwell <= 9.
Design: plain evolution as v0.3.0 (pop 24, 8 gens). Primary evolution base
700000, evaluation 710000-710047 (48/arm, fresh, paired). Robustness base
800000, evaluation 810000-810047. Arms: champion, champion shuffled-target,
single scheduled ((0,1,2,3),(6,6,6,6),0.11), single shuffled-target, static
final, gen0 best. Tracked trajectory per step for champion/shuffled/single.
- H1 pattern symmetry: intermediate patterns 0,1,2 refl_corr == -1 each AND
  |final pattern refl_corr| <= 0.05 (final pattern breaks reflection antisymmetry)
- H2 antisymmetry imposed then erased: champion mean refl at end of intermediate
  stages <= -0.30 AND champion-shuffled refl there <= -0.30 (shuffled stays >= ~0)
- H3 symmetry-breaking crossing: champion final refl >= 0.05 AND final refl minus
  intermediate-end refl >= 0.40
- H4 order/overlap timing: champion final order >= 0.65 AND final overlap >= 0.30
  AND |overlap at intermediate end| <= 0.08 (overlap appears only in final stage)
- H5 G3 corrected (content erasure interaction): champion efficiency minus
  shuffled efficiency <= 0.015 (content barely matters at champion) AND
  (single cryst - single-shuffled cryst) - (champion cryst - champion-shuffled
  cryst) >= 0.003 (content matters more at long dwell than at champion)
- H6 G8 corrected (efficiency, not absolute dose cap): champion cryst >= 0.58 AND
  champion dose <= single-scheduled dose AND champion efficiency >= 2x single
  efficiency
- H7 population symmetry breaking: mean early dwell gen8 <= gen0 - 5 AND mean
  carrier fraction f gen8 >= gen0 + 0.04
- H8 breaking point is early: breaking generation (mean early dwell <= 9) <= 3
- H9 carrier placement symmetry is null, allocation is not: |corr(carrier
  half-asymmetry, cryst)| <= 0.35 across 48 champion seeds AND
  corr(actual carrier fraction, cryst) >= 0.25
- H10 translation symmetry imposed: champion trans2 at intermediate end >= 0.30
  AND champion trans2 minus shuffled trans2 there >= 0.05
FAILs kept. Bars never moved; corrected claims need new prereg + fresh seeds.
