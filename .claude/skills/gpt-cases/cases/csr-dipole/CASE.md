# CSR in a single sector bend — does `csr1d` reproduce steady-state loss and its scaling?

**One line**: a 100 MeV, 1 nC, σ_z = 100 µm bunch through one 2 m sector bend (ρ = 5 m); GPT must
reproduce the steady-state unshielded CSR energy loss, the 1/ρ^{2/3} and 1/σ_z^{4/3} laws, and must be
tested for the chamber-shielding turnover it currently cannot do.

## 1. Real machine anchor

Numbers come from the LCLS BC1 chicane design (the canonical 1 nC, short-bunch CSR bend system, with
an explicit shielding calculation) and from the two CSR *measurements* that bracket it: the Jefferson
Lab ERL/FEL bend experiment (BPM-measured average loss vs compression, 135 MeV, 135 pC, σ_z → 150 fs)
and the Osaka 27 MeV, 22 nC chicane (0.5 % loss). The deck is a *scaled* single-bend version of BC1.

| quantity | value | source |
|---|---|---|
| beam energy | 250 MeV | Emma, LCLS BC1 design note (2004), Table 1 [1] |
| bunch population | 6.2×10⁹ (1 nC) | [1], §8.5 |
| rms bunch length | 830 µm → 195 µm (compressed) | [1], §1, §8.5 |
| bend radius per dipole | ρ = 2.345 m | [1], Table 1 |
| bend angle per dipole | 4.971° (L_B = 0.2032 m) | [1], Table 1 |
| vacuum chamber half-height | a = 15 mm; full height 2a | [1], §8.5 |
| shielding criterion | 2a < ½(πσ_z√(L_B/\|θ\|))^{2/3} ≈ 4 mm, hence *not* shieldable in BC1 | [1], Eq. (26) |
| measured CSR energy loss | BPM-based: average loss peaks at full compression, >2× larger after longitudinal linearisation; 1D CSR simulation reproduces the trend | Hall et al., PRST-AB 18, 030706 (2015) [2] |
| 1D-validity parameter | Derbenev κ = σ⊥/(ρσ∥²)^{1/3} reaches 0.85 in BC1-like arcs | [2], §III A |
| measured loss (extreme case) | ≈0.5 % of 27 MeV (≈0.135 MeV), 22 nC, single bunch, chicane | Okuda, Nakamura, Yokoyama, NIM A 445 (2000) 351 [3] |
| GPT's own chicane benchmark | 500 MeV, 1 nC, 200→20 µm, ρ = 10.35 m: ⟨ΔE⟩ = 0.34 % (Elegant: 0.42 %) | van der Geer & de Loos, GPT-CSR note (2020), §2.3 [4] |

## 2. Physics targets (falsifiable)

Deck parameters for T1–T3: E = 100 MeV (γ = 196), Q = 1 nC, σ_z = 100 µm, σ_x = σ_y = 100 µm
(Derbenev κ = 0.03), one sector bend ρ = 5 m over a 2.0 m arc (22.9°), B = 0.067 T,
cold beam (σ_E = 0), no Coulomb term.

