#!/bin/sh
# fel-microbunching: regenerate every number in REPORT.md.
#   15 gpt runs, ~15 min single-threaded; then:  $PY analyze.py   (needs easygdf, numpy, scipy, matplotlib)
# Requires gpt (Oct 2024 build or newer) in $PATH.  Element syntax verified for that build.
set -e
cd "$(dirname "$0")"
mkdir -p runs figures
mkdir -p "$PWD/.mplcache"; export MPLCONFIGDIR="${MPLCONFIGDIR:-$PWD/.mplcache}"
G="timeout 1800 gpt"          # timeout: a particle that never reaches the screen would loop for ever
PY="python3"
if ! $PY -c "import numpy, easygdf" >/dev/null 2>&1 && command -v uv >/dev/null; then
  mkdir -p "$PWD/.uvcache"
  export UV_CACHE_DIR="$PWD/.uvcache"   # a pre-set value may be read-only
  PY="uv run --offline --with easygdf,numpy,scipy,matplotlib python"
fi

# --- stage 0: R56 and achromaticity (T1, T3), Q = 0, +-1 % energy spread
$G -o runs/s0.gdf        decks/r56.in nps=3000
$G -o runs/s0_b1_0.gdf   decks/r56.in nps=3000 b1=0                   # no Enge fringe: R16 -> 0

# --- stages 1-3: the chicane, 250 pC, chirp h = -34.4 m^-1, ripple 15 % at 50 um
$G -o runs/q0.gdf        decks/chicane.in nps=20000 Qtot=0         h=-34.4 mode=0   # control (1.3 s)
$G -o runs/lsc.gdf       decks/chicane.in nps=20000 Qtot=-250e-12  h=-34.4 mode=1   # spacecharge3Dmesh
$G -o runs/t_csr.gdf     decks/chicane.in nps=20000 Qtot=-250e-12  h=-34.4 mode=2   # csr1d("NoCoulomb")
$G -o runs/both.gdf      decks/chicane.in nps=20000 Qtot=-250e-12  h=-34.4 mode=3   # csr1d() (2.6x slower)

# --- convergence / noise studies (T7 error band, section 6)
$G -o runs/csr_40k.gdf     decks/chicane.in nps=40000 Qtot=-250e-12 h=-34.4 mode=2
$G -o runs/csr_100k.gdf    decks/chicane.in nps=100000 Qtot=-250e-12 h=-34.4 mode=2
$G -o runs/csr_nfac_4.gdf  decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 nfac=4
$G -o runs/csr_npts_16.gdf decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 npts=16
$G -o runs/csr_prec_6.gdf  decks/chicane.in nps=20000 Qtot=-250e-12 h=-34.4 mode=2 prec=6

# --- stage 4: CSR loss vs rho at fixed theta (T4).  fac scales Lb and rho together.
$G -o runs/t4_rho10.35.gdf  decks/single_bend.in nps=20000 Qtot=-250e-12 rho=10.35 fac=1
$G -o runs/t4_rho20.70.gdf  decks/single_bend.in nps=20000 Qtot=-250e-12 rho=20.70 fac=1
$G -o runs/t4b_rho10.35.gdf decks/single_bend.in nps=20000 Qtot=-250e-12 rho=10.35 fac=2
$G -o runs/t4b_rho20.70.gdf decks/single_bend.in nps=20000 Qtot=-250e-12 rho=20.70 fac=2

# --- T6: LSC energy modulation in a drift (mesh sensitivity: repeat with nfac=4)
$G -o runs/lsc_drift.gdf    decks/lsc_drift.in nps=20000 Qtot=-250e-12
$G -o runs/lsc_drift_n4.gdf decks/lsc_drift.in nps=20000 Qtot=-250e-12 nfac=4

$PY analyze.py
