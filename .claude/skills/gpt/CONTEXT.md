# GPT Simulation — Context

The ubiquitous language for driving **GPT (General Particle Tracer)**: authoring input decks, running the tracker, and analyzing GDF output. Terms here are GPT/beam-dynamics specific; general programming terms are omitted.

## Files & workflow

**Deck**:
A GPT input file — C-like ASCII, extension `.in`, a list of `element(args);` statements. The single source of truth for a simulation.
_Avoid_: input file, script, model

**GDF**:
General Datafile Format — GPT's hierarchical **binary** output (`.gdf`). Read it with `easygdf` or `gdf2a`; never hand-edit.
_Avoid_: output file, data file, dump

**MR file**:
A `.mr` text file listing parameters to scan (`name from to step`) or fix (`name value`), driving a multi-run scan via the `mr` tool.
_Avoid_: scan file, sweep config

**Sol file**:
A `.sol` spec (`[VARIABLES]`/`[OPTIMIZE]` sections) telling `gdfsolve` which deck variables to vary and which objective to reach.
_Avoid_: optimizer config

## Particles & beam

**Macro-particle**:
One tracked particle representing `nmacro` elementary particles. Its charge matters only when a space-charge element is present.
_Avoid_: super-particle, sample

**GBx / GBy / GBz**:
Normalized momentum γβ set in the deck. In **output** the same state appears as velocity `Bx,By,Bz` (=β) plus `G` (=γ). So decks write `GB*`; analysis reads `B*` and `G`.
_Avoid_: momentum, px, beta-gamma

**Normalized emittance**:
Phase-space area `nemixrms = sqrt(⟨x²⟩⟨GBx²⟩−⟨x·GBx⟩²)` [m·rad]; quote as π·mm·mrad (×1e6). Longitudinal is `nemizrms` [eV·s].
_Avoid_: emittance (unqualified), nemix (the obsolete 4×-larger form)

**Courant–Snyder**:
The Twiss description of the beam ellipse: `CSalphax`, `CSbetax`, `CSgammax`. A waist is `CSalphax = 0`.
_Avoid_: Twiss (in code/prog names), optical functions

## Coordinate systems

**WCS**:
World Coordinate System — the base Cartesian frame, `"wcs"`.
_Avoid_: lab frame, global frame

**ECS**:
Element Coordinate System — the placement/orientation frame that is the **first argument of almost every element** (e.g. `"wcs","z",0.2`).
_Avoid_: local frame, element placement

**CCS**:
Custom Coordinate System — a named frame for bending beamlines; benders move particles from one CCS to another.
_Avoid_: bend frame, section frame

## Output & analysis

**Time output**:
Particle state at a simulation **time**, via `snapshot` (cheap, no fields) or `tout` (adds fields). Produces `time` groups ⇒ analyze with `group_by = time`.
_Avoid_: time dump, temporal output

**Screen**:
Position output — particle state as it **crosses a plane** in space, plus crossing time `t`. Produces `position` groups ⇒ `group_by = position`.
_Avoid_: detector, monitor, plane output

**gdfa prog**:
A scalar analysis function (`stdx`, `avgG`, `nemixrms`, `CSbetax`, …) applied per group by the `gdfa` tool.
_Avoid_: statistic, metric, quantity

**group_by**:
The hierarchy level `gdfa`/`gdftrans` collapse over: `time`, `position`, or a scanned parameter name. **Must match the output trigger used in the deck.**
_Avoid_: key, axis, index

## Tracking & numerics

**Global element**:
An element whose field is evaluated at the particle's position on every step — field maps, space charge, BEM charges. It has no hard entry/exit for the integrator, so a thin field region can be crossed between two accepted steps with **no error and no warning**; bound the step with `dtmax`. Contrast a local element (`drift`, `quadrupole`), whose geometry is known to the tracker.
_Avoid_: volume element, field source

**Field map**:
An externally computed field imported into the deck (`map1D_*`, `map2D_*`, `map25D_*`, `map3D_*`) as a GDF table of grid coordinates plus field components. Its array layout is a convention you must get right before trusting any physics — [`reference/field-maps.md`](reference/field-maps.md).
_Avoid_: table, grid file