| # | target | relation | value / tolerance |
|---|---|---|---|
| T0 | regression on the published chicane number | GPT-CSR note §2.3 | ⟨ΔE⟩/E = 0.34 % ± 15 % at 8M particles, `dtmax = L_b/c`, `accuracy(6)` |
| T1 | steady-state unshielded loss at bunch centre | dE/ds\|₀ = −0.440·(eQ/4πε₀)·ρ^{−2/3}σ_z^{−4/3}, from w(s) = −(e²/4πε₀)·2/(3^{4/3})·ρ^{−2/3}s^{−4/3}; 0.440 ≡ 2^{5/6}Γ(⅓)/(3^{4/3}√(2π)) [6] | 292 keV/m → ΔE = 0.29 MeV over 1 m / 0.58 MeV over 2 m; accept 0.6–1.4× (entrance transient adds to steady state), i.e. 0.35–0.85 MeV for L = 2 m |
| T2 | radius law, fixed *magnet length* L = 2.0 m | ΔE ∝ ρ^{−2/3} | ΔE(ρ=2.5 m)/ΔE(ρ=5 m) = 2^{2/3} = 1.59 ± 0.08 |
| T3 | bunch-length law | ΔE ∝ σ_z^{−4/3} | ΔE(200 µm)/ΔE(100 µm) = 2^{−4/3} = 0.397 ± 0.03 |
| T4 | head–tail structure (sign test) | wake acts tail-to-head; manual Fig. 3 | dG(z) monotonic, zero crossing inside the bunch, head *gaining* (dG > 0), tail losing; a monotone *step* with no crossing is a fail |
| T5 | shielding turnover | shield when 2h ≲ (ρσ_z²)^{1/3} = 3.7 mm (Emma Eq. 26 form: ½(πσ_z√ρ)^{2/3} = 3.9 mm); measured shielding: emission drops once the chamber is small compared with λ [7] | compare h = 20 mm vs h = 1.5 mm (2h = 40 mm vs 3 mm): physics requires ΔE ratio ≤ 0.5; **predicted GPT result: 1.00 ± 0.05** — see T6 |
| T6 | documented capability gap | GPT-CSR note §1.4, §3.1: "shielding or pipe effects" not included | a ratio of 1.00 proves `csr1d` is unshielded; the case records the error bar this puts on any small-chamber design |

Derived values are computed in this note from the quoted wake; measured rows are quoted as published.
T2 and T3 are prefactor-free: they test the physics even if the absolute normalisation of `csr1d` is off.

## 3. GPT modelling plan

Element families: `setparticles` + Gaussian `setxdist`/`setydist`/`setzdist` with `totalcharge = -1 nC`,
one `sectormagnet` (R, B = γmβ/(qR)) or `rectmagnet`, `csr1d("NoCoulomb")` declared once at the top,
`writedG()`, `tout()` every 0.2 m, `accuracy(6)`, `dtmax = 25 ps`.

1. **Stage 0 — null test (5k particles, 1 min).** Same deck with `csr1d` commented out: mean `dG`
   must be 0 to < 1e-6 and σ(dG) must not grow. This fixes the ambiguity of what `writedG` reports
   (Lorentz-factor change, ΔE[MeV] = ⟨dG⟩·0.511) before any CSR claim.
2. **Stage 1 — reduced deck (the milestone, 20k particles).** 0.3 m drift, one 2.0 m sector bend
   (ρ = 5 m, 22.9°), 2 m drift. Measure ⟨dG⟩ at bend exit and the dG(z) profile. One number: ΔE =
   0.58 MeV (accept 0.35–0.85). N_segs = N^{1/3} ≈ 27 — coarse, so also run 5k vs 20k vs 80k to show
   the loss is stable to ±10 %.
3. **Stage 2 — scaling (2 runs + 2 runs).** Same 2.0 m magnet, ρ = 2.5 m (B doubles, angle 45.8°)
   → ratio 1.59 ± 0.08; σ_z = 200 µm → ratio 0.397 ± 0.03. Re-use the ρ = 5 m, σ_z = 100 µm run as
   the denominator.
4. **Stage 3 — chamber (2 runs).** Add a `pipe` boundary of radius 20 mm, then 1.5 mm, at fixed bend.
   Compare the mean `dG` of the *central slice* |z| < 1.5σ_z (zero dispersion at the bunch centre, so
   the 1.5 mm pipe does not scrape the core) and require < 0.5 % particle loss. Expected 1.00 ± 0.05
   (T5/T6): `csr1d` has no half-height input, and a `pipe` is a scattering surface, not an image-charge
   boundary. Record this as the falsification of any shielded-CSR use of the element.
5. **Stage 4 — optional regression.** The published DESY-2002 deck (8M particles, MPI) for T0.

Cost: stages 0–3 are 9 short runs of 20k particles, ~600 steps each (`dtmax` is set by the radiation
cone, not by the bunch: ≥ `CSRprecision`=3 stores per 1/γ = 5.1 mrad of bend, i.e. ~8 mm steps over
2 m). No MPI needed. `dtmax` convergence: halve 25 → 12.5 ps and require ΔE stable to 2 %.

## 4. Capability questions this case settles

