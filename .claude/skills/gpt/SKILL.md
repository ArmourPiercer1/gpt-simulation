---
name: gpt
description: Drive GPT (General Particle Tracer) charged-particle simulations end to end — author .in decks, run gpt, analyze .gdf output, scan and optimize. Use when the user mentions GPT / General Particle Tracer, particle tracking, beam dynamics, .in decks, .gdf files, gdfa, emittance/envelope studies, or space-charge simulation.
---

# GPT — particle-tracking simulations

GPT (General Particle Tracer) models charged-particle beam dynamics. Every job is one pipeline:

**author a deck (`.in`) → run `gpt` → read `.gdf` → analyze/plot → optionally scan or optimize.**

The full command vocabulary is distilled in [`reference/`](reference/); the ubiquitous language (deck, GDF, ECS, group_by, emittance…) is in [`CONTEXT.md`](CONTEXT.md); ready-to-adapt decks are in [`templates/`](templates/).

## Preflight — before running anything

This skill **drives** GPT; it does not wrap it. GPT is a licensed external program that must already be installed and configured. Confirm the environment, and if something is missing **guide the user to fix it rather than working around it**:

- `gpt`, `gdfa`, `mr` resolve on PATH — check with `gpt -H`. If not, add `…\General Particle Tracer\bin` to PATH.
- `GPTLICENSE` is set in the environment (a `gpt` run fails without it). If not, the user sets it. Never print its value.
- Analysis deps import: `uv run python -c "import easygdf, numpy, matplotlib"`. If not, `uv add easygdf numpy matplotlib`.

## The pipeline

Each stage has a focused skill with the full procedure; reach for it when you are in that stage.

1. **Author the deck** → [`gpt-input`](../gpt-input/SKILL.md). A `.in` deck: particles + distribution, elements, one space-charge element *if* the beam is charged, output triggers. Start from a [template](templates/).
2. **Run** → [`gpt-run`](../gpt-run/SKILL.md). Smoke-run tiny first, then full. Products land in `sims/<name>/` **in the current working directory** (not this skill's folder).
3. **Analyze** → [`gpt-analyze`](../gpt-analyze/SKILL.md). Read `.gdf` with the shipped helpers (easygdf, golden-tested against `gdfa`); standard envelope/emittance/energy/phase-space plots.
4. **Scan / optimize** (optional) → [`gpt-scan`](../gpt-scan/SKILL.md). MR parameter scans; `gdfsolve` tuning.

## Run guardrail — execution obeys the user

A **smoke run** (tiny particle count, seconds) you may launch to validate a deck. A **full run** (large particle count, space charge, long tracking, or an MR/optimization sweep) you *propose*, then wait for the user's go-ahead before launching. When unsure which a run is, treat it as full and ask.

## Scope

Core: tracking, initial distributions, space charge, `gdfa` analysis, aberration analysis, MR scans, and `gdfsolve`. Two physics extensions have their own focused skills:

- **CSR** — coherent synchrotron radiation in bends/chicanes → [`gpt-csr`](../gpt-csr/SKILL.md) (`csr1d`).
- **BEM** — real static fields of shaped conductors/dielectrics/coils → [`gpt-bem`](../gpt-bem/SKILL.md) (`BEMdraw`/`BEMmesh`/`BEMsolve` → `BEMcharges`).

Multi-objective optimization (`gdfmgo`, Pareto fronts) remains a seam — reach for the `UserManual` when a task needs it.
