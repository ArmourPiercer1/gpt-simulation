# GPT reference — gdfa analysis (macroscopic beam parameters)

> Distilled from UserManual §3.12. `gdfa` reduces a hierarchical `.gdf` into time-/position-/scan-series of scalars. Long-tail (full prog list): [`manuals/UserManual-part1.md`](manuals/UserManual-part1.md) (or installed `UserManual.pdf` for figures).

## Invocation

```
gdfa [-o out.gdf] infile  group_by  prog [prog ...]
```

- **`group_by`** MUST match the output trigger used in the deck (see [`output.md`](output.md)):
  - `time` — for `snapshot`/`tout` output
  - `position` — for `screen` output
  - `<paramname>` — the scanned variable's name, under MR (see [`scan-optimize.md`](scan-optimize.md))
- Each `prog` is a scalar function evaluated per group; `gdfa` collapses the `group_by` level into arrays. The `group_by` variable is always emitted. Convert the result to text with `gdf2a` for numpy/pandas.
- **Averages are weighted by `nmacro`** (elementary particles per macro). When `nmacro=0` for all (charge-free beam), gdfa falls back to equal weights.

```
gdfa -o std.gdf result.gdf time stdx stdy avgz nemixrms nemiyrms avgG
gdf2a -o std.txt std.gdf
```

## Common progs

| Group | Progs |
|---|---|
| Averages | `avgx avgy avgz avgr` [m], `avgBx avgBy avgBz` (β), `avgG` (mean γ ⇒ energy), `avgt` [s], `avgp` (momentum) |
| Std-dev | `stdx stdy stdz` [m], `stdxy` (rms spot), `stdBx stdBy stdBz`, `stdG` (energy spread), `stdt` [s] |
| RMS emittance | **`nemixrms nemiyrms`** (transverse [m·rad]), **`nemirrms`** (rotation-robust, for cyl/solenoid beams), **`nemizrms`** (longitudinal [eV·s]) |
| 90/100% emittance | `nemix90 nemiy90 nemiz90`, `nemix100 nemiy100 nemiz100` |
| Courant–Snyder | `CSalphax/y/z`, `CSbetax/y/z`, `CSgammax/y/z` (Twiss; γβ−α²=1) |
| Robust (outlier-safe) | `medianx mediany medianz mediant`, 50% ranges `dx_50 dy_50 dz_50 dt_50` |
| Misc | `numpar` (alive count), `Q` (total charge), `rmax` [m], `eccentricity` (0=round,1=line), `cputime` [s] |

**Emittance definition** (what our `gpt_stats.py` reproduces, verified by the golden test):
`nemixrms = sqrt(⟨x²⟩⟨GBx²⟩ − ⟨x·GBx⟩²)`, with `GBx = γβx = G·Bx`, all nmacro-weighted. `nemizrms` uses the z–energy plane in eV·s.

**Caveat:** the obsolete `nemix`/`nemiy` are unweighted and read **4× larger** than `nemixrms` — always use the `rms` forms.

_See also [`analysis` runtime scripts](../../gpt-analyze/scripts/) which compute these from easygdf arrays and are calibrated to match gdfa._
