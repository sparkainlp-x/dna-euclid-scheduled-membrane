<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.8.0 — corrected crystallize-event laws (prereg frozen first)
**10/10 primary + 10/10 robustness (100%), 96/arm fresh seeds, tests 15/15.**
Toy/metaphor only, no DNA claim. Event = cryst>=0.55 sustained 2 steps;
fecundity confirmed only if event occurs.
- Champion cryst 0.611/0.610, event rate 0.958/0.948, latency 8.55/8.60,
  confirmed efficiency 0.0606/0.0590.
- Single rate 0.646/0.562, latency 24.25/24.86, conf eff 0.0212/0.0174.
- Drop dose->final rate 1.000/1.000, latency 2.39/2.38, conf eff 0.0826/0.0810.
- Alloc-low rate 0.177/0.115; no-carrier rate 0.000/0.000.
- E7 corrected PASS: single shuffle drop 0.292/0.281 (>=0.15), champion
  shuffle drop 0.167/0.208 (<=0.30). Raw interaction +0.125/+0.073.
- E9 corrected PASS: champion-shuffled confirmed efficiency gap
  +0.0114/+0.0144 (>=0.003).
- E10 confirmed final gap +0.064/+0.056; gate never inflates.
Law (toy): **fecundity is confirmed by the crystallize event, not by mean
cryst alone — champion confirms ~95% at latency ~8.6 vs single ~56-65%
at ~24-25; allocation gates confirmation; content loss is bounded for
champion, severe for long-dwell single.** v0.6 K9 and v0.7 E7/E9 FAILs
stay FAIL forever; corrected forms pass on fresh seeds at larger n.
