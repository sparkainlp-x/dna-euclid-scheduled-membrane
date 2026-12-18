<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.7.0 — crystallize event / fecundity confirmation (prereg frozen first)
**9/10 primary + 9/10 robustness, 48/arm fresh seeds, tests 15/15.**
Toy/metaphor only, no DNA claim. Event = cryst>=0.55 sustained 2 steps;
fecundity confirmed only if event occurs; confirmed efficiency gated by event.
- Champion cryst 0.612/0.614, event rate 0.938/0.979, latency 8.65/8.33,
  confirmed efficiency 0.0602/0.0626.
- Single rate 0.583/0.604, latency 24.92/24.85, conf eff 0.0191/0.0191.
- Drop dose->final rate 1.000/1.000, latency 2.35/2.35, conf eff 0.0816/0.0813.
- Alloc-low rate 0.146/0.104; no-carrier rate 0.000/0.000.
- E1-E6,E8,E10 PASS both. Confirmed-vs-unconfirmed final gap
  +0.064/+0.062; gate never inflates efficiency.
- E7 FAIL primary kept: event interaction +0.021 (<0.08 bar);
  robustness +0.229 PASS. Difference-of-differences is seed-noisy
  (champion-shuffled rate 0.688 primary vs 0.938 robustness).
- E9 FAIL robustness kept: champion minus shuffled confirmed efficiency
  +0.0154 primary PASS, +0.0058 robustness (<0.008 bar).
Law (toy): **crystallize event confirms fecundity — champion confirms
~94-98% vs single ~58-60%, allocation gates the event (0.10-0.15 at low f,
0 without carriers), drop-to-final confirms always and fastest; content
interaction magnitude is fragile in difference-of-differences form.**
Old K9 FAIL stays FAIL. Corrected form -> v0.8.0, fresh seeds, larger n.
