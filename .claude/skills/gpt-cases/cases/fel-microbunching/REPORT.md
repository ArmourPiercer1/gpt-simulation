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
| T4 | \|dG\|/m × ρ^(2/3), ρ = 10.35 vs 20.70 m | 1.225/1.150 (Lb = 1.0 m) and 0.920/0.872 (Lb = 2.0 m) | ±10 % | **pass** (6.5 %, 5.2 %); exponent −0.757/−0.744 |
| T5 | dG sign & shape | 97 % negative, mean −0.315 (−0.064 % of 250 MeV), core −0.488, +0.047 overshoot at the head | dG < 0, zero ahead of head | qualitative, mostly |
| T6 | LSC \|Z\| at λ = 50 µm | **94 Ω/m** (256 z-lines), 93.0 Ω/m mesh-free, 89.2 Ω/m at 192 lines; 9.4 Ω/m at 48 lines | 96 Ω/m ±30 % | **pass** (2 % vs the long-λ value, 6 % vs the full K1 form) — but only with ≈10 mesh cells per λ (§7) |
| T7 | gain G = b(k0C)/b_Q0(k0C) | **1.176** (default), 1.16–1.37 over the whole numerical band (nfac 1–4, npow 0.5, 20–100 k, npts, prec) | 2–5 (factor 2) | 2.4× below the low edge; Γ = 0.08 vs 0.4–0.8 m⁻¹ — the kernel with our parameters gives 1.6–6.2, and the measured energy modulation matches the steady-state Z, so the shortfall is the *phase*, not the impedance (§5) |
| T8 | gain is collective | charge scan at two settings: compressed G = 1.000/**1.187**/0.542/0.382 at 0/0.25/1/2 nC, uncompressed G = 1.000/0.995/0.896/0.302 at 0/0.25/1/4 nC; Q = 0 gives G = 1 by construction; T566 = **−30.3 mm** explains the 22 % "control" washout | G systematic in Q, G(Q=0) = 1 | **pass** (20–70× the noise) — but the collective term *changes sign*: the 2–5 gain does not appear at any charge tested (§6) |

Headline: the deck reproduces the geometry to 0.3 %, the CSR scaling to 6 %, the LSC impedance to 6 %
and the 4-bend gain to ~1.2 — and it shows that two "obvious" numbers were wrong: the old 138.6 Ω/m
LSC impedance (a factor-2 current-convention error plus an under-resolved mesh, now **94 Ω/m**) and
the old "the Q = 0 control keeps b constant" (compression itself removes 22 % of the Lagrangian
bunching through T566 = −30.3 mm, so every collective gain must be quoted relative to the Q = 0 run at
the same screen). The gain is CSR, not LSC; it is ~1.2, not 2–5, and the single-stage kernel is
exponentially sensitive to which wavenumber and current are inserted (1.6 for one bend at k0, 6.2 for
four, 9.6 for one bend at the compressed wavenumber), which is itself larger than the factor-2 tolerance.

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

## 5. Collective gain (T7)

Lagrangian b at k = k0·σ_z(0)/σ_z(s): Q = 0 0.0748 → 0.0585, CSR 0.0688, LSC 0.0575, `csr1d()`
0.0681. Growth is confined to s = 6.5–11 m: G = b_coll/b_Q0 = 1.003 (6.5 m) → 1.159 (10.5 m) →
**1.176** (11 m); Γ = ln G/2 m = **0.081 m⁻¹**. The complex collective addition at the exit is
|Δb| = 0.0153 at 53° to the Q = 0 phasor (mostly quadrature), which is why |b| grows by 17.6 % while
the vector difference is 26 % of b. LSC alone gives 0.982: at these parameters the LSC contribution is
unmeasurable, **the gain is CSR**. `csr1d()` adds nothing over `csr1d("NoCoulomb")` (1.163 vs 1.176)
at 2.6× the wall time.

