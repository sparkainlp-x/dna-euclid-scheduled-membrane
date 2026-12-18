<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# dna-euclid-scheduled-membrane
Classical toy simulation only. **No DNA chemistry, genetics, or life claim.**
"DNA" = weak-site pattern law from dna-fecundity-membrane; "Euclid" = neighbourhood
geometry (disk radius / metric kernels); "pre-programmed scheduled patterns" =
timed target-pattern sequence (halves -> wide -> medium -> hybrid fine/coarse final),
carriers (f=0.11) pinned to current scheduled target, signal diffuses locally.
Weak sites = same-bit 4-neighbours <=2 in final pattern (45.8%), beta 1.1 vs 1.8.

## Measured
v0.1.0 **8/8 primary + 8/8 robustness** (48/arm, fresh seeds, prereg frozen first):
cross 0.565 > euclid_r1 0.543 > r2 0.535 > euclid r3 0.521; scheduled 0.521 >
random_order 0.508, abrupt 0.507, shuffled null 0.488; weak repair 0.539 >
random repair 0.521; carriers 0.521 > f0 0.468; static_final 0.528 >= scheduled.
v0.2.0 **6/6 + 6/6**: coarse cross 0.820 vs euclid 0.669 (penalty 0.151);
fine cross 0.358 vs euclid 0.319 (penalty 0.039); cross scheduled-random +0.013;
weak repair cross +0.023; static cross 0.594 > scheduled 0.566.

## Law (toy)
**Locality beats Euclidean radius; pre-programmed order beats random/abrupt/shuffled,
but direct final pattern beats the schedule; weak repair beats random.**
No scale-matching optimum: large radius hurts coarse patterns most — over-diffusion
destroys spatial information (echoes joint-membrane-observer flood law).
Schedule is a scaffold, not a shortcut: ordering helps vs disorder, time on final helps more.

## Honest limits
Percentages this testbed only (24x24, tanh majority, structural weak sites).
Metaphor only; no claim about DNA, cells, brains, nature, or real scheduling systems.
v0.3.0 competing schedule programs **7/8 primary + 6/8 robustness** (48/arm, tests 8/8):
champion efficiency 0.0609/0.0605 vs single scheduled 0.0228/0.0272, static 0.0366/0.0383,
gen0 best 0.0348/0.0399; diversity preserved unique 1.000 vs plain 0.500/0.708 at no
efficiency cost; weak repair +0.012/+0.011, cross-euclid +0.030/+0.031.
FAILs kept: G3 shuffled-target null nearly matches champion (+0.006/+0.001 vs bar 0.02) —
intermediate content barely matters once early dwell is minimised; G8 robustness dose
2.16 > 2.11 bar. **Efficiency is allocation (minimise early dwell, maximise carriers),
not order content; schedule is scaffold, dose is the lever.**
Files: euclid.py, run_v010.py, run_v020.py, run_v030.py, prereg/results v0.1.0-v0.3.0, test_euclid.py, LICENSE.
