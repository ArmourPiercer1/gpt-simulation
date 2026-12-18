#!/bin/bash
# grid-triode case: reproduce every number in REPORT.md.
#   ./run.sh            full pipeline (diode scan + BEM cell + probes)
#   ./run.sh diode      only the Child-Langmuir deck
#   ./run.sh bem        only the BEM cell (5-6 min) + probes
# Needs on PATH: gpt, BEMdraw, BEMmesh, BEMsolve, and python with numpy/scipy/
# matplotlib/easygdf (e.g.  uv run --with easygdf,numpy,scipy,matplotlib python ...).
# Everything runs in the current directory; no files outside it are touched.
set -e
cd "$(dirname "$0")"          # this script lives in decks/ and runs there
DECK=$(pwd)

# ---- physics parameters (single source of truth) -----------------------------
V_GK=${V_GK:-70}          # grid-cathode voltage [V]
V_A=${V_A:-5070}          # anode voltage = V_gk + 10 MV/m * 0.5 mm
PITCH=0.10                # wire pitch [mm]
WIRE_R=0.010              # wire radius [mm]  (2a = 20 um)
D_GK=0.14                 # grid-cathode gap [mm]
D_GA=0.50                 # model height above the grid [mm]
SEP=$(python3 -c "print($V_A-$V_GK)")

stage=${1:-all}

if [ "$stage" = all ] || [ "$stage" = diode ] ; then
  echo "== 01 Child-Langmuir deck (steady stream, image-charge plane)"
  for f in 0.6 0.9 1.2 1.8 2.7 ; do
    timeout 1200 gpt -j 2 -o cl_nf$f.gdf $DECK/01-diode-cl.in N=1500 Nfac=$f
  done
  for v in 40 120 250 ; do
    timeout 1200 gpt -j 2 -o cl_v$v.gdf $DECK/01-diode-cl.in N=1500 Nfac=1.0 Vgap=$v
  done
fi

if [ "$stage" = all ] || [ "$stage" = bem ] ; then
  echo "== 02 BEM cell: draw -> mesh -> solve"
  mkdir -p bem && cd bem
  BEMdraw $DECK/02-cell-bem.geom
  BEMmesh -s 10 -l 0.002 -o wires_r.stl wires.stl cath.stl anod.stl
  time BEMsolve -j 4 -o cell.gdf wires_r.stl cath.stl anod.stl
  cd "$DECK"

  echo "== 03 field probes through one cell (observer particles, q = 0)"
  mkdir -p probe && cd probe
  cp ../bem/cell.gdf ../bem/wires_r.stl ../bem/cath.stl ../bem/anod.stl .
  for x in 0 25e-6 50e-6 ; do
    timeout 600 gpt -o p$x.gdf $DECK/03-cell-probe.in x0=$x Vg=$V_GK Va=$V_A
  done
  cd "$DECK"
fi

echo "== analysis: python ana/gdfdump.py <file>.gdf   (see REPORT.md for the recipe)"
