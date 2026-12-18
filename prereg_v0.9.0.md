<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.9.0 — crystallize-event boundary stress (frozen before measuring)
Reviewer questions on v0.8.0. Toy/metaphor only, no DNA claim.
Verified from code: sustained = cryst(t)>=0.55 AND cryst(t+1)>=0.55,
i.e. 2 consecutive steps (euclid.crystallize_event). Old FAILs stay FAIL:
v0.3 G3, v0.6 K9 robustness, v0.7 E7-primary/E9-robustness.
Fresh seeds, 96/arm: primary 1800000-1800095, robustness 1900000-1900095.
Arms (cross): champion ((0,1,2,3),(2,2,2,4),0.18), champion shuffled,
single ((0,1,2,3),(6,6,6,6),0.11), single shuffled, alloc-low
champion dwell f=0.11, no-carrier f=0, carrier sweep champion dwell
f in {0,0.05,0.09,0.11,0.14,0.18}. Trajectories from run_event.

Definitions: event(theta,dur) = first run of dur consecutive cryst>=theta.
Re-entry: after first event (0.55,2), a later step <0.55 (dip), and a
subsequent step >=0.55 (re-entry). Locked = event seed final cryst>=0.55.
Allocation gain per seed = champion cryst - alloc-low cryst (paired seeds).
Permuted allocation: within each seed pair, swap champion/alloc-low labels
with prob 1/2 (rng 424242), recompute mean gain (label-permutation null).
Seed-stratified: split seeds by alloc-low cryst median; gain in bottom half.

## Claims (both seed sets)
- S1 threshold sweep champion event rate monotone nonincreasing over
  theta {0.50,0.53,0.55,0.57,0.60} (tol 0.001), and |rate(0.53)-rate(0.57)|<=0.15
  (no cliff hidden at 0.54-0.56 boundary)
- S2 duration champion rate monotone nonincreasing dur {1,2,3,5};
  rate(dur2)-rate(dur3)<=0.15; rate(dur5)<=rate(dur2)-0.20
  (5-step sustain is horizon-censored at T=10, disclosed)
- S3 re-entry: champion event seeds dip-after-event fraction <=0.25
- S4 locked: champion event seeds final>=0.55 fraction >=0.90
- S5 carrier sweep rates monotone nondecreasing in f (tol 0.03 per step)
  and rate(f=0.18)-rate(f=0.09)>=0.40
- S6 carrier attribution: rate(f=0)=0 exactly in sweep and
  rate(f=0.11)<=0.35 while rate(f=0.18)>=0.85 (threshold between)
- S7 Goodhart paired: mean allocation gain >=0.05 cryst and
  champion event rate - alloc-low event rate >=0.50 (paired seeds)
- S8 Goodhart null/stratified: |permuted mean gain|<=0.03 and
  bottom-half-baseline allocation gain >=0.03
  (gain not only on seeds already spiking)
- S9 old FAIL arms sneak past gate but bounded: champion-shuffled
  event rate >=0.50 AND <= champion rate - 0.10;
  single-shuffled rate <= single rate - 0.15
- S10 old FAIL arms confirmed efficiency: champion-shuffled conf eff
  <= champion conf eff - 0.003 and no-carrier rate = 0
