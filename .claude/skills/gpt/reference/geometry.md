# GPT reference — building real device geometry

> Recipes for going from "the device looks like this" to a GMAT deck that samples it correctly.
> Every number here was measured on this build; the element signatures are in [`elements.md`](elements.md),
> placement rules in [`coordinates-units.md`](coordinates-units.md).

## Pick the representation first

| the device is… | represent it as | cost / trap |
|---|---|---|
| analytic (drift, dipole, quad, RF gap, solenoid) | the analytic element | exact and fast; fringe fields only via Enge `b1` ([`elements.md`](elements.md)) |
| a *field* you can import (CST, Opera, Superfish, POISSON) | `map1D_*`, `map2D_*`, `map3D_*` from a GDF | field outside the grid is **exactly 0**, silently; trilinear grid → keep `Δ ≤ σ/3` ([`field-maps.md`](field-maps.md)) |
| conductors you can draw as an STL | `BEMdraw` → `BEMmesh` → `BEMsolve` → `BEMcharges` | minutes to hours per solve; **flat faces keep 2 triangles** unless you build them from boxes ([`bem.md`](bem.md)) |
| a periodic cell of a large structure (grid, wire array, foil mesh) | solve **one** cell → export `map2D_E` → track the device through the map | the only tractable route at device scale: a Ø15 mm wire grid is ~4e5 triangles and ~10³× the per-step cost of one cell |
| a thin surface that removes/scatters | `scattermesh("surf.stl")`, `scatterpipe`, `multislit`, `aperture` | `aperture`/`rmax`/`zminmax` are **end-of-step tests** — they need `dtmax ≤ gap` or particles tunnel through |
| a shape with no field model (saturated iron, RF structure walls) | **it cannot be represented** | no pole-piece/iron model; RF structures only as imported eigenmode maps (`map3D_Ecomplex`) |

## Placement: frames, not coordinates

Every element is placed in a frame, and **only elements in the particle's frame are seen**. The
second argument is a transform string (`"I"`, `"z",pos`, `"zZ",1,45/deg`, `"A",ux,uy,uz,phi`…), letters
applied right-to-left. Consequences that bite:

- Omitting the transform string is the classic `Error: Invalid transformation`. `drift("wcs","I",L)`.
- A "rolled" element is `quadrupole("wcs","zZ",1,45/deg, L, G)` — translate then rotate. Do not try to
  encode the roll in the element's own arguments.
- Two local elements with the same origin in one frame produce the warning
  `Coordinate system "wcs" contains local elements with identical origin at z=…` and both act; a
  `drift` counts as a local element, so overlapping a drift with a map double-counts the length.
- `L` (in the transform string) forces a local element, `G` a global one. A global element is *not*
  seen through a translated frame — this is the "beam in the wrong frame, zero field, exit 0" failure.

## Multi-pole and skew fields

`bmultipole(ECS, zlen, Bdip,Bdl,Bb1, Gquad,Gdl,Gb1, Hsext,Hdl,Hb1, Ooct,Odl,Ob1)` gives a combined
dipole/quad/sextupole/octupole with Enge fringes. Rules learned the hard way:

- **Every `b1` must be > 0 when the corresponding amplitude is nonzero** — `Error: Bmultipole: b1 must be positive`.
  Pass a dummy nonzero `Bb1` even if you only want the octupole.
- The fringe scale sets the step: `b1 = 1e3` (a 1 mm fringe) turns a 0.2 s run into minutes. `b1 ≈ 50–200` is smooth.
- Octupole strength is `B = O·r³` with `O` in T/m³: at `r = 1 mm` and `O = 800` the field is 8e-7 T —
  three orders below anything observable, so an `O = 0…800` scan returns **bit-identical** outputs.
  The observable range is `O ~ 1e5…1e6`.

## A workable order of work

1. Draw only what the field needs. A grid is a set of wires, not a mesh of a whole cathode assembly.
2. Solve, then **gate on `/∫E·dz = applied voltage/`** along a field line (`q = 0` observers, `tout(0)`,
   read `fEz`) — a plausible-looking field that is 30 % low is the normal BEM failure.
3. Export a field map for tracking if the structure repeats; keep `BEMcharges` only for a single cell.
4. Verify geometry with one particle: it must hit the aperture you think it hits, and the survivor
   count must respond to `rmax`. A geometry test that removes nothing has not been tested.
