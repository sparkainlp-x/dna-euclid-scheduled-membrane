# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# %% [markdown]
# # Gravity membrane notebook — what may "gravity" affect in the toy?
#
# **Classical toy simulation only. No real-gravity claim.** Nothing here
# measures gravity, spacetime, quantum mechanics, DNA, brains, or nature.
# "Gravity" in this notebook = a **common-mode bias** `B` that pulls every
# unit the same (wrong) way, as in recalibration-membrane. Feynman gravity
# stays a question, not a claim.
#
# Carriers hold the light. Remove them, memory fades. Watching changes
# nothing. Joining flips the village. Measured. Not claimed.
#
# Run top to bottom. Same code as `gravity_membrane_notebook.ipynb`;
# requires `euclid.py` in the same folder (this repo) and numpy.

# %%
import numpy as np
from euclid import (EVENT_THETA, crystallize_event, distribution_stats,
                    event_arm, run_decay, run_event)

CHAMP = ((0, 1, 2, 3), (2, 2, 2, 4), 0.18)   # competing-schedule champion
SINGLE = ((0, 1, 2, 3), (6, 6, 6, 6), 0.11)  # long-dwell single schedule
SEEDS = list(range(20261218, 20261218 + 96))  # notebook seeds, illustrative
print("event theta (sustained 2 steps):", EVENT_THETA)
print("champion:", CHAMP, " single:", SINGLE, " seeds/arm:", len(SEEDS))

# %% [markdown]
# ## 1. Crystallize event — fecundity confirmed only if the event fires
# Event = `cryst >= 0.55` sustained 2 consecutive steps. Confirmed
# efficiency is zero when no event occurs, however high the mean looks.

# %%
for name, prog, kw in [("champion", CHAMP, {}),
                       ("single", SINGLE, {}),
                       ("no carriers", ((0, 1, 2, 3), (2, 2, 2, 4), 0.0), {})]:
    a = event_arm(SEEDS, prog, **kw)
    print(f"{name:12s} cryst={a['cryst']:.3f} event_rate={a['event_rate']:.3f} "
          f"latency={a['censored_latency']:.2f} "
          f"confirmed_eff={a['confirmed_efficiency']:.4f}")

# one trajectory, event marked
r = run_event(SEEDS[0], CHAMP)
print("seed", SEEDS[0], "traj:", [round(v, 3) for v in r["traj"]])
print("event, latency:", crystallize_event(r["traj"]))

# %% [markdown]
# ## 2. Carrier removal — ratchet needs carriers, decays without them
# After lock-in, remove carriers and continue. Dip = post cryst < 0.55;
# recovered = final cryst >= 0.55. Control keeps carriers pinned.

# %%
for shock in ["control", "carrier_removal", "common_mode"]:
    rs = [run_decay(s, CHAMP, shock) for s in SEEDS]
    pre = [x for x in rs if x["pre_event"]]
    print(f"{shock:16s} pre_event={len(pre)}/{len(rs)} "
          f"dip={np.mean([x['dip'] for x in pre]):.3f} "
          f"recovered={np.mean([x['recovered'] for x in pre]):.3f} "
          f"final={np.mean([x['final'] for x in pre]):.3f} "
          f"(pre {np.mean([x['pre_cryst'] for x in pre]):.3f})")

# %% [markdown]
# ## 3. "Gravity" = common-mode bias sweep, err = (1 - f) * B
# Recalibration law: a bias `B` shared by all units cannot be averaged
# away; only the carrier fraction `f` anchored to the true pattern
# resists it, leaving error `(1 - f) * B`. Analytic table below; the
# `common_mode` shock in cell 2 is the same idea inside the membrane
# (ordered-wrong pull, carriers pinned against it). Toy metaphor only —
# this is not a model of physical gravity.

# %%
print("err = (1-f)*B")
print("  f \\ B " + "".join(f"{B:8.2f}" for B in [0.0, 0.3, 0.6, 0.9, 1.2]))
for f in [0.0, 0.11, 0.18, 0.25, 0.50, 1.0]:
    print(f"  {f:.2f}  " + "".join(f"{(1 - f) * B:8.3f}"
                                   for B in [0.0, 0.3, 0.6, 0.9, 1.2]))
print("f=0: full bias survives. f=1: fully anchored. Observer (f=0) fixes nothing.")

# %% [markdown]
# ## 4. Tight band — post-removal distribution straddles the gate
# One unimodal band centred just under 0.55, not bimodal collapse vs
# holdout. Headline = decay + paired contrast, not "below-gate collapse":
# roughly a quarter of the band sits above 0.55 on Gaussian tails alone.

# %%
rs = [run_decay(s, CHAMP, "carrier_removal") for s in SEEDS]
finals = np.array([x["final"] for x in rs if x["pre_event"]])
st = distribution_stats(finals)
print(f"n={st['n']} mean={st['mean']:.3f} sd={st['sd']:.3f} "
      f"median={st['quantiles']['50']:.3f} IQR={st['iqr']:.3f}")
print(f"collapse<0.50: {np.mean(finals < 0.50):.3f}  "
      f"middle[0.50,0.55): {np.mean((finals >= 0.50) & (finals < 0.55)):.3f}  "
      f"recovered>=0.55: {np.mean(finals >= 0.55):.3f}")
print(f"bimodality coefficient={st['bimodality_coefficient']:.3f} "
      f"(<=0.555 unimodal)  hist={st['hist_counts']}")

# %% [markdown]
# ## 5. Paired margin — champion vs shuffled, same seeds
# Separation is a **same-seed paired** margin with bootstrap CI. Unpaired
# AUC is weak (0.58-0.60, FAIL kept in v0.11) and 0.0601 is a measured
# mean, **not a hard cutoff** for arbitrary unlabeled runs.

# %%
ch = np.array([run_event(s, CHAMP)["confirmed_efficiency"] for s in SEEDS])
cs = np.array([run_event(s, CHAMP, shuffled=True)["confirmed_efficiency"]
               for s in SEEDS])
diff = ch - cs
rng = np.random.default_rng(0)
boot = np.array([diff[rng.integers(0, len(diff), len(diff))].mean()
                 for _ in range(2000)])
print(f"champion confirmed_eff mean={ch.mean():.4f}  shuffled={cs.mean():.4f}")
print(f"paired margin={diff.mean():+.4f}  relative={diff.mean() / cs.mean():+.1%}  "
      f"paired win rate={np.mean(diff > 0):.3f}")
print(f"bootstrap 95% CI [{np.percentile(boot, 2.5):.4f}, "
      f"{np.percentile(boot, 97.5):.4f}]")

# %% [markdown]
# ## Resume (non-science)
# Carriers hold the light. Remove them, memory fades. Watching changes
# nothing. Joining flips the village. Schedule helps you start;
# allocation decides if you finish.
# From Fredericton, disability-led. No one left behind.
# Measured. Not claimed.
