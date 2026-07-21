# Minimal BEM geometry: a conducting sphere (radius 5 mm).
# Validates the whole pipeline — the on-axis field of the imported solution
# reproduces the analytic V*R/z^2 to <1%.
#
# Build it:
#   BEMdraw  bem_sphere.geom                       -> sphere.stl
#   BEMmesh  -s 15 -o sphere_r.stl sphere.stl      -> conditioned mesh
#   BEMsolve -p 4  -o sphere.gdf   sphere_r.stl    -> surface charges
# Then import with bem_import.in.

r = 5.0
s = sphere({0,0,0}, r)
writeSTL(s in mm, "sphere.stl", 12)
