# Space-charge-dominated transport of a 100 mA proton beam (LEDA)

**One line**: LEDA's 6.7 MeV, 75–100 mA proton beam in a 52-quadrupole FODO channel — a GPT benchmark
that first *measures the space-charge solver's own field error* against the exact uniform-cylinder
solution, then carries that error budget into the measured LEDA envelope.

## 1. Real machine anchor

LEDA (Los Alamos) is the cw 100 mA proton front end built for APT: a 75 keV dc injector, a 350 MHz
6.7 MeV RFQ, and — for the beam-halo experiment — a 52-quadrupole periodic transport channel with
beam-profile scanners in the drift spaces [1,2]. The benchmark anchor is the 6.7 MeV channel, the only
high-current proton channel with *measured* envelopes and emittance growth at 75 mA [1]. The 75 keV
injector is the second anchor: the regime where the beam genuinely fills the pipe and space charge,
not the lattice, sets the transport [4,7].

| quantity | value | source |
|---|---|---|
| RFQ output energy; frequency/length | 6.7 MeV; 350 MHz, 8 m, cw | [1] §III; [2] |
| RFQ transmission | ~94 % at 100 mA | [2] |
| RFQ output emittance (93 mA) | εx×εy = 0.25×0.31 π mm mrad (rms, normalized) | [3] |
| injector energy / current | 75 keV dc, 110 mA design (117 mA demonstrated) | [4] |
| transport channel | 52 quadrupoles, alternating, focusing period 42.0 cm | [1] §III |
| operating currents | 16–100 mA; the 75 mA run is the published comparison | [1] §III |
| input CS parameters (75 mA) | αx=−1.17, βx=0.255 m/rad, εx=2.93 mm·mrad; αy=−1.64, βy=0.548, εy=3.23 (unnormalized rms) | [1] §III |
| envelope diagnostics | scanners mid-drift after quads 4, 20, 22, 24, 26, 45, 47, 49, 51 | [1] §III |
| mismatch studied; measured ε growth | breathing mode, factor 1.5; final/initial rms ε = 1.51 | [1] §III–IV |
| LEBT | 2.69 m, two solenoids 21.59 cm long × 10 cm ID, 0.270 T / 0.367 T | [7]; [6] |
| LEBT neutralization | > 98 % (gas neutralized) | [4] |
| SNS cross-check | 65 keV H−, 38 mA, εN = 0.2 π mm mrad, 402.5 MHz RFQ → 2.5 MeV | [8] |

**Derived** (the same relations the sim is graded against, so recompute rather than trust): 6.7 MeV protons → β=0.11888, βγ=0.11973, β³γ³=1.716×10⁻³, I₀=4πε₀mc³/q=3.131×10⁷ A; K ≡ 2I/(I₀β³γ³) = 2.79×10⁻⁶ (75 mA), 3.72×10⁻⁶ (100 mA) — this K sits in r″=Kr/a², hence k_sc²=K/a²; a_x=√(βxεx)=0.864 mm, a_y=1.330 mm; σ₀x=L/βx=1.647 rad=94.4°/period, k₀²=15.4 m⁻²; k_sc²=3.74 m⁻² ⇒ **η_x=0.87** (0.82 at 100 mA); y-plane σ₀y=43.9°, k₀²=3.34 m⁻², η_y=0.73. The LEDA channel is therefore *moderately* space-charge dominated (η≈0.7–0.9): the strong-SC claim here rests on §3 stage 0 and on the injector, not on the 6.7 MeV lattice.
Injector: 75 keV, β³γ³=2.02×10⁻⁶, K=3.48×10⁻³ (110 mA); a 0.270 T solenoid gives k₀²=10.2 m⁻², so an *unneutralized* beam is confined only for a > √(K/k₀²) = 18.5 mm (image term then (a/R)²=0.14 at R=50 mm) — the real LEBT works only because it is >98 % neutralized [4], which GPT cannot model.

## 2. Physics targets (falsifiable)

| # | target | relation | tolerance |
|---|---|---|---|
| 1 | radial field of a uniform cylinder is linear | E_r=ρr/(2ε₀), slope 1.03×10⁷ V/m² at the stage-0 density | 2 % for r<0.5a, 5 % at r=0.9a |
| 2 | field outside the beam falls as 1/r | E_r=ρa²/(2ε₀r), r>a | 5 % at r=1.5a |
| 3 | matched uniform beam in a solenoid | a″+k₀²a=K/a+ε²/a³ (KV), matched a from its cubic root | 2 % in a |
| 4 | tune depression vs current | η=ω/ω₀=√(1−K/(k₀²a²)); σ/σ₀ from the envelope over ≥4 periods | 0.02 absolute |
| 5 | zero-current limit | η(I→0)→1; σ₀ from a single-particle run | 1 % |
| 6 | a matched beam does not heat | dε/ds=0 over 10 m | < 2 % growth |
| 7 | mismatched growth is physical, not numerical | μ=1.5 → final/initial ε≈1.5, as measured [1] | 25 % (experiment) |
| 8 | image-charge correction | Δk_sc²/k_sc²=(a/R)² in a round pipe of radius R | 3 % at a/R=0.4 |
| 9 | relativistic transverse suppression | lab defocusing = (1/γ²)×electrostatic (1.4 % at 6.7 MeV) | 2 % |
| 10 | field-readout self-consistency | E_r from the momentum kick = E_r from the analytic slope | 1 % |

