# grid-triode — a grid-modulated thermionic triode (CPI/Eimac Y-845 class)

**One line**: a Ø8 mm barium-dispenser cathode 0.14 mm behind a fine wire mesh, a 50–300 kV anode and an
RF drive on the grid: GPT must reproduce the Child–Langmuir current of the grid–cathode gap, the mesh
transmission, the amplification factor grown out of real 3-D geometry, the field enhancement on the wire
surface — and, as separate regimes, Fowler–Nordheim emission from a tip and photoemission from a curved
surface.

## 1. Real machine anchor

The device is the **CPI/Eimac Y-845 gridded dispenser cathode**, the standard grid-pulsed source of the
SLAC/CLIO/SPring-8/TRIUMF gun family. CPI's datasheet is not publicly retrievable; the numbers below come
from papers that build, simulate and operate this assembly. Two matter: the gap is **0.14–0.15 mm** (field
is MV/m at tens of volts), and **70 V of drive already gives 2.5 A** — a perveance device, not a voltage
device.

| quantity | value | source |
|---|---|---|
| cathode | Ba-impregnated porous-W dispenser, Ø8 mm (r = 4 mm), 0.50 cm² | [1]; [2] |
| cathode temperature | 1270 K | [3] |
| grid–cathode spacing | 0.14 mm | [4] |
| grid diameter | 15 mm; Wehnelt aperture Ø13 mm, 0.5 mm upstream | [4] |
| grid coverage 2a/p (screening) | 15–20 % | [5] (Y-646B, same family — *typical*) |
| 70 V drive → peak current | 2.5 A | [5] |
| max current, Y-845 | 6.23 A at V_gk = 250 V (*calculated*, 0.50 cm²) | [1] |
| cathode surface field at that drive | 1.2 MV/m (⇔ 168 V across 0.14 mm) | [3] |
| heater (Y-646B) | 6.3 V, 1.4 A | [5] |
| beam energy / current | 300 kV, 10 mA, 15.4 pC/bunch at 650 MHz | [6] |
| alternative gun | 50 kV gun + 238 MHz cavity, sub-ns pulses | [7] |
| thermal emittance | 0.92 mm mrad at r_b = 4 mm, T = 1270 K | [3] |
| amplification factor μ | **not published**; 40–100 from (d_ga/d_gk)^{4/3}, d_ga = 2–4 mm | *derived* |
| perveance | 5.95×10⁻³ A V^{−3/2} (planar CL, 0.50 cm², 0.14 mm) | *derived* |
| wire pitch p / diameter 2a | **not published**; case spec p = 100 µm, 2a = 20 µm | *chosen to match [5]* |

## 2. Physics targets (falsifiable)

| # | target | relation | tolerance |
|---|---|---|---|
| 1 | planar-diode **field** of a prescribed CL column | E_CL = −(4V/3d)(z/d)^{1/3}; GPT reproduces it to ≤ 10 % for z ≥ 40 µm and ∫E_z dz = −V to 0.5 %. *Not* a current prediction — I_CL is an input | 10 % for z ≥ 40 µm, ∫ 0.5 % |
| 2 | anode current at 70 V drive | I = T·I_CL, T = 0.80–0.85 → 2.4–2.6 A vs **2.5 A** measured [5]. *Arithmetic only*: GPT cannot predict I_CL (no self-consistent emitter; `spacecharge3Dmesh` takes no electrode voltage) | 10 % |
| 3 | the 250 V point | CL ceiling is **24 A**, [1] publishes 6.23 A: CL-only overpredicts 3.8×, the gun is **emission-limited** | factor 3.8 shown, not hidden |
| 4 | geometric transmission | T = 1 − 2a/p (round wires); coverage 0.15–0.20 → T = 0.80–0.85, from tracking hits on wires | 5 % rel. |
| 5 | μ from geometry | μ ≡ ∂V_a/∂V_g at constant I_a; anode field reaches the cathode as 1/μ; must follow (d_ga/d_gk)^{4/3} over a 4-point sweep | 20 % |
| 6 | mesh ≠ equipotential | V_eff − V_g ∝ p(E₁−E₀) [8]; for p/d_gk ≤ 0.5 it collapses to the equipotential limit | sign, 30 % of shift |
| 7 | wire-surface field | E_max/E_gap → 2 for p/a ≫ 1 (cylinder in transverse uniform field) | 5 % |
| 8 | grid-lens emittance | each cell is a lens; mesh σ-growth exceeds the smooth-foil value ([3] calls gridded cathodes emittance-poor) | 20 % |
| 9 | field-emission enhancement | hemisphere-on-plane γ_a = 3 **exactly** [15]; cone-on-post γ_a ≈ 3 + h/ρ | 2 % |
| 10 | Fowler–Nordheim | J = 1.5414×10⁻⁶(βE)²/φ·exp(−6.8309×10⁹φ^{3/2}/βE) A m⁻²; φ_W = 4.5 eV, βE = 3 GV/m → **1.1×10³ A m⁻²** | 2 % in log J |
| 11 | Schottky check, grid | 2.4 MV/m at the wire lowers the barrier by √(eE/4πε₀) = **0.059 eV** → grid dark current is thermionic-field, not FN | 0.005 eV |
| 12 | photoemission emittance | ε_n ≈ 1.0 ± 0.1 µm per mm rms (Cu, 266 nm) from a half-sphere momentum spread; QE 1.4×10⁻⁴ (Cu) / 10 % (Cs₂Te) sets charge only | 20 % |
| 13 | RF modulation | quasi-static I(t) = T·P·[V_g(t)+V_a/μ]_+^{3/2} (gap transit ≈ 28 ps ≪ 1.54 ns); 15.4 pC/bunch at 650 MHz [6] | 20 %, pulse ≤ 1 ns |

