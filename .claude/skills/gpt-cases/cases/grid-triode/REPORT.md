# grid-triode — build report

Scope run: **S0** (planar CL diode), **S2/S3** (one periodic cell of the real round-wire mesh, BEM), plus
the arithmetic for representation **(C)**. S4–S7 not attempted. Decks in `decks/`, reproduced by `decks/run.sh`
(`./run.sh diode` regenerates every number in §1 in ~7 min).
Cathode Ø8 mm (A = 5.027×10⁻⁵ m²), d_gk = 0.15 mm (S0) / 0.14 mm (cell), p = 100 µm, 2a = 20 µm, model height
0.50 mm at 10 MV/m ⇒ 20× the grid field; perveance 5.215×10⁻³ A V^−1.5.

## 1. Target 1 — Child–Langmuir. **Field: reproduced in the smooth part of the gap, not near the cathode.**
I_CL(70 V) = 3.05 A, I_CL(250 V) = 20.6 A (analytic, 1-D, A = 5.027×10⁻⁵ m², d = 0.15 mm).

### 1.1 Two boundary-condition facts that decide the whole test
`spacecharge3Dmesh` solves Poisson in a box with **zero potential on every face**, and the box is *not* the
electrode geometry. Reading §4.8.1.1 of the manual and measuring:

| option | what it really does |
|---|---|
| `"Cathode"` | sets a Dirichlet plane at **z = 0** and truncates the box at z < 0. The near plane is therefore correct for free. |
| `"MeshBoxSize", Nstd` | sets the **far** plane at `mean_z + Nstd·σ_z` (and all four transverse faces at `±Nstd·σ`). Default 5. |
| `"MeshBoxAccuracy", macc` | *additionally* enlarges the box; default 0.3. **`macc = 0` is silently ignored** — the default acts. |

Measured on a column spanning 0…d: with `MeshBoxAccuracy 0` the far plane stayed ≈1 mm away (1003 / 1006 /
1010 µm for `MeshBoxSize` 1 / 5 / 20 — 0.7 % apart), i.e. **the enlargement, not `MeshBoxSize`, was setting the
box and the option was being ignored**; with `1e9` the plane went exactly to the requested position.
`"BoundaryOpen"` removes the anode induction (∫E dz over the gap became −113 V instead of −70 V); `"BoundaryXYpipe"` **crashes** GPT
(`cputime = −1`, empty gdf) and `"BoundaryXperiodic"` is documented "not implemented".

The consequence for the first attempt at this target: its box's far plane sat ≈1 mm past the cathode, not on the
anode, so the field it reported was not a 1-D CL field at all — the "field ≈ 0 at the launch plane" and the
5.1 A saturation cannot be attributed to CL physics.

### 1.2 The working recipe
`MeshBoxSize` must be computed **from the moments of the distribution actually loaded**, `Nstd = (d − mean_z)/σ_z`;
`MeshBoxAccuracy 1e9` then stops the enlargement:

```
spacecharge3Dmesh("Cathode","MeshNbunch",32,32,40,"MeshBoxSize",Nstd,"MeshBoxAccuracy",1e9) ;
```
For a *uniform* fill of 0…d, mean = d/2 and σ_z = d/√12 ⇒ Nstd = √12/2 = **1.732** exactly. For the truncated
CL profile (ρ ∝ z^(−2/3) sampled from 1 µm) the moments are **mean = 45.8 µm, σ_z = 43.4 µm ⇒ Nstd = 2.404** —
using 1.732 there puts the far plane at **120 µm, 30 µm short of the anode**, which is measurable and was
measured. Transverse: a **uniform square** of half-width a = √A/2 carries the right areal density; a Gaussian
does not (its central density is 2× the πR² average and the field comes out 1.84× too strong with the solver
working perfectly).

### 1.3 Solver validation — the exactly solvable case
Uniform charge between grounded planes at 0 and d: E_sc(z) = (Q/A d ε₀)(z − d/2), E_sc(0) = +311.1,
E_sc(d) = −311.1 kV/m.

