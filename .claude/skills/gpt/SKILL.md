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

- `gpt`, `gdfa`, `mr` resolve on PATH — check with `gpt -H`. If not, put the installer's `bin` directory on PATH.
- The converters are a separate matter: `which asci2gdf gdf2a gdf2vtp` (whatever is absent, note it — the analysis step then reads GDF in Python instead of shelling out; see [`cli.md`](reference/cli.md)).
- Licensing is build-dependent: some installations need `GPTLICENSE`, others do not. Don't gate work on the variable — a one-particle, one-step deck settles it. Never print its value.
- Analysis deps import: `uv run python -c "import easygdf, numpy, matplotlib"`. If not, `uv add easygdf numpy matplotlib`.

## The pipeline

Each stage has a focused skill with the full procedure; reach for it when you are in that stage.

1. **Author the deck** → [`gpt-input`](../gpt-input/SKILL.md). A `.in` deck: particles + distribution, elements, one space-charge element *if* the beam is charged, output triggers. Start from a [template](templates/).
2. **Run** → [`gpt-run`](../gpt-run/SKILL.md). Smoke-run tiny first, then full. Products land in `sims/<name>/` **in the current working directory** (not this skill's folder).
3. **Analyze** → [`gpt-analyze`](../gpt-analyze/SKILL.md). Read `.gdf` with the shipped helpers (easygdf, golden-tested against `gdfa`); standard envelope/emittance/energy/phase-space plots.
4. **Scan / optimize** (optional) → [`gpt-scan`](../gpt-scan/SKILL.md). MR parameter scans; `gdfsolve` tuning.

## Build up in stages — never debug a whole machine at once

GPT's failure modes are mostly silent (a zero field, a transposed map, a beam that left the machine), so a broken early stage is indistinguishable from an interesting late result. Build **map self-test → one element → two elements → the line → the machine**, one particle, one numeric check per stage:

1. **Field map** — write it, read one grid point back, compare with the analytic value ([`field-maps.md`](reference/field-maps.md)).
2. **One element** — energy constant across a bend, energy changed by the analytic amount across an accelerating element, exit direction = entry + bend angle. If a stage shows *zero* effect, suspect the step size before the physics ([`output.md`](reference/output.md)).
3. **Two elements** — check the relation between them, not each one alone (the second bend must land where the first one's exit plane says).
4. **The line, then the machine** — add `rmax`/`zminmax` so a lost beam is visible, and report the survivor count with every result.

## Run guardrail — execution obeys the user

A **smoke run** (tiny particle count, seconds) you may launch to validate a deck. A **full run** (large particle count, space charge, long tracking, or an MR/optimization sweep) you *propose*, then wait for the user's go-ahead before launching. When unsure which a run is, treat it as full and ask.

When the task already authorises autonomous execution, record that fact — who authorised it, the scope, the budget — in the first run-log entry and proceed; the guardrail is about **consent**, not about re-asking on every `gpt` call.

## Scope

Core: tracking, initial distributions, space charge, `gdfa` analysis, aberration analysis, MR scans, and `gdfsolve`. Two physics extensions have their own focused skills:

- **CSR** — coherent synchrotron radiation in bends/chicanes → [`gpt-csr`](../gpt-csr/SKILL.md) (`csr1d`).
- **BEM** — real static fields of shaped conductors/dielectrics/coils → [`gpt-bem`](../gpt-bem/SKILL.md) (`BEMdraw`/`BEMmesh`/`BEMsolve` → `BEMcharges`).

Multi-objective optimization (`gdfmgo`, Pareto fronts) remains a seam — reach for the `UserManual` when a task needs it.
