# Starter deck templates

Copy one into your `sims/<name>/` and adapt. Each is standalone-runnable (`gpt -o out.gdf <file>.in`) and annotated. Cross-reference the element/output syntax in [`../reference/`](../reference/).

| Template | Setup | Shows |
|---|---|---|
| `solenoid.in` | 2 MeV beam through a solenoid | magnetostatic focusing, `snapshot`+`screen` |
| `quadscan.in` + `scan.mr` | quad doublet, energy as a knob | scannable variable + `screen`, MR scan |
| `photoinjector.in` | photocathode source, 100 pC | `settdist` emission, space charge, `erect` gun field |
| `accel.in` | uniform-field electrostatic accelerator | `erect`, energy gain vs time |
| `gdfsolve_waist.in` + `waist.sol` | quad doublet | `gdfsolve` root-finding a waist (`CSalphax=0`) |
| `csr_chicane.in` | 4-bend chicane, 500 MeV bunch | coherent synchrotron radiation (`csr1d`), energy loss `writedG` |
| `bem_sphere.geom` + `bem_import.in` | BEM sphere electrode | `BEMdraw`→`BEMmesh`→`BEMsolve`→`BEMcharges` field import |

All `.in` decks use defaults via `if(!defined(x)) x=... ;` so they run as-is; override on the command line (`gpt ... gamma=120`) or via MR/gdfsolve.

**CSR** (`csr_chicane.in`) is expensive — the full benchmark is an MPI/cluster run; a low-`nps` local run validates the physics. **BEM** (`bem_sphere.geom`) needs the `BEMdraw`/`BEMmesh`/`BEMsolve` pipeline run first (see the file header), then `bem_import.in`. See the [`gpt-csr`](../../gpt-csr/SKILL.md) and [`gpt-bem`](../../gpt-bem/SKILL.md) skills.
