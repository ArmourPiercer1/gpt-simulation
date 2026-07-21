---
name: gpt-scan
description: Scan a GPT parameter with MR, or tune a deck with gdfsolve optimization.
disable-model-invocation: true
---

# gpt-scan — parameter scans & optimization

Both MR and `gdfsolve` launch **many** `gpt` runs, so both are **full runs** — propose the sweep and wait for the user's go-ahead before launching (the [`gpt-run`](../gpt-run/SKILL.md) guardrail applies). Full syntax: [`scan-optimize.md`](../gpt/reference/scan-optimize.md).

## Parameterize the deck first

Give the knob a symbolic name with a default so the deck still runs standalone:
```
if( !defined(gamma) ) gamma = 100 ;
```

## MR — sweep a parameter, get a curve

1. Write `scan.mr`: one line per parameter — `name from to step` (scan) or `name value` (fixed).
2. `mr -o sims/<name>/scan.gdf scan.mr gpt deck.in`
3. Reduce by grouping on the scanned name: `gdfa -o curve.gdf scan.gdf gamma stdx nemixrms`.
4. **Gotcha:** for a "quantity at a location vs parameter" curve, scan a **screen-only** deck (comment out `snapshot`) — otherwise `gdfa` collapses onto the t=0 group. See [`scan-optimize.md`](../gpt/reference/scan-optimize.md).

## gdfsolve — tune variables to a target

1. Write a `.sol`: `[VARIABLES]` (each with `.absdelta`, and `.min`/`.max` bounds) plus either `[OPTIMIZE]` (minimize, e.g. `stdx`) or `[CONSTRAINTS]` (root-find, e.g. `CSalphax = 0` — faster, prefer it for a waist).
2. `gdfsolve -v -o sims/<name>/out.gdf spec.sol gpt deck.in gamma=100`
3. Output appears **only when solved**; read the winning variable values with `gdf2a`, analyze the run with [`gpt-analyze`](../gpt-analyze/SKILL.md).
4. If it stalls, the first knob to adjust is each variable's `.absdelta` (too small → noise minimum; too large → no progress).

`gdfmgo` (multi-objective genetic, Pareto fronts) is a phase-2 extension — reach for the `UserManual` when a task needs it.
