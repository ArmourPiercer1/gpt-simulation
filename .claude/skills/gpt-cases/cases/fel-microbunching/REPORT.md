# fel-microbunching — CSR-driven microbunching in a 4-bend chicane

`decks/{r56,chicane,lsc_drift,single_bend}.in`, GPT build of Oct 2024, 20 000 particles unless noted.
`run.sh` regenerates every `.gdf`; `analyze.py` rebuilds the figures and prints the headline numbers.
Reduced deck of CASE §3: 250 MeV (γ = 489), ρ = 10.35 m, Lb = 0.5 m (θ = 0.0483), L1 = 4.0 m,
L2 = 1.0 m, 250 pC, σ_z = 200 µm, σ_δ = 2e-5, r_b = 0.3 mm.

| # | quantity | measured | target (tolerance) | verdict |
|---|---|---|---|---|
| T1 | chicane R56 (fit z vs δ, s = 11 m) | **+20.355 mm** | −21.9 mm ±5 % | fail 6.6 %, but the formula is wrong, GPT is right (§1) |
| T2 | compression C = σ_z(0)/σ_z(end) | **3.32** (200 → 60.3 µm) | 4 ±5 % | fail (−17 %); equals 1/(1+h·R56_meas) exactly |
| T2 | peak current | **584 A** histogram, 496 A Gaussian-equiv | 600 A | +2.7 % histogram, −17 % Gaussian |
| T3 | achromaticity R16 after B4 | **+2.16 mm** (b1 = 2/gap, b2 = 0); 0.135 mm without fringe | < 0.1 mm over ±1 % | fail — the Enge fringe, not the geometry (§3) |
| T4 | |dG|/m × ρ^(2/3), ρ = 10.35 vs 20.70 m | 1.225/1.150 (Lb = 1.0 m) and 0.920/0.872 (Lb = 2.0 m) | ±10 % | **pass** (6.5 %, 5.2 %); exponent −0.757/−0.744 |
| T5 | dG sign & shape | 97 % negative, mean −0.315 (−0.064 % of 250 MeV), core −0.488, +0.047 overshoot at the head | dG < 0, zero ahead of head | qualitative, mostly |
| T6 | LSC |Z| at λ = 50 µm | **138.6 Ω/m** from the linear growth of the quadrature modulation in 4 m | 96 Ω/m ±30 % | fail +43 %, and mesh-dependent — not verifiable (§6) |
| T7 | gain G = b(k0C)/b_Q0(k0C) | **1.176** (default mesh), 1.363 (MeshNfac 4), 1.225 (100 k) | 2–5 (factor 2) | at the low edge: 2/1.18 = 1.7, Γ = 0.08 vs 0.4–0.8 m⁻¹ |
| T8 | gain is collective | Q = 0: b falls 0.0748 → 0.0585 (**−22 %**) | const to 1 % | **fail** — kinematic (T566) washout (§5) |

Headline: the deck reproduces the geometry to 0.3 % and the CSR scaling to 6 %, gives a gain of order
1.2–1.4 (Γ ≈ 0.08 m⁻¹) instead of 2–5, and shows that the `Q = 0` "control" is no control at all:
compression itself destroys 22 % of the bunching at fixed Lagrangian wavenumber, so every collective
gain must be quoted relative to the Q = 0 run at the same screen.

## 1. Stage 0 — R56 (T1, capability question 1)

`cov(z,δ)/var(δ)` at s = 11 m and 12 m: **+20.355 mm**. Exact 1-D trace of the same four arcs with
R = ρ(1+δ) → 20.297 mm (**GPT +0.3 %**); CASE formula −2θ²(L1+2L2/3) → −21.782 mm (6.6 % too large);
thin lens −2θ²L1 → −18.670 mm (8.3 % too small, not the 15 % claimed). Achieved bend angle 2.75–2.77°
vs nominal 2.768°, and b1 = 400/800/2000 changes R56 by < 0.2 % — **the Enge fringe is not the cause**
(CASE §4.1). The cause is the finite-length rectangular bend: at fixed θ, shrinking Lb gives
20.30 (0.5 m) → 19.36 (0.2) → 18.89 (0.05) → 18.77 mm (0.01), so the thin-lens limit is approached
from above and 21.78 is never reached. In this deck's convention R56 > 0, so compression needs
**h < 0** (head decelerated); a positive-h run was verified to debunch.

## 2. Compression (T2)

σ_z 199.94 → 60.30 µm; Gaussian peak current 149.5 → 495.9 A, actual histogram peak 173.7 → 584.2 A
(the compressed profile is peakier than a Gaussian). 1/(1+h·R56_meas) = 1/(1 − 0.700) = 3.33 at
h = −34.4 m⁻¹: the 17 % shortfall *is* the 6.6 % R56 shortfall levered by 1/(1+hR56). C = 4 needs
h = −36.9 m⁻¹ (not run).

