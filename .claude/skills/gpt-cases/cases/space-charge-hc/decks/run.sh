#!/bin/bash
# Reproduces the headline numbers of work/space-charge-hc/REPORT.md.
# Needs `gpt` on PATH and python with easygdf+numpy (+scipy,matplotlib for stage 3);
# ~12 cylinder runs + 6 FODO runs, ~60-90 min on a laptop (the Dirichlet+MeshBoxAccuracy 0
# cylinder runs dominate: 3-7 min each).  QUICK=1 runs a 4-run subset of the legacy stage-1/2
# matrix (all of stage 3) in ~20 min -- enough to check that the deck/scripts still reproduce
# the headline numbers.
# After the runs:  python scripts/metrics.py decks/runs_ship/*.gdf   (case-level field check)
set -u
cd "$(dirname "$0")"
W=../runs_ship; mkdir -p $W
run(){ n=$1; d=$2; shift 2; echo "== $n"; timeout 2400 gpt -o $W/$n.gdf $d "$@" >$W/$n.log 2>$W/$n.err; \
       echo "   exit=$? noconv=$(grep -c 'No convergence' $W/$n.err)"; }
# --- stage 1/2: mesh convergence at a 5-sigma box, Dirichlet and BoundaryOpen ---------------
if [ "${QUICK:-0}" = "1" ]; then
run nb16_dir  sc0_cylinder.in nps=20000 nb=16 box=5 bnd=0 macc=0
run nb32_dir  sc0_cylinder.in nps=20000 nb=32 box=5 bnd=0 macc=0
run nb32_open sc0_cylinder.in nps=20000 nb=32 box=5 bnd=1 macc=0
run gptdefault    sc0_cylinder.in nps=20000        # no options at all
else
run nb8_dir   sc0_cylinder.in nps=20000 nb=8  box=5 bnd=0 macc=0
run nb16_dir  sc0_cylinder.in nps=20000 nb=16 box=5 bnd=0 macc=0
run nb32_dir  sc0_cylinder.in nps=20000 nb=32 box=5 bnd=0 macc=0
run nb32_open sc0_cylinder.in nps=20000 nb=32 box=5 bnd=1 macc=0
# --- stage 1/2: box scan at 32 lines -------------------------------------------------------
run box3_dir  sc0_cylinder.in nps=20000 nb=32 box=3  bnd=0 macc=0
run box20_dir sc0_cylinder.in nps=20000 nb=32 box=20 bnd=0 macc=0
run box20_op  sc0_cylinder.in nps=20000 nb=32 box=20 bnd=1 macc=0
# --- stage 1/2: GPT defaults (MeshNbunch = N^(1/3), 5 sigma, MeshBoxAccuracy 0.3) ---------
run gptdefault    sc0_cylinder.in nps=20000        # no options at all
run gptdefault80k sc0_cylinder.in nps=80000
# --- stage 1/2: cross-solver comparison -----------------------------------------------------
run tree      sc2_solvers.in nps=20000 solver=2
run p2p       sc2_solvers.in nps=3000  solver=3
run line2d    sc2_line.in    nps=4000
fi
# --- stage 3: periodic FODO benchmark (6.7 MeV, 75 mA proton, 0.84 m period) ---------------
# Production runs use Dirichlet + a 5-sigma box. The mesh probes below measure the difference
# to BoundaryOpen at 0.02 % in sigma_x, so the cheaper setting is used for the 6-period runs;
# the 5-sigma image effect is -0.4 % (stage-1 result).
run fodo_nb32  sc3_fodo.in nps=20000 nb=32 box=5 bnd=0 macc=-1 mism=1.0
run fodo_nb48  sc3_fodo.in nps=20000 nb=48 box=5 bnd=0 macc=-1 mism=1.0
run fodo_mis   sc3_fodo.in nps=20000 nb=32 box=5 bnd=0 macc=-1 mism=1.5
# mesh/boundary convergence probe on ONE period (cheap enough to include BoundaryOpen)
run mesh_dir32 sc3_mesh.in nps=5000 nb=32 box=5 bnd=0 macc=-1
run mesh_dir48 sc3_mesh.in nps=5000 nb=48 box=5 bnd=0 macc=-1
run mesh_open  sc3_mesh.in nps=5000 nb=32 box=5 bnd=1 macc=-1
# --- stage 3: the three documented "option aborts" (tiny; measured: none of them aborts) ---
run opt_xy sc3_mesh.in nps=500 nb=8 opt=1
run opt_bs sc3_mesh.in nps=500 nb=8 opt=2
run opt_sa sc3_mesh.in nps=500 nb=8 opt=3
# --- analysis: field error vs the exact finite-cylinder field (quadrature, no extra run) ----
ROOT=$(git rev-parse --show-toplevel 2>/dev/null || echo "$PWD")
# the inherited UV_CACHE_DIR may be a read-only system cache; prefer the writable repo cache
if [ -z "${UV_CACHE_DIR:-}" ] || [ ! -w "${UV_CACHE_DIR:-/nonexistent}" ]; then
  [ -d "$ROOT/.uvcache" ] && export UV_CACHE_DIR="$ROOT/.uvcache"
fi
if [ -z "${MPLCONFIGDIR:-}" ] || [ ! -w "${MPLCONFIGDIR:-/nonexistent}" ]; then
  mkdir -p "$ROOT/.mplcache" 2>/dev/null && export MPLCONFIGDIR="$ROOT/.mplcache"
fi
PY="python3"
if ! $PY -c "import numpy, easygdf" >/dev/null 2>&1 && command -v uv >/dev/null; then
  PY="uv run --offline --with easygdf,numpy python"
fi
M=""
for f in nb32_dir gptdefault tree line2d; do [ -f $W/$f.gdf ] && M="$M $W/$f.gdf"; done
$PY ../scripts/metrics.py $M || echo "metrics skipped (needs python with easygdf+numpy)"
# stage-3 envelope design + per-period comparison + figures
P3="python3"
if ! $P3 -c "import numpy, scipy, easygdf, matplotlib" >/dev/null 2>&1 && command -v uv >/dev/null; then
  P3="uv run --offline --with easygdf,numpy,scipy,matplotlib python"
fi
$P3 ../scripts/envelope.py --design --json $W/stage3_design.json || echo "envelope design skipped"
$P3 ../scripts/envelope.py --analyze \
    $W/fodo_nb32.gdf=matched_nb32 $W/fodo_nb48.gdf=matched_nb48 $W/fodo_mis.gdf=mismatched_1.5 \
    --mesh $W/mesh_dir32.gdf=dirichlet_nb32 $W/mesh_dir48.gdf=dirichlet_nb48 $W/mesh_open.gdf=boundaryopen_nb32 \
    --outdir $W || echo "stage-3 analysis skipped"
