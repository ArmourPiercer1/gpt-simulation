#!/usr/bin/env bash
# Reproduce this case end to end. Requires `gpt` on PATH; the analysis scripts need python
# with easygdf, numpy, scipy and matplotlib (uv is used automatically if python3 lacks them).
# QUICK=1 trims the legacy stage-1/2 matrix (stage 3 always runs fully). ~60-90 min full,
# ~25 min with QUICK=1. Arguments are passed to decks/run.sh.
set -euo pipefail
cd "$(dirname "$0")"
exec bash decks/run.sh "$@"
