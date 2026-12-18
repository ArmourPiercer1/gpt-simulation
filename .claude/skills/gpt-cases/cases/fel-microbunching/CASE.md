# Microbunching in an FEL drive beam (LSC + CSR in a chicane)

**One line**: a 250–500 MeV photoinjector bunch, chirped and compressed in a 4-dipole magnetic
chicane; must GPT reproduce the geometric `R56`, the `ρ^(-2/3)` steady-state CSR loss, and an
exponentially growing density ripple at λ = 50 µm — i.e. a *growth rate*, not a trajectory.

## 1. Real machine anchor

LCLS compresses in two chicanes: BC1 at 250 MeV (830–850 → ~195–200 µm rms) and BC2 at 4.30–4.54 GeV
(→ 20 µm, |R56| 10–50 mm, nominal 24.7) [1][2][3]. FLASH: 146 MeV D-chicane (R56 122–255, set 142 mm)
then 450 MeV S-chicane [4], 0.5–1 nC, 1.3–2.2 kA, 1.5–3.5 mm mrad slice ε_n [5]. EuXFEL: 130/700/
2400 MeV, R56 = −100/−54/−20 mm [6]. The *simulation* geometry is the DESY-2002 CSR benchmark chicane
shipped with GPT's own CSR manual (500 MeV, 1 nC, ρ = 10.35 m, four 0.5 m bends, 200 → 20 µm) [8],
with the beam scaled to LCLS BC1.

| quantity | value | source |
|---|---|---|
| LCLS BC1 energy / \|R56\| | 250 MeV / 39 mm | [1] |
| LCLS BC1 compression | 830–850 µm → 195–200 µm rms | [2][3] |
| LCLS BC2 energy / \|R56\| | 4.30–4.54 GeV / 24.7 mm (range 10–50) | [2][1] |
| LCLS peak current (gun → BC1 → BC2) | ~100 A → ~450 A → ~4 kA | [1] |
| FLASH BC1 (146 MeV) / BC2 (450 MeV) | \|R56\| 122–255 (set 142) mm / 6-dipole S-chicane | [4] |
| FLASH beam: charge, peak current, slice ε_n | 0.5–1 nC, 1.3–2.2 kA, 1.5–3.5 mm mrad | [5] |
| EuXFEL E1/E2/E3, R56 | 130/700/2400 MeV, −100/−54/−20 mm | [6] |
| SXFEL (gain-formula reference case) | 0.5 nC, 208.4 MeV, R56 = 48 mm, I0 = 60 A, σ_E = 6.5 keV, r_b = 0.4 mm | [7] |
| benchmark chicane (deck) | 500 MeV, 1 nC, ρ = 10.35 m, Lb = 0.5 m, θ = 0.0483 rad | [8] |
| initial ripple in that deck | `addzoscillation`, kz = 25/σ_s ⇒ λ = 50 µm, α = 0.2 | [8] |
| CSR steady-state impedance coeffs | `-iA`, A = 1.63i − 0.94 (i.e. Re:Im = 1.63:0.94) | [9] |
| Saldin klystron gain + LSC impedance | Eq. (1)–(2) of [7]; see §2 | [7] |

## 2. Physics targets (falsifiable)

Write `θ = Lb/ρ`, drifts `L1` (B1–B2) and `L2` (B2–B3). **All numbers below are for the reduced deck
of §3** (250 MeV, γ = 489, ρ = 10.35 m, Lb = 0.5 m ⇒ θ = 0.0483, L1 = 4.0 m, L2 = 1.0 m,
Q = 250 pC, σ_z = 200 µm, σ_δ = 2e-5, r_b = 0.3 mm).

