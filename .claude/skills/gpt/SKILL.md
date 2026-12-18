---
name: gpt
description: Drive GPT (General Particle Tracer) charged-particle simulations end to end — author .in decks, run gpt, analyze .gdf output, scan and optimize. This is the entry point: it routes to five modules (pipeline, numerics, troubleshooting, specialist solvers, worked cases), plus `gpt-perf` for -j sizing. Use when the user mentions GPT / General Particle Tracer, particle tracking, beam dynamics, .in decks, .gdf files, gdfa, emittance/envelope studies, or space-charge simulation.
---

# GPT — particle-tracking simulations

GPT models charged-particle beam dynamics. Every job is one pipeline:

**author a deck (`.in`) → run `gpt` → read `.gdf` → analyze/plot → optionally scan or optimize.**

This file is the index. Each module below is self-contained; load the one the current step
needs instead of re-reading everything.

## The five modules

| # | when | module |
|---|---|---|
| 1 | anything at all — deck syntax, running, reading output, scans | **pipeline**: [`gpt-input`](../gpt-input/SKILL.md) → [`gpt-run`](../gpt-run/SKILL.md) → [`gpt-analyze`](../gpt-analyze/SKILL.md) → [`gpt-scan`](../gpt-scan/SKILL.md); how many workers/cores a run deserves in [`gpt-perf`](../gpt-perf/SKILL.md); command detail in [`reference/`](reference/), vocabulary in [`CONTEXT.md`](CONTEXT.md), decks in [`templates/`](templates/) |
| 2 | a number must be *trusted* to a tolerance; two runs disagree; choosing `accuracy`/`dtmax`/map spacing/space-charge mesh | [`gpt-numerics`](../gpt-numerics/SKILL.md) — the measured character of the solver |
| 3 | gpt failed, warned, or "succeeded" with a suspicious answer | [`gpt-troubleshoot`](../gpt-troubleshoot/SKILL.md) — message → cause → fix, plus the silent failures |
| 4 | coherent synchrotron radiation, shaped electrodes, high-current space charge | [`gpt-csr`](../gpt-csr/SKILL.md), [`gpt-bem`](../gpt-bem/SKILL.md), [`gpt-spacecharge`](../gpt-spacecharge/SKILL.md) |
| 5 | "has anyone done something like this, and what does a correct result look like?" | [`gpt-cases`](../gpt-cases/SKILL.md) — six audited scenarios with anchors, targets and pitfalls |

## Preflight — before running anything

This skill **drives** GPT; it does not wrap it. GPT is a licensed external program that must
already be installed. If something is missing, **guide the user to fix it** rather than working
around it:

- `gpt`, `gdfa` resolve on PATH (`gpt -H`). Converters are separate: `which asci2gdf gdf2a gdf2vtp` — some builds ship none of them; then read GDF in Python ([`cli.md`](reference/cli.md)).
- Licensing is build-dependent: some installations need `GPTLICENSE`, others do not. Don't gate work on the variable — a one-particle, one-step deck settles it. Never print its value.
- Analysis deps: `uv run python -c "import easygdf, numpy, matplotlib"`, else `uv add easygdf numpy matplotlib`. **Run relocatable:** cwd inside the workspace; map/output paths resolve against the *run* dir, not the deck.

## Build up in stages — never debug a whole machine at once

GPT's failure modes are mostly silent (zero field, transposed map, beam that left the machine),
so a broken early stage looks exactly like an interesting late result. One particle, one
numeric check per stage: **map self-test → one element → two elements → the line → the
machine.** At each stage: energy constant across a bend, energy changed by the analytic amount
across an accelerating element, exit direction = entry + bend angle. A stage that shows *zero*
effect is a bug, not physics — go to [`gpt-troubleshoot`](../gpt-troubleshoot/SKILL.md).
Add `rmax`/`zminmax` so a lost beam is visible, and report the survivor count with every result.

## Run guardrail — execution obeys the user

A **smoke run** (tiny particle count, seconds) you may launch to validate a deck. A **full run**
(large particle count, space charge, long tracking, or an MR/optimization sweep) you *propose*,
then wait for the user's go-ahead. When unsure, treat it as full and ask. When the task already
authorises autonomous execution, record who authorised it, the scope and the budget in the first
run-log entry and proceed — the guardrail is about **consent**, not about re-asking on every call.

## Limits worth knowing before you promise a result

No wave optics or diffraction, no brightness-limited optimum, no pole-piece/iron lens model, no
probabilistic absorbers, no RF on BEM electrodes, 1-D CSR only, no cylindrical wall for space
charge — each evidenced in [`reference/capabilities.md`](reference/capabilities.md); read it before
designing a study around one. Real geometry (grids, wires, STL electrodes, maps):
[`reference/geometry.md`](reference/geometry.md). Where the manual itself is wrong:
[`reference/manual-errata.md`](reference/manual-errata.md).
