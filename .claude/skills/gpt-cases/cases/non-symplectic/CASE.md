# Non-symplectic elements: grids, slits, pepper-pots, foils, apertures

**One line**: A 20–70 MeV photoinjector beamline instrumented with a slit-scan, a pepper-pot and a 10 µm Al foil — GPT must reproduce the transmitted fraction, the rms emittance *of the truncated distribution*, the Highland scattering angle, and the pepper-pot reconstruction, none of which conserve Liouville.

Throughout, "1 µm" of normalized emittance means 1 mm·mrad = 1e-6 m·rad, and `ε_n = sqrt(⟨x²⟩⟨(γβx)²⟩ − ⟨x·γβx⟩²)` with `nmacro` weights.

## 1. Real machine anchor

Two working instruments plus one foil. The pepper-pot numbers are from the JETi200 LWFA measurement analysed by Salgado et al. [1], whose GEANT4 model is the closest thing in the literature to a *validated* pepper-pot deck: 200 µm thick W mask, 33×33 holes, 120/150 µm pitch, 20 and 50 µm holes, 181 mm source–mask and 1269 mm mask–screen, M ≈ 8, 18 µm/pixel screen sampling. Their central result is that the method's resolution floor is set by the *point projection of the hole*, not by the beam: ~1.6 µm·mrad for 20 µm holes at 150 µm pitch. The slit-scan numbers are PITZ's (the FLASH/European-XFEL injector test stand): a 1 mm thick W mask with 10 and 50 µm openings, motor-scanned across a ~20 MeV, 1 nC beam, beamlets imaged on YAG ~3 m downstream [2][3]. The foil is a 10 µm Al profile/stripping foil; secondary-emission foils of the same family are sub-µm Al [6].

| quantity | value | source |
|---|---|---|
| pepper-pot beam energy | 72 MeV mean, σ_E/E ≈ 52 % | [1] §III.A |
| pepper-pot mask | 200 µm thick W, 33×33 holes, pitch 120/150 µm, holes 20/50 µm | [1] Fig. 1 caption |
| pepper-pot geometry | L(source→mask) = 181 mm, L(mask→screen) = 1269 mm, M ≈ 8 | [1] §III.A |
| screen sampling | 18 µm/pixel | [1] §III.A |
| beam rms divergence | 1.85 mrad | [1] §III.A |
| resolution floor, 150 µm pitch | 1.6 µm·mrad (20 µm holes), 3.8 µm·mrad (50 µm holes) | [1] §I and §III.B |
| mask design rules | t ≥ X₀(mask); 4θ_x·L_drift < Λ; imaging σ_x/Λ = L_drift·θ_x/r_i | [1] §II.B.1 |
| RF-gun convention | 100 µm holes, 200 µm pitch, ~60 cm mask–screen | [1] §II.B.1 (typical) |
| slit-scan mask | 1 mm thick W, 10 µm and 50 µm openings, motor scanned | [2] §III.A |
| slit-scan geometry | ~3 m slit→YAG, 50 µm point-spread, 20 MeV | [2] §III.A |
| slit-scan resolution floor | ε_rms ≈ 7 nm at 20 MeV | [2] §III.A (derived by the authors) |
| slit-scan systematic | 50 µm slit overestimates ε by ~10 % (space charge) | [2] §III.A |
| measured ε_n, 1 nC | 0.53 µm (20 dB gain) → 0.81 µm (4 dB gain) | [2] §III.B |
| PITZ scan step / drift | 50 µm steps, L = 2.64 m | [3] |
| wire scanner | 30 µm carbon wire, ~1 m/s | [5] |
| SE foil yield | ~5 % per 1 GeV proton on Al | [6] |
| radiation length | Al 8.897 cm (24.01 g/cm²), Cu 1.436 cm (12.86 g/cm²) | [7] |

## 2. Physics targets (falsifiable)

Beam: round Gaussian, σ_x = σ_y = 100 µm, ε_n,x = ε_n,y = 1 µm, γ = 195.7 (100 MeV), uncorrelated at the waist unless stated. φ, Φ are the standard normal pdf/cdf; a is the cut in units of σ.

