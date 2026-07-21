---
name: gpt-analyze
description: Analyze GPT .gdf output — beam statistics and standard diagnostic plots.
disable-model-invocation: true
---

# gpt-analyze — read and plot GDF output

Read `.gdf` into numpy with the shipped helpers (easygdf primary, validated against `gdf2a`), compute beam parameters that reproduce `gdfa`, and make the standard diagnostic plots. Runtime helpers live in [`scripts/`](scripts/): `gpt_read.py`, `gpt_stats.py` (golden-tested against `gdfa`), `gpt_plot.py`.

## Steps

1. **Pick `group_by` to match the deck's output trigger** — `time` for `snapshot`/`tout`, `position` for `screen`. Mismatching them yields empty or wrong series. → [`output.md`](../gpt/reference/output.md)
2. **Stats.** In-process:
   ```
   uv run python <this-skill>/scripts/gpt_stats.py sims/<name>/out.gdf time
   ```
   or import `gpt_stats.stats_series(path, "time"|"position")` for arrays of `stdx`, `nemixrms`, `avgG`, `CSbetax`, … For quantities not covered, shell out to `gdfa` directly. → [`analysis-gdfa.md`](../gpt/reference/analysis-gdfa.md)
3. **Plots.**
   ```
   uv run python <this-skill>/scripts/gpt_plot.py sims/<name>/out.gdf sims/<name>/plots
   ```
   writes `envelope.png` (σx,σy vs z), `emittance.png`, `energy.png`, `phasespace.png` beside the run.
4. **Report** the key numbers (final emittance, spot size, energy, waist location) and where the plots landed.

## Notes

- The helpers need `easygdf`, `numpy`, `matplotlib` in the active Python env. If import fails, `uv add easygdf numpy matplotlib` (preflight in [`gpt-run`](../gpt-run/SKILL.md) covers this).
- Fallback: if easygdf ever fails on a file, `gpt_read.read_via_gdf2a(path)` parses the official `gdf2a` dump instead.
- Definitions the helpers use (emittance `sqrt(⟨x²⟩⟨GBx²⟩−⟨x·GBx⟩²)`, Courant-Snyder with `x'=Bx/Bz`) are documented and golden-tested in [`analysis-gdfa.md`](../gpt/reference/analysis-gdfa.md).
