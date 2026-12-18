#!/bin/bash
# grid-triode case: reproduce every number in REPORT.md.
#   ./run.sh            full pipeline (CL field/current + BEM cell + probes)
#   ./run.sh diode      only the Child-Langmuir field + current study (~4 min)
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
SEP=$((V_A-V_GK))

stage=${1:-all}

PY=${PYTHON:-"uv run --offline --with easygdf,numpy,scipy,matplotlib python"}

if [ "$stage" = all ] || [ "$stage" = diode ] ; then
  echo "== 04/05 Child-Langmuir: field of a prescribed CL column, and its evolution"
  # The square (Rsq = 3.0 mm, A = 3.6e-5 m^2) fits inside the transverse box once
  # MeshBoxSize is set from the z-moments; mkcl.py prints the value to use.
  $PY $DECK/mkcl.py cl_fill.gdf --mode fill --profile cl --N 4000 \
      --trans square --Rsq 3.0e-3
  for n in 40 80 ; do
    timeout 1800 gpt -j 2 -o cl_n$n.gdf $DECK/04-cl-field.in nzb=$n
  done
  timeout 1800 gpt -j 2 -o cl_ev.gdf $DECK/05-cl-evolve.in
  $PY $DECK/06-cl-analyse.py field cl_n40.gdf cl_n80.gdf
  $PY $DECK/06-cl-analyse.py flux cl_ev.gdf
  $PY $DECK/06-cl-analyse.py fig "$DECK/../figures/case-diode-cl.png" cl_ev.gdf \
      cl_n40.gdf cl_n80.gdf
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