1. **Chamber geometry**: `csr1d` takes no half-height, gap or pipe argument, and the note says
   shielding is absent — does *any* GPT element (a `pipe` boundary, `spacecharge3D`'s
   `"BoundaryXYpipe"`, an aperture) change the CSR field seen by the bunch? (Predicted: no.)
2. **"Steady state"**: the note never states whether the model tends to the Saldin–Derbenev
   steady-state wake [5] or only reproduces transients; its only test case is a 0.5 m-magnet chicane that
   never reaches steady state. Does a 2 m bend (≈5 formation lengths, L₀ = (24ρ²σ_z)^{1/3} = 0.39 m)
   converge to Eq. T1 rather than to an entrance-transient value?
3. **Where the field acts**: radiation is emitted wherever momentum changes, but is the wake applied
   in the downstream drift (and does it decay like 1/(½L₀+S))? The manual leaves `Mincurvature` as the
   only history control, and only with `NoCoulomb`.
4. **Output semantics and units**: `writedG` writes a `dG` column described only as "difference in
   Lorentz factor"; it is not in ProgRef or the User Manual (0 hits) and neither is `csr1d`. Is
   ⟨dG⟩·511 keV exactly the radiative loss in a static sector bend (Stage 0), and is dG per particle
   or per segment average?
5. **Required `dtmax`/`CSRprecision`**: the note prescribes `dtmax = L_b/c` and `accuracy(6)` for a
   chicane but gives no convergence criterion for a long bend; what step makes the loss stable to 2 %?
6. **Deck order**: does `csr1d` have to precede the magnets (as the skill claims), or is it applied to
   the whole history regardless of position in the deck?

## 5. What NOT to expect

No transverse dependence of the received CSR field (1D model), so no quantitative CSR-driven
projected emittance growth — only the longitudinal signature. No shielding, finite-chamber impedance,
resistive wall, coherent emission into a real vacuum system, or bend-to-bend coherent interference in
a real chamber. No roll-over/full-compression slicing accuracy.
Multi-GeV beams with large deflection angles are slow and outside the method's sweet spot. CSR plus
space charge cannot be separated: `csr1d` already contains the Coulomb term, so "CSR only" means
`"NoCoulomb"`, and adding a `spacecharge*` element double-counts.

## 6. References

1. P. Emma, *Design, Parameters, and Tolerances for the LCLS First Bunch Compressor Chicane, "BC1"*,
   SLAC, 7 Oct 2004 — https://www-ssrl.slac.stanford.edu/lcls/linac/notes/bc1.pdf (Table 1, Eq. 26)
2. C. C. Hall, S. G. Biedron, A. L. Edelen, S. V. Milton, S. Benson, D. Douglas, R. Li, C. D. Tennant,
   B. E. Carlsten, Phys. Rev. ST Accel. Beams **18**, 030706 (2015),
   doi:10.1103/PhysRevSTAB.18.030706
3. S. Okuda, M. Nakamura, K. Yokoyama, Nucl. Instrum. Methods A **445**, 351–355 (2000) —
   https://www.osti.gov/etdeweb/biblio/20353978
4. B. van der Geer, M. de Loos, *Coherent Synchrotron Radiation (CSR) in GPT*, 4 March 2020 —
   `.claude/skills/gpt/reference/manuals/GPT-CSR.md` (§1.4 limitations, §3.1 CSR1D)
5. E. L. Saldin, E. A. Schneidmiller, M. V. Yurkov, Nucl. Instrum. Methods A **398**, 373 (1997),
   doi:10.1016/S0168-9002(97)00822-X (steady-state CSR on an arc)
6. G. Stupakov, *2D CSR wake: step beyond a simple theory*, DESY CSR Workshop 2002 —
   http://www.desy.de/csr/csr_workshop_2002/talks/g_stupakov/2d_csr_wake_step_beyond_a_simple_theory.pdf
   (point-charge steady-state wake −2/(3^{4/3}ρ^{2/3}s^{4/3}); shielding negligible for h ≳ s^{2/3}ρ^{1/3})
7. R. Corsini, *CTF3 note 042* (CSR: energy loss and spread, shielding when the chamber is small
   compared with the emitted wavelength) — https://clic-study.web.cern.ch/wp-content/uploads/2026/05/CTF3Note042.pdf
