---
name: gpt-bem
description: Model realistic electrodes in GPT with the Boundary Element Method — build geometry, solve surface charges, import the static field.
disable-model-invocation: true
---

# gpt-bem — Boundary Element Method fields

Use BEM when a task needs the **real static field of shaped conductors** (electron guns, Einzel lenses, apertures, spectrometers, dielectrics, coils) rather than an analytic element. The pipeline is four tools then a GPT import. Full syntax: [`bem.md`](../gpt/reference/bem.md).

## Pipeline

1. **Geometry — `BEMdraw script.geom`.** Parametric CAD → one `.stl` per electrode. Draw a 2D profile, `revolve`/`extrude` it, boolean out apertures, `outershell` for thin electrodes, `writeSTL(solid in mm, "e.stl", 5..20)`. Start from [`../gpt/templates/bem_sphere.geom`](../gpt/templates/bem_sphere.geom); the manual's Einzel-lens script ([`../gpt/reference/manuals/GPT-BEM.md`](../gpt/reference/manuals/GPT-BEM.md) §6) is the realistic pattern.
2. **Mesh — `BEMmesh -s 10 -o e_r.stl e.stl [neighbors...]`.** Once per electrode; list adjacent electrodes for refinement where they nearly touch.
3. **Solve — `BEMsolve -p 5 -o out.gdf [-n k -m] [-g grnd_r.stl] e1_r.stl e2_r.stl ...`.** Solves surface charge per electrode (at 1 V). Exploit symmetry (`-n`/`-m`/`-z`) to shrink it; ground fixed electrodes with `-g`; a trailing number marks a dielectric; add `-l line.gdf` for the fast near-axis expansion. **This is a full run** — a fine mesh solve is expensive; propose it and wait ([`gpt-run`](../gpt-run/SKILL.md) guardrail).
4. **Import into GPT.** Set voltages in the deck without re-solving:
   - `BEMcharges("wcs","I", "out.gdf", "Oversample", 3, "e_r.stl", V) ;` — full 3D field.
   - `map1D_E_Ylm("wcs","I", "line.gdf", "e_r.stl", V) ;` — fast, near-axis only.
   See [`../gpt/templates/bem_import.in`](../gpt/templates/bem_import.in).
5. **Track & analyze.** For a lens, add `aberrations(order,…)` + a `screen` at the focus (→ [`aberrations.md`](../gpt/reference/aberrations.md)). BEM-specific gdfa progs: `dr_50`, `Eccentricity`, virtual-source-size `vss_dr50`/`vsz_*`. Field/potential columns: `Vbem`, `EkinVbem`. → [`gpt-analyze`](../gpt-analyze/SKILL.md)

## Sanity check — two gates, in this order

1. **Mesh gate (before tracking).** `BEMmesh` does **not** refine a flat face: a box-shaped electrode
   keeps 2 triangles per face and the solved field comes out 2–4× wrong with no error. Measured on a
   5 kV grid cell: `∫E_z dz` = 3.5 kV instead of 5.07 kV. Build plane electrodes from an array of small
   boxes or a `scattermesh` slab, then integrate `E` along a field line with `q = 0` observer particles
   (`tout(0)`, read `fEz`) and require **/∫E·dz = the applied voltage/** before anything else.
2. **Field gate (before the physics).** Probe the imported field on axis and compare to the expected
   potential: for the sphere template `fEz` matches `V·R/z²`; for a lens the on-axis field should be
   smooth and peak between electrodes. Read `Vbem`/`EkinVbem` too — a solution that is right in shape
   and wrong in scale passes a picture test and fails `∫E·dz`.

## Notes

- Names matter: the electrode name in `BEMcharges` is the **mesh filename** passed to `BEMsolve` (e.g. `"elec_r.stl"`).
- `scattermesh("wcs","I","surf.stl") scatter="sm";` uses an STL as a collision boundary — use raw `writeSTL` output, not a BEMmesh mesh.
- Inspect a solve with `gdf2vtp` → ParaView; GPT has no built-in mesh viewer.
- **Scale:** a single 5-wire cell (r = 10 µm, p = 100 µm) is 12 780 facets and a 5 min solve, and `BEMcharges` sums every triangle per particle per step. A full Ø15 mm grid is ~4e5 triangles and ~10³× the per-step cost — export **one** periodic cell as a `map2D_E` and track the device through the map, never through the wire mesh.