## 3. GPT modelling plan

Exactly one space-charge element, before the beamline; charge via `setparticles`/`settotalcharge`
(reference `spacecharge.md`). Bunch charge for 350 MHz: Q = I/f = 0.286 nC at 100 mA.

**Stage 0 — analytic, no lattice (first milestone, ~20 lines, ~1 min/run).** Uniform cylinder:
`setparticles("beam",20000,mp,qe,2.86e-10,1.0)` (at rest, γ=1 ⇒ the solver's rest frame *is* the lab
frame), `setrxydist("beam","u",2.5e-3,5e-3)` + `setphidist("beam","u",0,2*pi)` (documented uniform-disk
idiom), `setzdist("beam","u",−1e-2,1e-2)` → a=5 mm, L=20 mm, aspect 4, ρ=1.82×10⁻⁴ C/m³,
E_r(a)=5.14×10⁴ V/m. Then `spacecharge3Dmesh(...)` and nothing else. Readout: one `tout` at t=0.1 ns,
E_r = 3.130·Δp_r/t for protons (from Δp=qEt/mc). Pass = row 1 of §2.

**Stage 1 — convergence table (the number this case exists for).** `MeshNbunch` ∈ {8,16,32,64} ×
`MeshBoxSize` ∈ {3,5,10,20}σ × {"D","BoundaryOpen"} = 32 runs, 20k macroparticles, one step each.
Per cell report: slope error at r/a=0.3, point error at r/a=0.9, fitted order p (Richardson in h), and
the box floor (residual at 20σ). That separates discretization from truncation — the two knobs the
manual (§4.8.1.4–4.8.1.8) discusses only qualitatively.

**Stage 2 — cross-model truth.** Same cylinder with `spacecharge2Dline` (coasting: `Qtot` = current in
A), `spacecharge3Dtree(0.5)`, and `spacecharge3D` at 2k particles. Agreement to 1 % proves the stage-1
error is the mesh, not the model.

**Stage 3 — the periodic FODO benchmark (built and validated).** `decks/sc3_fodo.in`: 6.7 MeV,
75 mA protons, symmetric FODO, G = 10 T/m, Lq = 0.10 m, period 0.84 m, 12 quads = 6 periods
(5.04 m), 20 k macroparticles, zero-current tune 61.85 deg/period. The launch is the *matched*
solution of the 3-D-ellipsoid rms envelope equations (`scripts/envelope.py`): sx = 2.0312 mm,
alphax = -1.8767, sy = 1.3302 mm, alphay = +0.8180, eps = 2.93/3.23 mm mrad, sigz = 12 mm,
Qtot = 7.53e-11 C, div (gamma-beta/m) = +0.1596/-0.1788. Matched-beam tunes 57.68/57.84 deg
=> **eta = 0.933/0.935** (weak-to-moderate SC at LEDA emittances).

| measurement | value |
|---|---|
| tracked vs envelope, 49 frames, 6 periods | mean abs dsigma/sigma 5.2 % (x), 2.0 % (y); max 11.2 / 3.8 % |
| rms emittance over 6 periods | ex 2.928 -> 3.071 mm mrad (+4.9 %), ey 3.228 -> 3.307 (+2.5 %) |
| mesh convergence, 1 period, 5000 p | nb 32 vs 48: dsigma_x 0.0007 %, deps_x 0.035 % |
| boundary condition | BoundaryOpen vs Dirichlet at 5 sigma: dsigma_x 0.018 %, deps_x 0.025 % |
| mismatch 1.5, 6 periods | eps growth +26.8 % (x), +8.1 % (y); matched 4.9 % / 2.5 % |
| option probes | MeshBoxXYmax clips correctly (-3.0 % at 4 mm); BeamScale/SolverAcc no effect; none abort |
| wall time (20 k, 6 periods) | nb 32: 136 s, nb 48: 308 s, mismatch: 129 s |

`G = 10 T/m` is exact to 0.2 % (centroid transfer matrix M11 = -1.0879 vs -1.0872 predicted);
single-particle tracking through the quads is numerically unusable (see SKILL-FEEDBACK 17).
Limitations: 6 periods only, no 25 mm apertures, symmetric rather than split tunes, no pipe.

## 4. Capability questions this case settles

1. Does `spacecharge3Dmesh` reproduce the exact cylinder slope ρ/(2ε₀) at all, and at which
   `MeshNbunch` does the error fall below 1 %? The manual states no accuracy figure anywhere.
