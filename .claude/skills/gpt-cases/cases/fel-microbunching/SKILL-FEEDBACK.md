# SKILL-FEEDBACK — GPT deck idioms verified while building `fel-microbunching`

Everything below was hit or verified with the Oct-2024 GPT build; no claim here is from reading the
manual alone. Deck examples: `decks/*.in` in this case directory.

## 1. Element / statement syntax that actually works

* **Every non-sector element takes a coordinate-system transform as its second argument**:
  `drift("wcs","I",L)`, `screen("wcs","I",z)`, `quadrupole("wcs","I",L,Go)`, and
  `rectmagnet("wcs","z",pos,a,b,B,dl,b1,b2)` (there the second argument is the *beam axis*, not a
  transform). Omitting it gives `Error: Invalid transformation`, which never names the culprit.
* `setparticles(name, nps, mass, charge, Qtot)` — mass/charge are `me`, `qe` (negative for electrons);
  `Qtot` carries the sign. Distributions: `setxdist/setydist/setzdist(name,"g",mean,sigma,cut,order)`,
  `setGdist(name,"g",gamma,sigma_gamma,...)`, `setGBxdist/...("g",0,eps_n/sigma_x,...)`.
* **Chirp**: `addzdiv(set, 0, div1)` adds `dδ/dz` in units of [1/m] *if* you use
  `div1 = (me*c*c/abs(qe))*(gamma-1)*h`. Verify with a two-screen run: `h = -34.4` gave a measured
  `dδ/dz = -34.33`. The nominal [eV/m] unit is easy to get wrong by a factor γ; always verify.
* **Ripple**: `addzoscillation(set, alpha, kz)` with `kz = 2π/λ` in **m⁻¹**; it realises
  `z → z + (alpha/kz)·sin(kz·z)`, so the bunching at that wavelength is `b ≈ alpha/2`
  (alpha = 0.15 → b = 0.075, measured 0.0748).
