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
# stage 4: octupole in a round beam (T7)
echo "== stage4 octupole"; timeout 900 gpt -o o5e5.gdf 04_octupole.in O=5e5
# stage 6: hexapole scaling (T6).  Exponents only -- this is a drift-only cell,
# whose ABSOLUTE coefficients are not physical (REPORT.md 4a).
for G in 100 300 1000; do
  echo "== stage6 hexapole pair G=$G"; timeout 600 gpt -o hex$G.gdf 06_hexapole.in G=$G sgn=-1
done
echo "== stage6 single-hexapole A2 control G=300"; timeout 600 gpt -o hex1.gdf 06_hexapole.in G=300 sgn=0
# stage 7: octupole in an astigmatic beam (T8) -- negative result, REPORT.md 4b
echo "== stage7 round-beam control"; timeout 900 gpt -o ast0.gdf 07_octupole_astig.in Go=0
echo "== stage7 astig roll=0";        timeout 900 gpt -o ast1.gdf 07_octupole_astig.in Go=2
echo "== stage7 astig roll=45deg";    timeout 900 gpt -o ast2.gdf 07_octupole_astig.in Go=2 roll=0.7853981634
# stage 8: probe current (T9) -- acceptance counted on the screen, no aperture
for T in 1e-3 2e-3 4e-3; do
  echo "== stage8 current alpha(cone)=$T"; timeout 600 gpt -o t9a_$T.gdf 08_current.in mode=1 th=$T
done
for D in 0.5e-3 1e-3 2e-3; do
  echo "== stage8 current source d=$D"; timeout 600 gpt -o t9d_$D.gdf 08_current.in mode=2 d=$D
done
echo "== stage8 acceptance (Rp=0.15 mm)"
for T in 1e-3 2e-3 4e-3; do ${PYTHON:-python3} analyze_current.py t9a_$T.gdf 0.15e-3; done
for D in 0.5e-3 1e-3 2e-3; do ${PYTHON:-python3} analyze_current.py t9d_$D.gdf 0.15e-3; done
cat <<'TXT'

Extract with easygdf (the aberration coefficients are children of each
'position' block):  C1 C3 C5 rot1100 rot2200 A2r A2i A3r A3i C1_1 C1_2
  python3 -c "import easygdf;d=easygdf.load('f4100.gdf');print([(b['value']) for b in d['blocks'] if b['name']=='position'])"
TXT
