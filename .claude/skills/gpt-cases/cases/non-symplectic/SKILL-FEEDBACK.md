# SKILL-FEEDBACK — non-symplectic case

What I would add to / change in the `gpt` skill. Each item is something I got
wrong or lost time to, with the evidence that pins it down.

## 1. `aperture` does nothing unless a step ends before the next screen

`Remove/aperture.c` is not an element: it registers `odeaddendfunction`, i.e. an
**end-of-step** user function. Consequence, measured in this case: an aperture at
z = 0.1 m with a screen at 0.11 m and free step control let the screen record
particles the aperture had already killed — 20001/20001 saved instead of 7856.
` -v` prints "0 local, 0 global, 0 boundary elements", which is the hint.
Fix that works: `dtmax = 1e-11` (3 mm) → correct 1182/3001. SKILL.md should say:
*any deck with an `aperture` (round, elliptical or bitmap) needs a `dtmax` smaller than
the gap to the next screen, or it silently over-counts transmission.*

Two more `aperture` traps found by reading `Remove/aperture.c`:
(a) the plane acted on is the **ECS z=0 plane**, so `aperture("wcs","z",0.1,R)` is a
frame transform, not a position argument, and the bitmap form
`aperture("wcs","I",bmp,xres,yres)` is fixed at world z = 0 — the manual's
`aperture(ECS,radius|rx,ry|bitmap,[xres,yres])` never says so;
(b) with the bitmap form and **no** xres,yres, `bmp.xres = 1/bmp.xres` then
`bmp.yres = 1/bmp.xres` reuses the already-inverted xres, so yres comes out in
pixels/metre instead of metres/pixel (a factor (1/xres)² in area). Always pass
both numbers.

Related: `multislit`, `xymax`, `gminmax`, `rmax` ARE local/global elements with a
hard z-extent, and need no `dtmax` (L = 1e-6 gives bit-identical T with
dtmax 1e-9 vs 1e-13, 0.21 s vs 16 s). The distinction "user function vs element"
is the whole performance story here and it is currently nowhere in
`reference/elements.md`.

## 2. eV → J: `abs(qe)` is mandatory, and it fails loudly in a weird direction

`G0 = 1 + qe*K0/(me*c^2)` with qe = −1.602e-19 and K0 in eV gives γ = 1.22e21
(the sign makes the kinetic energy *negative*). `G0 = 1 + abs(qe)*K0/(me*c^2)`.
Worth one line in SKILL.md next to the standard `G0` snippet, because every deck
needs it and the error surfaces as "the beam is instantly lost" or as an absurd
`avgG`.

## 3. `scatterbitmap` signature and the meaning of `xres`

Documented as `scatterbitmap(ECS,name,filename,xres,yres)` — the `name` argument
is easy to drop and the error is only `Syntax:`. `xres` is *not* a length: it is
the scattering-angle scale of one pixel **in units of γβ**, so a bitmap whose
pixels are at 60σ must be paired with `xres = γβ·θ0/60`. Because it is sampled
continuously inside the pixel, a 33-grey-level ramp reproduces a Gaussian to
<1 % in σ (measured 0.07 % for a 10 µm Al foil at 100 MeV vs Highland).
That "quantised bitmap, no physics" can be exact for MCS is surprising enough to
document with a worked line:
`xres = sqrt(G0^2-1)*theta0/SIGPIX; scatterbitmap("wcs","I","mcs.bmp",xres,xres)`.

## 4. Two bitmap elements, two pixel-centre conventions

`aperture.c` maps pixel i to x = (i − N/2)·xres (use an **odd** N so pixel N//2
sits at 0); `scatterbitmap.c` maps pixel i to (i + 0.5 − N/2)·xres (use an
**even** N). A mask generated for one and used in the other is off by half a
pixel — for a 20 µm hole at 5 µm pixels that is 40 % of the hole. Also, gpt's
own verbose line prints the bitmap extent as ±0.5·N·xres, which is half a pixel
wider than the lookup actually is (harmless, but confusing when you check the
mask against the printout).

## 5. Full widths, not half widths

`multislit(a,b,L,...)`: a, b, L are FULL width/height/thickness; the slit
half-width is a/2. Same for `xymax`. An easy 2× error that the analytic
transmission curve exposes immediately (T(2a) vs 2Φ(a)−1), which is exactly what
this case's stage 2 is for — worth a warning box.

`multislit` with N = 1 still leaves one spurious half-opening at |x| = d (the
periodic pattern is only clipped at |x| > (N+1)d/2). Harmless only if the beam is
inside d.

## 6. Thick masks do not collimate (and `L` barely matters)

A 200 µm wide, 1 mm long channel only collimates divergence above a/(2L) = 100 mrad.
At 0.05–1 mrad the thick and thin results agree to 0.1 %, i.e. a 1 mm W slit-scan
mask can be modelled as a knife edge; do not spend time on the channel geometry
unless the beam divergence is ≳50 mrad.

## 7. `gminmax` deletes, it never shifts

Filtering on γ can only remove particles: a window centred 4.4 keV below the peak
empties the beam (20001 → 0) and the survivors' `avgG` is unchanged to 12 digits.
If a case needs an energy *loss*, `gminmax` is the wrong tool; say so, because
"energy loss" is a natural stage in any foil case and this is the intuitive first
guess.

## 8. `erect` on the same plane as `scatterplate` is a trap

Overlapping a `scatterplate` with an `erect` field makes the adaptive integrator
crawl: 1001 particles took 91 s vs 0.5 s for 20001 particles without the field.
Do the energy loss as a separate element on its own z-plane (or not at all).

## 9. `gdfa` writes its output next to the input and it is easy to overwrite the run

`gdfa -o S_1.gdf S_1.gdf ...` silently replaces the simulation output with the
analysis output, after which the deck cannot be re-analysed. A one-line warning
("never use the same name for the gdfa output as the .gdf input") would have
saved me a re-run. Also useful: `gdfa` needs the *screen name* as the group
argument (`gdfa -o out.gdf in.gdf position stdx`), and reports "position group
not found" if you forgot it.

## 10. Pepper-pot decks need N ≈ 1.5e6, not 20 k

A 20 µm hole in a 150 µm pitch grid transmits 1.4 %; with N = 20001 that is 280
particles over ~1000 beamlets and no per-beamlet moment is measurable. N = 1.5e6
is 7 s and gives 21 k survivors. The skill should give this as a rule:
*N ≈ 70/hole-fill-fraction*, and note that the .gdf only stores survivors, so the
file stays small (1.6 MB).

## 11. A template deck for "I want the transmission through a mask"

The single most repeated task in this case was: make a beam, cut it, measure T
and ε of the survivors. A `templates/cut-transmission.in` with the two screens,
the `dtmax` note, the `abs(qe)` γ, and `gdfa` post-processing commands
(`numpar stdx stdy stdBx nemixrms nemix90 nemix100`) would remove most of the
setup time. `templates/` currently has nothing for scatter or for masks.