## 3. GPT modelling plan

Reduced deck first; every stage is a number, not a picture.

1. **S1 — planar diode, no grid.** Cathode disk Ø8 mm, anode at z = 0.15 mm, `erect` uniform field,
   `setparticles` + `setrxydist`/`setphidist` + `settdist` (continuous, zero start velocity),
   `spacecharge3Dmesh` with the §4.8.2.2 image-charge pair. **Number: 3.0 A at 70 V, 2 %**; then 250 V
   for the 24 A ceiling that target 3 needs.
2. **S2 — grid as equivalent foil.** Two gaps, V_gk/d_gk and (V_a−V_gk)/d_ga, full emitted charge kept
   in the gap (intercepted charge crosses it too and carries space charge), score I_anode = T·I_cathode.
   **Number: T = 0.82 ± 0.03 → 2.5 A.**
3. **S3 — the real mesh by BEM.** Unit cell → few wires → full Ø15 mm grid (`array` in `BEMdraw`,
   `BEMmesh`, `BEMsolve`, `BEMcharges`, `scattermesh` as the wire absorber). **Numbers: interception vs
   target 4, E_max vs 7, V_eff shift vs 6, emittance growth vs 8.**
4. **S4 — full triode.** Anode plane added; μ and g_m swept over d_ga and V_a (target 5); perveance
   against S2.
5. **S5 — field emitter.** `BEMdraw` hemisphere-on-post, β from the field map, FN applied analytically
   (targets 9–11). GPT proves the *field*, not the emission law.
6. **S6 — photoemission.** Cu disk, half-sphere momentum spread (`setGB*dist`), `setcurvature`
   (§4.2.1.2) for cathode and laser-front curvature (target 12).
7. **S7 — RF modulation.** No element puts a sinusoid on a BEM electrode (`BEMcharges` takes static
   voltages; `map2D_Et` allows a *linear* ramp only, §4.7.6). Encode I(t) in the emission time profile and
   check charge/bunch (target 13).

### 3.1 The central methodological question: three ways to represent the wire grid

| representation | gives | loses |
|---|---|---|
| **(A) BEM wires** — round wires, `BEMcharges` + `scattermesh` | true 1/r near the wire, β, interception vs impact parameter, cell lens, V_eff shift; the only option answering targets 6–8 | cost grows with wire count (`array`, `-n/-m/-z` symmetry); `BEMcharges` uses Barnes–Hut clouds with a Plummer radius, so a 10 µm wire needs R_plummer ≪ 1 µm and `Oversample` ≥ 3 or the surface field — hence β — is softened away |
| **(B) field map** — `map2D_E`/`map3D_V` of the periodic cell (BEM/CPO/CST) | correct periodic field at low tracking cost, repeats over the whole cathode | static: re-solve per voltage, no response to the beam's own field, only linear time scaling; interception still needs separate handling |
| **(C) equivalent foil** — transparency T = 1 − 2a/p on an equipotential plane | exact CL in the gap, right perveance and μ scaling, free — the only one that scales to a scan | no wire-surface field, no β, no cell lens (so no target 8), interception independent of angle/energy, grid-plane field deliberately wrong (tolerable only because gap and post-grid are scored in two decks) |

A fourth and often the best value: the **analytic periodic solution** for round wires between two planes
(bipolar coordinates, Spangenberg eqs. 7.18–7.21 [10]) or Read's effective-potential model [8]. Exact for
infinite round wires with no mesh; use it as the *reference* for (A) and (C), not as an element.

## 4. Capability questions this case settles

- Does `spacecharge3Dmesh` with the §4.8.2.2 image-charge recipe give planar Child–Langmuir to 2 % across
  a 0.15 mm gap, and at what macroparticle count? Can a 100 µm-pitch, 20 µm-wire mesh be represented at
  all — how many wires before `BEMsolve`/`BEMcharges` becomes impractical, and what does `Rplummer` do to
  the wire-surface field?
