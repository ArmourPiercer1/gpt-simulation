# csr-dipole — does `csr1d` reproduce steady-state CSR loss and its scaling?

**Short answer.** GPT reproduces the 2 m loss (0.574 MeV at 20k vs 0.58 → **T1 pass**), the head/tail
sign structure (T4 pass) and, as predicted, *nothing* when a chamber is added (ratio 1.000000). The two
scaling ratios land ~9 % off (1.45 vs 1.59; 0.433 vs 0.397).

Deck: 100 MeV, 1 nC, σ_z=100 µm, σ_x=σ_y=100 µm, σ_E=0, no divergence; 0.3 m drift, one 2.0 m sector
bend (ρ=5 m, 22.9°, B=0.0671 T), 2 m drift; `csr1d("NoCoulomb","CSRprecision",3,"Points",4)`,
`accuracy(6)`, `dtmax=25 ps`, `writedG()`, 14 screens at fixed wcs z.

## Targets

| # | target | measured | verdict |
|---|---|---|---|
| T1 | ΔE over 2 m = 0.58 MeV, accept 0.35–0.85 | **0.574 ± 0.004 (20k)**, 0.577 (5k) = 0.99× | **pass** |
| T2 | ΔE(ρ=2.5)/ΔE(ρ=5) = 1.59 ± 0.08 | **1.45** (5k/5k), 1.46 (5k/20k) | **fail**, 9 % low |
| T3 | ΔE(200 µm)/ΔE(100 µm) = 0.397 ± 0.03 | **0.433** | **fail**, 9 % high |
| T4 | dG(z): head gains, tail loses, zero crossing inside | ⟨dG⟩: head **+0.15**, centre **−1.70**, tail **−0.40**; zero at ξ=+1.60σ_z | **pass** (sign + crossing) |
| T5 | 20 mm vs 1.5 mm chamber → predicted 1.00 ± 0.05 | **1.000000** (mean and central slice) | **pass as predicted** |
| T6 | capability gap documented | no chamber input exists; the pipe is a *surface* | **confirmed** |

Measured effective exponents: ΔE ∝ ρ^-0.54, σ_z^-1.21 (targets −0.667, −1.333). Cause not isolated: at
ρ=2.5 the same arc bends 45.8° (weakest point of the 1D/paraxial model) and the entrance transient is a
larger share of the integral — both flatten the ratio. Two points per law, so the exponents are indicative.

## Runs (all `runs/*.gdf`, every number from these runs)

| run | nps | knob | ΔE(2 m) [MeV] | n at exit |
|---|---|---|---|---|
| A_main20k | 20000 | — | 0.57395 | 20000 |
| B_main5k | 5000 | — | 0.57740 | 5000 |
| C_rho2p5 | 5000 | rho=2.5 | 0.83907 | 5000 |
| D_sigz200 | 5000 | sigz=200e-6 | 0.25001 | 5000 |
| E_dtm12p5 | 5000 | dtm=12.5e-12 | 0.57734 | 5000 |
| F_stage0 | 5000 | csr=0 | \|dG\| ≤ 1.4e-7 (ΔE < 1e-7) | 5000 |
| G_prec6 | 2000 | prec=6 | 0.58022 | 2000 |
| H_order | 2000 | csrfirst=0 | 0.58009 | 2000 |
| I_pts16 | 2000 | pts=16 | 0.59194 | 2000 |
| J_pipe20 | 2000 | pipeR=20 mm | 0.58009 | 2000 |
| K_pipe15 | 2000 | pipeR=1.5 mm | 0.58009 | 2000 |

## Reading `dG` (Stage 0 settles it)

`writedG()` adds one column `dG` to every **screen** block, the per-particle change of the Lorentz
factor, so **ΔE[MeV] = ⟨dG⟩ · 0.510999** exactly. With `csr1d` off, |dG| < 1.5e-7 at every plane and
σ(dG)=0: no other element leaks into the column. Means are used for T1–T3, ξ for the T4 profile.

**Trap (cost me an inverted T4 at first):** all particles here lie on one curve, so at a screen the
longitudinal position cannot be recovered from `x,z` — `x sinθ + z cosθ` is dominated by the CSR
transverse kick and *anti*-correlates with the true slice. Use `ξ = −βc(t−t̄)` (fine in the upstream
drift, where the beam is cold) or, correctly, the `ID` column matched to the first screen: that is
what `scripts/csr_analyse.py` does.

## Steady state (capability question 2) — partial

Entrance transient: the first 0.25 m loses at 0.57 MeV/m (≈2× steady state), consistent with
L₀=(24ρ²σ_z)^{1/3}=0.39 m. After that the *bunch-mean* local rate sits at 0.23–0.28 MeV/m (0.79–0.96×
the T1 0.292 MeV/m) and the *bunch-centre* rate at 0.36–0.43 MeV/m (1.2–1.5× T1). Neither is constant:
the model does **not** reach a steady *local* rate within 2 m ≈ 5L₀, yet the 2 m *integral* lands on
2×0.292 to 2 % (0.98×), partly by that compensation. Quote the integral, not a local rate.

Where the field acts (question 3): all loss is inside the bend — after the exit the mean dG *recovers*
by 0.020 MeV (3.5 %) over the 2 m drift; no wake in the straight section.

## Chamber / shielding (T5, T6, question 1)

`pipeR=20 mm` and `pipeR=1.5 mm` give **bit-identical** output to the no-pipe run (0.58009 MeV, central
slice −0.65437, 2000/2000 particles). Two independent reasons: (i) `csr1d` takes no half-height, gap or
boundary argument, so the field cannot respond; (ii) `scatterpipe(ECS,"I",z1,z2,R)` is a **surface** of
radius R and a divergence-free beam never crosses it, so even the geometric part is a no-op. A chamber
cannot be put into the CSR field; small-chamber designs are outside the model.

## Convergence and cost (questions 5, 6)

| knob | change in ΔE | cost |
|---|---|---|
| dtmax 25 → 12.5 ps | −0.02 % | +15 % wall |
| CSRprecision 3 → 6 | +0.02 % | ~0 % (it changes *history storage*, not the step) |
| Points 4 → 16 | **+2.0 %** | ~1.4× |
| csr1d before/after magnet; 5k→20k | 0 (bit-identical); −0.6 % | — ; 4× |

25 ps is converged; the sensitive knob is `Points` (manual: "if 4 and 16 give very different results,
the 1D model is not applicable" → here 2 %, so 1D is good to ~2 %). 80k and the T0 chicane regression
were **not run** (45 min budget). Cost: 2k ≈ 70 s, 5k ≈ 3 min, 20k ≈ 11 min; 11 decks 4-way ≈ 10 min.

## Rerun
```bash
cd .claude/skills/gpt-cases/cases/csr-dipole && ./run.sh   # ~10 min, 4-way parallel
```
Knobs: `nps csr dtm rho sigz prec pts csrfirst pipeR pipeR2`. Figures: fig1 profile+dG(ξ), fig2 ΔE(s)+rate, fig3 T2/T3, fig4 null.