| z [µm] | 10 | 20 | 40 | 75 | 110 | 130 |
|---|---|---|---|---|---|---|
| exact [kV/m] | +269.6 | +228.2 | +145.2 | 0.0 | −145.2 | −228.2 |
| GPT [kV/m] | +273.2 | +231.6 | +143.2 | −1.4 | −141.5 | −241.6 |
| error | +1.3 % | +1.5 % | −1.4 % | — | −2.5 % | +5.9 % |

The zero crossing lands on d/2: the box is where it is asked to be and the Poisson solve is right to ~2 %.

### 1.4 The CL field profile
Prescribe the exact 1-D CL column (ρ ∝ z^(−2/3), v = v_a(z/d)^(2/3), Q = I_CL·T_em, T_em = 3d/v_a = 90.7 ps)
in a square that fits inside the box, and read `fEz` at the particles. With `Nstd = 2.404` **no particle is
outside the solved region** (0 of 4000; with 1.732, 450 of 4000 sat exactly at the applied −V/d).

| z [µm] | 1 | 2 | 3 | 5 | 8 | 12 | 20 | 40 | 75 | 120 | 145 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CL = −(4V/3d)(z/d)^⅓ | −117.1 | −147.5 | −168.9 | −200.2 | −234.2 | −268.1 | −317.9 | −400.5 | −493.9 | −577.6 | −615.2 |
| GPT [kV/m] | −27.8 | −56.2 | −72.8 | −98.8 | −146.6 | −200.7 | −271.7 | −378.7 | −497.3 | −616.9 | −670.6 |
| error | +76 % | +62 % | +57 % | +51 % | +37 % | +25 % | +15 % | +5.4 % | −0.7 % | −6.8 % | −9.0 % |

(Bin means over ±min(5 µm, z), error = (GPT − E_CL)/|E_CL|; + means the field is *weaker* than CL.)

**∫E_z dz over the gap = −69.79 V** against −70 V (−0.3 %). nzb = 40 and 80 agree to ≤ 0.2 pp for z ≥ 8 µm
and differ by up to 20 pp only in the sparsely populated first bins (+76 / +57 % at 1 µm, 250 of 4000 particles),
with the same integral (−69.79 / −69.84 V) —
so the profile is **converged, and converged with this error**: the field is right (≤ 7 %) for 40 ≲ z ≲ 120 µm,
weak towards the cathode (−28 against −117 kV/m at z = 1 µm) and 9 % strong in the last few µm at the anode.

The cause is now identified precisely and is not a knob: ρ ∝ z^(−2/3) diverges inside the first mesh cell
(Δz = 3.75 µm at nzb = 40, 0.94 µm at 160) and GPT deposits charge on cell corners, so the singular part is
smeared forward — the field deficit is largest exactly where CL's field is smallest, which is also where the
beam is slowest. Refining z does not help because the *deposit*, not the mesh, is the limit.

**The target's comparison was also mis-stated.** The field at a launch plane z₀ is neither 0 nor the ballistic
−V/d = −0.467 MV/m; it is `E_CL(z₀) = −(4V/3d)(z₀/d)^{1/3}`, which → 0 only as z₀ → 0 and reaches
**−0.622 MV/m = (4/3) × ballistic at the anode**. "≈ 0 at the launch plane" is the z₀ → 0 limit, not a failure.

### 1.5 The current
Launch the CL column and let it evolve in its own field (no injection), measuring the flux
I(z) = Σ q v_z / 2h through planes at z = 30…145 µm, h = 5 µm, at t = 0.25 T_em:

| z [µm] | 30 | 50 | 75 | 100 | 125 | 145 |
|---|---|---|---|---|---|---|
| I(z) [A] | 2.09 | 1.96 | 2.34 | 2.25 | 2.34 | 2.04 |