Why not 2–5? With this deck's own parameters the single-stage kernel
Γ = k0·R56·(4π/Z0)·I0·Z/(γI_A) gives **0.91 m⁻¹** (G = 1.58 for one bend, 6.2 for the 2 m of all four
bends; inserting the compressed wavenumber k_f = 3.3 k0 with Z(k_f) instead gives Γ = 4.5 m⁻¹, i.e.
G = 9.6 for a *single* bend) — the
formula is exponentially sensitive to those two conventions, by more than the factor-2 tolerance
itself. The impedance is *not* the problem: the measured per-bend energy modulation
(ΔA_dG = 6.5/8.3/11/20 × 10⁻³ at B1–B4) matches the steady-state CSR prediction at the modulation
current I(k) = I0·b, Δγ = Z_CSR·I(k)·L/(mc²/e), to within 35 % at every bend (fig. 6, right). What the linear
kernel assumes and the simulation does not give is **phase coherence**. The kernel's generator
rotates b by 90° per e-fold (b ∝ e^{iΓs}: modulation and density stay in quadrature while both grow);
in the simulation the modulation is deposited **anti-phase** with the density ripple at the first bend
(measured phase difference 180° at s = 0.5 m, where both are still at k0). And the measured
collective increment is a vector |Δb| = 0.0153 at 53° to b0 = 0.0585 — only |Δb|/b0 = 0.26. Even at
the optimal phase four bends could give at most G = 1.26, and at the observed 53° they give
√(1 + 0.26² + 2·0.26·cos 53°) = 1.176, which is the measured value exactly. The kernel reaches 2.86 by
inserting the *compressed* current (584 A) and letting b grow exponentially; in the simulation the CSR
energy modulation (Δγ ≈ 6e-3 at the first bend, 300× the beam's own Δγ = 2e-5) makes k R56 Δγ ≈ 15,
so the conversion into density happens in the folding regime and saturates instead of exponentiating.
The shortfall is a **phase/kinematics** problem, not an impedance problem: the impedance is measured
correctly and matches theory (§7). What remains is the current convention (I0 = 150 A; using the
compressed 584 A multiplies Γ by 3.9 and is the most common way to reach the published 2–5).

## 6. The collectivity test (T8) and T566

The Q = 0 run is not flat: b falls 0.0748 → 0.0585 (−22 %) at fixed Lagrangian wavenumber. A
point-source (±1 %) run gives the quadratic momentum compaction, fitting z = R56 δ + T566 δ²:
**R56 = 20.344 mm, T566 = −30.31 mm**. The entry distribution is chirped (δ = h z, h = −34.4 m⁻¹), so
across the compressed bunch δ spans ±7e-3 and the T566 term is a z-dependent phase error of order
k·T566·δ² ≈ 0.5 rad at λ = 50 µm. Mapping the entry particles through z + R56 δ + T566 δ² reproduces
the simulated exit bunching **0.0587 vs 0.0585**, while R56 alone leaves 0.0738: **T566 explains the
whole 22 % "control" washout**, and any gain quoted against b(s = 0) would be biased low (it would
even come out < 1).

The collective test is a charge scan at two machine settings, because the kinematic baseline is
different in each:

* **h = 0** (no compression): the Q = 0 bunching is flat (0.0750 → 0.0750 — no compression, so the
  T566 washout is absent too), and any b(Q) change is therefore collective. Measured G = 1.000 / 0.995 / 0.896 /
  0.302 at Q = 0 / 0.25 / 1 / 4 nC: **the collective term at h = 0 is destructive** (the CSR
  energy modulation has no compression to convert it back and instead decoheres the ripple),
  and its magnitude grows steeply with Q.
* **h = −34.4 m⁻¹** (the physics case): the kinematic baseline is the 22 % washout above; the same
  charge scan gives G = 1.000 / 1.187 / 0.542 / 0.382 at Q = 0 / 0.25 / 1 / 2 nC (a 4 nC compressed
  point is not in `run.sh`: it does not finish in 15 min).

So the collective term is not a small correction: in the compressed case it adds 19 % at the design
charge and then turns *destructive* between 0.25 and 1 nC; in the uncompressed case it is destructive
at every charge. The signature that makes it collective rather than numerical is that |G − 1| grows
with Q (the compressed curve peaks at the design charge and falls by 2.6× at 1 nC), that the
1/√N = 1 % noise floor is 20–70× below those changes, and that both scans use the same
CSR model, the same screen and the same estimator. The collapse at high charge is the *same* R56
phase mixing that produces the kinematic washout, now driven by the CSR-induced energy spread: the
measured modulation A_dG = 0.17 at 4 nC is δ_CSR = Δγ/γ ≈ 3.5e-4, so at the compressed
wavenumber the phase slip across the remaining chicane, k_f R56 δ_CSR ≈ 3 rad — a full decoherence.

What the test can show: that G − 1 changes strongly and systematically with Q (the signature of a
collective term), that switching off the compression removes the amplification, and that the
positive gain exists only in a narrow low-charge window. What it cannot show: the *sign* of the
impedance (only magnitude and phase enter b), and an absolute Γ — for that the T566 map and the
finite bunch length would have to be modelled to better than the 20 % that separates 1.18 from 1.0.

## 7. The LSC impedance (T6), measured properly

The observable is the linear growth of the k0 energy modulation in a 0.4 m drift,
A_dG(s) = 2|Σ dG e^{ikz}|/N = e|Z| I(k) s/(mc²), with the **modulation current** I(k) = I0·b (for
I(z) = I0(1+α cos kz), b = α/2 and the k-component of the current is I0α/2 = I0b, *not* 2I0b).
I0 = Qc/(√(2π)σ_z) = 149.5 A, b = 0.0748, so I(k) = 11.2 A. The old 138.6 Ω/m used 2I0b (factor 2)
and a mesh that did not resolve λ.

| mesh lines n_z | 48 | 64 | 128 | 192 | 256 | tree (mesh-free) |
|---|---|---|---|---|---|
| cells per λ | 2.4 | 3.2 | 6.4 | 9.6 | 12.8 | ∞ |
| \|Z\| [Ω/m] | 9.4 | 30.2 | 76.0 | 89.2 | **94.3** | **93.0** |

Long-λ LSC formula 96.5 Ω/m, full K1 form at k0 100.2 Ω/m: the converged value (**94 ± 2 Ω/m**) is
within 2 % of the long-λ estimate and 6 % of K1 — the analytic formula is fine, the mesh was the
problem. The criterion is **≈10 cells per modulation wavelength** at the exit (here
n_z ≥ 5σ_z/(λ/10) = 200); below that the mode is damped steeply (roughly quadratically in 1/(cells per λ)). What else was checked
(at n_z = 128): transverse lines 8/16/24/32 → 74.7/75.8/76.0/76.1 Ω/m (converged at 8, the LSC field
is transversely smooth); box 5σ vs 10σ vs 20σ → 76.02/76.03/76.05 (no effect); Dirichlet vs
`BoundaryOpen` → 76.04 vs 76.02 (no effect at this box); 40 k particles → 75.7 (0.5 % down, no
trend); `accuracy(6)` → 76.02 (bit-identical to `accuracy(4)`). The λ scan checks the
extraction against a *different* k: with the production 192-line mesh, λ = 100 µm (19 cells/λ) gives
**63.6 Ω/m against 61.0 Ω/m** from the full K1 form (+4 %), and the measured k-scaling
|Z|(50 µm)/|Z|(100 µm) = 1.40 against 1.63 from the long-λ formula — the same 5 % level of agreement
as at 50 µm. (At 128 lines the same run reads 61.0,
i.e. the apparent 0.02 % agreement there is a coincidence of the mesh error.) A σ_x scan at the same mesh (150/300/450/600 µm → 98.3/76.0/63.2/54.4 Ω/m vs
K1 122/100/88/79) reproduces the *shape* of the 1/σ_x² trend (ratios to the 300 µm point agree to
5-8 %) while sitting 20-30 % low, exactly the z-mesh error at 128 lines; those three runs are
exploratory (`sigx=` knob, 130 s each) and are not in `run.sh`. The `MeshBoxAccuracy 0` idiom
recommended elsewhere **hangs or writes a 0-byte file** with this beam and must not be used; leave
the default and pin the box with `MeshBoxSize` instead.

## 8. Numerics: what the gain number is worth

Noise floor 1/√N = 7.1e-3 at 20 k; exit b = 0.069 is 10× above it. The band over every numerical knob
tried (20 k default, 40 k, 100 k, `MeshNfac` 2/4, `MeshNpow` 0.5, `npts` 4/16, `CSRprecision` 3/6) is
**G = 1.176–1.373, median 1.21** — the two transverse-accuracy knobs (`MeshNfac 4`: 1.364,
`MeshNpow 0.5`: 1.373) both push it up by 16 %, `20 k → 100 k` particles by 5 %, and nothing in the
default direction pushes it below the 1.176 default; with both models on it is 1.163 (LSC slightly
cancels). Quote **1.18 (+0.20 / −0.00) ± 0.05 (statistics)**: the uncertainty is one-sided because
every accuracy knob raises G. `Points 4 → 16` changes G by 0.3 %, `CSRprecision 3 → 6` is
bit-identical, `randomize;` is a no-op (the default set is a Hammersley sequence). `MeshNfac 8` and `dtfac = 4e-4` both died silently after ~10 min leaving a
0-byte `.gdf`; a 4 nC LSC 3-D run is slow but does finish. `dtmax = Lb/c = 1.67 ns` in the chicane
(manual's CSR condition); in the pure-drift T6 deck `dtmax = 1, 5, 20 σ_z/c` give a *bit-identical*
impedance (30.21 Ω/m at 64 lines) in 619 / 132 / 51 s, so on this deck the integrator is
adaptive enough that `dtmax` is a pure cost knob worth 12× — the CASE's `dtmax = σ_z/c` is correct but
unnecessary. Wall times are
*not* reproducible: the identical `accuracy(6)` drift run took 86 s in one batch and had written
nothing after 900 s in another, the only visible difference being how many `gpt` processes were
running — every run is wrapped in `timeout` and every `.gdf` is size-checked before use.

## 9. Out of reach, and files

No FEL gain was simulated: `GLmm` (Gauss–Laguerre, SASE or seeded) exists but was not exercised, and
its mode count dominates the answer; the case verifies impedance and R56 physics, not amplification.
Stage 1 (1 nC/500 MeV), Stage 2 (two chicanes) and an absolute CSR impedance were not attempted.
Files: `decks/r56.in` (stage 0, also the T566 fit), `decks/chicane.in` (`mode` 0 = Q = 0,
1 = `spacecharge3Dmesh` nb³, 2 = `csr1d("NoCoulomb")`, 3 = `csr1d()` — never mix;
`h = 0` is the no-compression collective test), `decks/lsc_drift.in` (T6, all mesh knobs),
`decks/single_bend.in` (T4), `run.sh` (re-running it resumes: a completed `.gdf` is skipped),
`analyze.py` (also writes `figures/summary.json`, every headline number in one place),
`figures/fig{1_r56,2_current,3_spectrum,4_gain_scaling,5_lsc_impedance,6_gain_kernel,7_collective}.png`.
