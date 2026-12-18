# Aberration-corrected STEM probe formation

**One line**: the 200 kV cold-FEG column of a JEOL ARM200F / Nion UltraSTEM — gun, condenser doublet, round
objective lens, C3 corrector, aperture, sample — and whether GPT can reproduce its C3/C5/Cc, its residual
parasitic aberrations, and the probe-size minimum vs convergence angle α.

## 1. Real machine anchor

Anchor instrument: **JEOL JEM-ARM200F with the ASCOR probe (C3) corrector**, 200 kV, cold FEG [1,2]. Its
manufacturer spec table quotes both the *uncorrected* objective-lens C3 (5 mm) and the *post-correction*
residuals (C3 ≤ ±5 µm, A2/B2 ≤ 100 nm, S3/A3 ≤ ±3 µm, A4/B4/D4 ≤ 20 µm) — i.e. the whole aberration budget a
corrected probe lives on, before any paper. Second anchor, for the fifth-order/current-limited regime:
**Nion UltraSTEM 100/200** [3–5]. The intended "before/after" pair of coefficients (C3 = 1 mm → −37 nm,
C5 = 100 mm at 22 mrad) is the Peng-corrected vs uncorrected probe state reproduced in [6].

| quantity | value | source |
|---|---|---|
| beam energy | 200 kV (80 kV, 30 kV selectable) | [1] |
| gun | cold FEG W(310), ΔE = 0.33 eV FWHM, brightness ≥ 8×10⁸ A cm⁻² sr⁻¹ (= 8×10¹² A m⁻² sr⁻¹) [1]; CFEG, 0.3 eV on the second anchor [4] | [1], [4] |
| objective-lens C3, uncorrected | 5 mm (ARM200F); 1 mm for the 200/300 kV class column of [6] | [1], [6] |
| C3 after correction | ≤ ±5 µm (spec); −37 nm in the corrected state of [6] | [1], [6] |
| residual parasitic aberrations | A2 ≤ 100 nm, B2 ≤ 100 nm, S3 ≤ ±3 µm, A3 ≤ ±3 µm, A4/B4/D4 ≤ ±20 µm | [1] |
| C5, corrected | 100 mm in [6]; **≲ 4 mm is required** for 30 mrad + 1 Å, since C5α⁵ ≤ 0.1 nm (derived here) | [6], derived |
| Cc | ≈ 1.2 mm (typical for a 200 kV probe-corrected column; *not* in [1]) → Δf = CcΔE/E = 2.0 nm at 200 kV | typical, derived |
| convergence semi-angle α | 22 mrad (0.1 nm probe, ARM200F [10]); 30 mrad (UltraSTEM, 1.3 Å at 60 kV [3], <1 Å at 100 kV [4]); optimum 34.8 mrad at fixed current [5] | [3–5], [10] |
| probe size | STEM resolution 70.7 pm at 200 kV [1]; 65 pm aberration-limited, UltraSTEM 100 [5]; 66 pm at 10 pA, 77 pm at 100 pA [5] | [1], [5] |
| probe current | ≥ 1 nA into a 0.136 nm probe [1]; 30 pA at 30 mrad/<1 Å [4]; ~100 pA at 1.3 Å, 60 kV [3] | [1], [3], [4] |
| probe-forming lens excitation | 6.6 kA-turns on a 100 mm single loop gives f ≈ 1 m at γβ = 2 (manual tutorial); scaling B ∝ p gives ≈ 2.3 kA-turns at 200 kV (derived) | [G1] §2, derived |
| working distance | ≈ 3 mm sample-to-pole-face (typical; not specified in [1]) | typical |
| corrector type | ARM200F: ASCOR probe Cs corrector (internal design not stated in [1]); UltraSTEM: corrector of 3rd and 5th order [4]. Hexapole relations: A2 = 3ηΨ₃ₛLf₀³, C3 = −3\|ηΨ₃ₛ\|²L³f₀⁴ < 0 | [1], [4], [7], [9] |

## 2. Physics targets (falsifiable)

r_geom(α) = 0.61λ/α + C3α³/4 + C5α⁵ + Cc(ΔE/E)α (Crewe/Scherzer form, [6]); λ = 2.508 pm at 200 kV,
3.701 pm at 100 kV.