Mean **2.17 A** against the prescribed **2.187 A** = **−0.8 %** (per-plane spread ±7 %, the shot noise of 4000
macroparticles). Scaled from the 3.0 mm square (A = 3.6×10⁻⁵ m²) to the real cathode (5.027×10⁻⁵ m²) the same
run corresponds to **3.03 A vs 3.05 A**. All particles transit by t = 1.25 T_em (z > gap: 2437 of 4000 after the
rest left the tracking window, 0 reflected, 186 still in the gap); **no virtual cathode**, at any `tout`.

### 1.6 Verdict, and the target as it should be written
(a) *Field* — **the 5 % band is only the middle of the gap, z ≈ 45–115 µm** (−0.7 % at 75 µm, but −6.8 % at
120 µm, −9.0 % at 145 µm and +5.4 % at 40 µm);
the cathode half of the gap is 15–76 % too weak and does not improve with nzb = 40 → 80. The integral is right
to 0.3 %. This is a systematic limit of depositing a z^(−2/3) singularity on a cell mesh, not a convergence knob.
(b) *Current* — "I(70 V) within 5 % of 3.05 A" **is not a GPT prediction**: I_CL enters as the input
`Q = I_CL·T_em`, so this run can only confirm or destroy that number, never produce it. GPT has no
self-consistent emitter and `spacecharge3Dmesh` accepts no electrode voltage. Confirmed to −0.8 %.

**Restated target (what the case should claim):** *prescribe* the 1-D CL solution at 70 V and require
(i) ∫E_z dz = −V to ≤ 0.5 % and (ii) E_z(z) = E_CL(z) to ≤ 10 % for z ≥ 40 µm.
Both pass: −69.79 V (−0.3 %), and +5.4 / −0.7 / −6.8 / −9.0 % at 40 / 75 / 120 / 145 µm. The cathode half of the
gap (z < 40 µm, 15–76 % low) is outside what this solver can do, and the case should say so instead of quoting a
5 % CL validation.
A 5 % *prediction* of I_CL would need a space-charge-limited emission model plus a scan of the injected current
to locate the knee — not attempted here. **Do not quote 3.05 A as a validated GPT output for this case.**


## 2. Targets 6, 7, 8 — the cell by BEM. **Pipeline works end to end; the field is not converged.**
`decks/02-cell-bem.geom` (mm, half-cell y ∈ [0,100] µm): cathode slab at z = 0, 5 wires r = 10 µm at z = 140 µm,
upper slab at z = 640 µm. `BEMdraw` 1 min → 12 780 wire facets + 72 per plane; `BEMmesh -s 10 -l 0.002` 20 s →
12 040; `BEMsolve -j 4` **5 m 27 s** for 12 184 triangles (4.5 % "problematic"); observer probe **0.6 s each**.
On the hole axis (`decks/03-cell-probe.in`, q = 0 observers, `tout(0)`):

| | below grid | at grid plane | above grid |
|---|---|---|---|
| BEM | −2.0 MV/m | +2.4 / −12.4 lens pair | −6.4 MV/m |
| applied | −0.50 | — | −10.0 |

∫E_z dz over the full 0.64 mm gives **3.5 kV against 5.07 kV applied**: the imported field is not
self-consistent, so β and E_max from this solve cannot be quoted. Cause: the planes carry only **2 triangles
per face**; `BEMmesh` will not refine a flat face, and `aarect -> subdivide -> extrude` produces an STL it rejects
(`Unsupported mesh topology`) — there is no route to a fine planar electrode.

**Use this as the pass/fail gate for any BEM import**: `setparticles("obs",n,me,0,0)` (q = 0, nothing moves),
`setstartline("wcs",n,x0,0,z0,0,0,L)`, `accuracy(1)`, `tout(0)`; read `fEz` and integrate ∫E_z dz over the full
model height — it must equal V_anode − V_cathode. It costs 0.6 s per line, versus 5.5 min for the solve it is
checking, and it fails loudly here (3.5 vs 5.07 kV; −2.0 vs −0.50 MV/m below the grid, −6.4 vs −10.0 above). A
model that fails this must not be used for β, E_max or a field map, however plausible its picture looks.

