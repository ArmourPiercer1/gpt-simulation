# SKILL-FEEDBACK — `gpt` skill, from the `csr-dipole` case

Everything below was measured while building `cases/csr-dipole` (GPT Oct-2024, gpt 3.x, 1 nC / 100 MeV /
2 m sector bend). Suggested edits are phrased for the files named.

## 1. `reference/csr.md` — "declare once, at the top" is not a requirement

The heading claims a position requirement that does not exist. Verified: the same 2 k deck with
`csr1d("NoCoulomb","CSRprecision",3,"Points",4)` **before** and **after** `sectormagnet` produced
bit-identical output (ΔE = 0.58009 MeV, all digits, all 14 screens). Rewrite as:

> `csr1d` is a global field evaluator: its position in the deck is irrelevant (verified bit-identical
> before vs after the magnets). Put it once near the top for readability. It acts on the stored beam
> history for the whole run.

## 2. `reference/csr.md` — `writedG` semantics are now pinned down

Current text only says "Lorentz-factor change". Add the verification and the readout formula:

> `writedG()` appends a per-particle `dG` (= G − G_initial) column to every **screen** (and `tout`)
> block, not to the initial distribution. Verified against a null run: with `csr1d` off, |dG| ≤ 1.5e-7
> at every screen over 4 m, i.e. machine zero — `dG` contains only the radiation loss.
> Readout: **ΔE[MeV] = ⟨dG⟩ · 0.510999** (electron mass, not 0.5110 rounded; the difference is 1e-6).
> Bunch mean for totals, per-slice for the head/tail profile.

## 3. NEW warning — you cannot get the bunch coordinate from `x,z` at a screen

This cost the case an inverted T4 result and is not in the skill. With `σx=σy=100 µm` and **zero
divergence**, every particle sits on the same curve, so at a screen `x` and `z` carry *no* bunch-length
information; `x·sinθ + z·cosθ` is dominated by the CSR-driven transverse kick and **anti**-correlates
with the true slice (measured corr(ξ,t) = 0.82 for the wrong coordinate, −0.84 for the right one).
Add to `reference/csr.md` (or `analysis-gdfa.md`):

> To label slices at a screen use time, `ξ = −βc(t − t̄)` (valid in a cold upstream drift), or — best —
> match the `ID` column of the screen block to the first screen. Never use the transverse position as the
> longitudinal coordinate for a divergence-free beam.

Reference implementation: `cases/csr-dipole/scripts/csr_analyse.py`.

## 4. `reference/csr.md` — `dtmax` / `CSRprecision` / `Points`: what actually matters

The current guidance "`dtmax = Lb/c`" is inherited from the 0.5 m chicane and is far too conservative
for a long bend. Measured on the 2 m bend (5 k particles, `accuracy(6)`):

| change | ΔΔE | wall |
|---|---|---|
| `dtmax` 25 ps → 12.5 ps | −0.02 % | +15 % |
| `CSRprecision` 3 → 6 | +0.02 % | ~0 % |
| `Points` 4 → 16 | **+2.0 %** | ~1.4× |

> Start at `dtmax = 25 ps` (≈7.5 mm) for 100 MeV / 1 nC; halving it buys nothing. `CSRprecision` controls
> how often the history is *stored* per radiation-cone angle, not the integrator step — changing 3→6 is
> free and was a no-op here. The sensitive knob is `Points`: 4 vs 16 differing by 2 % means the 1D model
> is good to ~2 % (manual's own criterion).

## 5. `reference/elements.md` — `scatterpipe` is a *surface*, and no pipe can test shielding

The docs list `scatterpipe(ECS,"I",z1,z2,R)`; it is worth stating explicitly that a particle only
interacts when it *crosses* r = R. Consequence for chamber studies: with a divergence-free beam, pipes
of 20 mm and 1.5 mm are both bit-identical to no pipe at all (ratio 1.000000, 2000/2000 particles
survive). And `csr1d` has no half-height/gap argument, so the CSR field cannot respond to a chamber even
in principle. Proposed text:

> A `scatterpipe` is a scattering **surface** (cylinder r = R), not a boundary condition: it removes
> particles only if they cross it. It cannot model image-charge shielding. `csr1d` takes no chamber
> argument, so shielding is absent by construction (verified: 20 mm vs 1.5 mm → identical output).

## 6. Small skill-text corrections

- **`setextrapolate` sign.** "start the beam outside the first fringe field" is easy to get wrong; the
  working form for a beam that must be at the magnet entrance at t = 0 is
  `setextrapolate("beam", -Ld0/c)` (negative, = −(drift length)/c), not `z0/c`.
- **`screen` needs `"I"`.** `screen("wcs","z",pos)` aborts with
  `gpt: <deck>(N): Error: Screen position is not unique: 0` when pos = 0. Use
  `screen("wcs","I",pos)` throughout (the skill's templates do; say why).
- **`forwardscatter` before `scatterpipe`.** Otherwise:
  `gpt: <deck>(N): Error: Scattering function "remove" not defined`. Order: `forwardscatter("wcs","I",
  "remove",0);` then any `scatter*` with `scatter="remove"`.
- **Benign warning.** `csr1d` prints
  `gpt: <deck>(N): Warning: Performance: Please set a nonzero radius of curvature using "MinCurvature".`
  Add it to a "known harmless messages" list so agents do not chase it; suppressing it with
  `"Mincurvature",R` also stops history storage in straights.
- **"radiates wherever momentum changes"** is true for where the loss is *generated*, but in this model
  all of it appears inside the bend: after the exit the mean `dG` **recovers** by 3.5 % over 2 m of
  drift. Worth one sentence (users otherwise look for post-bend deceleration).

## 7. `reference/csr.md` — cost and parallelism

"Production runs use MPI" is right for one big job, but parameter scans are better run as independent
single-core decks. Measured on 32 cores / 157 GB: 2 k ≈ 70 s, 5 k ≈ 3 min, 20 k ≈ 11 min single-deck;
11 decks started at once took 10 min but ran ~6× slower each than one alone — memory-bandwidth bound.
Recommend 4 concurrent decks, not 11.

## 8. Steady state — the skill should not promise it

The case's T1 formula (steady-state Saldin–Derbenev) is matched by the **2 m integral** (0.574 vs
0.580 MeV, 0.99×) but not by any local rate: the first 0.25 m loses at 0.57 MeV/m (2× steady), the
bunch-mean rate then sits at 0.23–0.28 MeV/m and the bunch-centre rate at 0.36–0.43 MeV/m, neither
constant over 2 m ≈ 5 L₀ (L₀ = 0.39 m). Add to the Limitations list:

> The 1D model has a strong entrance transient (~L₀ = (24ρ²σ_z)^{1/3}) and no demonstrated asymptotic
> local rate over a few L₀. Validate on the *integrated* loss over the magnet, not on a local slope.