| # | target | relation / value | tolerance |
|---|---|---|---|
| T1 | round-lens spherical aberration is positive | any static, space-charge-free, rotationally symmetric lens → C3 > 0 for every excitation and bore radius (Scherzer [7,8]) | sign, 100 % of the scan |
| T2 | C3 scales with focal length | C3 ∝ f^1 for a single-loop lens over a 2× excitation range; C3/f = O(1) | exponent 1.0 ± 0.2 |
| T3 | probe minimum vs α (aberration branch) | α_opt = (λ/C3)^{1/4}; with C3 = 5 mm at 200 kV → 4.7 mrad | ±20 % |
| T4 | fifth-order branch | probe curve must turn up as α⁵ once C3 → 0; a C5 of 100 mm gives 0.5 nm at 22 mrad and 2.4 nm at 30 mrad, so 30 mrad + 1 Å forces C5 ≲ 4 mm | ±30 % on the C5α⁵ term |
| T5 | chromatic defocus | Cc = ∂C1/∂δ from the fit; Δf = CcΔE/E = 2.0 nm at 200 kV, 4.0 nm at 100 kV (ΔE = 0.33 eV) | Cc ±10 % |
| T6 | hexapole corrector scaling | C3 < 0 with \|C3\| ∝ G², A2 ∝ G (G = hexapole strength), so \|C3\|/A2² ∝ L/f₀² is strength-independent | each law ±15 % |
| T7 | octupole in a *round* beam | A3 ∝ O_oct·L grows, C3 stays ≈ 0 (a single octupole cannot correct C3) | C3 blur < 1 % of A3 blur |
| T8 | octupole in an *astigmatic* beam | quadrupole-induced astigmatism at the octupole makes C3 appear; rotating the astigmatism azimuth by 45° flips its sign (A3 → C3 ± S3) | sign flip, \|ΔC3\| > 3σ |
| T9 | probe current scaling | I_p ∝ α²d² at fixed source brightness (finite-emittance branch) | ±10 % |

## 3. GPT modelling plan

Elements: `solenoid` for round lenses (exact field everywhere, "very useful to study aberrations" [G1] §4.6.16),
`quadrupole` for the stigmator/condenser astigmatism, `sextupole` (hard-edge, [G1] §4.6.15) for the hexapole cell,
`bmultipole` with only `Ooctupole` set for octupoles (§4.6.2 — there is **no** standalone octupole element; all
other amplitudes get dummy nonzero Enge coefficients `Bb1/Gb1/Hb1`), `aperture(ECS,radius)` in the aperture plane
(§4.10.1), `aberrations(order,…)` + `screen` for the coefficient fit [G2].

1. **Reduced deck — one number: C3 of a single round lens.** 200 kV electrons, `setparticles` point source at the
   origin, angular fan to 5 mrad, `solenoid("wcs","z",0.30,0.005,I)`, `drift` to the paraxial focus, `screen`,
   `aberrations(5,"MinR2",0.99,"Verbose")`. Find I for f = 30 mm, read `C3`, `C5`, `C1`. Then scan I over 4 values
   → T1 and T2. Success = `acAdjustedR2` ≥ 0.99 and a clean C3 ∝ f line.
2. **Aperture and the α-scan.** Insert `aperture("wcs","z",z_ap,R_ap)` before the lens (α = R_ap/(z_lens−z_ap)),
   1e5 particles, second `screen` at focus. Sweep α = 2…30 mrad, take the rms spot (`gdfa` on the screen position
   group; removed particles drop out — normalise). Add 0.61λ/α by hand and locate the minimum → T3, then repeat
   with C3 corrected (a compensating `quadrupole`/defocus pair) → T4.
3. **Chromatic.** `setGdist("beam","g",G0,0.33/511e3,3,3)` (σ_γ = 6.5e-7, i.e. 0.33 eV); fit with
   `aberrations(3,"MaxEnergyOrder",2)` and read `C1_c` = Cc → T5.
4. **Octupole tests.** (a) `bmultipole` with O_oct = 50…500 T/m³, L = 20 mm, O_b1 = 50 m⁻¹, round beam → T7.
   (b) `quadrupole` doublet producing a line focus inside the same octupole, then rotate the doublet roll by 45°
   (`"zZ"` rotation of the ECS) and compare fitted C3 → T8.