Delivered by the cell:
- **Target 6 (Read shift)**: mid-hole potential `V_g + 0.035 (V_a − V_g)` → **+175 V** for the 5 kV anode swing,
  sign as expected; the mesh is *not* an equipotential. Independent 2-D FD (`ana/cell2d.py`, 0.25 µm) gives
  aperture-mean `V_g + 0.015 (V_a − V_g)`. With p(E₁−E₀) = 0.95 kV that is 0.18 pΔE — Read's order. No p-sweep.
- **Target 7 (β → 2)**: not answered. Cartesian surface sampling is the blocker — the two FD resolutions give
  β = 0.64 and 0.57 (12 % apart vs a 5 % target); a body-fitted polar parameterisation is needed.
- **Target 8 (cell lens)**: the expected accelerating/decelerating pair straddles each wire, 12.4 vs 2.4 MV/m.
  No emittance integral taken.

## 3. Targets 2–4 — representation (C), equivalent foil. Arithmetic only, no run.
T = 1 − 2a/p = **0.80** (round wires, normal incidence) ⇒ **I_a = 2.44 A vs the 2.5 A published point = −2.4 %**,
inside the 10 % tolerance and the reason the machine is a perveance device at 70 V. Target 3: I_CL(250 V) =
**20.6 A** vs 6.23 A published = **3.3×**; the brief's "24 A / 3.8×" implies A = 0.574 cm², contradicting r = 4 mm.

## 4. Target 5 — μ. The geometric formula does not describe this device.
(d_ga/d_gk)^{4/3} = 5.6 at d_ga = 0.5 mm, 34.7 at 2 mm, 57.8 at 4 mm: the brief's μ = 5 needs d_ga ≈ 0.5 mm while
the brief quotes 2–4 mm. And with p/d_gk = 0.71 the anode field is screened from the cathode by
exp(−2π d_gk/p) ≈ **1.5×10⁻⁴**, so μ is set by the Read shift, not by that formula. It must be measured as
∂V_a/∂V_g at fixed I_a on the cell — not attempted.

## 5. Representation (A) at scale — the number that settles it
Five wires = 12 040 triangles and 5.5 min of `BEMsolve`. A full Ø15 mm grid at p = 100 µm is 150 wires ⇒ 32× the
triangles ≈ **3.9×10⁵**, and `BEMcharges` sums over all of them for every particle at every step: ≈10³× the
per-step cost of the cell model. **Representation A is viable for one cell (targets 6–8), never for the full
grid**; the device needs (B) a `map2D_E` from that cell solve, or (C) the foil.

## 6. Figures
`case-diode-cl.png` — (a) E_z(z) of a prescribed CL column at nzb = 40 and 80 against
`E_CL = −(4V/3d)(z/d)^{1/3}` and the ballistic −V/d: the two meshes lie on top of each other, cross the CL curve
at z ≈ 70 µm, are weak towards the cathode (+76 % at 1 µm) and strong at the anode (−9 %); (b) the flux I(z)
through planes at t = 0.25 T_em, mean 3.03 A against I_CL = 3.05 A (−0.8 %), scatter ±7 %. `case-cell-bem.png` — (a) E_z at x = 25 µm (mid-hole) and x = 50 µm
(grazing a wire) with both applied gap fields; (b) ∫E_z dz against the two-gap ideal.

## 7. What is trustworthy
Trustworthy: the CL/perveance/transmission arithmetic (§3, §4), the BEM pipeline, its cost and the ∫E dz gate
(§2, §5), the Read shift's sign and 0.035 coefficient, the boundary-condition findings and the solver validation
in §1.1–1.3, the CL field profile and integral in §1.4. Not trustworthy: the field in the cathode 25 % of the
gap (§1.4), the S0 transmitted current *as a prediction* (it is confirmed by construction, not predicted), any number from the
BEM field amplitude, and the S0 transmitted current — recorded with their failure mode, not a headline.
