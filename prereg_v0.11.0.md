<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg v0.11.0 — reviewer stress: ROC / CI / ratchet-vs-artifact (frozen BEFORE measuring)
Toy/metaphor only, no DNA claim. Old FAILs stay FAIL forever.
Arms: champion ((0,1,2,3),(2,2,2,4),f=0.18) positive vs champion-shuffled
(intermediates shuffled) negative, paired seeds, 192/arm fresh:
primary 3000000-3000191, robustness 3100000-3100191.
Scores: gate=event binary; eff=confirmed_efficiency continuous;
joint(e)=event AND eff>=e. AUC=Mann-Whitney (ties 0.5).
Bootstrap: paired resample seeds 4000x, percentile 95% CI of mean
champion-minus-shuffled confirmed efficiency; also per-arm SD/SE and
paired win rate. Multiple-comparison note reported, not hidden.
Decay: after champion run, continue 10 final-target steps under
(a) control, (b) flip 30% non-carrier signs at shock, (c) Gaussian noise
sigma=1.0 added at shock, (d) common-mode field -2.0*FINAL for 5 steps,
(e) carriers removed (no pinning, no broadcast) for 10 steps.
Dip = any post-shock cryst<0.55 among pre-shock event runs;
recovery = final cryst>=0.55. Monotone audit: fraction of champion
trajectory steps where cryst decreases; state-change check under shock.
Structural signature: shuffled joint-passers (eff>=0.055) vs failers:
latency, final cryst, actual carrier fraction, weak-site carrier
coverage, carrier asymmetry.
Claims (both seed sets unless stated):
- R1 AUC(eff) >= AUC(gate)+0.05
- R2 joint(0.055): FP <= gate FP-0.20 AND TP >= 0.50
- R3 paired bootstrap 95% CI lower bound of eff margin > 0.003
- R4 relative margin (champ-sh)/sh >= 0.10 AND paired win rate >= 0.60
- R5 flip-shock dip rate >= 0.30 (decay mechanism exists; not absorbing)
- R6 flip-shock recovery final>=0.55 rate >= 0.70 (ratchet re-locks)
- R7 common-mode dip rate >= 0.50 AND control dip rate <= 0.05
- R8 carrier-removal final cryst <= control final cryst-0.05
- R9 monotone audit: cryst-decrease step fraction <= 0.20 AND
  shock changes final cryst by >=0.02 vs control (not monotone-absorbing)
- R10 shuffled passers latency <= failers latency-1.0 AND
  passers final cryst >= failers+0.03 (structural signature exists)
