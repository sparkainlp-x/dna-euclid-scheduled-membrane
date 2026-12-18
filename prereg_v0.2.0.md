<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.2.0 — scale x metric interaction (frozen before measuring)
Classical toy only, no DNA/genetics/life claim. Pilot seeds 1-32 parameter/scale check, not scored.
Primary 30000-30047, robustness 40000-40047, 48/arm, f=0.11, steps_per=6.
- F1 coarse final: cross - euclid(r3) >= 0.08
- F2 fine final penalty >= 0.02 AND coarse penalty > fine penalty + 0.03 (no scale-matching optimum at large radius)
- F3 cross scheduled - random_order >= 0.01
- F4 euclid scheduled - shuffled_target >= 0.02
- F5 cross weak repair - random repair >= 0.01
- F6 cross static_final >= scheduled - 0.005
FAILs kept, bars never moved.
