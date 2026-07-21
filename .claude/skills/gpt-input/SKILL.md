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
3. **Elements, in beam order.** Each takes an ECS first arg (`"wcs","z",pos`). Magnets, RF, field maps, drifts. → [`elements.md`](../gpt/reference/elements.md), [`coordinates-units.md`](../gpt/reference/coordinates-units.md)
4. **Space charge — at most one element, only if charged.** `spacecharge3Dmesh()` is the workhorse. Omit entirely when `Qtot=0`. → [`spacecharge.md`](../gpt/reference/spacecharge.md)
5. **Output triggers — matched to the analysis you intend.** `snapshot`/`tout` for quantities vs time (`group_by=time`); `screen` for a plane in space (`group_by=position`). → [`output.md`](../gpt/reference/output.md)
6. **Aberration analysis (optional).** Add `aberrations(order)` + a `screen` near the focus. → [`aberrations.md`](../gpt/reference/aberrations.md)

## Static self-check (completion criterion)

Before the deck is "done", confirm each: every element leads with an ECS; **at most one** space-charge element, present iff the beam is charged; the output trigger matches the `group_by` you will analyze; every variable is assigned or defaulted with `if(!defined(x)) x=… ;`; units are SI. A deck is only *validated* once it parses in a smoke run — hand to [`gpt-run`](../gpt-run/SKILL.md).
