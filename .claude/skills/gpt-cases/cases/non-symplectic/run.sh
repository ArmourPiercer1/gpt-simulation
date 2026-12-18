#!/usr/bin/env bash
# Reproduce every measurement in REPORT.md.
#
#   ./run.sh            everything (~2 min on 1 core, 1.5e6 particles in the pp)
#   ./run.sh quick      N=2001 in the scraping cases, skips the 50 um pepper-pot
#   ./run.sh pp         pepper-pot only
#
# Output goes to ./out; figures are rewritten in ./figures.
# Decks live in ./decks.  GPT resolves the .bmp names relative to the cwd, so the
# bitmaps are copied into ./out next to the decks being run.
#
# Requires on PATH: gpt, gdfa (the Windows build through WSL interop works), and
# a python with easygdf, numpy, scipy, matplotlib.  Point $PYTHON at it if the
# default python3 lacks them, e.g.
#   PYTHON="uv run --with easygdf,numpy,scipy,matplotlib python" ./run.sh
mkdir -p "$PWD/.mplcache"; export MPLCONFIGDIR="${MPLCONFIGDIR:-$PWD/.mplcache}"
set -euo pipefail
cd "$(dirname "$0")"

MODE=${1:-all}
PYTHON=${PYTHON:-python3}
# fall back to uv when the default python3 has no easygdf/numpy
if ! $PYTHON -c "import numpy, easygdf" >/dev/null 2>&1; then
  if command -v uv >/dev/null; then
    mkdir -p "$PWD/.uvcache"
    export UV_CACHE_DIR="$PWD/.uvcache"   # a pre-set value may be read-only
    PYTHON="uv run --offline --with easygdf,numpy,scipy,matplotlib python"
  fi
fi
OUT=out
mkdir -p "$OUT"
# the masks are generated (deterministic), not shipped: they are 6.7 MB of BMP
$PYTHON scripts/make_bmps.py >/dev/null
cp decks/bmps/*.bmp "$OUT"/
QUICK=()
[ "$MODE" = quick ] && QUICK=(N=2001)

run() {                       # run <outfile> <deck> [args...]
  local o=$1 d=$2; shift 2
  echo ">>> $o  ($d $*)"
  ( cd "$OUT" && timeout 900 gpt -v -o "$o" "../decks/$d" "$@" 2>&1 \
      | grep -E "killed|Saving|rror" || true )
}

if [ "$MODE" != pp ]; then
  # ---- stage 1: round aperture, a = R/sigma_x = 0.5 / 1 / 2
  for a in 0.5 1 2; do run "A_$a.gdf" 01-aperture.in a=$a "${QUICK[@]}"; done
  # ---- stage 2: 1-D slit a = 0.5 / 1, then the same slit 1000x thicker
  for a in 0.5 1;  do run "B_$a.gdf"   02-slit.in     a=$a "${QUICK[@]}"; done
  run B_thick.gdf 02-slit.in a=1 L=1e-3 "${QUICK[@]}"
  # ---- stage 3: 10 um foil -- Al, Cu, and Al at 200 MeV
  run F_Al.gdf         05-foil.in                 "${QUICK[@]}"
  run F_X0_1436e-2.gdf 05-foil.in X0=1.436e-2     "${QUICK[@]}"
  run F_K0_200e6.gdf   05-foil.in K0=200e6        "${QUICK[@]}"
  # ---- stage 3b/3c: can the mean energy loss be represented at all?
  run GL_1.gdf 06-gminmax.in band=1 "${QUICK[@]}"   # window 4.4 keV low -> 0 survive
  run GL_0.gdf 06-gminmax.in band=0 "${QUICK[@]}"   # control window     -> all survive
  run EF.gdf   07-efield.in          "${QUICK[@]}"  # uniform 4.4e8 V/m field
fi

# ---- stage 4: pepper-pot.  The mask file must match the pixel size.
# A string variable on the command line needs its quotes passed through.
run PP20.gdf  08-pepperpot.in
run PP10.gdf  08-pepperpot.in maskfile='"pp20_10p0um.bmp"' pix=1e-5
run PP2p5.gdf 08-pepperpot.in maskfile='"pp20_2p5um.bmp"' pix=2.5e-6
run PP50.gdf 08-pepperpot.in maskfile='"pp50_5p0um.bmp"'

# ---- analysis + figures (reads the file names above)
echo ">>> analysis"
$PYTHON scripts/analyze.py "$OUT"

echo
echo "done.  numbers: $OUT/results.json   figures: figures/"
echo "pepper-pot detail:  $PYTHON scripts/pp_recon.py $OUT/PP20.gdf 20 150"
