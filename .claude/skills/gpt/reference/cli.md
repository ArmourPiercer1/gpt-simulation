# GPT reference — command-line tools

> The GPT toolchain — `gpt`, `gdfa`, `mr`, `gdfsolve`, `BEM*` install together (on the installer's `bin` directory, which must be on PATH), but the converters (`asci2gdf`, `gdf2a`, `gdf2vtp`, …) are separate downloads in some distributions. Distilled from UserManual §1.2, §3.

## Run

```
gpt [-v] [-j nCPU] [-o out.gdf] in.in [var=value ...]
```
- `-o out.gdf` write GDF output (else stdout); `-v` per-step progress to stderr; `-j nCPU` worker threads for the whole run (default: every core; `-j 1` leaves a core 55–65 % idle, `-j > 1` is *slower* below ~5 000 particles — see [`gpt-perf`](../../gpt-perf/SKILL.md)); `-s` spin tracking.
- `var=value` overrides a deck variable (e.g. `gamma=100`); names are **positional**, with no leading dash (`-phi0=…` → `gpt: Error: Invalid commandline option`); strings need escaped quotes.
- The value must be a **plain number** (or quoted string): `phi=45/deg` is rejected with `Invalid commandline option` — pass radians, `phi=0.785398`. **An override only survives if the deck does not overwrite it.** Command-line variables are defined *before* the deck runs, so an unconditional `Va = 1.0 ;` silently replaces `gpt deck.in Va=5` — measured: `Va` stays 1.0, exit 0, no warning, and a 20-point sweep produces 20 identical runs. Guard every knob (`if(!defined(Va)) Va = 1.0 ;`) and confirm the override landed with `outputvalue("Va_used", Va)` in the first run. The same silence covers a name the deck never uses at all.
- **Licensing** is build-dependent: some installations need `GPTLICENSE` (env var or `GPTLICENSE=N` arg), others run without it. Don't gate work on the variable — run a one-particle, one-step deck and let `gpt` answer. Never print a license value.

Canonical run→analyze sequence:
```
gpt      -o result.gdf beam.in
gdfa     -o std.gdf    result.gdf time stdx stdy avgz nemixrms
gdf2a    -o std.txt    std.gdf          # only if gdf2a is installed
```
If `gdf2a` is absent, skip it and read `std.gdf` with easygdf (`load_screens_touts`) or `gpt-analyze/scripts/gpt_read.py` — see [`analysis-gdfa.md`](analysis-gdfa.md).

## Convert INTO GDF (field maps, particle files)

| Tool | Purpose |
|---|---|
| `asci2gdf -o out.gdf in.txt` | ASCII table → GDF (columns named by a `#`-header line; per-column scale factors → SI) |
| `astra2gdf`, `fish2gdf`, `raw2gdf` | ASTRA / SUPERFISH / raw-binary → GDF |

**Check before relying on one:** `which asci2gdf gdf2a gdf2vtp` (or the platform equivalent) — the converters are frequently not installed even when `gpt` is. Fallbacks: write a map with `easygdf.save` ([`field-maps.md`](field-maps.md)), read output with `easygdf` / `gpt_read.py` ([`analysis-gdfa.md`](analysis-gdfa.md)).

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