| # | target | analytic relation | tolerance |
|---|---|---|---|
| T1 | chicane `R56` | `R56 = -2θ²(L1 + 2L2/3)` = **−21.9 mm** (thin-lens [16] `-2L1θ²` = −18.7 mm underestimates by 15 % when L2 = L1/4; fit z(δ), don't trust either) | 5 % |
| T2 | compression / peak current | `C = 1/(1+hR56)`; h = −34.4 m⁻¹ ⇒ **C = 4**, σ_z 200 → 50 µm, I_peak 150 → 600 A (I = Qc/√(2π)σ_z) | 5 % |
| T3 | achromaticity | after B4: `R16 = R26 = 0` ⇒ ⟨x⟩, ⟨x′⟩ independent of δ | < 0.1 mm over ±1 % δ |
| T4 | CSR loss scaling | mean `|dG|` **per metre of bend** × ρ^(2/3) is constant (Re Z ∝ ρ^(−2/3)); compare ρ = 10.35 vs 20.70 m | 10 % |
| T5 | CSR loss sign/size | dG < 0 everywhere, zero ahead of the bunch head; |dG| for the 1 nC / 200 µm case of order 10⁻³–10⁻² (see [8] Fig. dG vs z) | qualitative |
| T6 | LSC energy modulation | in a drift, `Δγ/γ` from `Z_LSC(k) = iZ0/(πkr_b²)[1-(kr_b/γ)K1(kr_b/γ)]`, long-λ limit `iZ0k/(4πγ²)(1+2ln(γ/kr_b))`; at λ = 50 µm, r_b = 0.3 mm: **96 Ω/m** | 30 % |
| T7 | microbunching growth (**the case**) | `b(k,s) = b0 + ∫K b`, kernel `K = ikR56(4π/Z0)·I_b Z∥/(γI_A)·exp(−k²U²σ_δ0²/2)` [9]; single-stage `G = Ck|R56|·(I0/(γI_A))·(|Z|/Z0)·exp(−½C²k²R56²σ_δ²)` [7] | factor 2 in G |
| T8 | gain is *collective* | `b(k)` grows monotonically through the chicane; a `Q = 0` run shows `b = const` to 1 % | — |

Derived estimates to check against (arithmetic in the deck log, not a black box): with C = 4,
k = 2π/50 µm = 1.2566e5 m⁻¹, Ck|R56| = 1.10e4, I0/(γI_A) = 1.8e-5, |Z_LSC·L|/Z0 ≈ 0.5 (over 2 m of
drift) ⇒ G_LSC ≈ 0.1 (i.e. *below unity*); |Z_CSR| ≈ 595 Ω/m ⇒ over 2 m of bend |Z|/Z0 ≈ 3.2 ⇒
G_CSR ≈ 3.5. So the expected measurable gain at 50 µm is **G ≈ 2–5, Γ = ln G/L_bend ≈ 0.4–0.8 m⁻¹**,
not 10³ — the huge published LCLS/FLASH gains are at λ ≲ 10 µm and after two stages [10][11][12].

**Growth-rate definition used throughout**: `Γ ≡ (1/L_bend)·ln[b(k,s_f)/b(k,s_0)]`, with
`b(k) = |FFT of z-histogram| / N` at the chosen λ; the stage gain is `G = exp(Γ·L_bend)`. Report
`b` at ≥ 4 screens inside the chicane so Γ comes from a straight-line fit of `ln b` vs `s`, not
from two points.

### Status after the verification run (details in `REPORT.md`)

| # | measured | verdict |
|---|---|---|
| T1 | R56 = +20.355 mm (GPT) vs −21.9 mm formula | formula 6.6 % off; GPT 0.3 % from the exact trace — pass (the formula is the outlier) |
| T2 | C = 3.32, I_peak = 584 A (histogram) / 496 A (Gaussian) | −17 % vs C = 4; equals 1/(1+hR56_meas) exactly |
| T3 | R16 = +2.16 mm (b1 = 2/gap), 0.135 mm (no fringe) | **fail** at the recommended fringe; geometry OK |
| T4 | ρ-exponent −0.757/−0.744, ratios 6.5 %/5.2 % | **pass** (10 %) |
| T5 | dG mean −0.315, 97 % negative, +0.047 head overshoot | pass qualitatively |
| T6 | \|Z_LSC\| = 94 Ω/m (converged; 93 mesh-free; 9.4 at 48 z-lines) | **pass** (2 % vs 96, 6 % vs 100); needs ≈10 cells/λ |
| T7 | G = 1.176 (band 1.176–1.373), Γ = 0.081 m⁻¹ | 2.4× below "2–5"; CSR not LSC; phase-limited (§5) |
| T8 | compressed G = 1.000/1.187/0.542/0.382 at 0/0.25/1/2 nC (4 nC not run); uncompressed G = 1.000/0.995/0.896/0.302 at 0/0.25/1/4 nC; T566 = −30.3 mm | **pass** as a collectivity test (systematic in Q, ≫ noise); the Q = 0 "control" is not b = const, and the collective term changes sign — no 2–5 gain at any charge |

## 3. GPT modelling plan

Elements: `setparticles`/`setzdist`/`setGdist`/`addzdiv` (chirp) + `addzoscillation` (ripple) [13];
four alternating `rectmagnet("wcs","z",…,B,dl,b1,b2)` [14]; optional `csr1d("NoCoulomb")` **or**
`spacecharge3Dmesh`, never both [15]; `writedG`; `tout`; `screen`. Keep `accuracy(6)`,
`dtmax = σ_z/c` (both verified not to matter, REPORT §8), 20 000 particles, |R56|-measurement run at Q = 0.

**Stage 0 — reduced deck (the milestone, ~11 m of beamline, 20 000 particles, minutes).**
(a) *One number first*: `setparticles(2000,me,qe,0)`, `setzdist "d"`, `setGdist "u",γ0,±1 %`,
4-bend chicane, one `tout` after B4; fit `z` vs `δ` ⇒ **R56 = −21.9 mm ± 5 %** (T1). This is the
deck that proves the geometry before any collective physics is switched on.
(b) Then the same chicane with 250 pC, `addzoscillation(α=0.15, kz=2π/50 µm)`, `Q=250 pC`, two runs
(`spacecharge3Dmesh` only, then `csr1d("NoCoulomb")` only) plus one `Q=0` control; FFT the density
at each `tout` ⇒ **Γ ≈ 0.4–0.8 m⁻¹, G ≈ 2–5** (T7), with the LSC-only and CSR-only gains separated.
(c) `writedG` on the `csr1d` run ⇒ T4/T5 (ρ^(−2/3) scaling in two runs).

**Stage 1 — facility-like**: 500 MeV / 1 nC / σ_z = 200 µm (DESY-2002 numbers [8]) and LCLS-BC1-like
250 MeV with σ_δ = 4e-6 (2 keV slice spread, Landau factor `exp(−½C²k²R56²σ_δ²)` ≈ 1) — the gain
should rise here, and this is where GPT's noise floor starts to matter.

**Stage 2 (optional)** — two chicanes + drift, gain = G1·G2, reproducing the `few × 10²` TTF
amplification [12]; 2× Stage 1, only if the 1/√N noise is under control.

## 4. Capability questions this case settles

1. Does a 4× `rectmagnet` chicane reproduce `R56 = -2θ²(L1 + 2L2/3)` to 5 %, or does the Enge fringe
   `b1` shift it beyond that (the manual warns the realised bend angle falls short of the input θ)?
2. Does `csr1d` reproduce `Re Z_CSR ∝ ρ^(-2/3)` (T4) and the sign/zero-ahead-of-head structure of
   `dG(z)` (T5) — i.e. is the implemented steady-state 1-D impedance the Murphy/Derbenev one?
3. At 20 000 particles (b_noise ≈ 1/√N = 7e-3), is a gain of 2–5 at λ = 50 µm measurable above noise,
   and is the residual growth in the `Q = 0` run really zero (T8)?
4. Does `spacecharge3Dmesh` in a drift reproduce the 1-D free-space LSC impedance, including its
   `1 + 2 ln(γ/kr_b)` dependence on r_b and γ (T6) — i.e. is the mesh resolve the bunch, not the pipe?
5. Do `CSRprecision`, `MeshNfac`, `MeshNpow` (documented as *adding* noise) change the fitted Γ by
   more than the T7 tolerance? If yes, the "growth rate" is a numerical artefact.
6. Does `Points 4` vs `Points 16` (the manual's 1-D validity test) differ by < 20 % at θ = 0.048?
7. Does `setextrapolate(σ_z/c)` + starting 10 mm upstream of B1 (as in the shipped deck) change R56
   relative to starting at the B1 entrance plane?

## 5. What NOT to expect

- **No chamber shielding.** `csr1d` has no beam-pipe model ("shielding … will be added using mirror
  bunches" — future work) [15]; LCLS/FLASH/XFEL chicanes are shielded, so absolute gains will be high.
- **1-D longitudinal CSR only**: no transverse dependence of the received field, slices fail at full
  compression (roll-over), poor at multi-GeV + large deflection angles [15]. Do not attempt 4.5 GeV BC2.
- **No true shot-noise ensemble**: `randomize` + 20 k particles gives b_noise ~ 7e-3; shot-noise-to-
  saturation needs ≥ 1e6 particles and MPI. No laser-heater damping unless put in as initial σ_δ.
- **No optical radiation / wave optics**; no exit-transient or edge-radiation refinement beyond the
  retarded-field history; no 3-D CSR. **No FEL lasing** (that needs `GLmm` + `Unduplan`/`Undueqfo`).
- No linac wakefields (`Wakefield` exists but is not what this case tests); CSR-induced emittance
  growth in the dispersive drifts is noise-dominated here and is not a target.

## 6. References

1. M. Dohlus, *Bunch compression in LCLS and European FEL* (DESY, 2006), slides 1–2 — https://www.desy.de/xfel-beam/data/talks/talks/dohlus_-_rf_param_sensitivity_lcls_xfel_20060821.pdf
2. P. Emma, *Design, Parameters, and Tolerances for the LCLS Second Bunch Compressor Chicane, BC2*, LCLS Linac Note, SLAC (2006) — https://www-ssrl.slac.stanford.edu/lcls/linac/notes/BC2.pdf
3. FEL 2004 proceedings, LCLS compression section (p. 94) — https://accelconf.web.cern.ch/f04/fel2004proceedings.pdf
4. DESY pubdb record 465206 (FLASH BC1 D-chicane R56 = 122–255 mm, set 142 mm; BC2 at 450 MeV S-chicane) — https://bib-pubdb1.desy.de/record/465206/files/revised.pdf
5. DESY thesis 07-040, Appendix A (FLASH parameters: 450/1000 MeV, 0.5–1 nC, 1.3–2.2 kA, 1.5–3.5 mm mrad) — http://www-library.desy.de/preparch/desy/thesis/desy-thesis-07-040.pdf
6. *Beam dynamics simulations for the European XFEL* (E1/E2/E3 = 130/700/2400 MeV; R56 = −100/−54/−20 mm) — https://www.desy.de/xfel-beam/s2e/xfel/Special/pC1000_10kA/XFEL_1nC_10kA.pdf
7. D. Huang, Q. Gu, Z. Wang, M. Zhang, K.-Y. Ng, *Analysis of the microbunching instability in a mid-energy electron linac*, arXiv:1406.6427 (SXFEL table; Saldin gain Eq. 1; LSC impedance Eq. 2) — https://arxiv.org/abs/1406.6427
8. GPT-CSR manual, §2 test case + Listing 1 (DESY-2002 4-magnet chicane deck, `addzoscillation("beam",amp,25/sigma_s)`) — `../gpt/reference/manuals/GPT-CSR.md`
9. B. Liu, C.-Y. Tsai, Y. Jiao, W. Liu, F. Zeng, W. Qin, arXiv:2403.19938 (steady-state CSR impedance `-iA(Z0/4π)k^(1/3)/|ρ|^(2/3)`, A = 1.63i−0.94; 4-bend R56 matrix) — https://arxiv.org/abs/2403.19938
10. Z. Huang, K.-J. Kim, *Formulas for coherent synchrotron radiation microbunching in a bunch compressor chicane*, PRST-AB **5**, 074401 (2002) — doi:10.1103/PhysRevSTAB.5.074401
11. Z. Huang, M. Borland, P. Emma, J. Wu, C. Limborg, G. Stupakov, J. Welch, *Suppression of microbunching instability in the LCLS*, PRST-AB **7**, 074401 (2004) — doi:10.1103/PhysRevSTAB.7.074401
12. E. L. Saldin, E. A. Schneidmiller, M. V. Yurkov, *Longitudinal space charge-driven microbunching instability in the TESLA Test Facility linac*, NIM-A **528**, 355 (2004) — doi:10.1016/j.nima.2004.04.067
13. GPT User Manual §4.2.2.2 (`addzoscillation`), §4.2.5 (`addzdiv`) — `../gpt/reference/manuals/UserManual-part1.md`
14. GPT User Manual §4.6 (`rectmagnet`, Enge fringe `b1`, apex geometry) — `../gpt/reference/elements.md`
15. GPT-CSR manual, limitations & `csr1d` options (`NoCoulomb`, `CSRprecision`, `Points`, no shielding) — `../gpt/reference/csr.md`
16. USPAS lecture (Rutgers 2015), *4-bend chicane* `R56 = -2L1θ0²` — https://uspas.fnal.gov/materials/15Rutgers/Lecture_Mo3.pdf
