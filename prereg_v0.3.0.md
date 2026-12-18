<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.3.0 — competing schedule programs for fecundity efficiency (frozen before measuring)
Classical toy only. No DNA chemistry/genetics/life claim. "Fecundity" = crystallized
survivor fraction above viability floor 0.50; efficiency = max(0, cryst-0.50)/dose,
dose = carrier fraction f x total dwell steps (carrier-steps per site).
Pilot seeds 1-32 + pilot evolution bases 5000/7000 used only to fix design, not scored.
Program gene: stage order = permutation of [0,1,2] then final 3 (genuine schedule,
all stages visited), dwell per stage 2..12, f in {0.05,0.07,0.09,0.11,0.14,0.18}.
Competition: population 24, 8 generations, tournament size 3, 2 elites, crossover,
mutation; fitness on 4 rotating replica seeds/generation; champion = best of final
population re-validated on 16 separate seeds. Plain arm: truncation parents top 25%.
Diversity-preserved arm: tournament parents + higher mutation + duplicate rejection.
Primary evolution base 500000, evaluation 510000-510047 (48/arm, fresh, paired).
Robustness evolution base 600000, evaluation 610000-610047. Controls evaluated same seeds:
single scheduled (0,1,2,3 dwell 6,6,6,6 f=0.11), static final (3,3,3,3 dwell 6s f=0.11),
shuffled-target null (champion program, intermediate targets shuffled),
gen0 best unevolved program (validated same way), champion under euclid metric,
champion + weak repair vs champion + random (sham, strong-site) repair.
- G1 champion efficiency - single scheduled >= 0.02
- G2 champion efficiency - static final >= 0.01
- G3 champion efficiency - shuffled-target null >= 0.02
- G4 champion efficiency - gen0 best unevolved >= 0.01 (evolution, not selection only)
- G5 diversity-preserved final unique fraction - plain >= 0.05 AND preserved champion
  efficiency >= plain champion efficiency - 0.01
- G6 champion+weak repair efficiency - champion+random repair >= 0.008
- G7 champion cross efficiency - champion euclid efficiency >= 0.015
- G8 champion cryst >= 0.58 AND champion dose <= 0.8 x single-scheduled dose
FAILs kept. Bars never moved; corrected claims need new prereg + fresh seeds.
