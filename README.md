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
v0.4.0 symmetry tracking **9/10 primary + 8/10 robustness** (tests 11/11):
intermediate patterns reflection-antisymmetric (refl_corr -1), final breaks
it (0.0); state refl -0.42/-0.45 at intermediate end -> +0.16/+0.13 final;
overlap only in final stage; G3/G8 corrected laws hold (content erasure
interaction +0.013/+0.008 cryst; efficiency >=2x single at lower dose).
FAILs kept: H8 robustness breaking generation 4>3; H10 trans2 stage-specific,
below shuffled. v0.5.0 corrected symmetry laws **10/10 + 10/10 (100%)** fresh
seeds: breaking generation 3/3, early-dwell gen4/gen0 0.511/0.527, trans2
peak 0.711/0.708 decaying to 0.090/0.087, carrier placement symmetry null
(corr +0.068/+0.139) vs allocation corr +0.433/+0.614.
**Reflection antisymmetry universal, translation symmetry stage-specific;
competition breaks population symmetry early; allocation, not placement
symmetry, is the lever.**
Files add: run_v040.py, run_v050.py, prereg/results v0.4.0-v0.5.0.
v0.6.0 outside-review stress tests **10/10 primary + 9/10 robustness**
(tests 13/13): shuffle/reverse/drop schedule does not break champion
(drop dose->final 0.650/0.644 > champion 0.610/0.611); reflection
equivariance exact per seed (max diff 0.0); transpose diff 0.001;
order-permutation range 0.019/0.022 vs allocation gain +0.075 — no
efficiency-formula leakage. FAIL kept: K9 robustness content-interaction
+0.003 < 0.005 bar. Files add: run_v060.py, prereg/results v0.6.0.
v0.7.0 crystallize event in fecundity confirmation **9/10 + 9/10**
(tests 15/15): event = cryst>=0.55 sustained 2 steps, fecundity counts
only if event occurs. Champion event rate 0.938/0.979 latency 8.65/8.33
confirmed efficiency 0.0602/0.0626 vs single 0.583/0.604, 24.92/24.85,
0.0191/0.0191; drop rate 1.000 latency 2.35; alloc-low 0.146/0.104;
no-carrier 0.000. FAILs kept: E7 primary event interaction +0.021<0.08;
E9 robustness confirmed-efficiency gap +0.0058<0.008.
v0.8.0 corrected event laws **10/10 + 10/10 (100%)**, 96/arm fresh seeds:
champion rate 0.958/0.948, single 0.646/0.562, single shuffle drop
0.292/0.281 vs champion drop 0.167/0.208, confirmed-efficiency gap
+0.0114/+0.0144. **Fecundity is confirmed by the crystallize event;
allocation gates confirmation; content loss bounded for champion,
severe for long-dwell single.** Files add: run_v070.py, run_v080.py,
prereg/results v0.7.0-v0.8.0.
v0.9.0 event boundary stress **8/10 + 9/10** (tests 16/16): theta sweep
0.53:1.000/0.990 -> 0.57:0.771/0.802 -> 0.60:0.292/0.396, S1 FAIL both
(boundary sharp); duration dur2-dur3 0.229 primary S2 FAIL; dip/re-entry
0.000, locked 1.000; carrier sweep f0.11 0.083/0.167 -> f0.18 0.927/0.896;
allocation gain anti-Goodhart (permuted null +0.004/+0.005, bottom-half
+0.079/+0.084, corr -0.58/-0.59); champion-shuffled sneaks past gate
0.781/0.729, confirmed efficiency separates. v0.10.0 corrected boundary
laws **10/10 + 10/10 (100%)** fresh seeds. **Locked once fired, sharp
gate boundary, steep carrier threshold, anti-Goodhart allocation.**
Files add: run_v090.py, run_v0100.py, prereg/results v0.9.0-v0.10.0.
v0.11.0 reviewer stress ROC/CI/ratchet **8/10 + 8/10** (192/arm, tests
17/17): AUC gate 0.581/0.589 vs AUC eff 0.595/0.584 (R1 FAIL both —
unpaired separation weak); joint eff>=0.055 TP 0.635 FP 0.500/0.526,
eff>=0.0601 TP 0.516/0.484 FP 0.380/0.385; paired margin
+0.0103/+0.0105 CI [0.0069,0.0138]/[0.0075,0.0137] relative +21%;
decay real (flip30 dip 0.495 recovery 1.000; common-mode dip 1.000;
carrier removal dip 0.863/0.914 final 0.520/0.514 vs control 0.645);
cryst-decrease steps 0.329/0.324 (R9 FAIL — not monotone); shuffled
passers carrier-lucky (carrier frac 0.186/0.187 vs 0.172/0.174).
0.0601 is a measured mean, nowhere in tests; S10 bar was margin>=0.003.
v0.12.0 corrected **10/10 + 10/10 (100%)** fresh seeds. **Paired margin
strong, unpaired AUC weak; two-stage filter trades recall for FP;
ratchet needs carriers, decays without them.** Files add:
run_v0110.py, run_v0120.py, prereg/results v0.11.0-v0.12.0.
v0.13.0 recovery-distribution audit **9/10 + 9/10** (192/arm, tests
18/18): post-carrier-removal final cryst is a **tight unimodal band
straddling the 0.55 gate, not bimodal collapse-vs-holdout** — mean
0.519/0.522, SD 0.042/0.044, IQR 0.052/0.057, collapse 0.361/0.331,
middle [0.50,0.55) 0.422/0.431 (largest group), recovered
0.217/0.238; bimodality coefficient 0.361/0.427 <= 0.555, GMM BIC
1-comp wins or ties. corr(pre_cryst,final) +0.653/+0.668. FAIL kept:
T10 weak-site coverage corr -0.088/-0.001 — placement predicts
nothing after removal. v0.14.0 corrected **10/10 + 10/10 (100%)**
fresh seeds: recovery 0.278/0.242, middle 0.389/0.444, BC
0.431/0.357, corr(carrier fraction,final) +0.224/+0.205 with weak
coverage null. **The 0.28 recovery ceiling is a gate-crossing
fraction of one band centred just under 0.55; pre-shock strength
first, carrier count second, weak placement never.**
**Gate honesty (paired, not unpaired): champion-vs-shuffled
separation is a same-seed paired margin (+21%, bootstrap CI
[0.0069,0.0138]); unpaired AUC is weak (0.58-0.60) and distributions
overlap heavily. 0.0601 is a measured mean confirmed efficiency,
NOT a hard cutoff — it does not separate arbitrary unlabeled runs,
and no test asserts it.** Files add: run_v0130.py, run_v0140.py,
prereg/results v0.13.0-v0.14.0.

## Band-straddling guard (reviewer audit, 2026-12-18)
Post-removal band mean 0.519 SD 0.042 straddles gate 0.55; roughly a quarter sits above 0.55 on Gaussian tails alone. Headline claim is decay + paired contrast, NOT "below-gate collapse". Paired separation explicit; 0.0601 measured mean, not hard cutoff.
Most scrutinize first: G3 v0.3 shuffled-target FAIL (+0.006/+0.001 vs 0.02 bar) and R1 unpaired AUC FAIL (0.58-0.60) — both kept forever.

## Notebook
`gravity_membrane_notebook.ipynb` (+ runnable `gravity_membrane_notebook.py`,
same cells): crystallize event, carrier-removal decay, "gravity" as
common-mode bias sweep err=(1-f)B, tight-band distribution, paired margin
bootstrap. Classical toy only; **no real-gravity claim** — gravity here is
a common-mode pull metaphor. Verified executes end to end.
