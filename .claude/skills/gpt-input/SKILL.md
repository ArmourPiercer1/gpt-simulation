---
name: gpt-input
description: Author or edit a GPT .in deck (particles, elements, output triggers).
disable-model-invocation: true
---

# gpt-input — author a GPT deck

Build a `.in` deck in the canonical order, then static-check it before handing to [`gpt-run`](../gpt-run/SKILL.md). Keep every parameter SI (energy in eV, angles in rad). Reference syntax lives in [`../gpt/reference/`](../gpt/reference/).

## Steps

1. **Start from a template, not a blank file.** Pick the closest [`../gpt/templates/`](../gpt/templates/) deck (photoinjector, solenoid, quadscan, accel, gdfsolve_waist) and adapt. Copy it into the run's `sims/<name>/`.
2. **Particles + distribution.** `setparticles("beam",N,me,qe,Qtot)`, then one `set<coord>dist` per phase-space projection. `Qtot=0` for optics/aberration studies; nonzero to enable space charge. → [`distributions.md`](../gpt/reference/distributions.md)
3. **Elements, in beam order.** Each takes an ECS **and a transform string** (`element("wcs","I",…)`, `("wcs","z",pos,…)`); omitting the second argument is the classic `Error: Invalid transformation`. Magnets, RF, field maps, drifts. → [`elements.md`](../gpt/reference/elements.md), [`coordinates-units.md`](../gpt/reference/coordinates-units.md). If the deck imports a field map you must author, settle the file layout first and read one grid point back before any physics — [`field-maps.md`](../gpt/reference/field-maps.md).
4. **Space charge — at most one element, only if charged.** `spacecharge3Dmesh()` is the workhorse. Omit entirely when `Qtot=0`. → [`spacecharge.md`](../gpt/reference/spacecharge.md)
5. **Output triggers — matched to the analysis you intend.** `snapshot`/`tout` for quantities vs time (`group_by=time`); `screen` for a plane in space (`group_by=position`). → [`output.md`](../gpt/reference/output.md)
6. **Aberration analysis (optional).** Add `aberrations(order)` + a `screen` near the focus. → [`aberrations.md`](../gpt/reference/aberrations.md)

## Static self-check (completion criterion)

Before the deck is "done", confirm each: every element leads with an ECS; **at most one** space-charge element, present iff the beam is charged; the output trigger matches the `group_by` you will analyze; every scanned knob is guarded (`if(!defined(x)) x=… ;`) and one override is confirmed with `outputvalue` (an unconditional `x=…` silently discards `gpt deck.in x=5`); comments start with `#` only (`//`, `/* */` and `;` all fail with `Error: syntax error`); units are SI; derived values are computed in the deck (`G0 = 1 + abs(qe)*K0/(me*c^2)`), not pasted from another language; and any thin field region has a step bound (`dtmax ≈ t_cross/(20…50)` with `t_cross = L/(βc)`, [`output.md`](../gpt/reference/output.md)). A deck is only *validated* once it parses in a smoke run — hand to [`gpt-run`](../gpt-run/SKILL.md).