2. Default is N_bunch=αN^(1/3), α=1 (§4.8.1.5, eq. 4.136): at 20k particles only ~27 lines span the
   bunch *whatever its size*. Is the default therefore resolution-limited, and does "more particles →
   more mesh" silently confound statistics with discretization in the particle-number scans the manual
   recommends (§1.5)?
3. Is the error second order in h, as "second-order finite differences" (§4.8.1.8) implies, or is it
   box-limited? (Fix the box at 20σ, fit p.)
4. With the default 5σ Dirichlet box (§4.8.1.4), how much spurious image-charge defocusing appears,
   and does `"BoundaryOpen"` remove it? §4.8.1.4 asserts the box acts "similar to image charges" but
   gives no magnitude — make it a number.
5. Can a *round* pipe be represented? The only routes are `MeshBoxXYmax` with the pipe "assumed
   square" (§4.8.1.4) and `BoundaryXYpipe`, marked "work in progress". At a/R=0.4 the image term is
   14–16 % of k_sc² — does the square box recover the round-pipe answer to 3 %?
6. Is the §4.8.1.10 cigar rescaling (`z←Sz`, `E_x←S·E_x`, `E_z←S²E_z`) right? At fixed Q, ρ→ρ/S gives
   E_r→E_r/S (so S·E_x is consistent), but the interior E_z∝ρz is invariant, i.e. S⁰ — the S² looks
   wrong by two powers. Test at aspect ratio 50 with `BeamScale`.
7. Does tightening `SolverAcc` 1e-2→1e-6 move E_r more than the mesh error? §4.8.1.8 claims a smaller
   value "usually does not improve the result" — one hour to check.
8. Does the scheme heat a matched KV beam? Halve h at fixed physics: the growth must be resolution
   independent, else §2 row 6 is unmeasurable (grid heating).
9. Does `Fieldfactor` (a plain multiplier) reproduce the 98 %-neutralized LEBT — i.e. is the LEDA
   75 keV injector reachable in GPT at all?

## 5. What NOT to expect

- **Neutralization**: the LEBT beam is >98 % space-charge neutralized [4]; GPT has no plasma, so an unneutralized 75 keV run is a solver benchmark, not a machine replica (`Fieldfactor` is a fudge).
- **Collisions, secondary electrons, gas ionization** — absent from every model here.
- **Granularity** (disorder-induced heating, Boersch): only `spacecharge3Dtree`/`spacecharge3D`, and only at a few thousand macroparticles, where statistical noise swamps a true 3-D non-uniform beam.
- **True 3-D low-N beams**: the input distribution is the dominant uncertainty even with 2.8×10⁶ macroparticles and a 65×65×129 grid [1] — do not read solver error out of a halo-profile mismatch.
- **Round-pipe image charges, wakes, RF buckets**: no exact round boundary; the 6.7 MeV channel is a coasting transport with no cavities, and the micro-bunches debunch over the ~11 m channel.
- **Strong space charge in the 6.7 MeV channel**: the LEDA-derived estimate is η≈0.8, and the
  symmetric benchmark lattice measures η = 0.93 at the same emittances; claim strong-SC validation
  only from stages 0–1 and the injector analysis.

## 6. References

1. J. Qiang, P. L. Colestock, D. Gilpatrick, H. V. Smith, T. P. Wangler, M. E. Schulze, "Macroparticle simulation studies of a proton beam halo experiment", PRST-AB **5**, 124201 (2002), doi:10.1103/PhysRevSTAB.5.124201.
2. H. V. Smith Jr. et al., "Commissioning results from the LEDA RFQ", LINAC2000 THP3A05, https://epaper.kek.jp/e00/PAPERS/THP3A05.pdf.
3. H. V. Smith Jr., J. D. Schneider, "Status report on the Low-Energy Demonstration Accelerator (LEDA)", LINAC2000 TUD14, https://epaper.kek.jp/l00/papers/TUD14.pdf (arXiv:physics/0008170).
4. J. D. Sherman et al., "Development of a 110-mA, 75-keV proton injector for high-current, cw linacs", LINAC96 THP23, https://epaper.kek.jp/l96/PAPERS/THP23.PDF.
5. H. V. Smith Jr., J. D. Sherman, R. R. Stevens Jr., L. M. Young, "Simulations of the LEDA LEBT H+ beam", PAC97 6W022, http://accelconf.web.cern.ch/pac97/papers/pdf/6W022.PDF.
6. "Comparison of simulations with measurements for the LEDA LEBT H+ beam", LA-UR-99-1394, https://www.osti.gov/servlets/purl/758951/.
7. L. D. Hansborough et al., "Mechanical engineering of a 75-keV proton injector for LEDA", https://digital.library.unt.edu/ark:/67531/metadc689642/m2/1/high_res_d/541862.pdf (solenoid length/ID, 2700 G / 3667 G).
8. M. P. Stockli, "Preparing the SNS injector for feeding the Spallation Neutron Source", FNAL 2005, https://beamdocs.fnal.gov/AD/DocDB/0020/002025/001/FNAL05.pdf.
