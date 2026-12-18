# GPT reference — BEM (Boundary Element Method)

> Distilled from the `GPT-BEM` manual ([`manuals/GPT-BEM.md`](manuals/GPT-BEM.md)). BEM solves the surface-charge density on triangulated conductors (and dielectrics/coils/image charges) so static 3D electric/magnetic fields for any electrode-voltage combination can be reconstructed cheaply inside GPT. Use for realistic electrodes: guns, Einzel lenses, apertures, spectrometers.

## Pipeline (four command-line tools + GPT import)

```
BEMdraw script.geom      ->  one .stl per electrode      (parametric CAD geometry)
BEMmesh  -o e_r.stl e.stl->  conditioned solver mesh     (run once per electrode)
BEMsolve -o out.gdf e_r.stl [V] ...  ->  surface charges (.gdf)   (the solve)
GPT deck: BEMcharges(...) or map1D_E_Ylm(...)            ->  field inside the tracker
```

Verified minimal example (sphere at 1 V): on-axis `fEz` reproduces the analytic `V·R/z²` to <1%. Template: [`../templates/bem_sphere.geom`](../templates/bem_sphere.geom) + [`bem_import.in`](../templates/bem_import.in).

## 1. BEMdraw — parametric geometry (`.geom`)

`BEMdraw [-hHv] script.geom [param=value ...]` → writes `.stl` (one per electrode). Scripted CAD (OpenCascade B-rep), values in whatever unit you choose, scaled **only** in `writeSTL(... in <unit>, ...)`.

- **Polylines:** `p = {-1,1} -> {-1,3} -> {1,3} -> close` (`close` = filled, `closewire` = hollow ring, none = open wire). Curves: `arc via {x,y}`, `arc bezier …`. Corners: `{1,1} fillet 0.5` / `chamfer d`.
- **3D from 2D:** `poly -> extrude h`, `poly -> revolve {ax,ay,az}[,angle]`, `loft(a,b)`, `sweep(sec,spine)`, `coilwires(...)` (coils).
- **Built-in shapes:** `sphere(c,r)`, `cylinder(start,end,r)`, `cone(s,e,r1,r2)`, `aabox(llb,urt)`, `aarect(ll,ur)`, `circle(c,r[,normal])`, `torus(c,R,r)`.
- **Booleans:** `a + b` (union), `a - b` (cut), `a and b` (intersect).
- **Modifiers:** `outershell` (hollow shell of outer faces — key for thin electrodes), `array n,{dx,dy,dz}` / `carray` (centered), `parray`/`pcarray` (polar), `fillet/chamfer [selection,] r`, `component`, `slice`, `offset`, `complement` (flip normals — dielectrics).
- **Transforms:** `translate/rotate/scale/mirrorplane {...}`, prefix `duplicate` to keep original. Predefined `xy2zx` rotates an xy-drawn profile onto the z propagation axis.
- **Output:** `writeSTL(solid in mm, "e.stl", angle)` — `angle` = triangulation resolution in degrees (5–20). Also `writeSTEP`, `writeWIRES(wires in mm,"coil.gdf",angle)` for coils.

## 2. BEMmesh — condition the mesh

`BEMmesh [-s angle] [-j nCPU] [-l min] [-u max] -o e_r.stl e.stl [neighbor.stl ...]`

Turns a visualization mesh into a near-equilateral solver mesh. Run **once per electrode**; list neighbouring electrodes as trailing args for local refinement where they nearly touch. `-s angle` = max smooth angle (default 20; sharper edges are "creases"). Pair a low `writeSTL` angle with a higher `-s`, e.g. `writeSTL(...,5)` + `BEMmesh -s 10`.

**A flat electrode face is not refined — and nothing warns you.** `BEMmesh` honours the STL as given: a
planar slab written as a box keeps **two triangles per face**, and the resulting field is then wrong by
a factor 2–4 *silently*. Measured on a grid/anode cell (5 kV across 0.64 mm, 12 184 triangles,
`BEMsolve -j 4` = 5 min 27 s): `E_z` = −2.0 MV/m below the grid against an applied −0.50, −6.4 against
−10.0 above, and `∫E_z dz` over the gap = **3.5 kV against 5.07 kV applied** — every field number in
the run is off by ~30 % before tracking starts. `-s`/`-l` cannot fix it: `BEMmesh` refuses to refine a
flat face, and the obvious cure (`aarect` → subdivide → extrude) is rejected as `Unsupported mesh topology`.
Build plane electrodes from an **array of small boxes** (or a `scattermesh` slab) so the faces carry
triangles, then gate the solve on `/∫E·dz = applied voltage/` along a field line before you use it.