| target | relation | value / tolerance |
|---|---|---|
| round aperture transmission, R = aσ | T = 1 − exp(−a²/2) | a=1 → 39.3 %; a=2 → 86.5 %; 2 % rel. |
| ε_x after round aperture | ε/ε₀ = sqrt{[1−(1+a²/2)e^{−a²/2}]/(1−e^{−a²/2})} | a=1 → 0.479; a=0.5 → 0.247; 2 % |
| slit (1-D cut, half-width aσ) transmission | T = 2Φ(a) − 1 | a=1 → 68.3 %; 2 % |
| ε_x after slit | ε/ε₀ = sqrt{1 − 2aφ(a)/[2Φ(a)−1]} | a=1 → 0.540; a=0.5 → 0.284; 2 % |
| 4-D emittance after round aperture | (ε_x/ε₀)(ε_y/ε₀) = 0.479² = 0.229 | 4 % |
| Highland θ₀, 10 µm Al | θ₀ = (13.6 MeV/βcp)·z·sqrt(x/X₀)·[1+0.038 ln(x/X₀)] | x/X₀ = 1.12e-4 → θ₀ = 0.94 mrad at 100 MeV; 5 % |
| Highland θ₀, 10 µm Cu | same, X₀ = 1.436 cm | x/X₀ = 6.96e-4 → θ₀ = 2.6 mrad at 100 MeV; 5 % |
| energy independence of the *normalized* kick | γθ₀ = 13.6/(β m_ec²)·sqrt(x/X₀)[1+0.038 ln(x/X₀)] | 10 µm Al → γθ₀ = 0.185 for any E ≫ 511 keV; 5 % |
| foil emittance growth (at a waist) | ε_n² → ε_n0² + (γσ_xθ₀)² | σ_x = 100 µm → Δε_n = 18.5 µm·mrad (Al), 51 (Cu); 5 % |
| foil mean energy loss | Bethe–Bloch at minimum ionizing | 10 µm Al ≈ 4.4 keV (derived: ρx = 2.70 mg/cm²); 20 % |
| drift invariance | linear optics preserves ε of a slit-cut beam | < 0.5 % over 1 m |
| pepper-pot reconstruction | Eq. (11) of [1] with hole deconvolution Eq. (12) | within 20 % for ε ≥ 5× resolution floor |
| pepper-pot bias | hole size d contributes dM/√12 to beamlet width | reconstruct ε with and without deconvolution; bias must show up |

The point of the last three rows: scraping at a waist lowers ε and *linear* transport then conserves it; the "growth" people report is (i) renormalising ε to the surviving charge, (ii) the truncated beam being mismatched to the lattice it is injected into (filamentation in the next nonlinear element), or (iii) finite detector resolution. Only the foil actually raises ε at fixed charge.

## 3. GPT modelling plan

**Stage A — reduced deck, one effect, analytic answer.** Gaussian beam, one round aperture, no other element:

```
setparticles("beam",20001,me,qe,0);
setxdist("beam","g",0,100e-6,5,5); setydist("beam","g",0,100e-6,5,5);
setGdist("beam","d",195.7);
setGBxdist("beam","g",0,0.01,5,5); setGBydist("beam","g",0,0.01,5,5);   # σx'=51 µrad ⇒ εn=1 µm
aperture("wcs","z",100e-6);                                            # R = 1σ
tout(0,1e-10,1e-10);
```

One number: `numpar/N = 0.393 ± 2 %`. Second number: `nemixrms = 0.479 µm ± 2 %`. Third: `Q` = 39.3 % of set charge. Then swap `aperture` for a 1-D cut (`multislit("wcs","z",200e-6,4e-3,1e-6,1e-3,1)`) to get 68.3 % / 0.540 — the aperture-vs-slit asymmetry is the cheapest discriminator between "truncation" and "bug".

**Stage B — the two traps.** (i) `xymax(ECS,a,b)` takes *full* widths and removes for |x| > a/2, so a 200 µm slit means `a=200e-6`; get this wrong and every number is a factor 2. (ii) `nemix90`/`nemix100` versus `nemixrms` on a scraped beam: rms is tail-dominated, the 90 % number is not; report both.

**Stage C — foil.** No built-in element does multiple Coulomb scattering. Route 1: `scatterbitmap` with a Gaussian angular map (px,py changed by `xres`,`yres` per pixel — quantised, no energy loss). Route 2 (correct): a custom C element via `gptinstallscatterfnc`/`gptscatteraddparmqn` [9] implementing Highland + a mean energy loss, attached to `scatterplate`. Check θ₀ from `stdBx`/`stdBy` before and after, then Δε_n and γθ₀. Also confirm the 4-D ε grows in both planes and `nemizrms` barely moves.

**Stage D — pepper-pot.** `multislit` is a *1-D* array (N slits in x, continuous in y) — a 2-D 33×33 grid needs `aperture` with a 256-grey `.bmp`, pixel size ≤ 10 µm (≈ 500 px across 5 mm). Screen at 1.269 m as a `screen`, beamlet peaks and widths fitted in Python, ε from Eq. (11) of [1]. First prove the untruncated case returns the input ε, then add thickness (`multislit` with L = 200 µm and a = b = 20 µm does model a straight collimating channel, but its walls do not scatter).

**Stage E — full machine** adds the solenoid/booster and space charge; it adds nothing to the non-symplectic physics but shows whether the scraping survives realistic optics.