## 3. Achromaticity (T3, capability question 3')

R16 = dx/dδ at s = 12 m: **+2.16 mm** with the recommended `b1 = 2/gap, b2 = 0`; +6.92 mm with
`b1 = b2 = 2/gap`; **+0.135 mm with b1 = b2 = 0** (⟨x⟩ = 0.000 vs −2.0 and −6.7 mm). The exact
geometric trace gives 0.000 mm: the geometry is achromatic, the energy-dependent edge focusing of the
Enge fringe field in the bend plane is not. T3 is unreachable at the recommended fringe setting.

## 4. CSR scaling, sign and magnitude (T4, T5)

One 0.5 m bend, 60 µm/250 pC beam, `csr1d("NoCoulomb")`, same θ, ρ = 10.35 vs 20.70 m; total mean dG
at the bend exit ÷ Lb: 0.5915 for Lb = 1.0/2.0 m (predicted 2^(−2/3) = 0.6299, **6.5 % off**) and
0.5973 for 2.0/4.0 m (**5.2 % off**) → T4 passes, with a fitted exponent of −0.757/−0.744 (12 %
steeper than −2/3). Per-metre loss falls along a bend (0.29 → 0.12 /m), so only same-θ ratios are
meaningful. In the chicane dG = −0.315 mean at the exit, 97 % of particles negative, deepest in the
core; the extreme head overshoots to +0.047, i.e. the wake is not literally zero ahead of the head.

## 5. Collective gain (T7) and the Q = 0 control (T8)

Lagrangian b at k = k0·σ_z(0)/σ_z(s): Q = 0 0.0748 → 0.0585, CSR 0.0688, LSC 0.0575, `csr1d()`
0.0681. Growth is confined to s = 6.5–11 m: G = b_coll/b_Q0 = 1.004 → 1.159 (10.5 m) → **1.176**
(11 m); Γ = ln G/2 m = **0.081 m⁻¹**, 5–10× below prediction. LSC alone gives 0.982 (no growth, as
predicted: G_LSC ≈ 0.1 is unmeasurable); `csr1d()` adds nothing over `csr1d("NoCoulomb")` (1.163 vs
1.176) at 2.6× the wall time. The un-normalized b would give Γ < 0, which is exactly the T8 lesson:
non-linear compression (T566) washes out 22 % of the bunching, so the "Q = 0 control" must be a
*numerical baseline*, not a claim that b is constant.

## 6. Numerics: what the gain number is worth

Noise floor 1/√N = 7.1e-3 at 20 k; exit b = 0.069 is 10× above it, so the gain is measurable but the
numerical error dominates the statistical one. Solid: 20 k/40 k/100 k → b = 0.0688/0.0694/0.0722
(+5 % at 100 k, where Nsegs = 46 instead of 27); `Points 4 → 16` changes G by 0.3 %; `CSRprecision
3 → 6` is bit-identical; `randomize;` is a no-op (default set is a Hammersley sequence). Not solid:
**`MeshNfac 1 → 4` (Nsegs 27 → 108) raises G to 1.363 (+16 %)**; `MeshNfac 8` and the `dtfac = 4e-4`
run both died silently after ~10 min leaving a 0-byte `.gdf` → quote **G = 1.2–1.4, Γ = 0.08–0.15 m⁻¹**. The same caveat kills T6: 138.6 Ω/m at
`MeshNfac 1` (134.2 Ω/m when the ripple amplitude doubles, so the extraction is linear) but a 120×
larger modulation at `MeshNfac 4` — `spacecharge3Dmesh` at 20 k particles does not resolve a 15 µm
modulation. `dtmax = Lb/c = 1.67 ns` throughout (the manual's CSR condition); the CASE's
`dtmax = σ_z/c` is 2500× finer and did not complete in 20 min, so it was not adopted.

## 7. Out of reach, and files

No FEL gain was simulated: `GLmm` (Gauss–Laguerre, SASE or seeded) exists but was not exercised, and
its mode count dominates the answer; the case verifies impedance and R56 physics, not amplification.
Stage 1 (1 nC/500 MeV), Stage 2 (two chicanes) and an absolute CSR impedance were not attempted.
Files: `decks/r56.in` (stage 0), `decks/chicane.in` (`mode` 0 = Q = 0, 1 = `spacecharge3Dmesh`,
2 = `csr1d("NoCoulomb")`, 3 = `csr1d()` — never mix), `decks/lsc_drift.in` (T6),
`decks/single_bend.in` (T4), `run.sh`, `analyze.py`, `figures/fig{1_r56,2_current,3_spectrum,
4_gain_scaling}.png`.
