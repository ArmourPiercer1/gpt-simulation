# GPT reference — capability boundaries

> What GPT cannot do, what it can do but these skills do not cover, and what it will do
> *silently wrongly*. Each line names its evidence: a manual section, a measured number, or a
> case in [`gpt-cases`](../../gpt-cases/SKILL.md).

## Real boundaries — GPT has no such model

| you might expect | reality | evidence |
|---|---|---|
| wave optics of a *passive* system (diffraction, coherence, an aperture's near field) | particles are point-like; there is no field solver for radiation, only prescribed fields and maps | manual §4.1–4.11 has no wave element; the only radiation field is the FEL one below |
| an iron/pole-piece lens with saturation | fields are analytic multipoles or maps; `bmultipole` takes `B`-derivatives, not geometry or current | [`elements.md`](elements.md) |
| probabilistic scattering, straggling, energy-loss distribution | `forwardScatter` is a deterministic angular kick, not MCS; `copperScatter` is low-energy electron reflection; `scatterBitmap` is a **quantised 8-bit rejection bitmap** — it does reproduce Highland to 0.07 % in σ (pixel scale `xres = γβ·θ0/SIGPIX`, note γβ) but grows only ε_x, ε_y by the energy-independent `γθ0` = 0.185 and leaves ε_z bit-identical; `erect` loses −4.416 keV against −4.4 Bethe (0.4 %) with `stdG` = 1.3e-11, i.e. **no straggling and no loss–angle correlation at all** | measured; manual §4.8.3 |
| a conducting **round** pipe for space charge | the mesh is a rectangular box (`BoundaryXYpipe` is work in progress); a cylindrical *distribution* is available, a cylindrical *wall* is not | measured; manual §4.8.1 |
| image charges for a beam off the box centre | the grounded box follows the beam: offsetting the beam changed ⟨Ex⟩ by 0.000 V/m | measured |
| RF on BEM electrodes | `BEMcharges` is electrostatic; a time-dependent scale is linear in the voltage only | measured; manual §4.9 |
| 3-D CSR, CSR in a quadrupole/wiggler, or chamber shielding | `csr1d` is 1-D steady-state with no chamber; the shielding test came out **exactly 1.00** (no effect) | measured; manual §4.12.3 |
| moving/rotating element frames, beam-frame time-dependent fields | only `sectormagnet`/`ccsflip` change the frame, instantaneously | manual §1.4.3 |
| collisional or ionization physics, secondary emission, dark current | not modelled; emission is a distribution you write | manual §2 |

## Outside these skills' coverage — GPT has it, ask the manual

- **FEL, self-consistent** — `GLmm(ECS,wo,Lc,fmin,fmax,Nm,alpha,pmax,lmax)`, Gauss-Laguerre modes,
  SASE or seeded (manual §4.12.1). This is a real FEL interaction element; it needs expert
  parameter choices (mode counts, `Nm` > bandwidth × pulse length) and is not documented here.
- **Wakefields** — `wakefield(ECS,L,b1,wakefile,z,Wx,Wy,Wz)` with a tabulated wake function
  (manual §4.12.4); 1-D convolution, units are V/C/m² so a table from another code must be
  converted.
- **Multi-objective optimization** — `gdfmgo` and Pareto analysis (manual §5); the skills cover
  `gdfsolve`/MR scans only.
- **Spin tracking** (`gpt -s`, Thomas–BMT) — output columns `spinx…sping`; no golden tests here.

## Will run and produce a wrong number — the dangerous list

1. An element in a frame the beam is not in: zero field, exit 0, no warning
   ([`../gpt-troubleshoot`](../../gpt-troubleshoot/SKILL.md)).
2. An `aperture`/`rmax`/`zminmax` cut with free steps: the test runs at the end of a step only, so
   particles that cross the plane mid-step survive (20001/20001 through a gap that should keep
   1182/3001). Bound the step with `dtmax ≈ min(gap, radius)`; `gpt -v` reporting "0 local, 0 global
   elements" is the tell ([`elements.md`](elements.md)).
3. A particle one step outside a map: field exactly 0, silently (measured, `B = 0` at 10.5 mm
   for a map ending at 10 mm).
4. A step that jumps a thin global element: right answer needs `dtmax`, and no warning is
   printed (measured: x = 0.000000 m vs 0.3818 m).
5. A space-charge run whose box is smaller than the beam, or whose mesh is coarser than the
   beam: percent-level envelope error that looks like physics (1σ box = −50 %).
6. `csr1d` plus any `spacecharge*` element in the same run: the Coulomb field is already in
   `csr1d`, the sum double-counts it (manual §4.12.3).
7. An optimiser run on a non-converged deck: `accuracy` and `dtmax` inherit the error into the
   objective, so the "optimum" is a numerical artefact ([`../gpt-numerics`](../../gpt-numerics/SKILL.md)).
8. A single run used to quote a shot-noise-limited observable: Hammersley has no shot noise at
   all (−60 % emittance growth measured).

_See also: [`elements.md`](elements.md), [`spacecharge.md`](spacecharge.md), [`csr.md`](csr.md),
[`bem.md`](bem.md)._