**Emittance bookkeeping (where these cases go wrong).** Use `gdfa … time numpar Q stdx stdy stdBx stdBy nemixrms nemiyrms nemix90 nemix100 rmax`. `nemixrms` is `sqrt(⟨x²⟩⟨GBx²⟩−⟨x·GBx⟩²)` with GBx = γβx, nmacro-weighted; the obsolete `nemix`/`nemiy` are unweighted and read ~4× larger. After a removal element, groups that lost every particle come back with empty arrays and `nan` — filter on `n > 0`. For the pepper-pot, do not trust `gdfa`: read `tout`/`screen` groups (easygdf or `reference/analysis-gdfa.md`'s scripts) and compute the second moments in Python with explicit weights, because the reconstruction needs per-beamlet moments, not global ones.

## 4. Capability questions this case settles

1. Does `aperture` reproduce T = 1 − exp(−R²/2σ²) to 2 % at R = σ, i.e. is the aperture applied at a polynomially interpolated z = 0 plane? [9] §4.10.1 says yes — this measures it.
2. Does `gdfa` recompute moments from the *surviving* particles after a removal element, or rescale? (Test: 0.479, i.e. exactly the truncated-moment value.)
3. Is there any built-in scatter model that gives a Gaussian angular kick of Highland width? Expected **no**: `forwardscatter` generates a "specularly reflected macro-particle … with the same energy as the incident particle in the forward direction" (zero kick), and `copperscatter` is 50–3000 eV electron reflection data on Cu, explicitly "extrapolated data not yet experimentally confirmed" [9] §4.9.1–4.9.2.
4. Can a 150 µm-pitch / 20 µm-hole grid be represented at all, and at what bitmap pixel size does the answer stop changing?
5. Does `multislit` model a 2-D grid? Does `multislit` with L = 200 µm reproduce beamlet collimation of a thick mask?
6. Does `XYmax` take full width (factor-2 trap)?
7. Does `StdXYZmax` re-centre every timestep and thereby bias the emittance of a beam with a drifting centroid?
8. Does the 6-D volume grow while the 4-D emittance shrinks (aperture: both shrink; foil: 4-D grows in the scattering plane)?
9. Can `Gminmax` substitute for a foil's energy loss? (Expected no: it removes, it does not shift γ.)
10. Is `nemix90` stable where `nemixrms` is not, for a hard-edged scraped distribution?

## 5. What NOT to expect

True Molière/atomic-scale scattering, channeling, plural and large-angle single scattering (Highland is a Gaussian core; the pepper-pot's real background is large-angle mask scattering plus bremsstrahlung X-rays [1] — not modelable with the built-in elements). Energy loss and straggling as an element: no Bethe–Bloch/Vavilov element exists; you either write one or accept a mean shift. Secondary-electron emission, SE yield versus angle/energy, and detector response (YAG/OTR/scintillator PSF, camera noise floor, the SNR-driven charge cut that dominates real slit-scan ε [2]) are post-processing, not GPT. Space charge inside a 10–50 µm slit or a beamlet must be switched on deliberately — it is the source of the ~10 % 50 µm-slit bias [2]. Wire scanners: GPT supplies the distribution, the signal is a convolution with the 30 µm wire; no wire heating, sublimation or beam-wire scattering.

## 6. References

1. F. C. Salgado et al., *Limitations of emittance and source size measurement of laser-accelerated electron beams using the pepper-pot mask method*, Phys. Rev. Accel. Beams (2026), doi:10.1103/d4bl-67kt; arXiv:2412.09971 — https://ar5iv.labs.arxiv.org/html/2412.09971
2. H. Qian et al., *Analysis of photoinjector transverse phase space in action and phase coordinates*, arXiv:2202.09455 — https://ar5iv.labs.arxiv.org/html/2202.09455
3. F. Stephan, *Emittance measurement procedure* (PESP 2010, DESY), DESY PubDB record 89670 — https://bib-pubdb1.desy.de/record/89670
4. R. Niemczyk et al., *Slit-Based Slice Emittance Measurements Optimization at PITZ*, JACoW IBIC2019 TUPP013 — https://proceedings.jacow.org/ibic2019/doi/JACoW-IBIC2019-TUPP013.html
5. F. Roncarolo, *LHC wire scanner system*, CERN beam-size review (2019) — https://indico.cern.ch/event/837340/contributions/3510873/
6. CERN PS/BD Note 2000-011, *Secondary-emission foils for beam profile measurement* — http://cds.cern.ch/record/2814618/files/CERN-PS-DR-Note-2000-011-Tech.pdf
7. PDG, *Atomic and Nuclear Properties of Materials* — https://pdg.lbl.gov/AtomicNuclearProperties/
8. GPT User Manual §4.9 (scattering), §4.10 (remove particles), §4.11.3 (`collision`) — [UserManual-part2.md](/home/user/auto-research/skills-improve/gpt/.claude/skills/gpt/reference/manuals/UserManual-part2.md#L1063-L1636)
9. GPT Programmer's Reference §2.15 (scatter elements: `gptinstallscatterfnc`, `gptscatteraddparmqn`, `gptscatterremoveparticle`) — [ProgRef.md](/home/user/auto-research/skills-improve/gpt/.claude/skills/gpt/reference/manuals/ProgRef.md#L2513-L2640)
10. `gdfa` progs and the rms-emittance definition — [analysis-gdfa.md](/home/user/auto-research/skills-improve/gpt/.claude/skills/gpt/reference/analysis-gdfa.md)
