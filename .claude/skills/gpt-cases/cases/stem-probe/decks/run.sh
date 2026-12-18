#!/bin/sh
# stem-probe -- reproduce the numbers in REPORT.md.  Needs gpt (+ easygdf for the table).
# No absolute paths; run from this directory:   sh run.sh
set -e
cd "$(dirname "$0")"          # deck names below are relative to this directory
# Each run is wrapped in timeout: a particle that never reaches a screen would
# otherwise loop for ever and leave a 0-byte gdf (see 02_alpha.in).
# stage 1: focus scan + C3/C5 for six excitations.  z0 = Gaussian focus of that
# current (found by stage 1a: scan z0 +- 8 mm, minimise sqrt(C1^2+(2 rot1100)^2)).
for I in 2900 3500 4100 4700 5300 5900; do
  case $I in
    2900) Z=0.31611 ;; 3500) Z=0.31124 ;; 4100) Z=0.30837 ;;
    4700) Z=0.30650 ;; 5300) Z=0.30519 ;; 5900) Z=0.30421 ;;
  esac
  echo "== stage1 I=$I"; timeout 900 gpt -o f$I.gdf 01_focus.in I=$I z0=$Z dz=0.0002
done
# stage 2: alpha scan through the physical aperture (best of 7 screens at the focus)
for A in 0.002 0.005 0.010 0.020 0.030; do
  echo "== stage2 alpha=$A"; timeout 900 gpt -o a$A.gdf 02_alpha.in alpha=$A zc=0.30837
done
# stage 3: chromatic defocus + single-ray focus yardstick
for D in 0 1e-3 2e-3; do
  echo "== stage3 delta=$D"; timeout 900 gpt -o c$D.gdf 03_chromatic.in delta=$D
done
echo "== stage3 ray th=1e-5"; timeout 900 gpt -o r0.gdf 05_ray_focus.in th=1e-5 t0=1.4700e-9 t1=1.4800e-9 dt=5e-16
echo "== stage3 ray th=5e-3"; timeout 900 gpt -o r1.gdf 05_ray_focus.in th=5e-3 t0=1.4700e-9 t1=1.4800e-9 dt=2e-15
# stage 4: octupole (see REPORT.md: only the O=0 plane was reached in budget)
#   gpt -o o0.gdf 04_octupole.in O=0
cat <<'TXT'

Extract with easygdf (the aberration coefficients are children of each
'position' block):  C1 C3 C5 rot1100 rot2200 A2r A2i A3r A3i C1_1 C1_2
  python3 -c "import easygdf;d=easygdf.load('f4100.gdf');print([(b['value']) for b in d['blocks'] if b['name']=='position'])"
TXT
