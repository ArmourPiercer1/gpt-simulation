# One periodic cell of the Y-845-class grid, drawn in mm.
# cathode plane z=0 | 5 round wires (radius a, pitch p) at z=zg | upper plane z=zA
# half-length in y only: solve with "BEMsolve -m" (y -> -y mirror).
if(!defined(p))  p  = 0.10 ;
if(!defined(a))  a  = 0.010 ;
if(!defined(zg)) zg = 0.14 ;
if(!defined(zA)) zA = 0.64 ;
if(!defined(Ly)) Ly = 0.10 ;
if(!defined(Xh)) Xh = 0.25 ;
if(!defined(nw)) nw = 5 ;
if(!defined(nd)) nd = 8 ;

# --- plane electrodes: a subdivided rectangle extruded into a thin closed slab
cath = aabox({-Xh,-Ly,-0.1},{Xh,Ly,0.0}) ;
anod = aabox({-Xh,-Ly,zA},{Xh,Ly,zA+0.1}) ;

# --- wires: one cylinder, then a centred linear array
w0 = cylinder({-(nw-1)/2*p, 0, zg}, {-(nw-1)/2*p, Ly, zg}, a) ;
wires = w0 -> array nw, {p, 0, 0} ;

writeSTL(cath  in mm, "cath.stl", 10) ;
writeSTL(anod  in mm, "anod.stl", 10) ;
writeSTL(wires in mm, "wires.stl", 15) ;
