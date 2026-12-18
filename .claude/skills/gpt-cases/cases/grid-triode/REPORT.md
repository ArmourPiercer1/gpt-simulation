# grid-triode — build report

Scope run: **S0** (planar CL diode), **S2/S3** (one periodic cell of the real round-wire mesh, BEM), plus
the arithmetic for representation **(C)**. S4–S7 not attempted. Decks in `decks/`, reproduced by `decks/run.sh`.
Cathode Ø8 mm (A = 5.027×10⁻⁵ m²), d_gk = 0.15 mm (S0) / 0.14 mm (cell), p = 100 µm, 2a = 20 µm, model height
0.50 mm at 10 MV/m ⇒ 20× the grid field; perveance 5.215×10⁻³ A V^−1.5.

## 1. Target 1 — Child–Langmuir. **Not reproduced; the recipe fails, and here is why.**
I_CL(70 V) = 3.05 A, I_CL(250 V) = 20.6 A (analytic, 1-D).
`decks/01-diode-cl.in` launches a steady stream, `Q = Nfac·I_CL·T_em` (`T_em = 3d/v_a = 9.07×10⁻¹¹ s`),
`spacecharge3Dmesh("Cathode")` as the §4.8.2.2 image-charge plane, emission over `[T_em/2, T_em]` so
`I_emit = 2·Nfac·I_CL`. Eight runs, 1500 particles, ~20 s each:

| Nfac | 0.6 | 0.9 | 1.2 | 1.8 | 2.7 |
|---|---|---|---|---|---|
| crossed / 1500 | 1500 | 1213 | 988 | 696 | 476 |
| f·I_emit [A] | 3.66 | 4.44 | 4.83 | 5.10 | 5.24 |

It saturates — but at ≈**5.1 A, 1.7× the CL value, not at it** — and only at 3–4×I_CL, so the flow is never
CL-limited in the right sense. The field diagnosis is unambiguous (figure, left): at every charge level the
field at the launch plane is **≈0 instead of the ballistic −0.467 MV/m** — the space charge over-shields the
cathode — while the integrated current still exceeds CL, and the last `tout` shows most particles still below
z = 10 µm at t = 2T_em.

Diagnosis: (i) particles start at rest at z = 1–2 µm, but CL needs ρ ∝ z^(−2/3) at the cathode, which a uniform
PIC mesh with Δz ≈ 7 µm cannot carry — the first cell is asked to hold the singular part; (ii) the launch sheet
therefore puts the virtual cathode ahead of where CL puts it and the flow does not relax inside 22 T_em;
(iii) two estimators of the current (fixed-window flux vs f·I_emit) disagree by 5×, a symptom of the same pile-up.

**Verdict**: `spacecharge3Dmesh` + the image-charge pair does *not* give planar CL to 2 % at this aspect ratio
(150:1). Fixes, in order: (a) inject at z₀ ≈ 5 µm with `v(z₀) = v_a(z₀/d)^{2/3}`, ρ ∝ z^{1/3};
(b) `"MeshNtotal",[nx,ny,nz]` with nz ≥ 200; (c) `accuracy(6)`. Not a CL validation until (a)+(b) are done.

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
`case-diode-cl.png` — (a) field at the launch plane for Nfac = 0.6/1.2/2.7 vs the ballistic −V/d, pinned at ≈0;
(b) the CL law vs the simulated flow. `case-cell-bem.png` — (a) E_z at x = 25 µm (mid-hole) and x = 50 µm
(grazing a wire) with both applied gap fields; (b) ∫E_z dz against the two-gap ideal.

## 7. What is trustworthy
Trustworthy: the CL/perveance/transmission arithmetic (§3, §4), the BEM pipeline, its cost and the ∫E dz gate
(§2, §5), the Read shift's sign and 0.035 coefficient, the diagnosis in §1. Not trustworthy: any number from the
BEM field amplitude, and the S0 transmitted current — recorded with their failure mode, not a headline.