* `rectmagnet`: field only for `|x-xc| < a/2` and `|z-pos| < b/2`, entry/exit planes ⟂ z, so the bend
  angle is `L_b/ρ` with `ρ = p/(eB)` — **energy dependent**. `b1` = entry Enge coefficient, `b2` = exit
  one (in m⁻¹; `2/gap` is the manual's suggestion). `b2 = 0` is *not* "don't care": it means "no exit
  fringe", which breaks the entry/exit symmetry (§4).
* `if( !defined(x) ) x = default ;` plus `gpt -o out.gdf deck.in nps=20000 h=-34.4 nfac=4` is the
  cheapest way to make one deck serve every scan. String overrides work too (`mode="2"` via int compare).
* `writedG();` must come before the screens; `outputvalue("k0", value);` writes a named block.

## 2. Reading the `.gdf`

* `screen("wcs","I",z)` → `position` blocks **with** `t`. `tout` and `snapshot` → `time` blocks
  **without** `t`. `easygdf.load` in Python, or `gdfa` in the shell.
* Longitudinal coordinate: `z` is the absolute z; bunch length must be taken as `-c*(t - median(t))`
  (equivalently `z - median(z)`) — using raw `z` folds the bunch's drift into the length.
* `dG` is **Δγ**, not Δγ/γ: a mean `dG = -0.315` at γ = 489 is a 0.064 % energy loss. Divide by γ
  before quoting relative energies.
* A `screen` at `z = 0` in a beam that starts at `z = 0` catches only ~half the particles
  (10002/20000). Start the beam 10 mm upstream or ignore the first screen.
* Charge from the file: `Q = abs(q*nmacro).sum()`, not the CLI value (screens subsample).

## 3. `csr1d` / `spacecharge3Dmesh`

* `csr1d("NoCoulomb")` = CSR only; `csr1d()` = CSR + 1-D Coulomb. **Never** add a `spacecharge*`
  element to either — that double-counts. `csr1d()` cost 2.6× the wall time and changed the gain by
  1 % at these parameters.
* Without `MinCurvature` set, `csr1d("NoCoulomb")` prints
  `Warning: Performance: Please set a nonzero radius of curvature using "MinCurvature"` and runs fine.
* `CSRprecision 3 → 6`: **bit-identical** results here (so don't pay for it). `Points 4 → 16` changed
  the gain by 0.3 %. `MeshNfac 1 → 4` (CSR segments 27 → 108 at 20 k particles) changed it by
  **+16 %** — the mesh is the dominant numerical knob and it biases the gain *upward*.
* `randomize;` is a **no-op** with the default particle set: it is a deterministic Hammersley
  sequence, so two "independent" runs are bit-identical. For a real noise study change `nps`, not the
  seed.
* `spacecharge3Dmesh` must resolve the **modulation wavelength**, not just the bunch envelope. The
  rule "6–10 mesh lines per σ" is necessary and far from sufficient: for a 15 % ripple at
  λ = 50 µm in a σ_z = 200 µm bunch, |Z_LSC| came out 9.4 / 30 / 60 / 76 / 89 / 94 Ω/m at
  nbz = 48 / 64 / 96 / 128 / 192 / 256 lines, against 93 Ω/m from the mesh-free
  `spacecharge3Dtree` and 96–100 Ω/m from the analytic formula. The criterion is
  **≈ 10 cells per λ at the exit** (here nbz ≈ 5σ_z/(λ/10) = 200); below that the mode is
  numerically damped, roughly as (cells/λ)². Extract a *slope* of the energy modulation over
  several screens, never one screen.
* **Never set `"MeshBoxAccuracy",0`** on `spacecharge3Dmesh` with a long, small-box beam: in this
  deck it either hangs (>500 s for a 0.4 m drift) or writes a 0/160-byte `.gdf` with exit status 0.
  The default (0.3) and small values such as 0.01 work. Pinning the box with `MeshBoxSize` already
  does what one wants; `MeshBoxAccuracy` is not the knob to tighten it.
* `dtmax` is a pure *cost* knob, not an accuracy knob: with an adaptive integrator, `dtmax = 1·σ_z/c`,
  5·σ_z/c and 20·σ_z/c gave **bit-identical** dG, bunching and |Z| (30.21 Ω/m at 64 z-lines) in
  619 / 132 / 51 s — the step is set by accuracy, not by dtmax. Use the largest value that still
  converges one test run. (The CSR `dtmax ≲ L_b/c` rule is a separate, real constraint.)
* **`accuracy(n)` is cheap to check and not worth raising blindly.** `accuracy(4)` vs `accuracy(6)`
  in a 0.4 m 3-D space-charge drift at 128 z-lines gave the *same* |Z| (76.02 vs 76.02 Ω/m) in
  127 s vs 86 s. What is *not* reliable is the wall time: the identical `accuracy(6)` run once took
  86 s and another time had not written a byte after 900 s (killed), the only difference being how
  many other `gpt` processes were running. Symptom: a run that hangs without a solver error and
  leaves a 0-byte `.gdf`. Number: 86 s → >900 s, same deck, same knobs. Sentence: always wrap `gpt`
  in `timeout`, run one `gpt` per directory at a time, and check `.gdf` size before analysing
  rather than trusting the exit status.
* **Long runs can die silently in this harness**: `MeshNfac 8` and `dtfac=4e-4` both vanished after
  ~10 min with a 0-byte `.gdf`, no error and no exit status (only the MinCurvature warning in
  stderr). A 1 nC LSC 3-D run is slow but does finish (~15 min); the 4 nC compressed case did not
  finish in 15 min. Always check the output size and treat a 0-byte `.gdf` with exit 0 as a failure.

## 4. Errors found in the case brief (worth fixing upstream)

1. `R56 = -2θ²(L1 + 2L2/3)` is **6.6 % too large** for finite-length rectangular bends; the exact
   geometric trace of the same four arcs gives 20.30 mm and GPT 20.36 mm (0.3 %). The thin-lens
   `-2θ²L1` is 8.3 % low, not the claimed 15 %.
2. The brief attributes the R56 shift to the Enge fringe `b1`: **wrong**. b1 = 400/800/2000 changes
   R56 by < 0.2 %. The realised bend angle is 2.75–2.77° vs 2.768° nominal.
3. The sign in the brief is negative; with `rectmagnet` and a fixed z-extent the measured R56 is
   **positive**, so compression needs `h < 0` (head decelerated).
4. T3 (achromaticity < 0.1 mm) is **incompatible with the manual's recommended `b1 = 2/gap`**:
   R16 = 2.16 mm with it, 6.92 mm with b1 = b2 = 2/gap, 0.135 mm with no fringe. The geometry is fine;
   the Enge fringe's energy-dependent edge focusing is not achromatic.
5. "A Q = 0 run shows b = const to 1 %" is not a valid expectation: kinematic (T566) washout costs
   **22 %** of the Lagrangian bunching through this chicane. Quote collective gains relative to the
   Q = 0 run at the same screen, never against b(s = 0).
6. `I_peak = Qc/(√(2π)σ_z)` under-predicts the real histogram peak of a compressed beam (496 A vs
   584 A here) because the compressed profile is peakier than a Gaussian. Report both.
7. The LSC impedance formula in the brief, `Z = iZ0/(πkr_b²)[1-(kr_b/γ)K1(kr_b/γ)]`, is **correct**
   and gives 100.2 Ω/m at λ = 50 µm, r_b = 0.3 mm; the quoted 96 Ω/m is its long-λ limit
   `iZ0k/(4πγ²)(1+2ln(γ/kr_b))`. GPT (mesh-free `spacecharge3Dtree`) gives 93.0 Ω/m, i.e. 4 % below
   the long-λ value and 7 % below the full K1 — the analytic formula is good to < 10 %, the hard part
   is the *mesh*, not the formula. At this bunch length the *LSC* term is negligible for the gain
   (0.98 × the Q = 0 bunching); the gain is CSR, and the reason the textbook CSR gain is 2–4× too big
   is phase, not the impedance (§6, third bullet).
8. T6 in the original report (138.6 Ω/m) was wrong twice: it used `I_1 = 2 I0 b` where the k-component
   of the current is `I0 b` (factor 2), and it read a mesh that did not resolve λ (another factor
   ~1.5 at the old 27-line mesh, unbounded below). The converged value is 94 ± 2 Ω/m.
9. `GLmm` (Gauss–Laguerre FEL interaction) exists in the manual; "GPT cannot do FEL gain" is wrong.
   It was not exercised here — a verification case does not need it — but the report should say so.

## 5. Analysis recipes

```python
z  = -c*(t - np.median(t))                       # longitudinal coordinate
b  = abs(np.exp(1j*k*z).sum())/len(z)            # bunching at wavenumber k
kL = k0 * sigma_z0/sigma_z(s)                    # Lagrangian (co-moving) wavenumber
G  = b_coll(kL)/b_Q0(kL)                         # collective gain, same screen
A  = 2*abs((dG*np.exp(1j*k*z)).sum())/len(z)     # energy-modulation amplitude at k, dG = Delta gamma
Z  = (dA/dL)*mc2/e / (I0*b)                      # |Z| from A(s) = e|Z| I(k) s/mc^2, I(k)=I0*b
```
The `I(k) = I0*b` (not `2 I0 b`) point is worth repeating: for `I(z) = I0(1+alpha cos kz)` the
bunching is `b = alpha/2` and the *Fourier component of the current at k* is `I0 alpha/2 = I0 b`.
Using `2 I0 b` halves the extracted impedance. (The DC energy loss, by contrast, is driven by `I0`.)
R56: `np.cov(z, delta)[0,1]/np.var(delta)` on a `Q = 0`, `±1 %` run with a point source. The
`cov/var` fit is insensitive to the screen position inside a drift, and both s = 11 m and 12 m gave
20.355 mm.

## 6. Physics numbers worth carrying between decks (machine-neutral)

* **A chirped bunch in a chicane does not keep its bunching at Q = 0.** Symptom: the "control" run
  loses 20 % of `b` between entry and exit. Number: `T566 = −30.3 mm` (coefficient of δ²) for a
  0.5 m/10.35 m four-bend chicane at 250 MeV; with the chirp `δ = h z` (h = −34.4 m⁻¹) the term
  `T566 δ²` is a z-dependent phase error of ~0.5 rad at λ = 50 µm. Sentence: measure `T566` from a
  point-source `±1 %` run (`fit z = R56 δ + T566 δ²`), map the entry particles through
  `z + R56 δ + T566 δ²`, and use *that* map as the kinematic baseline; do not assume `b` is constant.
  A gain quoted against `b(s=0)` can then come out **below 1** even when the collective term is real.
* **The gain in a chicane at 50 µm is CSR, not LSC.** Symptom: adding only `spacecharge3D` changes
  the exit bunching by < 2 %, adding only `csr1d("NoCoulomb")` by 18 %. Number: `G_LSC ≈ 0.98`,
  `G_CSR ≈ 1.18` at 250 pC, 60 µm bunch, 50 µm ripple. Sentence: compute the two terms separately
  before attributing a gain; at these bunch lengths the LSC contribution is unmeasurable.
* **The steady-state CSR impedance does not over-predict the *energy modulation*; the gain is lost to
  phase, not to impedance.** Symptom: the textbook kernel `G = exp(C k0 R56 (4π/Z0) I0 Z L/(γ I_A))`
  gives 1.6–6.2 (one bend → four bends, `Z_CSR = 1.881 (Z0/4π) k^(1/3)/ρ^(2/3)` = 595 Ω/m) while the
  simulation gives 1.18. Number: the measured energy modulation per bend (6.5/8.3/11/20 ×10⁻³) is
  0.65–1.0 × the steady-state prediction at the *modulation* current `I(k) = I0 b` (not `2 I0 b`;
  using `2 I0 b` is what made it look like `0.4 Z_ss`). The kernel's error is that it assumes the
  CSR modulation arrives in the phase that converts optimally through the remaining `R56`; in the
  simulation it arrives 180° out of phase, so it adds a *quadrature* component and only the
  quadrature part of `b` grows. Sentence: check the *phase* of the
  energy modulation against the density ripple before blaming the impedance, and do not insert the
  compressed current together with the entry `b` (that double-counts compression and gives 6+).
