# GPT reference — CSR (Coherent Synchrotron Radiation)

> Distilled from the `GPT-CSR` manual ([`manuals/GPT-CSR.md`](manuals/GPT-CSR.md)). Models 1D tail-to-head CSR via retarded Liénard-Wiechert potentials on a longitudinally-sliced bunch. Matters for **short/compressed bunches in bends** (chicanes, bunch compressors).

## `csr1d` — declare once, at the top

```
csr1d( [option, value, ...] ) ;
```

Placed **once near the top of the deck, like a space-charge element** — not per bend. It acts on the whole run via GPT's stored beam history; it radiates wherever the beam's momentum changes (any bend/deflection).

**The Coulomb (near, space-charge-like) field is built into `csr1d`.** Do **not** also add a `spacecharge*` element. Toggle the Coulomb term with `"NoCoulomb"`.

`csr1d()` with no options is the full, valid model. `csr1d("NoCoulomb")` is recommended for high-energy, small-transverse-size beams (avoids the r⁻² Coulomb singularity and lets the history manager skip straight sections).

### Options

| Option | Default | Meaning |
|---|---|---|
| `"NoCoulomb"` | (on) | drop the Coulomb near-field term (recommended for high γ / small σ⊥) |
| `"NoRadiation"` | (on) | drop the radiation term (diagnostic) |
| `"NoTransverseFields"` | (on) | keep only E along velocity (debug only, no speedup) |
| `"FieldFactor", f` | 1 | scale all CSR fields by `f` |
| `"MeshNfac", n` | 1 | segment-count prefactor; `Nsegs = n·N^Npow` |
| `"MeshNpow", p` | 1/3 | segment-count power (raising it adds noise — CSR amplifies noise) |
| `"MeshAdapt", a` | 0.5 | segment length ∝ density^(−a); **lower** it when tail CSR matters |
| `"Mincurvature", R` | — | skip history where radius of curvature > R (only with `NoCoulomb`) |
| `"CSRprecision", v` | 3 | store beam ≥ v times per radiation-cone-angle turn; **raise for microbunching** |
| `"Points", v` | 4 | off-axis emission points per segment (only **4** or **16**; if they differ a lot, 1D model invalid) |

### `writedG` — record the energy loss

```
writedG() ;
```

Writes a per-particle **`dG`** column (Lorentz-factor change vs the initial distribution) to every `tout`/`screen` output — plot energy loss vs longitudinal position. It must appear **before** the output triggers. **`dG` is Δγ, not Δγ/γ**: a mean `dG = −0.315` at γ = 489 is a 0.064 % loss; convert with `ΔE[MeV] = ⟨dG⟩·0.510999` (rest energy in MeV/e) or divide by γ. Read it as a relative number and you are wrong by a factor γ — measured on two independent decks.

## Measured behaviour (Oct-2024 build: 100 MeV, 1 nC, σ_z = 100 µm, 0.3 m drift + 2 m bend at ρ = 5 m)

- **A pure bend gives 0.574 MeV** through 2 m (predicted 0.58, 1.5 %), and a `csr=0` control gives |dG| ≤ 1.5e-7 at every screen — every number in that column is radiative.
- **Where `csr1d` is declared does not matter** — before, between, or after the magnet is bit-identical. Declaring at the top is style, not semantics.
- **`CSRprecision` is history storage, not step size**: 3 → 6 changed the loss by 0.02 % at ~zero cost. **`Points` is the real knob**: 4 → 16 moved it **2.0 %** (and by the manual's own criterion that 2 % bounds the 1-D model's accuracy).
- **`dtmax` is a ceiling, not a target.** The manual's `dtmax ≲ L_b/c` (6.7 ns here) is far too coarse for CSR field integration in practice; this case converged at **25 ps** (halving to 12.5 ps: −0.02 % for +15 % wall time), the chicane case at 1.67 ns. Always confirm with a halving test.
- **The spectrum scales as ρ^(−2/3) and σ_z^(−4/3)** in the classical limit; measured exponents over two points were −0.54 and −1.21, i.e. 9 % off each ratio — report the exponent, not a single-point match.
- **The loss profile is not monotone**: head **+0.15**, centre **−1.70**, tail **−0.40** (Δγ units), crossing zero at ξ ≈ +1.6 σ_z. A "monotone head-to-tail step" is a symptom of mis-slicing.
- **Slice coordinate trap:** with a divergence-free beam every particle lies on one curve, so `x·sinθ + z·cosθ` is the *CSR transverse kick* and anti-correlates with the slice — it fakes a monotone profile. Take ξ from `t` at a cold upstream screen and map it through `ID`, never from the downstream `x,z`.
- **No shielding, structurally:** `csr1d` has no half-height/gap argument, and `scatterpipe` is a *surface* a divergence-free beam never crosses. A 20 mm → 1.5 mm "chamber" test is **bit-identical** (1.000000). Do not promise a shielded CSR result.
- **`csr1d("NoCoulomb")` = CSR only, `csr1d()` = CSR + 1-D Coulomb**, and `csr1d()` cost 2.6× the wall time for 1 % at high energy. Never add a `spacecharge*` element to either.
- Without `MinCurvature` set, `csr1d("NoCoulomb")` prints `Warning: Performance: Please set a nonzero radius of curvature using "MinCurvature"` and runs correctly; the warning is cosmetic with `NoCoulomb`.
- **Long runs can die silently**: `MeshNfac 8` and a 2500×-too-fine `dtmax` both vanished after ~10 min leaving a **0-byte `.gdf`**, no error and no exit status. Check the file size after every run.

## Deck ingredients

- **Bunched, charged beam:** `setparticles("beam",N,me,qe,Qtot)` with `Qtot≠0` and a real `setzdist` (bunch length). Twiss setup via `setGBxdist`/`addxdiv` etc.
- **A bend:** `rectmagnet`/`sectormagnet` (a chicane is four alternating `rectmagnet`s). CSR shows up in the bends.
- **`setextrapolate("beam", z0/c)`** to start the beam outside the first fringe field.

Template: [`../templates/csr_chicane.in`](../templates/csr_chicane.in) (DESY-2002 4-bend benchmark).

## Cost & running — always a full run

CSR is expensive (stores and re-evaluates beam history). Production runs use MPI with one single-core `gpt` per core:
```
mpirun -np N gpt -j 1 -o out.gdf csr_chicane.in nps=8e6 amp=0.02
```
Guidance: `accuracy(6)`, `dtmax = Lb/c`; don't chase resolution via `MeshNfac`/`MeshNpow` (adds noise). A local low-particle run validates the physics (energy loss `dG<0`) but not the benchmark numbers.

## Limitations

1D longitudinal model: received field has **no transverse dependence**; slicing fails at full compression (roll-over); no beam-pipe shielding; poor for multi-GeV beams with large deflection angles.
