# GPT reference — space-charge models

> Distilled from UserManual §1.5 + §4.8. Add exactly **one** space-charge element to the deck (before the beamline). It has effect only if the beam carries charge (`Qtot≠0` in `setparticles`, or `settotalcharge`).

## Choosing a model

| Command | Signature | Scaling | Granular? | Use when |
|---|---|---|---|---|
| `spacecharge3Dmesh` | `([opt,params]…)` | ~O(N^1.1) | no | **Workhorse.** PIC/Poisson on adaptive multigrid in the rest frame; up to millions of particles |
| `spacecharge3Dtree` | `(theta [,opts])` | O(N log N) | yes | Barnes–Hut; resolves stochastic effects (disorder heating, Boersch). `theta` 0.3 (accurate)…1.0 |
| `spacecharge3D` | `([precision])` | O(N²) | yes | Pairwise relativistic P2P; benchmark quality, ≤ few thousand particles |
| `spacecharge3Dclassic` | `([precision])` | O(N²) | yes | Non-relativistic P2P |
| `spacecharge2Dcircle` | `([precision])` | O(N²) | no | Cyl-symmetric beam (each particle = a charged ring); pair with `setcharge2Dcircle(set,Q)` |
| `spacecharge2Dline` | `([precision])` | O(N²) | no | Continuous / very long beams (each particle = line charge); `Qtot` ⇒ beam current [A] |
| `spacechargeP2Pgpu` | `(mode [,platform,device] [,precision])` | O(N²) | — | GPU P2P; `mode` ∈ `"3D"/"3Dclassic"/"2Dcircle"/"2Dline"` |

`precision` ∈ `"SinglePrecision"` / `"MixedPrecision"` / `"DoublePrecision"`.

## `spacecharge3Dmesh` options (the ones you'll actually use)

- `"Cathode"` — image charge in the cathode plane (photoinjectors). Combine with a tree model + `"Fieldfactor",-1` per manual §4.8.2.2 for image-charge setups.
- Mesh sizing: `"MeshNfac"`, `"MeshNpow"`, `"MeshNtotal"`, `"MeshAdapt"`.
- `"Boundaries"` (D/A/O/P/E/N), `"SolverMethod"` (`MG`/`MGCG`/`CG`/`SOR`), `"BeamScale"`, `"Fieldfactor"`.

**Defaults for a first run:** `spacecharge3Dmesh();` (no options) is a sensible start for a bunched beam. Drop to `spacecharge3D()` for a small high-fidelity benchmark. Turn space charge **off** for optics/aberration studies (`Qtot=0`).

_BEM image charges / conductor boundaries — see [`bem.md`](bem.md) and the [`gpt-bem`](../../gpt-bem/SKILL.md) skill._