- Does the BEM field reproduce the cylinder limit E_max = 2E_gap, and γ_a = 3 exactly for a hemisphere?
- Is `scattermesh` on raw-`writeSTL` wires accurate enough for target 4 without thinning the beam?
- Does the mesh behave as an equipotential at p/d_gk = 0.7, or does the Read shift move μ at the 1 % level?
- Can per-particle charge weights emulate a statistical absorber (needed by representation C)? Can any
  element modulate a BEM electrode sinusoidally, or is a quasi-static emission profile the only route?
- Does `setcurvature` + a half-sphere momentum spread give 1 µm/mm intrinsic emittance, and are laser
  front (Lc) and cathode curvature (Rc) separable?

## 5. What NOT to expect

True thermionic emission physics (Richardson–Dushman with a work function: GPT starts particles by
distribution, there is no emitter element). Emission *laws* — FN, Schottky, QE — are never solved
self-consistently; they enter as analytic weights, so any "emission current" is an input, not a result.
No secondary emission from the grid, no back-bombardment heating, no ion/plasma effects, no breakdown, no
cathode evaporation. Thermal velocity spread is partly doable (`setGdist`/`setGB*dist`) but the cathode is
not in thermal equilibrium with the gap. Grid heating, RF coupling through the ceramic and the SF₆ vessel
are outside the model.

## 6. References

1. Kobayashi, Asaka, Hori, *The improvement of the electron gun for the SPring-8 linac*, SPring-8 Ann. Rep. 1998, 116 — http://www.spring8.or.jp/pdf/en/ann_rep/98/P116-117.pdf
2. Magome et al., PASJ 14 (2017) WEP108 — http://www.pasj.jp/web_publish/pasj2017/proceedings/PDF/WEP1/WEP108.pdf
3. Asaka, *Low-emittance electron gun with a commercially available gridded thermocathode*, KEK seminar 2021 — https://www-linac.kek.jp/seminar/2021/lowemittance-gun-asaka.pdf
4. Asaka et al., 加速器 19(1) (2022) 190114 — https://www.jstage.jst.go.jp/article/pasj/19/1/19_190114/_article/-char/ja
5. Chaput, *Electron gun for the FEL CLIO*, EPAC'90, 544 — https://epaper.kek.jp/e90/PDF/EPAC1990_0544.PDF
6. Ames et al., *TRIUMF ARIEL RF modulated thermionic electron source*, LINAC2016 TUPRC020 — http://accelconf.web.cern.ch/linac2016/papers/tuprc020.pdf
7. Asaka, Tanaka, *Pulsed HV and RF combined gun system using gridded thermionic cathode*, LINAC2018 THPO124 — https://accelconf.web.cern.ch/linac2018/papers/thpo124.pdf
8. Read, Bowring, Bullivant, Ward, Rev. Sci. Instrum. **69** (1998) 2000, doi:10.1063/1.1148888; NIM A **427** (1999) 363
9. RCA, *Electron Tube Design* (1962), "The shielding effect of a grid" (coverage 2r/a, window factors a/b, a/c) — https://archive.org/stream/RCA_1962_Electron_Tube_Design
10. Spangenberg, *Vacuum Tubes* (McGraw-Hill 1948), ch. 7, eqs. 7.18–7.21 — https://archive.org/stream/Spangenberg-_Vacuum_Tubes_1948
11. Langmuir, Phys. Rev. **2** (1913) 450, doi:10.1103/PhysRev.2.450 (V^{3/2} law; credited with Child 1911)
12. Fowler, Nordheim, Proc. R. Soc. A **119** (1928) 173, doi:10.1098/rspa.1928.0091
13. Jensen, J. Appl. Phys. **126** (2019), doi:10.1063/1.5117289 (the triangular-barrier FN form used above is the standard approximation)
14. Jensen, *Introduction to the physics of electron emission* (Wiley 2017); ch. 8 in *Modern Developments in Vacuum Electron Sources* (Springer 2020)
15. γ_a = 3 for a hemisphere on a plane — arXiv:1909.10338
16. Cu QE 1.4×10⁻⁴ at 266 nm, φ = 4.6 eV, 1.0 µm/mm rms thermal emittance — https://www.hzdr.de/projects/CARE/index.files/photocathodes/metal/Cu.htm
17. Cs₂Te 10 % QE at 266 nm — https://indico.cern.ch/event/779185/contributions/3245385/
18. GPT docs (local): `gpt/reference/manuals/UserManual-part1.md` §4.2.1.2, §4.5.3, §4.5.4, §4.7.6; `UserManual-part2.md` §4.8.1–4.8.2, §4.9.7, §4.10.3, §4.13.8; `manuals/GPT-BEM.md`; `gpt-bem/SKILL.md`