5. **Hexapole cell.** Two `sextupole("wcs","z",z,L,G)` (L = 20 mm) separated by a 1:1 `solenoid` transfer doublet,
   antisymmetric excitation; fit `A2` and `C3` for 3 strengths and 2 lengths → T6. Calibrate the factor-2 `G`
   convention of §4.6.15 once, then check only the scaling laws.
6. **Full column.** Gun-side condenser doublet + objective lens + corrector cell + aperture; verify that the
   assembled residual C3 ≤ 5 µm and A2/B2 ≤ 100 nm (the [1] spec), and that the geometric probe is ~70 pm before
   the diffraction term is added. The full machine adds only the aperture, the energy spread, the corrector and
   the parasitic terms — every one of them already validated in stages 1–5.

## 4. Capability questions this case settles

1. Does `aberrations` return a C3 for a single-loop `solenoid` whose f-scaling matches the thin-lens law (T2), and
   does the fit stay `acAdjustedR2` ≥ 0.99 at α = 30 mrad where C3α³ ≫ the paraxial spot (order 5 vs order 7)?
2. Can `bmultipole` with only `Ooctupole` set produce a pure octupole field — nonzero A3, C3 ≈ 0 — for a round beam?
3. Does GPT reproduce the sign flip of octupole-induced C3 when the astigmatic beam's azimuth rotates by 45°
   (the A3 → C3 ± S3 rule of [7])?
4. Does a two-`sextupole` antisymmetric cell with a 1:1 round-lens transfer give net C3 < 0 with A2 cancelled below
   1 % of the single-hexapole A2 — i.e. can GPT hold a corrector's second-order balance?
5. Is the manual's "factor 2 stronger than other codes" `sextupole` convention measurable, i.e. does doubling G give
   exactly 4× the C3 and 2× the A2?
6. Does the fitted `C1_c` equal the analytic Cc of the same lens within 10 %, and does a 0.33 eV spread widen the
   focus by the predicted 2 nm at 200 kV?
7. Does an `aperture` with 1e5 particles give a converged rms spot to < 1 %, and does I_p ∝ α²d² hold on the
   emittance branch (T9)?

## 5. What NOT to expect

- **Diffraction.** GPT is a particle tracker: no λ/α term, no Airy disc, no wave-optical probe. Every "probe size" is a geometric rms plus a hand-added 0.61λ/α; absolute agreement with a published 70 pm probe is not a GPT result.
- **Coherence, Ronchigram, phase contrast, Zemlin tableau.** Not representable; the [1] "Ronchigram flat ≥ 50 mrad" spec cannot be checked.
- **Brightness / finite virtual source.** GPT has no source brightness, only an initial distribution. The published *fixed-current* optima (34.8 mrad at 66 pm for 10 pA [5]) are brightness-limited, not aberration-limited, and will not follow from the geometric curve; only the geometric branch (T3) and the α²d² scaling (T9) are in reach.
- **Real lens fields.** `solenoid` is a current loop with no pole piece, no bore, no saturation or hysteresis; C3/f and the field shape differ from a Glaser lens. Transfer ratios and scaling laws, not absolutes.
- **Specimen physics.** Channeling, thermal diffuse scattering, incoherent broadening, secondary electrons, and the true atomic-scale current distribution are outside the model.
- **Space charge** at pA probe currents is irrelevant here; the `spacecharge*` family should stay off.

## 6. Measured status of the targets

Updated after the run that produced [`REPORT.md`](REPORT.md); "PASS" means the *falsifiable
criterion* of §2 was met by a measurement, not that the machine anchor was reproduced.

| # | status | where |
|---|---|---|
| T1 | physics PASS, sign convention FAILS | REPORT §1–§2 |
| T2 | exponent PASS, C3/f FAILS (10⁴×) | REPORT §1 |
| T3 | formula PASS, anchor unreachable | REPORT §3 |
| T4 | PARTIAL (C5 sign/scale, crossover not observable) | REPORT §1 |
| T5 | PASS as a ratio | REPORT §1 |
| T6 | **PASS** on both laws: C3<0 at every G>0, \|C3\|∝G^2.02±0.05, single-hexapole A2∝G^0.98±0.01; the pair's own A2 is a ±20 % difference of two large kicks, so \|C3\|/A2² is strength-independent only via the measured linear A2 law | REPORT §4a, deck `06_hexapole.in` |
| T7 | PARTIAL: A3 measurable, grows as O^0.82 not O | REPORT §1 |
| T8 | **FAILS**: adding quadrupole astigmatism makes the order-3 fit drop C3 as insignificant (it moves into `Astigr`); no 45° sign flip is resolvable | REPORT §4b |
| T9 | **PASS**: acceptance counted on the rays (no aperture) — n/N ∝ α^−1.997 and ∝ d^−1.996, both exactly the geometric π Rp²/(4α²z²) and π Rp²/d², hence I_p ∝ α²d² to 0.2 % | REPORT §4c |

