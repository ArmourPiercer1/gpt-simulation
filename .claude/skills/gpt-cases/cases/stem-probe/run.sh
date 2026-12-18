#!/usr/bin/env bash
# Reproduce this case end to end. Requires `gpt` on PATH (and BEMdraw/BEMmesh/
# BEMsolve for grid-triode); analysis scripts need python3 with easygdf, numpy,
# scipy, matplotlib ($PYTHON overrides). Arguments are passed to decks/run.sh.
set -euo pipefail
cd "$(dirname "$0")"
exec bash decks/run.sh "$@"
