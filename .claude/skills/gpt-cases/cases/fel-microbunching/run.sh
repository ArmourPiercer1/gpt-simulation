#!/bin/sh
# fel-microbunching: regenerate every number in REPORT.md.
#   34 gpt runs, ~60 min single-threaded (the T6 mesh raster and the 2-4 nC
#   collective runs dominate; every other run is < 2 min).  Then:
#     $PY analyze.py     (needs easygdf, numpy, scipy, matplotlib)
#   Quick subset (~8 min): comment out the T6 block and the 2/4 nC T8 runs.
#   Re-running resumes: a run whose .gdf is already > 100 kB is skipped (gpt stalls
#   at random once in ~20 runs, see REPORT.md #8, so run.sh may need a second go).
# Requires gpt (Oct 2024 build or newer) in $PATH.  Element syntax verified for that build.
set -e
cd "$(dirname "$0")"
mkdir -p runs figures
mkdir -p "$PWD/.mplcache"; export MPLCONFIGDIR="${MPLCONFIGDIR:-$PWD/.mplcache}"
G="timeout 900 gpt"           # a particle that never reaches the screen loops for ever;
                              # the same run also stalls at random (REPORT.md #8), so every run
                              # is timeout-wrapped and every result is size-checked
# R <tag> <deck> <knob=value>...  : skip runs already completed, so re-running run.sh resumes.
R(){ f="runs/$1.gdf"; shift; [ -s "$f" ] && [ "$(wc -c <"$f")" -gt 100000 ] && { echo "   (kept $f)"; return 0; }; $G -o "$f" "$@"; }
PY="python3"
if ! $PY -c "import numpy, easygdf" >/dev/null 2>&1 && command -v uv >/dev/null; then
  mkdir -p "$PWD/.uvcache"
  export UV_CACHE_DIR="$PWD/.uvcache"   # a pre-set value may be read-only
  PY="uv run --offline --with easygdf,numpy,scipy,matplotlib python"
fi

# --- stage 0: R56 and achromaticity (T1, T3), Q = 0, +-1 % energy spread
R s0                     decks/r56.in nps=3000
R s0_b1_0                decks/r56.in nps=3000 b1=0                   # no Enge fringe: R16 -> 0

# --- stages 1-3: the chicane, 250 pC, chirp h = -34.4 m^-1, ripple 15 % at 50 um
R q0                     decks/chicane.in nps=20000 Qtot=0         h=-34.4 mode=0   # control (1.3 s)
R lsc                    decks/chicane.in nps=20000 Qtot=-250e-12  h=-34.4 mode=1   # spacecharge3Dmesh
R t_csr                  decks/chicane.in nps=20000 Qtot=-250e-12  h=-34.4 mode=2   # csr1d("NoCoulomb")
R both                   decks/chicane.in nps=20000 Qtot=-250e-12  h=-34.4 mode=3   # csr1d() (2.6x slower)

# --- T7 error band: CSR segmentation, history, particle count, LSC model
R csr_40k                decks/chicane.in nps=40000 Qtot=-250e-12 h=-34.4 mode=2
R csr_100k               decks/chicane.in nps=100000 Qtot=-250e-12 h=-34.4 mode=2
R csr_nfac_4             decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 nfac=4
R csr_npts_16            decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 npts=16
R csr_prec_6             decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 prec=6
R t7_nfac2               decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 nfac=2
R t7_np05                decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 np=0.5

# --- stage 4: CSR loss vs rho at fixed theta (T4).  fac scales Lb and rho together.
R t4_rho10.35            decks/single_bend.in nps=20000 Qtot=-250e-12 rho=10.35 fac=1
R t4_rho20.70            decks/single_bend.in nps=20000 Qtot=-250e-12 rho=20.70 fac=1
R t4b_rho10.35           decks/single_bend.in nps=20000 Qtot=-250e-12 rho=10.35 fac=2
R t4b_rho20.70           decks/single_bend.in nps=20000 Qtot=-250e-12 rho=20.70 fac=2

# --- T6: |Z_LSC| from the linear growth of the 50 um energy modulation.
# The z-mesh must resolve the *modulation wavelength*, not just the bunch:
# nbz = 64 -> 30 ohm/m, 128 -> 76, 192 -> 89, 256 -> 94, tree -> 93 (converged).
R lsc_drift              decks/lsc_drift.in nps=10000 nbz=192               # 280 s
R lsc_drift_n48          decks/lsc_drift.in nps=10000 nbz=48
R lsc_drift_n64          decks/lsc_drift.in nps=10000 nbz=64
R lsc_drift_n128         decks/lsc_drift.in nps=10000 nbz=128
R lsc_drift_n256         decks/lsc_drift.in nps=10000 nbz=256
R lsc_drift_tree         decks/lsc_drift.in nps=10000 model=1                # mesh-free
R lsc_drift_dir          decks/lsc_drift.in nps=10000 nbz=128 open=0         # Dirichlet
R lsc_drift_box10        decks/lsc_drift.in nps=10000 nbz=128 box=10
R lsc_drift_n40k         decks/lsc_drift.in nps=40000 nbz=128
R lsc_drift_lam100       decks/lsc_drift.in nps=10000 nbz=192 lam=100e-6    # k-dependence

# --- T8: is the gain collective?  Charge scan with h=0 (no compression) and
# with the usual chirp.  The 4 nC runs are the expensive ones (7-15 min each);
# the compressed 4 nC point is left out -- it does not finish reliably.
R t8_h0_q0               decks/chicane.in nps=10000 Qtot=0        h=0    mode=0
R t8_h0_q025             decks/chicane.in nps=10000 Qtot=-250e-12 h=0    mode=2
R t8_h0_q1               decks/chicane.in nps=10000 Qtot=-1e-9    h=0    mode=2
R t8_h0_q4               decks/chicane.in nps=10000 Qtot=-4e-9    h=0    mode=2
R t8_hc_q025             decks/chicane.in nps=10000 Qtot=-250e-12 h=-34.4 mode=2
R t8_hc_q1               decks/chicane.in nps=10000 Qtot=-1e-9    h=-34.4 mode=2
R t8_hc_q2               decks/chicane.in nps=10000 Qtot=-2e-9    h=-34.4 mode=2

$PY analyze.py
