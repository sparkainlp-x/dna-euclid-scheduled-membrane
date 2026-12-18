<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.13.0 — recovery-ceiling distribution audit (frozen BEFORE measuring)
Toy/metaphor only, no DNA claim. Old FAILs stay FAIL forever.
Reviewer audit of v0.11/v0.12 carrier-removal recovery 0.280/0.210:
is seed-level post-removal final cryst bimodal (collapse vs holdout)
or a tight band straddling the 0.55 gate? Plus README gate-honesty:
paired separation explicit, no hard 0.0601 cutoff inference.
Arms: champion ((0,1,2,3),(2,2,2,4),f=0.18), 192/arm fresh seeds
primary 3400000-3400191, robustness 3500000-3500191. Same run_decay
carrier_removal (10 steps, no pinning/broadcast) and control arms.
Population: pre-shock event runs only (recovery denominator, as v0.11).
Per seed: final cryst, recovered = final>=0.55, collapse = final<0.50,
middle = 0.50<=final<0.55, holdout = final>=0.55 (=recovered).
Distribution: histogram bins [0,.40,.45,.50,.525,.55,.575,.60,1],
quantiles 5/10/25/50/75/90/95, mean/SD/IQR, bimodality coefficient
BC=(skew^2+1)/kurtosis (BC>0.555 suggests bimodal), 1- vs
2-component Gaussian mixture (EM, deterministic init at quartiles)
BIC comparison. Predictors: pre_cryst, actual carrier fraction,
weak-site carrier coverage vs final cryst (Pearson corr) and
recovered-vs-collapse means.
Claims (both seed sets):
- T1 recovery rate in [0.15,0.45] (ceiling replicates, not 0 or 1)
- T2 carrier-removal final mean in [0.47,0.57] AND <= control-0.05
- T3 final SD <= 0.08 (no extreme split)
- T4 final IQR <= 0.10 (tight band)
- T5 bimodality coefficient BC <= 0.555 (unimodal-leaning)
- T6 2-comp GMM BIC >= 1-comp BIC-10 (mixture not decisively better)
- T7 middle band [0.50,0.55) fraction >= 0.20 (gate straddle exists)
- T8 collapse fraction >= 0.15 AND holdout fraction >= 0.15
- T9 corr(pre_cryst, final) >= 0.30 (pre-shock strength predicts)
- T10 corr(weak_coverage, final) >= 0.10 (carrier placement predicts)
README wording (same commit): paired separation stated explicitly;
0.0601 = measured mean, NOT a hard cutoff; unpaired AUC weak;
arbitrary unlabeled runs are NOT separated by 0.0601.
