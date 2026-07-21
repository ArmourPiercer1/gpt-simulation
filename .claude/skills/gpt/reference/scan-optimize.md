# GPT reference — parameter scans (MR) & optimization (gdfsolve)

> Distilled from UserManual §2.4, §3.14, §3.18. v1 covers **MR scans** and **gdfsolve**; `gdfmgo` (multi-objective genetic) is a phase-2 extension.

## Design a deck for scanning

Give the knob a **symbolic name** in the `.in` and leave it undefined; supply it on the command line or via MR. Keep the deck runnable standalone with a default:

```
if( !defined(Q1) ) Q1 = 3.9 ;    # default so `gpt quads.in` still runs
quadrupole("wcs","z",0.2,0.1, Q1) ;
```

## MR — parameter scan

An `.mr` file lists one parameter per line:
- **scan:** `name from to step`   e.g. `gamma 90 110 5`
- **fixed:** `name value`   e.g. `radius 6e-3`

```
mr -v -o result.gdf scan.mr  gpt beam.in
```

MR runs `gpt` once per value and aggregates **all** runs into one hierarchical `result.gdf` (an outer group per scanned value). Analyze by grouping on the scanned name:

```
gdfa -o curve.gdf result.gdf  gamma  stdx nemixrms   # emittance vs gamma
gdf2a -o curve.txt curve.gdf
```

**Gotcha — mixed output under MR:** if the deck has *both* `snapshot`/`tout` and `screen`, then under each scanned value there are many `time` groups **plus** the `position` group, and `gdfa <param> stdx` collapses onto the **first subgroup (t=0)** — giving the *initial* beam for every value. For a "quantity-at-a-location vs parameter" curve, scan a **screen-only** deck (comment out `snapshot`) so exactly one group sits under each scanned value.

Nested scans (multi-D) = multiple scan lines. For large scans keep each `gpt` single-threaded (`gpt -j 1`) so MR parallelizes across runs.

## gdfsolve — root-find / optimize

```
gdfsolve [-hHv] [-o outfile] infile.sol  gpt inputfile.in [var=value]
```

The **`.sol`** file has two sections:

```
[VARIABLES]
Q1 = 3 ;              # start value
Q1.absdelta = 0.01 ;  # initial step — the #1 thing to tune (too small→noise minimum; too big→no start)
Q1.min = 0 ;          # bound (here: keep the sign)
Q2 = -3 ;
Q2.absdelta = 0.01 ;
Q2.max = 0 ;

[OPTIMIZE]
stdx = 0 ;            # drive stdx toward 0 ...
stdx.position = 1.0 ; # ... at the screen at z = 1 m  (deck needs a screen there)
stdx.abstol = 0.1e-3 ;# "close enough" tolerance — as important as absdelta
stdy = 0 ;
stdy.position = 1.0 ;
stdy.abstol = 0.1e-3 ;
```

```
gdfsolve -v -o quads.gdf opti.sol gpt quads.in gamma=100
```

- **Prefer root-finding to minimizing** when possible: a waist is `CSalphax = 0` / `CSalphay = 0` (root) — far faster and more robust than minimizing `stdx`/`stdy`. For root-finding, replace `[OPTIMIZE]` with a **`[CONSTRAINTS]`** section holding the targets (e.g. `CSalphax = 0 ; CSalphax.position = 1 ; CSalphax.abstol = 1 ;`). gdfsolve root-finds when #constraints = #variables.
- Output is written **only when solved**; inspect variable settings with `gdf2a`, analyze the winning run with `gdfa`.
- Scan an optimum vs another variable by wrapping in MR: `mr -o out.gdf gamma.mr gdfsolve root.sol gpt quads.in`.

_`gdfmgo` (NSGA multi-objective → Pareto front) is a phase-2 extension; see `UserManual` §3.15 when needed._
