<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.7.0 — crystallize event in fecundity confirmation (frozen before measuring)
Jean: "Redo for 9/10 pass. Make crystallize event in fecundity confirmation."
Toy/metaphor only, no DNA claim. Old FAILs stay: K9 v0.6 robustness
interaction +0.003 < 0.005 bar remains FAIL forever; E7 is its corrected
event-level form, new bar, fresh seeds.
Pilot (unscored, seeds 900000-900047) chose event definition only.

## Event definition
Per step t=1..T record cryst(t) = fraction sign==FINAL and |x|>0.5.
CRYSTALLIZE EVENT: cryst(t)>=0.55 AND cryst(t+1)>=0.55 (sustained crossing).
Event rate = fraction of seeds with >=1 event. Latency = first event t;
censored latency = T+5 if no event (mean over seeds).
FECUNDITY CONFIRMATION: a seed's fecundity counts only if its crystallize
event occurs. Confirmed efficiency per seed =
1[event] * max(0, cryst_final-0.50)/dose, dose=f*sum(dwell); arm = mean.
Unconfirmed efficiency = same without the 1[event] gate (comparison only).

Arms (cross metric): champion ((0,1,2,3),(2,2,2,4),0.18), champion
shuffled intermediates, single ((0,1,2,3),(6,6,6,6),0.11), single shuffled,
drop dose->final ((3,),(10,),0.18), alloc-low champion dwell f=0.11,
no-carrier f=0. 48/arm, primary seeds 1400000-1400047,
robustness 1500000-1500047 (fresh, unused before).

## Claims (both seed sets must pass for 100%)
- E1 champion event rate >= 0.85
- E2 champion rate >= single rate + 0.15
- E3 champion censored latency <= single latency - 5 steps
- E4 drop rate >= 0.95 and drop latency <= champion latency - 3
- E5 alloc-low rate <= champion rate - 0.40 (allocation is event lever)
- E6 no-carrier rate <= 0.05 (event needs carriers)
- E7 K9 CORRECTED event interaction:
  (single rate - single-shuffled rate) - (champion rate -
  champion-shuffled rate) >= 0.08
- E8 champion confirmed efficiency >= 2x single confirmed efficiency
- E9 champion-shuffled confirmed efficiency <= champion confirmed
  efficiency - 0.008 (content gates confirmation)
- E10 confirmation is informative: pooled champion+single confirmed seeds
  final cryst >= unconfirmed seeds final cryst + 0.02, and confirmed
  efficiency <= unconfirmed efficiency in every arm (gate never inflates)
