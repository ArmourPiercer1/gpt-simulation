#!/bin/bash
# Reproduce the csr-dipole case: 11 GPT runs (4 at a time, ~10 min wall on
# 32 cores) + analysis + figures.
# Needs: gpt on PATH, uv (pulls easygdf/numpy/matplotlib).
set -u
cd "$(dirname "$0")" || exit 1
mkdir -p runs figures
export MPLCONFIGDIR="$PWD/.mplcache"
D=decks/csr_bend.in
# use the skill checkout's offline uv cache when it exists, else fetch normally
# uv cache: the repo's offline cache if present, else a local writable one
CACHE="$PWD/.uvcache"; mkdir -p "$CACHE"
if [ -d "$PWD/../../../../../.uvcache" ]; then CACHE="$PWD/../../../../../.uvcache"; FLAGS="--offline"; else FLAGS=""; fi
export UV_CACHE_DIR="$CACHE"   # a pre-set value may point at a read-only cache
UV="uv run $FLAGS --with easygdf,numpy,matplotlib"

run () {  # run <name> <knobs...>
  local n=$1; shift
  echo "gpt -o runs/$n.gdf $D $*"
  timeout 1800 gpt -o "runs/$n.gdf" "$D" "$@" > "runs/$n.log" 2>&1 || echo "FAILED $n"
}

JOBS=0
launch () { run "$@" & JOBS=$((JOBS+1))
            if [ "$JOBS" -ge 4 ]; then wait -n; JOBS=$((JOBS-1)); fi; }

launch A_main20k   nps=20000
launch B_main5k     nps=5000
launch C_rho2p5     nps=5000 rho=2.5
launch D_sigz200    nps=5000 sigz=200e-6
launch E_dtm12p5    nps=5000 dtm=12.5e-12
launch F_stage0     nps=5000 csr=0
launch G_prec6      nps=2000 prec=6
launch H_order      nps=2000 csrfirst=0
launch I_pts16      nps=2000 pts=16
launch J_pipe20     nps=2000 pipeR=0.020
launch K_pipe15     nps=2000 pipeR=0.0015
wait

echo "--- analysis ---"
$UV python scripts/csr_analyse.py runs/A_main20k.gdf runs/B_main5k.gdf \
    runs/C_rho2p5.gdf runs/D_sigz200.gdf
$UV python scripts/make_figures.py
echo "done: figures/fig1..fig4"