Consequences for §3's modelling plan: the *drift-only* hexapole cell must not be used for
absolute coefficients (§4a of REPORT), and any transmission/current measurement should count
particles on the screen rather than trust `aperture` (§4c).

## 7. References

1. Nankai University shared-instrument platform, JEM-ARM200F spec table (Cs = 0.5 cm; corrected C3 ≤ ±5 µm, A2/B2 ≤ 100 nm, S3/A3 ≤ ±3 µm, 0.33 eV, 1 nA in 0.136 nm, STEM 0.0707 nm). http://less.nankai.edu.cn/equipment/content/480
2. JEOL, JEM-ARM200F NEOARM product page (cold FEG + ASCOR, 200/30 kV). https://th.jeol.com/products/scientific/tem/JEM-ARM200F_NEOARM.php
3. "Local low rank denoising for enhanced atomic resolution imaging", Ultramicroscopy (2018): UltraSTEM 100, 60 kV, α = 30 mrad, ~100 pA, 1.3 Å. https://www.sciencedirect.com/science/article/pii/S030439911730325X
4. Nature Communications (2026), instrument description: UltraSTEM 100, 100 kV, cold FEG 0.3 eV, fifth-order corrector, < 1 Å at 30 mrad, 30 pA. https://www.nature.com/articles/s41467-026-71671-x
5. "Probe size" performance table (book-chapter excerpt): UltraSTEM 100/200, 65/41 pm aberration-limited, optimum semi-angle 34.8/37.7 mrad, brightness 2/4×10¹³ A m⁻² sr⁻¹, probe size vs current. https://www.sciencedirect.com/topics/mathematics/probe-size
6. PhD dissertation, Vanderbilt/ORNL (OSTI 1339365): r_s = C3α³/4, r_d = 0.61λ/α, r ≈ 0.43 λ^{3/4}C3^{1/4}, and the corrected (Δf = 20 Å, C3 = −37 nm, C5 = 100 mm, 22 mrad) vs uncorrected (C3 = 1 mm) probe pair. https://www.osti.gov/servlets/purl/1339365
7. M. Linck, "How do aberration correctors work?", CEOS GmbH, MC2025 Karlsruhe: Scherzer's theorem, hexapole A2 = 3ηΨ₃ₛLf₀³ and C3 = −3|ηΨ₃ₛ|²L³f₀⁴ < 0, octupole A3 → C3 ± S3. https://www.ceos-gmbh.de/de/grundlagen/Workshop-Beitraege/01_How-do-aberration-correctors-work-pdf.pdf
8. O. Scherzer, Z. Phys. 101 (1936) — positive spherical aberration of round lenses (as cited in [7]).
9. M. Haider et al., Adv. Imaging Electron Phys. 153 (2008) 43–119, doi:10.1016/S1076-5670(08)01002-1 (corrector optics, cited by [7]).
10. Advanced Materials Interfaces (2015), doi:10.1002/admi.201500087: ARM200F, 200 kV, α = 22 mrad, 0.1 nm probe, C3 ≈ 1 µm, A2 < 50 nm, B2 < 20 nm (Zemlin tableau). https://doi.org/10.1002/admi.201500087
11. E. J. Kirkland, "On the optimum probe in aberration corrected ADF-STEM", Ultramicroscopy (2011): match the aperture to corrector accuracy, not to Scherzer's C3. https://www.sciencedirect.com/science/article/pii/S0304399111002129
12. GPT manual (local): [G1] `reference/manuals/UserManual-part1.md` §4.6.2 `Bmultipole`, §4.6.15 `Sextupole` (factor-2 field convention), §4.6.16 `Solenoid`; `aperture` §4.10.1 in part2. [G2] `reference/aberrations.md` + `manuals/Aberrations.md` (`aberrations` element, C3/C5/Cc naming, R²_adj filter).