## 3. BEMsolve — solve surface charges

```
BEMsolve [-hHmvzZ] [-j nCPU] [-p precision] [-d file.vtp] [-n nfold] [-g ground.stl]
         [-l line.gdf] [-L xyz.gdf] [-r restart.gdf] [-o out.gdf]
         mesh1.stl [e1] mesh2.stl [e2] ... [coilN.gdf] [chargesN.gdf]
```

- `-p precision` → residual ≤ 10^−precision (4–6 typical). `-j` cores. `-n k`/`-N k` = k-fold z symmetry / anti; `-m`/`-M` zx-mirror; `-z`/`-Z` xy-mirror (exploit symmetry to shrink the solve).
- `-g ground.stl` = fixed 0 V electrode. `-d file.vtp` writes the mesh+solution+error for ParaView. `-r` restart from a prior solution.
- **Positional inputs:** `meshN.stl` = electrode (solved at 1 V, others grounded); a trailing **number** after a mesh marks it a **dielectric** with that permittivity ratio (`… diel.stl 10`); `coilN.gdf` = magnetostatic coil wires; `chargesN.gdf` (columns `x,y,z,q`) = image/induced charges. Per-triangle voltages via a sibling `mesh.V.gdf` (`x,y,z,V`).
- **`-l line.gdf`** → on-axis multipole / spherical-harmonic expansion (up to 6th order): 49 columns `reYlm=l_m` (+ `x,y,z,dte`). Feeds `map1D_E_Ylm`.
- **Output:** GDF with global mesh + one `electrode` group per input (named by the mesh filename) holding `q` (charge at 1 V) and `Vtarget`.

## 4. Import the field into GPT

| Element | Use |
|---|---|
| `BEMcharges(ECS, "out.gdf", [opts], "mesh1", V1, "mesh2", V2, …)` | full 3D field as fixed Barnes-Hut charges; set electrode voltages here without re-solving. Writes `Vbem`, `EkinVbem`. |
| `map1D_E_Ylm(ECS, "line.gdf", ["electrode"], fac, [opts])` | fast near-axis 6th-order expansion (>10× faster; valid near axis). `fac` = electrode voltage. |
| `map1D_B_Ylm(ECS, "line.gdf", fac)` | magnetostatic analogue (name a coil). |
| `scattermesh(ECS, "surf.stl") scatter="sm";` | STL surface as a collision/removal boundary (raw `writeSTL`, not BEMmesh). |

`BEMcharges` options: `"Oversample",N` (N² points/triangle), `"Rplummer",R` (softening), `"BEMtheta",θ` (tracking speed), `"Zminmax",zmin,zmax`, `"Magnetostatic"`/`"Electrostatic"`, `"Voutside",V`.
`map1D_E_Ylm` options: range `"Zmin"/"Zmax"/"Rmax"`; Maxwell-safe `"m_select"/"m_drop"/"m_max"/"m_scale"`; testing-only `"l_*"`.

Example (Einzel lens): `BEMcharges("wcs","I", "einzel.gdf", "Oversample",3, "elec_r.stl", -3817);`

## 5. BEM-specific gdfa progs

- `dr_50` — 2× centroid-subtracted median radius (= FWHM for a round Gaussian); also `dx_50`,`dy_50`.
- `Eccentricity` — `sqrt(1−b²/a²)` of the fitted xy-ellipse (0 round … 1 line).
- **Virtual-source-size** family (robust, discards outer 25%): `vss_dx50`/`vss_dy50`/`vss_dr50` (source size), `vsz_*` (optimal source-plane z), `vsx_*`/`vsy_*` (median position there).

## Worked example

The manual's end-to-end case ([`manuals/GPT-BEM.md`](manuals/GPT-BEM.md) §6) is a 3-electrode **Einzel lens array**: `BEMdraw` (revolve + apertures + `outershell` + 1/8 symmetry) → `BEMmesh -s 10` each → `BEMsolve -n 4 -m -p 5 -g grnd_r.stl elec_r.stl` → track with `BEMcharges` + `aberrations(7,…)`. Consult it when building a real lens; the shipped template is the minimal sphere.
