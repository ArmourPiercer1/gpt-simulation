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
* `spacecharge3Dmesh` at the default mesh does not resolve a 15–50 µm current modulation: the energy
  modulation at λ = 50 µm came out 120× larger with `MeshNfac 4` than with the default. Any LSC
  impedance extracted at 20 k particles / default mesh is not converged.
* **Long runs die silently in this harness**: `MeshNfac 8` and `dtfac=4e-4` both vanished after
  ~10 min with a 0-byte `.gdf`, no error and no exit status (only the MinCurvature warning in
  stderr). Always check the output size and treat >10 min single gpt invocations as unreliable.
* `dtmax`: the manual's CSR condition is `dtmax ≲ L_b/c` (1.67 ns here, 33 s/run). The CASE's
  `dtmax = σ_z/c` is 2500× finer and did not finish in 20 min at 20 k particles — use `L_b/c` and say
  so.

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
7. The LSC impedance formula in the brief, `Z = iZ0/(πkr_b²)[1-(kr_b/γ)K1(kr_b/γ)]`, is dimensionally
   wrong as printed (it must be `kr_b/γ` inside and the `k` in the prefactor cancels nothing);
   its long-λ limit `iZ0k/(4πγ²)(1+2ln(γ/kr_b))` is what reproduces the quoted 96 Ω/m.
8. `GLmm` (Gauss–Laguerre FEL interaction) exists in the manual; "GPT cannot do FEL gain" is wrong.
   It was not exercised here — a verification case does not need it — but the report should say so.

## 5. Analysis recipes

```python
z  = -c*(t - np.median(t))                       # longitudinal coordinate
b  = abs(np.exp(1j*k*z).sum())/len(z)            # bunching at wavenumber k
kL = k0 * sigma_z0/sigma_z(s)                    # Lagrangian (co-moving) wavenumber
G  = b_coll(kL)/b_Q0(kL)                         # collective gain, same screen
Z  = (dA/dL)*gamma*mc2/e / (2*I0*b)              # |Z| from the linear growth of 2|<dG e^{ikz}>|/N
```
R56: `np.cov(z, delta)[0,1]/np.var(delta)` on a `Q = 0`, `±1 %` run with a point source. The
`cov/var` fit is insensitive to the screen position inside a drift, and both s = 11 m and 12 m gave
20.355 mm.
