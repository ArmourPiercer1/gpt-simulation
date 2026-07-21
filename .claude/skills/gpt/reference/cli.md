# GPT reference — command-line tools

> The GPT toolchain (all on PATH at `C:\Program Files\General Particle Tracer\bin\`). Distilled from UserManual §1.2, §3.

## Run

```
gpt [-v] [-j nCPU] [-o out.gdf] in.in [var=value ...]
```
- `-o out.gdf` write GDF output (else stdout); `-v` per-step progress to stderr; `-j nCPU` cores (default: all); `-s` spin tracking.
- `var=value` supplies/overrides a deck variable (e.g. `gamma=100`); strings need escaped quotes.
- **`GPTLICENSE`** must be set (env var or `GPTLICENSE=N` arg). Never print its value.

Canonical run→analyze sequence:
```
gpt      -o result.gdf beam.in
gdfa     -o std.gdf    result.gdf time stdx stdy avgz nemixrms
gdf2a    -o std.txt    std.gdf
```

## Convert INTO GDF (field maps, particle files)

| Tool | Purpose |
|---|---|
| `asci2gdf -o out.gdf in.txt` | ASCII table → GDF (columns named by a `#`-header line; per-column scale factors → SI) |
| `astra2gdf`, `fish2gdf`, `raw2gdf` | ASTRA / SUPERFISH / raw-binary → GDF |

## Analyze / convert OUT of GDF

| Tool | Purpose |
|---|---|
| `gdfa -o o.gdf in.gdf group_by prog...` | **macroscopic parameters** (avg/std/emittance…) — see [`analysis-gdfa.md`](analysis-gdfa.md) |
| `gdf2a [-w 16] -o o.txt in.gdf [cols...]` | GDF → ASCII columns (`-w 16` for double precision) |
| `gdftrans -o traj.gdf in.gdf group_by x y z ...` | transpose to per-particle **trajectories** (sorted by `ID`) |
| `gdf2his -o h.gdf in.gdf array binsize` | histograms |
| `gdf2vtp`, `gdf2dxf`, `gdf2sdds` | → ParaView VTP / CAD DXF / SDDS(elegant) |
| `gdfselect`, `gdfflatten`, `gdf2gdf` | select group / collapse a level / concatenate GDF files |

## Scan / optimize

| Tool | Purpose |
|---|---|
| `mr -o out.gdf scan.mr gpt in.in` | multiple-run **parameter scan** — see [`scan-optimize.md`](scan-optimize.md) |
| `gdfsolve -o out.gdf spec.sol gpt in.in` | root-find / single-objective **optimize** |
| `gdfmgo` | multi-objective genetic optimizer (Pareto) — phase-2 extension |

**Python bridge:** prefer `easygdf.load` / `easygdf.load_screens_touts` to read `.gdf` directly into numpy (validated against `gdf2a`); the runtime helpers in `gpt-analyze/scripts/` wrap this.
