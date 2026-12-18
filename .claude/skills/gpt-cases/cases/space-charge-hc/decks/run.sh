#!/bin/bash
# Reproduces the headline numbers of work/space-charge-hc/REPORT.md.
# Needs `gpt` on PATH and python with easygdf+numpy for the field metrics; ~12 runs, ~8 min.
# After the runs:  python scripts/metrics.py decks/runs_ship/*.gdf   (case-level field check)
set -u
cd "$(dirname "$0")"
W=../runs_ship; mkdir -p $W
run(){ n=$1; d=$2; shift 2; echo "== $n"; timeout 1800 gpt -o $W/$n.gdf $d "$@" >$W/$n.log 2>$W/$n.err; \
       echo "   exit=$? noconv=$(grep -c 'No convergence' $W/$n.err)"; }
# --- mesh convergence at a 5-sigma box, Dirichlet and BoundaryOpen -------------------------
run nb8_dir   sc0_cylinder.in nps=20000 nb=8  box=5 bnd=0 macc=0
run nb16_dir  sc0_cylinder.in nps=20000 nb=16 box=5 bnd=0 macc=0
run nb32_dir  sc0_cylinder.in nps=20000 nb=32 box=5 bnd=0 macc=0
run nb32_open sc0_cylinder.in nps=20000 nb=32 box=5 bnd=1 macc=0
# --- box scan at 32 lines ------------------------------------------------------------------
run box3_dir  sc0_cylinder.in nps=20000 nb=32 box=3  bnd=0 macc=0
run box20_dir sc0_cylinder.in nps=20000 nb=32 box=20 bnd=0 macc=0
run box20_op  sc0_cylinder.in nps=20000 nb=32 box=20 bnd=1 macc=0
# --- GPT defaults (MeshNbunch = N^(1/3), 5 sigma, MeshBoxAccuracy 0.3) --------------------
run gptdefault    sc0_cylinder.in nps=20000        # no options at all
run gptdefault80k sc0_cylinder.in nps=80000
# --- cross-solver comparison ---------------------------------------------------------------
run tree      sc2_solvers.in nps=20000 solver=2
run p2p       sc2_solvers.in nps=3000  solver=3
run line2d    sc2_line.in    nps=4000
# --- analysis: field error vs the exact finite-cylinder field (quadrature, no extra run) ----
PY="python3"
if ! $PY -c "import numpy, easygdf" >/dev/null 2>&1 && command -v uv >/dev/null; then
  mkdir -p .uvcache ; export UV_CACHE_DIR="$PWD/.uvcache"
  PY="uv run --offline --with easygdf,numpy python"
fi
$PY ../scripts/metrics.py $W/nb32_dir.gdf $W/gptdefault.gdf $W/tree.gdf $W/line2d.gdf \
  || echo "metrics skipped (needs python with easygdf+numpy)"
