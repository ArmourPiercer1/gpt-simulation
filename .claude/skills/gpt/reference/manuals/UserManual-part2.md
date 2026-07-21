ASCI2GDF -o EBmap.gdf EBfield.txt x 1e-3 y 1e-3 z 1e-3 Ex 1 Ey 1 Ez 1 Bx 1e-4 By 1e-4 Bz 1e-4

## 4.7.14 Map3D\_Ecomplex

map3D\_Ecomplex(ECS, mapfile.gdf, x, y, z, Exre, Eyre, Ezre, Exim, Eyim, Ezim, ffac, phi, w); Reads a 3D rectangular field map for an oscillating electric field from the specified GDF-file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF-file containing the fields.</td></tr><tr><td>x</td><td>Name of array in the file specifying the x coordinates.</td></tr><tr><td>y</td><td>Name of array in the file specifying the y coordinates.</td></tr><tr><td>z</td><td>Name of array in the file specifying the z coordinates.</td></tr><tr><td>Exre</td><td>Name of array in the file specifying the real part of the electric field in the x direction.</td></tr><tr><td>Eyre</td><td>Name of array in the file specifying the real part of the electric field in the y direction.</td></tr><tr><td>Ezre</td><td>Name of array in the file specifying the real part of the electric field in the z direction.</td></tr><tr><td>Exim</td><td>Name of array in the file specifying the imaginary part of the electric field in the x direction.</td></tr><tr><td>Eyim</td><td>Name of array in the file specifying the imaginary part of the electric field in the y direction.</td></tr><tr><td>Ezim</td><td>Name of array in the file specifying the imaginary part of the electric field in the z direction.</td></tr><tr><td>ffac</td><td>Multiplication factor for the field.</td></tr><tr><td>phi</td><td>Phase offset: φ.</td></tr><tr><td>w</td><td>Angular frequency: ω.</td></tr></table>

The electric fields of this element are given by:

$$
\mathbf {E} = \cos (\omega t + \varphi) \mathbf {E} _ {\mathrm{re}} - \sin (\omega t + \varphi) \mathbf {E} _ {\mathrm{im}} \tag {4.126}
$$

where $E_{re}$ and $E_{im}$ are obtained by trilinear interpolation of the fields specified in mapfile. Please see map3D\_E and map3D\_B for a description of the interpolation equations.

To keep map3D\_Ecomplex as versatile as possible, no assumptions are made as to the names of the columns in the GDF-file specifying the data. Therefore the names of the columns in the GDF-file have to be specified on the commandline.

The x, y and z rows specified in the GDF file filename must be sorted in ascending order to allow the code to directly interpolate from a memory map of the file. This significantly enhances performance especially when the same map is used multiple times. Gridlines do not need to be equidistant where the overhead of using non-equidistant meshlines is $O\left(\log\left(\max\left(N_{x}, N_{y}, N_{z}\right)\right)\right)$ with $N_{x}, N_{y}$ and $N_{z}$ the number of meshlines in respectively the x, y and z-directions.

## 4.7.14.1 CST MW-Studio

Fields calculated by the Eigenmode solver of CST Microwave Studio can be imported in GPT with a trivial modification. The procedure for the E field is as follows:

## In CST MW-Studio:

- Select the desired eigenmode in the Navigation Tree, under 2D/3D Results/Mode $n$ .  
- Typically, only a small part of the calculation domain is relevant for tracking. The desired subvolume to be exported can be defined under Properties.../Specials.../Subvolume...  
- Export the fields in the subvolume with File/Export/Plot data (ASCII). The step width must be fixed, but it does not need to be equal in all directions.

With an ASCII editor capable of handling large files:

\- The first two lines of the ASCII file produced by MW-Studio are typically

```txt
x [mm] y [mm] z [mm] ExRe [V/m] EyRe [V/m] EzRe [V/m] ExIm [V/m] ...
```

• These two lines must be changed into the following single line, where spacing is irrelevant

```txt
x y z ExRe EyRe EzRe ExIm Eyim Ezim
```

In GPT:

\- Before this ASCII file can be used as a field-map in a GPT inputfile, it must be converted to the GDF format. Assuming the ASCII filename is mapE.txt, and assuming the dimensions are in mm, this can be done in a (GPT) batch file with

```batch
asci2gdf -o mapE.gdf mapE.txt x 1e-3 y 1e-3 z 1e-3
```

\- It is good practice to check the produced field map by opening it in GPTwin and just plotting a few 2D projections, such as z-Ezre, x-y, etc.

\- The field map can subsequently be positioned in a GPT inputfile with:

```matlab
Zpos=1.3 ; # z-position of z=0 in the field-map
fac=1 ;
w=2*pi*2998e6 ;
phi=0 ;
map3D_Ecomplex("wcs", "z", zpos, "mapE.gdf", "x", "y", "z", "Exre", "Eyre", "Ezre", "Exim", "Eyim", "Ezim", fac, phi, w) ;
```

The procedure for importing the H field is fully analogous, where it is noted that the two field-map elements are imported on top of each other in the GPT inputfile. This is by design; GPT automatically adds all fields, and the combination of the E and B fields is the desired total field.

## 4.7.15 Map3D\_Hcomplex

map3D\_Hcomplex(ECS, mapfile.gdf, x, y, z, Hxre, Hyre, Hzre, Hxim, Hyim, Hzim, ffac, phi, w);

Reads a 3D rectangular field map for an oscillating magnetic field from the specified GDF-file.

ECS Element Coordinate System.
mapfile Filename of GDF-file containing the fields.
x Name of array in the file specifying the x coordinates.
y Name of array in the file specifying the y coordinates.
z Name of array in the file specifying the z coordinates.
Hxre Name of array in the file specifying the real part of the electric field in the x direction.
Hyre Name of array in the file specifying the real part of the electric field in the y direction.
Hzre Name of array in the file specifying the real part of the electric field in the z direction.
Hxim Name of array in the file specifying the imaginary part of the electric field in the x direction.
Hyim Name of array in the file specifying the imaginary part of the electric field in the y direction.
Hzim Name of array in the file specifying the imaginary part of the electric field in the z direction.
ffac Multiplication factor for the field.
phi Phase offset: $\varphi$ .
w Angular frequency: $\omega$ .

The electromagnetic fields of this element are given by:

$$
\mathbf {B} = \mu_ {0} \cos (\omega t + \varphi) \mathbf {H} _ {\mathrm{re}} - \mu_ {0} \sin (\omega t + \varphi) \mathbf {H} _ {\mathrm{im}} \tag {4.127}
$$

where $\mathbf{H}_{\mathrm{re}}$ and $\mathbf{H}_{\mathrm{im}}$ are obtained by trilinear interpolation of the fields specified in mapfile. Please see map3D\_E and map3D\_B for a description of the interpolation equations.

To keep map3D\_Hcomplex as versatile as possible, no assumptions are made as to the names of the columns in the GDF-file specifying the data. Therefore the names of the columns in the GDF-file have to be specified on the commandline.

The x, y and z rows specified in the GDF file filename must be sorted in ascending order to allow the code to directly interpolate from a memory map of the file. This significantly enhances performance especially when the same map is used multiple times. Gridlines do not need to be equidistant where the overhead of using non-equidistant meshlines is $O\left(\log\left(\max\left(N_{x}, N_{y}, N_{z}\right)\right)\right)$ with $N_{x}$ , $N_{y}$ and $N_{z}$ the number of meshlines in respectively the x, y and z-directions.

## 4.7.16 Map3D\_V

map3D\_V(ECS, mapfile.gdf, x, y, z, V, Vfac, [Vtype]);

Reads a 3D rectangular field map for the electric potential from the specified GDF file.

<table><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>x</td><td>Name of array in the file with the x-coordinates.</td></tr><tr><td>y</td><td>Name of array in the file with the y-coordinates.</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates.</td></tr><tr><td>v</td><td>Name of array in the file with the electric potential.</td></tr><tr><td>Vfac</td><td>Multiplication factor for the electric potential.</td></tr><tr><td>Vtype</td><td>Interpolation method for v. Must be &quot;lin&quot;.</td></tr></table>

To keep map3D\_V as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file filename don't need to be in any particular order, because the complete set is first sorted in the x-, y- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. xmin, xmax, and xdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm\Delta\ 10^{-3}$ off their optimal position, where $\Delta$ is the grid spacing in the corresponding direction.

When the interpolation type for the electric potential is "lin", a bilinear interpolation is performed. The source code allows other interpolation types to be implemented, but currently the only available interpolation type is "lin".

When the electric potential is specified, the electric field is calculated using

$$
\mathbf {E} = - \nabla V = - \operatorname{grad} V \tag {4.128}
$$

which yields the following using the bilinear interpolation method for potential $V$ :

$$
E _ {x} = \left[ u ^ {\prime} v ^ {\prime} V _ {1} - u ^ {\prime} v ^ {\prime} V _ {2} - u v ^ {\prime} V _ {3} + u v ^ {\prime} V _ {4} + u ^ {\prime} v V _ {5} - u ^ {\prime} v V _ {6} - u v V _ {7} + u v V _ {8} \right] / \Delta x
$$

$$
E _ {y} = \left[ t ^ {\prime} v ^ {\prime} V _ {1} + t v ^ {\prime} V _ {2} - t v ^ {\prime} V _ {3} - t ^ {\prime} v ^ {\prime} V _ {4} + t ^ {\prime} v V _ {5} + t v V _ {6} - t v V _ {7} - t ^ {\prime} v V _ {8} \right] / \Delta y \tag {4.129}
$$

$$
E _ {z} = [ t ^ {\prime} u ^ {\prime} V _ {1} + t u ^ {\prime} V _ {2} + t u V _ {3} + t ^ {\prime} u V _ {4} - t ^ {\prime} u ^ {\prime} V _ {5} - t u ^ {\prime} V _ {6} - t u V _ {7} - t ^ {\prime} u V _ {8} ] / \Delta z
$$

Please note that because the potential is interpolated linearly, its derivative E is constant between the gridpoints. This results in discontinuities in the electric field. A higher-order interpolation is needed to produce a continuous electric field. Therefore it is currently more accurate to use the electric field in a simulation than the potential.

## 4.7.17 Map3D\_B

map3D\_B(ECS, mapfile.gdf, x, y, z, Bx, By, Bz, Bfac) ;

Reads a 3D rectangular field map for the magnetic field from the specified GDF file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>x</td><td>Name of array in the file with the x-coordinates.</td></tr><tr><td>y</td><td>Name of array in the file with the y-coordinates.</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates.</td></tr><tr><td>Bx</td><td>Name of array in the file with the magnetic field in the x-direction.</td></tr><tr><td>By</td><td>Name of array in the file with the magnetic field in the y-direction.</td></tr><tr><td>Bz</td><td>Name of array in the file with the magnetic field in the z-direction.</td></tr><tr><td>Bfac</td><td>Multiplication factor for the magnetic field.</td></tr></table>

To keep map3D\_B as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The x, y and z rows specified in the GDF file filename must be sorted in ascending order to allow the code to directly interpolate from a memory map of the file. This significantly enhances performance especially when the same map is used multiple times. Gridlines do not need to be equidistant where the overhead of using non-equidistant meshlines is $O\left(\log\left(\max\left(N_{x}, N_{y}, N_{z}\right)\right)\right)$ with $N_{x}, N_{y}$ and $N_{z}$ the number of meshlines in respectively the x, y and z-directions.

Very similar, bilinear interpolation of the magnetic field yields:

$$
B _ {x} = t ^ {\prime} u ^ {\prime} v ^ {\prime} B x _ {1} + t u ^ {\prime} v ^ {\prime} B x _ {2} + t u v ^ {\prime} B x _ {3} + t ^ {\prime} u v ^ {\prime} B x _ {4} + t ^ {\prime} u ^ {\prime} v B x _ {5} + t u ^ {\prime} v B x _ {6} + t u v B x _ {7} + t ^ {\prime} u v B x _ {8}
$$

$$
B _ {y} = t ^ {\prime} u ^ {\prime} v ^ {\prime} B y _ {1} + t u ^ {\prime} v ^ {\prime} B y _ {2} + t u v ^ {\prime} B y _ {3} + t ^ {\prime} u v ^ {\prime} B y _ {4} + t ^ {\prime} u ^ {\prime} v B y _ {5} + t u ^ {\prime} v B y _ {6} + t u v B y _ {7} + t ^ {\prime} u v B y _ {8}
$$

$$
B _ {z} = t ^ {\prime} u ^ {\prime} v ^ {\prime} B z _ {1} + t u ^ {\prime} v ^ {\prime} B z _ {2} + t u v ^ {\prime} B z _ {3} + t ^ {\prime} u v ^ {\prime} B z _ {4} + t ^ {\prime} u ^ {\prime} v B z _ {5} + t u ^ {\prime} v B z _ {6} + t u v B z _ {7} + t ^ {\prime} u v B z _ {8} \quad [ 4. 1 3 0 ]
$$

The magnetic field is continuous in all directions, but please note that if $\nabla \cdot B \neq 0$ in the original datafile, the effect of magnetic monopoles is simulated.

## 4.7.18 Map3D\_remove

map3D\_remove(ECS, mapfile.gdf, x, y, z, R) ;

Reads a 3D rectangular map indicating if a particle must be removed or not.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>x</td><td>Name of array in the file with the x-coordinates.</td></tr><tr><td>y</td><td>Name of array in the file with the y-coordinates.</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates.</td></tr><tr><td>R</td><td>Name of array in the file containing either 1 or 0, where 1 indicates that particles at that location must be removed.</td></tr></table>

To keep map3D\_remove as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file filename don't need to be in any particular order, because the complete set is first sorted in the x-, y- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. xmin, xmax, and xdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm\Delta\ 10^{-3}$ off their optimal position, where $\Delta$ is the grid spacing in the corresponding direction. In order to reduce memory pressure every

Particles are removed if the bilinar interpolated value of all corners of the enclosing box is larger than 0.5.

## 4.8 Spacecharge

This section describes the built-in space-charge routines of GPT. Please see section 1.5 for a brief comparison between the different routines.

4.8.1 Spacecharge3Dmesh.... 199  
4.8.2 spacecharge3Dtree....208  
4.8.3 Spacecharge3D 209  
4.8.4 Spacecharge3Dclassic 210  
4.8.5 SetTotalCharge 210  
4.8.6 Spacecharge2Dcircle 210  
4.8.7 Setcharge2Dcircle 212  
4.8.8 Spacecharge2Dline 212  
4.8.9 SpacechargeP2Pgpu 213

GPT uses the concept of macro-particles where each particle in the simulations potentially represents a (large) number of elementary particles. In this case spacecharge3Dmesh is the method of choice. However, for the simulation of stochastic effects, every particle in the simulations must represent exactly one elementary particle. The simplest method to instruct GPT simulate 1:1, is to set the total charge based on the number of particles (assuming electrons, and assuming N is defined elsewhere):

```txt
Qtot = N*qe ;
```

```txt
setparticles ("beam", N, me, qe, Qtot)
```

alternatively, it is possible to do the reverse and calculate the number of particles based on the total charge Qtot (assuming electrons, and assuming Qtot is defined elsewhere):

```javascript
N = round(|Qtot/q|);
```

```txt
setparticles("beam", N, me, qe, Qtot)
```

where the round() function rounds towards the nearest integer and where || indicates the absolute value.

Many spacecharge models listed in this section have an optional precision parameter. The available options are given in Table 4-K shown below.

Table 4-K: Precision options for space-charge models

<table><tr><td>precision</td><td>Description</td></tr><tr><td>&quot;SinglePrecision&quot;</td><td>All computations are performed in 32-bit single precision. This gives the best overall performance, but subtracting single-precision particle coordinates relatively far away from the origin often results in an unacceptable loss of precision. For this reason, we advise against the use of this option except for quick-and-dirty tests.</td></tr><tr><td>&quot;MixedPrecision&quot;</td><td>Particle positions are kept in 64-bit double precision whereas all other computations are performed using 32-bit single precision arithmetic. This is the best compromise between accuracy and performance for the majority of cases and this option is particularly useful on CPUs with vector-capabilities such as the Intel AVX2 and AVX512 $^{8}$  instruction sets.</td></tr><tr><td>&quot;DoublePrecision&quot;</td><td>Default. All computations are performed in 64-bit double precision. This is overkill for most situations, but it is better to be safe than sorry.</td></tr></table>

It is possible to write new and/or more efficient space-charge models for specific situations. The procedure to develop such custom space-charge models is given in the GPT Programmer's Reference.

## 4.8.1 Spacecharge3Dmesh

spacecharge3Dmesh([option, parameter(s)], ...);

Mesh-based 3D space-charge routine.

We would like to express our thanks to Dr Gisela Pöplau from Rostock University, Germany for the development of the non-equidistant 3D multi-grid Poisson solver, tailor-made for this application.

## 4.8.1.1 Syntax and options

The sc3dmesh element calculates 3D space-charge fields by solving Poisson's equations on a non-equidistant mesh adapted to the beam geometry. The model is very fast, allowing over a million particles to be tracked on a normal PC. The element scales almost linear with the number of particles in terms of CPU time. This element is not suitable for the simulation of the effect of short-range Coulomb interactions such as disorder induced heating. Please see section 4.8.2 for the correct approach for calculating point-to-point interactions.

The charge density is determined on a mesh in the rest frame of the bunch where no self-magnetic fields are present. A non-equidistant multi-grid technique is used to solve Poisson's equation to obtain the electrostatic potential. Interpolations and Lorentz transformations are used to transform the particle coordinates to the rest frame and to transform the calculated fields back to the laboratory frame.

Note: This element gives a poor estimate of the space-charge forces in bunches with a large energy spread, because particles still have relatively large velocities in the rest frame of the bunch. A warning is printed to inform the users when this is the case.

<table><tr><td>Option</td><td>Parameter(s)</td><td>Default</td><td>Description</td></tr><tr><td>"RestMaxGamma"</td><td>Gmax</td><td>2.0</td><td>Triggers a warning when particles have a Lorentz factor larger than Gmax in the zero-momentum frame of the bunch.</td></tr><tr><td>"MeshNtotal"</td><td>[Nx, Ny, Nz]</td><td></td><td>Use a total of Nx, Ny and Nz meshlines in the x-, y- and z-direction respectively to fill the bounding box.</td></tr><tr><td>"MeshNbunch"</td><td>Nx, Ny, Nz</td><td></td><td>Slice the particle bunch in Nx, Ny and Nz meshlines in the x-, y- and z-direction respectively. Additional meshlines are added in all directions to fill the bounding box.</td></tr><tr><td>"MeshNfac"</td><td>Alpha</td><td>1</td><td>Automatically determine the total number of meshlines in the bunch using the following equation:</td></tr><tr><td>"MeshNpow"</td><td>mpow</td><td>1/3</td><td>Nx=Ny=Nz=alpha*Nparticles^mpow.Can be used in combination with MeshNtotal without parameters to specify the total number of meshlines in the bounding box instead of in the bunch.</td></tr><tr><td>"MeshAdapt"</td><td>Fn</td><td>0.5</td><td>Sets the mesh adaptivity. The meshing algorithm ensures that the maximum difference in distance between neighboring meshlines is always kept less than the specified fn.</td></tr><tr><td>"SinglePrecision"</td><td></td><td></td><td>Use single precision (32-bit) arithmetic. This option reduces memory pressure and increases performance, at the cost of a reduction in simulation accuracy. If specified, it must be the very first option.</td></tr><tr><td>"MemOvershoot"</td><td>n</td><td>10</td><td>Percentage of memory overhead consumed by the memory management scheme. If set to 0, all block memory management is disabled resulting in the lowest memory consumption at the cost of a significant increase in page faults and CPU time.</td></tr><tr><td>"MeshBoxSize"</td><td>Nstd</td><td>5</td><td>Sets the minimum size of the bounding box in units of standard deviation for each dimension.</td></tr><tr><td>"MeshBoxAccuracy"</td><td>macc</td><td>0.3</td><td>Sets the minimum size of the bounding box, as a fraction of the effect of image charges in the walls of the box.</td></tr><tr><td>"MeshMaxAspect"</td><td>A</td><td>∞</td><td>Enforces the maximum ratio between the largest and smallest mesh-spacing in each dimension to be lessthan A. Because this restriction is enforced by reducing the mesh adaptivity, using this option can result in a dramatic increase in the number of meshlines.</td></tr><tr><td>"SolverAcc"</td><td>Verror</td><td>0.01</td><td>Sets the accuracy of the multigrid Poisson solver.</td></tr><tr><td>"SolverMethod"</td><td></td><td>"MGCG"</td><td>Sets the method of the Poisson solver to any of the options listed below.</td></tr><tr><td></td><td>"MG"</td><td></td><td>Multigrid algorithm.</td></tr><tr><td></td><td>"MGCG"</td><td></td><td>Multigrid preconditioned cg-algorithm.</td></tr><tr><td></td><td>"CG"</td><td></td><td>Preconditioned cg-algorithm.</td></tr><tr><td></td><td>"SOR"</td><td></td><td>Use SOR procedure, for comparisons only.</td></tr><tr><td>"SolverStartZero"</td><td></td><td></td><td>Start from zero potential. If not specified, the solver starts from the previously obtained solution if the mesh size equal to mesh size of previous step.</td></tr><tr><td>"Cathode"</td><td></td><td></td><td>Simulates a flat cathode plane by setting a dirichlet boundary condition at z=0. Truncates the bounding box at all negative z-coordinates.</td></tr><tr><td>"BoundaryOpen"</td><td></td><td></td><td>Use open boundary conditions.</td></tr><tr><td>"BoundaryXperiodic"</td><td>Xsize</td><td></td><td>Use periodic boundary conditions in X. Not implemented yet.</td></tr><tr><td>"BoundaryYperiodic"</td><td>Ysize</td><td></td><td>Idem in Y.</td></tr><tr><td>"BoundaryZperiodic"</td><td>Zsize</td><td></td><td>Idem in Z.</td></tr><tr><td>"BoundaryXYpipe"</td><td>Xsize,Ysize</td><td></td><td>Use Dirichlet boundary conditions on a beam-pipe with elliptical cross section in the xy-plane. Work in progress...</td></tr><tr><td>"Boundaries"</td><td>String</td><td>"DDD DDD"</td><td>Specify boundary conditions for each boundary individually, as a string in the following order:  $x_{min}$ ,  $x_{max}$ ,  $y_{min}$ ,  $y_{max}$ ,  $z_{min}$ ,  $z_{max}$ . Options are several combinations of ‘DAOPEN’, see section 4.8.1.8.</td></tr><tr><td>"BeamScale"</td><td>small, large</td><td> $10^{-4}$  $10^{+4}$ </td><td>Enforces the bunch aspect-ratio between small and large using a linear coordinate transform. The electromagnetic fields are adapted accordingly, but results will be incorrect when feature sizes in the bunch with an aspect ratio outside the specified range are present.</td></tr><tr><td>"Fieldfactor"</td><td>scale</td><td>1</td><td>Multiplication factor for all fields.</td></tr><tr><td>"MeshBoxXYmax"</td><td>size</td><td></td><td>Limits the transverse size of the mesh to given size.</td></tr><tr><td>"jRho"</td><td>cores</td><td>8</td><td>Calculate charge deposition in parallel on the specified number of cores. When not specified, the -j commandline option overrides the default with a maximum of 8.</td></tr></table>

The typical use of the sc3dmesh element is to use the default settings:

sc3dmesh();

To overwrite any of the default settings, the name of the option must be specified followed by one or more parameters. For example, to set a fixed number of 33 meshlines in all directions, the following line must be used:

sc3dmesh("MeshNtotal", 33, 33, 33);

The order of independent options is irrelevant. As a result, to combine a fixed number of meshlines with the simulation of a cathode plane at $z = 0$ , either one of the following lines can be used:

sc3dmesh("Cathode", "MeshNtotal", 33, 33, 33);

sc3dmesh("MeshNtotal", 33, 33, 33, "Cathode");

## 4.8.1.2 Introduction to the algorithms

The chosen algorithm for this space-charge model in GPT is a mesh-based Poisson solver in the rest frame of the bunch. First the bunch is transformed to the frame with no average momentum. In this rest frame, only electrostatic forces are present as long as the velocities in this frame are non-relativistic. The bunch length in the rest frame is longer by the Lorentz factor $\gamma$ .

Subsequently, a Cartesian mesh is generated in a box around the bunch. The distribution of the meshlines is non-equidistant and adapted to the projected charge density. To reduce the number of meshlines needed, an adaptive meshing technique is used. The purpose of this scheme is to both reduce ‘wasted’ CPU time in empty volume and reduce numerical errors by choosing more meshlines in regions with higher charge density.

The non-equidistant mesh is used to store an approximation of the charge density on the corners of the mesh. This information is obtained using a linear distribution of the charge of every particle over the eight corners of its enclosing meshbox.

The charge density on the mesh is fed into a Poisson solver to obtain the potential. A state-of-the-art multigrid Poisson solver has been constructed for the non-equidistant meshes described in subsection 4.8.1.8. It scales linearly in CPU time with the number of meshnodes. Selectable Dirichlet or open boundary conditions allow the simulation of bunches within pipes with rectangular cross section, bunches near a cathode and a bunch in open space.

The resulting potential is interpolated and differentiated using a $2^{nd}$ order interpolation scheme to obtain the electric field in the rest frame of the bunch at all particle coordinates. This electric field is transformed back to the laboratory frame to obtain the electric and magnetic fields. The GPT kernel combines these fields with the external fields in the tracking engine.

The chosen algorithm implies that the velocity in the rest frame of the bunch is non-relativistic. This assumption is not always true for long bunches in the first stages of acceleration. Therefore, it is possible that new electrons are emitted with an energy in the eV level while the front of the bunch has already been accelerated to relativistic velocities. This is a known limitation of the routine reducing the applicability.

## 4.8.1.3 Rest frame

The first step in calculating the space-charge forces is the determination of a rest-frame velocity. This is the frame in which all particle velocities are (nearly) zero, resulting in an electrostatic field only. Because not all particles have equal velocity in a bunch with energy spread, a shared rest frame typically does not exist. The rest frame is then defined as the frame in which the total momentum is zero. The velocity $\beta_{0}$ of this frame is defined by the average of all particle velocities, weighted by the Lorentz factor $\gamma$ :

$$
\boldsymbol {\beta} _ {0} = \frac {\overline {{\gamma \boldsymbol {\beta}}}}{\bar {\gamma}} = \frac {\sum n _ {i} \gamma_ {i} \boldsymbol {\beta} _ {i}}{\sum n _ {i} \gamma_ {i}} \tag {4.131}
$$

where $n_{i}$ is the number of elementary particles represented by the macro-particle i. The normalized momentum $\gamma_{0}\beta_{0}$ and the Lorentz factor $\gamma_{0}$ of the rest frame are then given by:

$$
\gamma_ {0} \pmb {\beta} _ {0} = \frac {\pmb {\beta} _ {0}}{\sqrt {1 - \pmb {\beta} _ {0} ^ {2}}}
$$

$$
\gamma_ {0} = \sqrt {1 + \gamma_ {0} ^ {2} \boldsymbol {\beta} _ {0} ^ {2}} \tag {4.132}
$$

When there is energy spread, the velocity of the rest frame is identical to the average velocity only when all velocities are non-relativistic.

The particle coordinates $r_{i}$ are different in the rest frame, denoted with a prime. They are a factor $\gamma_{0}$ expanded in the direction of the velocity of the frame:

$$
\left\{ \begin{array}{l} \mathbf {r} _ {i \perp} ^ {\prime} = \mathbf {r} _ {i \perp} \\ \mathbf {r} _ {i \parallel} ^ {\prime} = \gamma_ {0} \mathbf {r} _ {i \parallel} \end{array} \Rightarrow \mathbf {r} _ {i} ^ {\prime} = \mathbf {r} _ {i} + \frac {\mathbf {r} _ {i} \cdot \gamma_ {0} \boldsymbol {\beta} _ {0}}{\gamma_ {0} + 1} \gamma_ {0} \boldsymbol {\beta} _ {0} \right. \tag {4.133}
$$

The particle velocity $u_{i}$ hereby changes also:

$$
\left\{ \begin{array}{l} \mathbf {u} _ {i \perp} ^ {\prime} = \frac {\mathbf {u} _ {i \perp}}{\gamma_ {0} (1 - \boldsymbol {\beta} _ {u} \cdot \boldsymbol {\beta} _ {0})} \\ \mathbf {u} _ {i \parallel} ^ {\prime} = \frac {\mathbf {u} _ {i \parallel}}{(1 - \boldsymbol {\beta} _ {u} \cdot \boldsymbol {\beta} _ {0})} \end{array} \Rightarrow \mathbf {u} ^ {\prime} = \frac {c}{\gamma_ {u} \gamma_ {0} - \gamma_ {u} \boldsymbol {\beta} _ {u} \cdot \gamma_ {0} \boldsymbol {\beta} _ {0}} \left[ \left(\frac {\gamma_ {u} \boldsymbol {\beta} _ {u} \cdot \gamma_ {0} \boldsymbol {\beta} _ {0}}{\gamma_ {0} + 1} - \gamma_ {u}\right) \gamma_ {0} \boldsymbol {\beta} _ {0} + \gamma_ {u} \boldsymbol {\beta} _ {u} \right] \right. \tag {[4.134]}
$$

It's more convenient to use the Lorentz factor given by:

$$
\gamma_ {u ^ {\prime}} = \gamma_ {0} \gamma_ {u} (1 - \beta_ {0} \beta_ {u}) \tag {4.135}
$$

Ideally, all velocities in the rest frame are well below the speed of light. If this is not the case, a warning is printed counting the number of particles with a Lorentz factor $\gamma_{u}$ larger than Gmax. The parameter Gmax can be set with the "RestMaxGamma" option.

## 4.8.1.4 Bounding box

To calculate the electromagnetic potential, a Cartesian 3D mesh is used to store an estimate of the charge in the rest frame of the bunch. To solve the potential in free space, an infinite mesh is required. Because this is impractical, the actual mesh is truncated at a bounding box where the potential is assumed to be zero. The center of this bounding box is chosen as the average particle coordinate in the rest frame of the bunch. The effect of a bounding box (with Dirichlet boundary conditions) is similar to the effect of image charges.

Choosing a too large box is a waste of CPU time and memory, while choosing a too small box violates the assumption that the potential at the edges of the bounding box is zero. A combination of several options is available to set the correct size of the bounding box. The minimum size of the bounding box is always nstd times the standard deviation in each dimension, as can be set with the "MeshBoxSize" option. For low and high aspect ratio bunches this sets a too small box for the transverse and longitudinal dimensions respectively. The "MeshBoxAccuracy" option can be used to increase the box based on the maximum ratio of the actual fields divided by the fields produces by the image charges. This essentially makes the box sufficiently large to mimic a free space calculation. However, in extreme cases, this can set a mesh that is larger than the physical size of the beam pipe. This gives unphysical results and it is also a waste of CPU time to zero a large mesh. The "MeshBoxXYmax" option can be used to limit to maximum transverse size of the mesh that is used for the space-charge calculations. The size should be set to the actual size of the beam pipe where it should be noted that the pipe is assumed to have square cross section.

## 4.8.1.5 Number of meshlines

The bounding box is divided by a number of Carthesian meshlines. The meshlines form the edges of rectangular boxes filling the calculation domain. As explained in subsequent sections, the corners of the boxes, the crossings of the meshlines, are used to store an estimate of the charge density and to calculate the electrostatic fields.

Figure 4-18 shows a schematic of a typical meshline distribution in one dimension. A number of meshlines within the bunch dimension, $N_{bunch}$ , are positioned more closely together where more charge is present. The lower and upper parts of the bounding box are filled with $N_{low}$ and $N_{upp}$ meshlines respectively, where the spacing between the meshlines gradually increases near the edge of the bounding box. The total number of meshlines is $N_{total}$ .

![](images/d664e01c8578122863d97ba68fc429415c311112485ca7ddc3d8ab11db31b114.jpg)

<details>
<summary>text_image</summary>

N_low + N_bunch + N_upp = N_total
</details>

Figure 4-18: One-dimensional schematic of a typical meshline distribution.

By default, the number of meshlines in the bunch, $N_{bunch}$ , is equal in all directions and chosen as a function of the number of particles N:

$$
N _ {\text { bunch }} = \text { alpha } N ^ {\text { mpow }} \tag {4.136}
$$

where alpha and mpow can be set with the "MeshNfac" and "MeshNpow" options.

Alternatively, the number of meshlines slicing the bunch can be specified with the "MeshNbunch" option. Then, the number of meshlines in the bunch is fixed at Nx, Ny and Nz in the x-, y- and z-direction respectively and set independent on the number of particles in the bunch. In both cases, the space between the bunch and the edges of the bounding box is filled with as few additional meshlines as possible to save CPU and memory usage, see section 4.8.1.6.

A disadvantage of the options above is that an a-priori unknown number of meshlines are added to fill the bounding box. This can result in unpredictable memory usage and CPU time. To avoid this, the "MeshNtotal" option sets the total number of meshlines in the bounding box. When "MeshNtotal" is specified without further parameters, the total number of meshlines, $N_{total}$ , is equal in all directions and given by:

$$
N _ {\text { total }} = \mathbf {a l p h a} N ^ {\mathrm{mpow}} \tag {4.137}
$$

With parameters, the total number of meshlines is $\mathbf{N}\mathbf{x},\mathbf{N}\mathbf{y}$ and $\mathbf{N}\mathbf{z}$ in the $x-$ , $y-$ and $z$ -direction respectively.

## 4.8.1.6 Meshline positions

The positioning of the meshlines is an iterative process. To determine the position of the x'-lines, planes in the yz-plane, first a histogram of the x'-coordinates of the particles is created. To obtain a good trade-off between bin width and noise, the number of bins is taken equal to the square root of the number of particles, see Figure 4-19.

![](images/421a950f5b515f5289a5cb02be040deb4e5737d69d0ba19f08a55629dcbe1dac.jpg)

<details>
<summary>scatterplot</summary>

| x | y |
| --- | --- |
| -3.5 | 1.2 |
| -2.8 | 0.9 |
| -2.1 | 0.6 |
| -1.5 | 0.3 |
| -0.8 | 0.0 |
| -0.2 | -0.3 |
| 0.3 | -0.6 |
| 0.7 | -0.9 |
| 1.1 | -1.2 |
| 1.5 | -1.5 |
| 1.9 | -1.8 |
| 2.3 | -2.1 |
| 2.7 | -2.4 |
| 3.1 | -2.7 |
| 3.5 | -3.0 |
| 3.9 | -3.3 |
| 4.3 | -3.6 |
| 4.7 | -3.9 |
| 5.1 | -4.2 |
| 5.5 | -4.5 |
| 5.9 | -4.8 |
| 6.3 | -5.1 |
| 6.7 | -5.4 |
| 7.1 | -5.7 |
| 7.5 | -6.0 |
| 7.9 | -6.3 |
| 8.3 | -6.6 |
| 8.7 | -6.9 |
| 9.1 | -7.2 |
| 9.5 | -7.5 |
| 9.9 | -7.8 |
| 10.3 | -8.1 |
| 10.7 | -8.4 |
| 11.1 | -8.7 |
| 11.5 | -9.0 |
| 11.9 | -9.3 |
| 12.3 | -9.6 |
| 12.7 | -9.9 |
| 13.1 | -10.2 |
| 13.5 | -10.5 |
| 13.9 | -10.8 |
| 14.3 | -11.1 |
| 14.7 | -11.4 |
| 15.1 | -11.7 |
| 15.5 | -12.0 |
| 15.9 | -12.3 |
| 16.3 | -12.6 |
| 16.7 | -12.9 |
| 17.1 | -13.2 |
| 17.5 | -13.5 |
| 17.9 | -13.8 |
| 18.3 | -14.1 |
| 18.7 | -14.4 |
| 19.1 | -14.7 |
| 19.5 | -15.0 |
| 19.9 | -15.3 |
| 20.3 | -15.6 |
| 20.7 | -15.9 |
| 21.1 | -16.2 |
| 21.5 | -16.5 |
| 21.9 | -16.8 |
| 22.3 | -17.1 |
| 22.7 | -17.4 |
| 23.1 | -17.7 |
| 23.5 | -18.0 |
| 23.9 | -18.3 |
| 24.3 | -18.6 |
| 24.7 | -18.9 |
| 25.1 | -19.2 |
| 25.5 | -19.5 |
| 25.9 | -19.8 |
| 26.3 | -20.1 |
| 26.7 | -20.4 |
| 27.1 | -20.7 |
| 27.5 | -21.0 |
| 27.9 | -21.3 |
| 28.3 | -21.6 |
| 28.7 | -21.9 |
| 29.1 | -22.2 |
| 29.5 | -22.5 |
| 29.9 | -22.8 |
| 30.3 | -23.1 |
| 30.7 | -23.4 |
| 31.1 | -23.7 |
| 31.5 | -24.0 |
| 31.9 | -24.3 |
| 32.3 | -24.6 |
| 32.7 | -24.9 |
| 33.1 | -25.2 |
| 33.5 | -25.5 |
| 33.9 | -25.8 |
| 34.3 | -26.1 |
| 34.7 | -26.4 |
| 35.1 | -26.7 |
| 35.5 | -27.0 |
| 35.9 | -27.3 |
| 36.3 | -27.6 |
| 36.7 | -27.9 |
| 37.1 | -28.2 |
| 37.5 | -28.5 |
| 37.9 | -28.8 |
| 38.3 | -29.1 |
| 38.7 | -29.4 |
| 39.1 | -29.7 |
| 39.5 | -30 |
| 39.9 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
| 40 | -30 |
</details>

![](images/f2cb7c4587116227eb32340104f2f17ef7a9a5d158c2f7db49eed29617fe1ff6.jpg)

<details>
<summary>histogram</summary>

| x Range       | Counts |
| ------------- | ------ |
| -4.0 to -3.8  | 0      |
| -3.8 to -3.6  | 0      |
| -3.6 to -3.4  | 0      |
| -3.4 to -3.2  | 0      |
| -3.2 to -3.0  | 0      |
| -3.0 to -2.8  | 0      |
| -2.8 to -2.6  | 0      |
| -2.6 to -2.4  | 0      |
| -2.4 to -2.2  | 0      |
| -2.2 to -2.0  | 0      |
| -2.0 to -1.8  | 0      |
| -1.8 to -1.6  | 0      |
| -1.6 to -1.4  | 0      |
| -1.4 to -1.2  | 0      |
| -1.2 to -1.0  | 0      |
| -1.0 to -0.8  | 0      |
| -0.8 to -0.6  | 0      |
| -0.6 to -0.4  | 0      |
| -0.4 to -0.2  | 0      |
| -0.2 to 0.0   | 0      |
| 0.0 to 0.2    | 0      |
| 0.2 to 0.4    | 0      |
| 0.4 to 0.6    | 0      |
| 0.6 to 0.8    | 0      |
| 0.8 to 1.0    | 0      |
| 1.0 to 1.2    | 0      |
| 1.2 to 1.4    | 0      |
| 1.4 to 1.6    | 0      |
| 1.6 to 1.8    | 0      |
| 1.8 to 2.0    | 0      |
| 2.0 to 2.2    | 0      |
| 2.2 to 2.4    | 0      |
| 2.4 to 2.6    | 0      |
| 2.6 to 2.8    | 0      |
| 2.8 to 3.0    | 0      |
| 3.0 to 3.2    | 0      |
| 3.2 to 3.4    | 0      |
| 3.4 to 3.6    | 0      |
| 3.6 to 3.8    | 0      |
| 3.8 to 4.0    | 0      |
</details>

Figure 4-19: Particle positions in the xy-plane and a corresponding x-histogram for a Gaussian charge-density distribution. 10,000 sample particles are used for a Gaussian distribution with $\sigma = 1$ .

The next step approximates the Cumulative Density Function (CDF) by integrating the histograms. To compensate for the fact that we use three projections to adapt the meshline spacing to the charge density, the cubic root of the height of the histograms is used. This typically broadens the distribution. The inverse of this CDF is used to map Nx equidistantly spaced points to Nx meshline positions following the beam density.

The above procedure, however, cannot be used directly because it allows very large differences in neighboring mesh intervals, creating a non-optimal meshline distribution for the Poisson solver described in section 4.8.1.8. Therefore, the fn parameter is introduced to restrict the difference in spacing between neighboring meshlines. When fn is 0.25, this means that the difference in spacing between neighboring meshlines cannot vary by more than 25%. As an example, any mesh spacing of 1 mm with fn=0.25 enforces a spacing between 0.8 and 1.25 mm for its neighbours. The parameter fn can be set with the "MeshAdapt" option.

To span the mesh over the bounding box defined in section 4.8.1.4, additional meshlines are added left and right of the bunch. The spacing of these additional meshlines is increased towards the boundary, restricted to fn, to add as few lines as possible. If a fixed number of meshlines is chosen, the number of meshlines in the bunch decreases proportionally with the increase of meshlines between the edge of the bunch and the edge of the bounding box.

The addition of meshlines and the effect of fn is shown in Figure 4-20. When fn=0, the spacing between all neighboring meshlines is allowed to vary by 0%, creating an equidistant mesh. Such a mesh is most stable to solve for the Poisson solver, but it will create many empty meshboxes. On the other extreme, setting fn=0.5 results in dense sampling of the electron bunch and sparse sampling of the surrounding area.

## 4.8.1.7 Charge on mesh

After the meshlines are positioned, the charge of all particles is distributed over the corners of the meshboxes using a trilinear interpolation technique. For every particle, the corresponding meshbox index $(n_{\mathrm{x}}, n_{\mathrm{y}}, n_{\mathrm{z}})$ is found by three separate bisection searches for the three dimensions. Then the relative distances t, u and v to the lower, left, bottom corner of the box are calculated from the meshlines positions l:

![](images/405b00e620fa5b8dedb6e0a2b67b552689287679e17a30ef8dbfa3dac659f93b.jpg)

<details>
<summary>natural_image</summary>

Three 3D surface plots showing a single sharp peak with grid overlay, no text or symbols present
</details>

Figure 4-20: xy-meshline positions for a Gaussian charge density with fn=0 (top), fn=0.2 (middle) and fn=0.5 (bottom), with a bounding box of 5 sigma. The vertical axis shows the total charge in each meshbox, where the height of the top has been normalized in all plots individually.

$$
t = \left(x _ {i} - l _ {x} (n _ {x})\right) / \left(l _ {x} (n _ {x} + 1) - l _ {x} (n _ {x})\right)
$$

$$
u = \left(y _ {i} - l _ {y} (n _ {y})\right) / \left(l _ {y} (n _ {y} + 1) - l _ {y} (n _ {y})\right) \tag {4.138}
$$

$$
v = \left(z _ {i} - l _ {z} (n _ {z})\right) / \left(l _ {z} (n _ {z} + 1) - l _ {z} (n _ {z})\right)
$$

The charge $Q_{i}$ of each particle $i$ is distributed over all eight corners $Q_{\mathrm{mesh}}(n_{\mathrm{x}}, n_{\mathrm{y}}, n_{\mathrm{z}})$ of the enclosing meshbox as follows:

$$
Q _ {m e s h} \big (n _ {x}, n _ {y}, n _ {z} \big) = Q _ {i} (t - 1) (1 - u) (1 - v)
$$

$$
Q _ {m e s h} \left(n _ {x}, n _ {y}, n _ {z} + 1\right) = Q _ {i} (t - 1) (1 - u) v
$$

$$
Q _ {m e s h} \big (n _ {x}, n _ {y} + 1, n _ {z} \big) = Q _ {i} (t - 1) u (1 - v)
$$

$$
Q _ {m e s h} \big (n _ {x}, n _ {y} + 1, n _ {z} + 1 \big) = Q _ {i} (t - 1) u v
$$

$$
Q _ {m e s h} \left(n _ {x} + 1, n _ {y}, n _ {z}\right) = Q _ {i} t (1 - u) (1 - v)
$$

$$
Q _ {m e s h} \big (n _ {x} + 1, n _ {y}, n _ {z} + 1 \big) = Q _ {i} t (1 - u) v
$$

$$
Q _ {m e s h} \left(n _ {x} + 1, n _ {y} + 1, n _ {z}\right) = Q _ {i} t u (1 - v)
$$

$$
Q _ {m e s h} \left(n _ {x} + 1, n _ {y} + 1, n _ {z} + 1\right) = Q _ {i} t u v \tag {4.139}
$$

## 4.8.1.8 Solve potential

The electrostatic potential $V$ in the rest frame of the bunch satisfies Poisson's equation:

$$
- \nabla^ {2} V = \frac {\rho}{\varepsilon_ {0}} \text { in } \Omega \tag {4.140}
$$

where $\rho$ is the charge density given in units of $[C/m^{3}]$ and $\Omega$ denotes the bounding box explained in section 4.8.1.4.

Possible boundary conditions are:

‘D’: Dirichlet boundary conditions with V=0 on $\partial\Omega$ .  
'A': Dirichlet boundary conditions with an approximate value for the potential at the boundary based on the analytical expressions of a uniformly charged brick with equal RMS sizes.  
‘O’: Open boundary conditions, which describe the decay of the potential of the bunch and ensure that $\lim_{r\to\infty}V=0$ .  
‘P’: Periodic boundary condition. Not implemented yet.  
‘E’: Elliptical boundary condition. Work in progress...  
‘N’: Neumann boundary condition with $\partial V/\partial n = 0$ on $\partial \Omega$ .

Poisson's equation is discretized by means of second-order finite differences. The generation of the underlying mesh is described in section 4.8.1.6. The resulting linear system of equations $AV_{\mathrm{mesh}} = Q_{\mathrm{mesh}}$ is solved by means of a multigrid (MG) technique adapted to non-equidistant grids. A more detailed description of this solver can be found in [18, 19].

The input of the Poisson solver are the meshline positions and the charge on all meshnodes $Q_{\mathrm{mesh}}(n_{\mathrm{x}}, n_{\mathrm{y}}, n_{\mathrm{z}})$ . The output is the potential on all meshnodes $V_{\mathrm{mesh}}(n_{\mathrm{x}}, n_{\mathrm{y}}, n_{\mathrm{z}})$ .

Two multigrid schemes are implemented: The most stable algorithm is the multigrid preconditioned conjugate gradient method (MGCG) that is set as default. For saving CPU time it is possible to choose the plain MG algorithm for bunches with ‘good’ behavior:

sc3dmesh("SolverMethod", "MG");

The number of multigrid iterations is determined by the option "SolverAcc" with the default setting $10^{-2}$ . That means for the relative residual

$$
\frac {\left| A V _ {m e s h} ^ {(n)} - Q _ {m e s h} \right| _ {\max}}{\left| Q _ {m e s h} \right| _ {\max}} \leq 1 0 ^ {- 2} \tag {4.141}
$$

where $V_{mesh}^{(n)}$ denotes the solution after n multigrid iterations. In our experience this solver accuracy suffices for most applications. A smaller number usually does not improve the result because all discretizations occurring in the simulation (this also applies to the tracking itself) restrict the accuracy that can be achieved. Furthermore the achievable accuracy is restricted by the noise that the charge density contains.

In cases the multigrid Poisson solver does not provide acceptable results, or does not even converge, several parameters can be changed:

## Change the size of the bounding box

In several cases enlarging the bounding box helps. This leads to a better approximation of the field near the surface of this bounding box (see section 4.8.1.4) in cases where the field of the bunch decays.

If the potential of the bunch has a decay of at least as 1/r, the difference between simulations with Dirichlet or open boundaries is not essential. In case the stability of the algorithm turns out to be a problem Dirichlet boundary conditions should be preferred.

## Change the Poisson solver algorithm

Beside the multigrid algorithms two other Poisson solvers are implemented: A preconditioned conjugate gradient (CG) method with the diagonal of the matrix $A$ as preconditioner and the SOR relaxation. The related commands are:

sc3dmesh("SolverMethod", "CG"); and sc3dmesh("SolverMethod", "SOR"); respectively.

Although both algorithms are much slower than the multigrid method (CG faster that SOR) they can be applied in order to verify that the problem is due to the solver (for instance no convergence).

## Change the discretization:

Problems with the Poisson solver are mostly caused by the discretization. As already mentioned in section 4.8.1.6 large differences in neighboring step sizes can be the underlying reason. Furthermore, the global aspect ratio $h_{\mathrm{max}} / h_{\mathrm{min}}$ must not be too large. A smaller value for fn, which controls the step sizes of the mesh, therefore improves the discretization of Poisson's equation, e.g. sc3dmesh ("MeshAdapt", 0.2);

Another possibility to verify the mesh is to vary the number of meshlines (see section 4.8.1.5). A general advice cannot be given because an appropriate choice very much depends on the characteristics of the application. Note that a larger number of meshlines specified with "MeshNtotal" usually provides an undesired larger aspect ratio!

## 4.8.1.9 Interpolate E' from V'

The electric field in the rest frame of the bunch is given by the derivative of the potential:

$$
\mathbf {E} ^ {\prime} = - \nabla V \tag {4.142}
$$

Centered differencing and a trilinear interpolation scheme are used to calculate this derivative at all particle positions. First, for every particle, the procedure described in 4.8.1.7 is again used to find the enclosing meshbox index $(n_{\mathrm{x}}, n_{\mathrm{y}}, n_{\mathrm{z}})$ . To obtain the x-component of the electric field, first the electric fields interpolated at the left and at the right sides of the box, trilinear interpolated to the yz-position of the particle, are calculated using centered differencing:

$$
\begin{array}{l} \left((1 - u) (1 - v) V (- 1, 0, 0) + (1 - u) v V (- 1, 0, 1) + u (1 - v) V (- 1, 1, 0) + u v V (- 1, 1, 1)\right) - \\ E _ {x, \mathrm{left}} = \frac {\big ((1 - u) (1 - v) V (+ 1 , 0 , 0) + (1 - u) v V (+ 1 , 0 , 1) + u (1 - v) V (+ 1 , 1 , 0) + u v V (+ 1 , 1 , 1) \big)}{l _ {x} (n _ {x} + 1) - l _ {x} (n _ {x} - 1)} \\ \left((1 - u) (1 - v) V (0, 0, 0) + (1 - u) v V (0, 0, 1) + u (1 - v) V (0, 1, 0) + u v V (0, 1, 1)\right) - \\ E _ {x, \text {right}} = \frac {\left((1 - u) (1 - v) V (2 , 0 , 0) + (1 - u) v V (2 , 0 , 1) + u (1 - v) V (2 , 1 , 0) + u v V (2 , 1 , 1)\right)}{l _ {x} \left(n _ {x} + 2\right) - l _ {x} \left(n _ {x}\right)} \tag {4.143} \\ \end{array}
$$

The notation $V(a,b,c)$ is used to represent the potential $V$ at index $(n_{\mathrm{x}} + a,n_{\mathrm{y}} + b,n_{\mathrm{z}} + c)$ .

Linear interpolation is used to obtain the final x-component of the electric field at the particle position:

$$
E _ {x} = (1 - t) E _ {x, \text { left }} - \text { left } + t E _ {x, \text { right }} \tag {4.144}
$$

The equations for the y- and z-components of the electric field are fully analogous.

## 4.8.1.10 Aspect ratio scaling

Very low and very high aspect ratio bunches are difficult to simulate with the described mesh-based space-charge routine. For relatively uniform bunches, an option to increase the accuracy is to multiply the particle coordinates in one dimension such that the aspect ratio of the bunch falls in the range between 0.01 and 100.

Very high aspect ratio bunches $(A>100)$ have nearly identical fields when the total charge is constant. From a physical point of view this is clear, because in the ‘pancake’ regime the bunch behaves as a surface charge and the precise thickness of this surface does not affect the fields. As a result, it is safe to scale the longitudinal coordinate of all particles in a pancake bunch as long as it stays sufficiently flat. Symbolically:

$$
\text {   If   } \left\{ \begin{array}{l} s t d z <   s t d x / S _ {\text { large }} \\ s t d z <   s t d y / S _ {\text { large }} \end{array} \right. \Rightarrow \left\{ \begin{array}{l} S = \frac {\min (s t d x , s t d y)}{S _ {\text { large }} s t d z} \\ z _ {i} \leftarrow S z _ {i} \end{array} \right. \text {   where   } S _ {\text { large }} \approx 1 0 0 \tag {4.145}
$$

Clearly, this scaling can only be used when the features of interest in the bunch are ‘pancake’. If a ‘hotspot’ near a cathode has a radius of one-tenth of the radius of the bunch, the $S_{large}$ parameter needs to be in the order of 1000 to allow scaling.

Scaling is also possible for very low aspect ratio bunches (A<0.01). These ‘cigar’-shaped bunches have equal transverse fields as long as the charge density remains constant. The longitudinal fields, except at the very edges, however scale inverse linear with the length. Therefore, the scaling recipe becomes:

$$
\text {   If   } \left\{ \begin{array}{l} s t d z > s t d x / S _ {\text { small }} \\ s t d z > s t d y / S _ {\text { small }} \end{array} \right. \Longrightarrow \left\{ \begin{array}{l} S = \frac {\max (s t d x , s t d y)}{S _ {\text { small }} s t d z} \\ z _ {i} \leftarrow S z _ {i} \\ E _ {x} \leftarrow S E _ {x} \\ E _ {y} \leftarrow S E _ {y} \\ E _ {z} \leftarrow S ^ {2} E _ {z} \end{array} \right. \quad \text { where   } S _ {\text { small }} \approx 0. 0 1 \tag {4.146}
$$

The parameters $S_{small}$ and $S_{large}$ can be set with the "BeamScale" option.

## 4.8.1.11 Transform to rest frame

To obtain the actual electromagnetic 3D space-charge fields, the electric field $\mathbf{E}_i^{\prime}$ is transformed back to the laboratory frame. This is accomplished with the following Lorentz transformation:

$$
\mathbf {E} _ {i} = \gamma_ {0} \left[ \mathbf {E} _ {i} ^ {\prime} - \frac {\gamma_ {0}}{\gamma_ {0} + 1} (\pmb {\beta} _ {0} \cdot \mathbf {E} _ {i} ^ {\prime}) \pmb {\beta} _ {0} \right]
$$

$$
\mathbf {B} _ {i} = \frac {\gamma_ {0} \boldsymbol {\beta} _ {0} \times \mathbf {E} _ {i} ^ {\prime}}{c} \tag {4.147}
$$

## 4.8.2 spacecharge3Dtree

spacecharge3Dtree(theta, [options...]);

3D space-charge routine based on the Barnes-Hut hierarchical tree algorithm [20,21].

theta Overall accuracy parameter. The typical range is from 0.3 (publication quality) to 1.0 (quick and dirty).

The main use of spacecharge3Dtree is to calculate stochastic/granularity effects such as disorder-induced heating and Boersh effect efficiently: spacecharge3Dtree covers all Coulomb interactions from first principles, and therefore includes both space charge and stochastic effects.

The fields of relativistic bunches are calculated in a co-moving frame, fully analogous to the spcecharge3Dmesh element. This element is however substantially slower compared to the PIC method employed in spacecharge3Dmesh. Consequently, it is wise to use this element only when granularity effects are important.

A Barnes-Hut algorithm is used to efficiently compute the fields of many interacting particles. This is an $\mathcal{O}(N \log N)$ -scheme based on hierarchical grouping of distant particles. The interaction between near neighbours is calculated individually, but distant charges are grouped together into a single-charge or multipole expression, leading to substantial savings in the number of interactions necessary to calculate the fields compared to the point-to-point method employed in spacecharge3D. Only in the case of excessive energy spread, when there is no co-moving frame with all velocities far below the speed of light, the fully relativistic spacecharge3D element should be considered.

The algorithm calculates near-neighbour interactions individually, and all other particles are grouped in increasingly larger clusters as function of distance. The dimensionless parameter theta sets the accuracy of the calculations by indirectly defining the number of particles that are grouped together. It is defined as the threshold for the ratio between the size of a distant cluster and its distance. For a detailed explanation of theta, see [22]. A smaller value for theta results in a higher accuracy at the expense of CPU time. Typical values are in the range 0.3 to 2.0, with a recommended range between 0.5 and 1.0. In the extreme case theta=0, the algorithm does not use any grouping and calculates all $N^2$ interactions individually.

The current implementation requires the Plummer radius to be identical for all particles, see section 4.2.1.9

Quadrupole moments of the charge distribution are taken into account in the calculation as it increases the accuracy at fairly modest computational costs. If the particle distribution contains both negative and positive charge also the dipole moment is taken into account.

For special use the following optional arguments are available:

<table><tr><td>Option</td><td>Parameter(s)</td><td>Default</td><td>Description</td></tr><tr><td>&quot;Zminmax&quot;</td><td>zmin, zmax</td><td>-∞,∞</td><td>Skip field calculations for particles having z &lt; zmin or z &gt; zmax.</td></tr><tr><td>&quot;ZminmaxEmission&quot;</td><td>zmin, zmax</td><td>-∞,∞</td><td>Prevent particles having z &lt; zmin or z &gt; zmax influencing the fields at the location of other particles.</td></tr><tr><td>&quot;Gwarning&quot;</td><td>Gmax</td><td>2</td><td>Triggers a warning when particles have a Lorentz factor larger than Gmax in the zero-momentum frame of the bunch</td></tr></table>

## 4.8.2.1 Lorentz transformations for relativistic bunches

All particle interactions are calculated in the rest frame of the bunch, fully analogous to the spacecharge3Dmesh method. The rest frame is defined as the frame with zero total momentum. It has a velocity $\beta_{0}$ and accompanying Lorentz factor $\gamma_{0}$ of respectively:

$$
\pmb {\beta} _ {0} = \frac {\overline {{\gamma \pmb {\beta}}}}{\bar {\gamma}} = \frac {\sum n _ {i} \gamma_ {i} \pmb {\beta} _ {i}}{\sum n _ {i} \gamma_ {i}}
$$

$$
\gamma_ {0} = 1 / \sqrt {1 - \beta_ {0} ^ {2}} \tag {4.148}
$$

The particle coordinates $\mathbf{r_i}$ are different in the rest frame, denoted with a prime. They are a factor $\gamma_0$ expanded in the direction of the velocity of the frame:

$$
\left\{ \begin{array}{l} \mathbf {r} _ {i \perp} ^ {\prime} = \mathbf {r} _ {i \perp} \\ \mathbf {r} _ {i \|} ^ {\prime} = \gamma_ {0} \mathbf {r} _ {i \|} \end{array} \Rightarrow \mathbf {r} _ {i} ^ {\prime} = \mathbf {r} _ {i} + \frac {\mathbf {r} _ {i} \cdot \gamma_ {0} \boldsymbol {\beta} _ {0}}{\gamma_ {0} + 1} \gamma_ {0} \boldsymbol {\beta} _ {0} \right. \tag {4.149}
$$

Ideally, all velocities in the rest frame are well below the speed of light. A warning is printed if the Lorentz factor of a particle as measured in the rest frame exceeds the value of 2. The calculated electric field $\mathbf{E}'_{\mathrm{i}}$ is Lorentz transformed back to the laboratory frame to get the required $\mathbf{E}$ and $\mathbf{B}$ fields for the tracking:

$$
\mathbf {E} _ {i} = \gamma_ {0} \left[ \mathbf {E} _ {i} ^ {\prime} - \frac {\gamma_ {0}}{\gamma_ {0} + 1} (\pmb {\beta} _ {0} \cdot \mathbf {E} _ {i} ^ {\prime}) \pmb {\beta} _ {0} \right]
$$

$$
\mathbf {B} _ {i} = \frac {\gamma_ {0} \boldsymbol {\beta} _ {0} \times \mathbf {E} _ {i} ^ {\prime}}{c} \tag {4.150}
$$

## 4.8.2.2 Image charges

The spacecharge3Dtree model cannot be used directly to calculate the effect of image charges because the fields are singular at the cathode plane. Nevertheless, stochastic Coulomb interactions can be simulated while also taking into account the bulk effect of image charges. The recipe is combining three different spacecharge lines in the GPT inputfile as follows:

spacecharge3Dtree(theta) ;

spacecharge3Dmesh("Cathode");

spacecharge3Dmesh("Fieldfactor", -1);

This works because image charges are, by definition, the fields of the bunch including the (cathode) boundary condition, minus the fields of the bunch in free space. This can be simulated with two different spacecharge3Dmesh lines on top of the tree-based stochastic space charge model.

## 4.8.3 Spacecharge3D

spacecharge3D([precision]);

Instructs GPT to take 3D space-charge effects into account using a point-to-point method.

precision Any of "SinglePrecision", "MixedPrecision" or (default) "DoublePrecision". See Table 4-K on page 199 for further information.

The fields generated by the spacecharge3D routine are calculated directly from relativistic particle-particle interaction. For each particle-particle contribution both particles have to be within the range zmin < z < zmax. Retardation and radiation effects are not taken into account. The advantage of this method is that no approximations are made; the disadvantage is the price in terms of CPU time. Particle-particle interactions are $N^{2}$ processes, where N is the number of traced macro-particles.

To calculate the fields generated by particle j at the position of particle i, first both particle coordinates are transformed to the rest frame of particle j. Due to Lorentz contraction, the distance between the two particles thereby changes:

$$
\mathbf {r} _ {j i} = \mathbf {r} _ {i} - \mathbf {r} _ {j}
$$

$$
\mathbf {r} _ {j i} ^ {\prime} = \mathbf {r} _ {j i} + \frac {\gamma_ {j} ^ {2}}{\gamma_ {j} + 1} \left(\mathbf {r} _ {j i} \cdot \boldsymbol {\beta} _ {j}\right) \boldsymbol {\beta} _ {j} \tag {4.151}
$$

where $\mathbf{r}_{ji}$ is the distance measured in the lab frame and $\mathbf{r}'_{ji}$ is the distance in the rest frame.

Within the rest frame of particle $j$ , only an electric field is present. This coulomb field is given by

$$
\mathbf {E} _ {j \rightarrow i} ^ {\prime} = \frac {1}{4 \pi \varepsilon_ {0}} \frac {Q \mathbf {r} _ {j i} ^ {\prime}}{\left(\mathbf {r} _ {j i} ^ {\prime 2} + R ^ {2}\right) ^ {3 / 2}} \tag {4.152}
$$

where R is the Plummer sphere radius. This extra term in the denominator is to prevent rare divisions by zero, and it slightly increases tracking speed. It can be set with the keyword setrmacrodist described in section 4.2.1.9. To prevent an unrealistic drop in field amplitude, the radius R should be set smaller than the typical distance between two particles.

Transforming this electric field back to the lab frame and summing over all particles yields the electromagnetic fields at the position of particle i:

$$
\mathbf {E} _ {i} = \sum_ {j \neq i} \gamma_ {j} \left[ \mathbf {E} _ {j \rightarrow i} ^ {\prime} - \frac {\gamma_ {j}}{\gamma_ {j} + 1} \big (\pmb {\beta} _ {j} \cdot \mathbf {E} _ {j \rightarrow i} ^ {\prime} \big) \pmb {\beta} _ {j} \right]
$$

$$
\mathbf {B} _ {i} = \sum_ {j \neq i} \frac {\gamma_ {j} \boldsymbol {\beta} _ {j} \times \mathbf {E} _ {j \rightarrow i} ^ {\prime}}{c} \tag {4.153}
$$

## 4.8.4 Spacecharge3Dclassic

spacecharge3Dclassic([precision]);

Instructs GPT to take 3D non-relativistic space-charge effects into account using a point-to-point method.

precision Any of "SinglePrecision", "MixedPrecision" or (default) "DoublePrecision". See Table 4-K on page 199 for further information.

The fields generated by the spacecharge3Dclassic routine are calculated directly from non-relativistic particle-particle interaction. For each particle-particle contribution both particles have to be within the range zmin < z < zmax. Retardation, relativistic and radiation effects are not taken into account.

The coulomb field generated by particle j at the position of particle i is given by

$$
\mathbf {r} _ {j i} = \mathbf {r} _ {i} - \mathbf {r} _ {j}
$$

$$
\mathbf {E} _ {j \rightarrow i} = \frac {1}{4 \pi \varepsilon_ {0}} \frac {Q \mathbf {r} _ {j i}}{\left(\mathbf {r} _ {j i} ^ {2} + R ^ {2}\right) ^ {3 / 2}} \tag {4.154}
$$

where R is the Plummer sphere radius. This extra term in the denominator is to prevent rare divisions by zero, and it slightly increases tracking speed. It can be set with the keyword setrmacrodist described in section 4.2.1.9. To prevent an unrealistic drop in field amplitude, the radius R should be set smaller than the typical distance between two particles.

## 4.8.5 SetTotalCharge

settotalcharge(set, Q) ;

Sets the total charge of all particles in a set.

set    Particle set.

Q Total charge [C] of the set.

This element can be used to specify the total charge of a set, analogue to the Q parameter of the setparticles function. It can only be used after all particles are added to the specified set.

## 4.8.6 Spacecharge2Dcircle

spacecharge2Dcircle([precision]);

Calculates 2D space-charge fields using charged circles.

precision Any of "SinglePrecision", "MixedPrecision" or (default) "DoublePrecision". See Table 4-K on page 199 for further information.

The spacecharge2Dcircle element can be used to calculate the space-charge effect of cylinder-symmetric beams by representing every particle as a homogeneously charged circle. Because every particle represents a complete circle, the amount of particles needed to obtain correct statistics is much less when compared to the point-to-point calculations. The influence of the transverse velocity on the space-charge field is neglected.

For the calculation of the total fields working on particle i due to the space charge, first the parameters of the circle representing particle j are obtained. The radius $R_{j}$ , charge density $\lambda_{j}$ and center position $C_{j}$ are defined by:

$$
R _ {j} = \sqrt {x _ {j} ^ {2} + y _ {j} ^ {2}}
$$

$$
\lambda_ {j} = \frac {Q _ {j}}{2 \pi R _ {j}} \tag {4.155}
$$

$$
\mathbf {C} _ {j} = (0, 0, z _ {j})
$$

The velocity of the circle is the longitudinal velocity of particle $j$ . Therefore, the Lorentz factor $\gamma_{j}$ of the circle is given by:

![](images/85fd2f8744ea299d69a9f5cd5f22b9facbddc0df49a89e8ea216f16d68439248.jpg)

<details>
<summary>text_image</summary>

Circlecharge j
Rj
z
Sample particle i
r
</details>

$$
\gamma_ {j} = \frac {1}{\sqrt {1 - \beta_ {z , j} ^ {2}}} \tag {[4.156]}
$$

In the rest frame of the circle, there is only an electrostatic field $^{9}$ . This field is derived from the electrostatic potential of a uniformly charged circle, given in polar coordinates by:

$$
V _ {j} ^ {\prime} (r, \theta) = \frac {\lambda_ {j} R}{4 \pi \varepsilon_ {0}} \int_ {0} ^ {2 \pi} \frac {1}{\sqrt {R ^ {2} + r ^ {2} - 2 R r \sin (\theta) \cos (\varphi)}} d \varphi
$$

$$
= \frac {Q _ {j}}{2 \pi^ {2} \varepsilon_ {0}} \frac {K \left(\frac {4 R r \sin (\theta)}{a ^ {2} + r ^ {2} + 2 R r \sin (\theta)}\right)}{\sqrt {R ^ {2} + r ^ {2} + 2 R r \sin (\theta)}} \tag {4.157}
$$

using the definition $^{10}$ :

$$
K (k) = \int_ {0} ^ {2 \pi} \frac {1}{\sqrt {1 - k \sin (\theta)}} d \theta \tag {[4.158]}
$$

The resulting electric field in the rest frame is calculated from $E' = -\nabla V'$ . Calculating the gradient and converting from polar to cylindrical coordinates yields ${}^{11}$ :

$$
E _ {r} ^ {\prime} = \frac {Q}{4 \pi^ {2} \varepsilon_ {0} r \sqrt {d ^ {2} + 4 R r}} \Bigg (K (\alpha) - \frac {R ^ {2} - r ^ {2} + z ^ {2}}{d ^ {2}} E (\alpha) \Bigg)
$$

$$
E _ {z} ^ {\prime} = \frac {Q z}{2 \pi^ {2} \varepsilon_ {0} d ^ {2} \sqrt {d ^ {2} + 4 R r}} E (\alpha) \tag {4.159}
$$

using the definition

$$
E (k) = \int_ {0} ^ {2 \pi} \sqrt {1 - k \sin (\theta)} d \theta \tag {[4.160]}
$$

and where $d^{2} = (R - r)^{2} + z^{2} + r_{\text{macro}}^{2}$ and $\alpha = 4Rr/(d^{2} + 4Rr)$ . The addition of the $r_{macro}$ term is to prevent a numerical singularity when two circles are too close together, analogously to the Plummer radius of the spacecharge3D model. The value for $r_{macro}$ must be nonzero and it can be set using setrmacrodist. Due to

Lorentz contraction in the laboratory frame, $z = \gamma_{j}(z_{i} - z_{j})$ . No relativistic effects occur in the transverse direction because the circle is assumed to have a longitudinal velocity component only.

Transforming this electrostatic field back to the lab frame and adding the contributions of all particles j yields:

$$
E _ {x} = \sum_ {j \neq i} \gamma_ {j} E _ {x, j} ^ {\prime} B _ {x} = \sum_ {j \neq i} - \gamma_ {j} \frac {\beta_ {z , j} E _ {y , j} ^ {\prime}}{c}
$$

$$
E _ {y} = \sum_ {j \neq i} \gamma_ {j} E _ {y, j} ^ {\prime} \quad B _ {y} = \sum_ {j \neq i} + \gamma_ {j} \frac {\beta_ {z , j} E _ {x , j} ^ {\prime}}{c} \tag {4.161}
$$

$$
E _ {z} = \sum_ {j \neq i} E _ {z, j} ^ {\prime} \qquad B _ {z} = 0
$$

Currently, it is not allowed to start particles at x=y=0 while using the spacecharge2Dcircle element. Because this element assumes cylindrical symmetry anyway, it is best to only fill the positive x-axis as shown in the following example.

Example: Start a 100 pC beam with a radius of 1 mm, optimally distributed for spacecharge2Dcircle. The optional setphidist can be specified after setxdist to fill the entire xy-plane.

1. nps = 1000 ; # Start 1000 particles  
2. Qtot = -100e-12 ; # Total charge 100 pC  
3. R = 1e-3 ; # Beam radius of 1 mm  
4. setparticles("beam", nps, me, qe, Qtot);  
5. setxdist("beam", "u", R/2, R);  
6. setphidist"beam", "u", 0, 2\*pi);  
7. setcharge2Dcircle("beam", Qtot);  
8. spacecharge2Dcircle();

## 4.8.7 Setcharge2Dcircle

setcharge2Dcircle(set, Q) ;

Sets the total charge of a particle set for the rz space-charge models.

set    Particle set.

Q Total charge of the particle set [C].

The number of elementary particles represented by each macro-particle, $n_{i}$ , is calculated. In contrast to setparticles and settotalcharge, the $n_{i}$ 's are not constant but a linear function of the distance of the particle to the z-axis. The total charge of all the particles in the specified set sums to Q.

When a point-to-point space-charge model is used, the optimal initial particle distribution is uniform in the xy-cross section for a uniform beam. This results in more particles at a larger radius, each representing the same number of elementary particles. However, when an $rz$ space-charge model like spacecharge2Dcircle is used, it is better to distribute the particles equidistantly in $r$ . This implies that particles further off-axis should carry more charge, linear with this distance. Thus each particle should represent $n$ elementary particles as specified by:

$$
n _ {i} = \frac {\mathbf {Q} \sqrt {x _ {i} ^ {2} + y _ {i} ^ {2}}}{\sum_ {i} q _ {i} \sqrt {x _ {i} ^ {2} + y _ {i} ^ {2}}} \tag {4.162}
$$

where $q_{i}$ is the elementary charge of particle $i$ . For a uniform distribution in $x$ of identical particles, the equation reduces to:

$$
n _ {i} = \frac {2 \sqrt {x _ {i} ^ {2} + y _ {i} ^ {2}} \Omega}{N R q} \tag {4.163}
$$

## 4.8.8 Spacecharge2Dline

spacecharge2Dline([precision]);

Calculates 2D space-charge fields using infinitely long line charges [23].

precision Any of "SinglePrecision", "MixedPrecision" or (default) "DoublePrecision". See Table 4-K on page 199 for further information.

The spacecharge2Dline element can be used to provide a quick estimate for space-charge forces in continuous beams or very long bunches. Every particle is represented as a moving line charge, directed in the particle's velocity. Because every particle represents a complete line, the amount of particles needed to obtain correct statistics is much less when compared to the point-to-point calculations in spacecharge3D.

To calculate the fields at the position of particle i, generated by the moving line charge representing particle j, first the distance d between the point i and the line j is calculated by:

$$
\mathbf {d} _ {j i} = \left(\mathbf {r} _ {j} - \mathbf {r} _ {i}\right) - \left[ \left(\mathbf {r} _ {j} - \mathbf {r} _ {i}\right) \cdot \hat {\mathbf {v}} _ {j} \right] \cdot \hat {\mathbf {v}} _ {j} \tag {4.164}
$$

The total charge (Qtot) parameter of setparticles is interpreted as the beam current [A] when spacecharge2Dline is used. Therefore, each particle j represents a current $i_{j}$ [A] and charge density $\lambda_{j}$ [C/m] given respectively by:

$$
i _ {j} = \frac {\mathbf {Q t o t}}{\mathbf {N}}, \lambda_ {j} = \frac {i _ {j}}{v _ {j}} \tag {4.165}
$$

![](images/0f81039648efec7522ac1a682ce7c671474257eb93f12c405c5dcf6def0fc836.jpg)

<details>
<summary>text_image</summary>

Linecharge j
v
r_j - r_i
d
Sample particle i
</details>

The total electromagnetic field, at the position of particle i, is the sum of the contributions of the individual line charges j. The magnetic contribution is due to the current $i_{j}$ , the electrical contribution due to the charge density $\lambda_{j}$ .

$$
\mathbf {E} _ {i} = \sum_ {j \neq i} \frac {i _ {j}}{| v _ {j} |} \frac {1}{2 \pi \varepsilon_ {0} d _ {j i} ^ {2}} \cdot - \mathbf {d} _ {j i}
$$

$$
\mathbf {B} _ {i} = \sum_ {j \neq i} \frac {i _ {j}}{| v _ {j} |} \frac {\mu_ {0}}{2 \pi d _ {j i} ^ {2}} \cdot (\mathbf {d} _ {j i} \times \mathbf {v}) \tag {4.166}
$$

These equations are relativistically correct, even though no Lorentz transformation is applied. The transverse distribution is not restricted in any way.

When setrmacrodist is used, the line charges have a radius R. Within this radius, the equations reduce to:

$$
\mathbf {E} _ {i} = \sum_ {j \neq i} \frac {i _ {j}}{\left| v _ {j} \right|} \frac {1}{2 \pi \varepsilon_ {0} R ^ {2}} \cdot - \mathbf {d} _ {j i}
$$

$$
\mathbf {B} _ {i} = \sum_ {j \neq i} \frac {i _ {j}}{| v _ {j} |} \frac {\mu_ {0}}{2 \pi R ^ {2}} \cdot (\mathbf {d} _ {j i} \times \mathbf {v}) \tag {4.167}
$$

Because every particle represents a line, the simulation must be started with a thin disk of particles. When the longitudinal dimensions of the disk become too large due to energy spread, the accuracy of the model diminishes rapidly.

## 4.8.9 SpacechargeP2Pgpu

spacechargeP2Pgpu(mode, [platform, device], [precision])

Calculates Point-to-Point (P2P) Coulomb interactions on a GPU

(MS-Windows and MacOSX only)

mode Any of "3D", "3Dclassic", "2Dcircle" or "2Dline".

platform GPU platform, default 1.

device GPU device, default 1.

precision Any of "SinglePrecision", "MixedPrecision" or "DoublePrecision".

This element calculates Point-to-Point (P2P) Coulomb interactions on a GPU, where the mode parameter selects the desired P2P equation. The following options for mode are implemented:

<table><tr><td>mode</td><td>Equivalent CPU version</td><td>Description</td></tr><tr><td>&quot;3D&quot;</td><td>spacecharge3D</td><td>3D stochastic Coulomb interactions.</td></tr><tr><td>&quot;3Dclassic&quot;</td><td>spacecharge3Dclassic</td><td>3D stochastic Coulomb interactions for non-relativistic beams.</td></tr><tr><td>&quot;2Dcircle&quot;</td><td>spacecharge2Dcircle</td><td>Spacecharge approximation for cylindrically symmetric beams.</td></tr><tr><td>&quot;2Dline&quot;</td><td>spacecharge2Dline</td><td>Spacecharge approximation for continuous beams.</td></tr></table>

All interaction models are implemented using a brute force $\mathcal{O}(N^{2})$ algorithm. However, this element has significantly better performance compared to the CPU counterparts because of the parallel nature of the GPU architecture. This element also outperforms the $\mathcal{O}(N\log N)$ spacecharge3Dtree element up to a surprisingly large number of particles, i.e. 10k or more, on a dedicated GPU.

Some additional options present in the CPU versions are unavailable because this element primarily focuses on performance, not features. Implementing these additional features would result in conditional branch instructions that would significantly degrade performance. We advise against using this element when tracking a large number of particles while simultaneously using the same GPU for demanding 3D graphics.

If multiple GPUs are present in the system, the optional platform, device parameters must be used to specify the target GPU. If you are not sure what numbers to use, just run GPT with the -v option, try 1, 1 and 1, 2 and 2, 1 and 2, 2, and read the verbose output that states the name of the GPU, and continue from there.

The last optional parameter can be used to force the equations to be evaluated in a specified precision as decribed in Table 4-K on page 199. Please note that almost all GPUs have significantly better single precision performance compared to double precision. This is particularly true for low-end GPUs in consumer laptops where performance can differ by an order of magnitude. Experimenting with "SinglePrecision" and "MixedPrecision" options is typically worth the effort.

The MS-Windows version requires an OpenCL driver to be installed for the target GPU and a fatal error message is printed if such a driver is not present. The MacOSX version makes use of the OS built-in drivers, either targeting a dedicated GPU for Intel machines or using the on-chip GPU of the M1/M2 processors. The latter processors regrettably only support single precision.

## 4.9 Scattering

Despite the name of this section, it contains a description of both boundary and scatter elements. In combination, they can be used to generate particles scattered off a surface, as described in section 1.11. Arbitrary diffraction patterns can be simulated using the scatterbitmap element.

4.9.1 ForwardScatter 215  
4.9.2 CopperScatter 215  
4.9.3 ScatterBitmap 216  
4.9.4 ScatterCone 217  
4.9.5 ScatterIris....218  
4.9.6 ScatterPipe 218  
4.9.7 ScatterPlate 219  
4.9.8 ScatterSphere 220  
4.9.9 ScatterTorus....220

An aspect ratio of 1 is recommended when inspecting scattered trajectories. Without such an aspect-ratio all angles will be deformed, making interpretation much harder.

## 4.9.1 ForwardScatter

forwardscatter(ECS,name,P,[nmin]);

Scatter a particle in the forward direction with probability P.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>name</td><td>Name of the surface.</td></tr><tr><td>P</td><td>Scatter probability.</td></tr><tr><td>nmin</td><td>Minimum nmacro.</td></tr></table>

A specularly reflected macro-particle is generated with the same energy as the incident particle in the forward direction. The new number of elementary particles this macro-particle represent is P\*nmacro. When this P\*nmacro<nmin, the new particle is not generated. Scatter output is written in the outputfile relative to the specified ECS.

One of the applications of the boundary elements is to remove particles using the forwardscatter element with a scattering probability of 0. This is demonstrated in the following example:

forwardscatter("wcs", "I", "remove", 0);

scatteriris("wcs", "z", 1, 0.5, 2) scatter="remove";

## 4.9.2 CopperScatter

copperscatter(ECS, name, nmin, nmax) ;

Scatter a particle from a copper surface.

The copperscatter element uses extrapolated data not yet experimentally confirmed.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>name</td><td>Name of the surface.</td></tr><tr><td>nmin</td><td>Minimum nmacro, typically 1% of the initial nmacro.</td></tr><tr><td>nmax</td><td>Maximum nmacro, typically ignored by setting to 200% of the initial nmacro.</td></tr></table>

The probability for forward scattering is 1/3, the chance for backward is 2/3. The overall reflection chance is the product of the angle of incidence dependence and the dependence on the kinetic energy of the incident particle, as shown in Figure 4-21 and Figure 4-22. This overall reflection chance determines the nmacro of the reflected particle as calculated in forwardscatter. When the product of the scattering probabilities times the nmacro of the incident particle is below nmin, no new particle is generated. The total kinetic energy of the reflected particle varies uniformly between 45% and 95% of the kinetic energy of the incident particle.

![](images/72131052105a040494b84b44bf8541a4d27c91ce4acc3a725c73ddcc03ce4938.jpg)

Figure 4-21: Reflection chance as function of angle of incidence. Zero angle corresponds to normal incidence.  
![](images/e962a9d0cbfb93121720150862e48fbde4885451ba8ed93a21d966e2b9e2abce.jpg)

<details>
<summary>line chart</summary>

| Energy [eV] | Probability |
| ----------- | ----------- |
| 50          | 0.05        |
| 400         | 0.95        |
| 800         | 0.45        |
| 3000        | 0.05        |
</details>

Figure 4-22: Reflection chance as function of incoming kinetic energy.

The simple function for the reflection chance as function of incoming kinetic energy comes from an extrapolation of the data from [24]. Custom scatter routines can be written, as is explained in the Programmer's Reference.

## 4.9.3 ScatterBitmap

scatterbitmap(ECS, name, filename, xres, yres) ;

Scatter a particle with an arbitrary distribution as specified in a bitmap.

ECS Element Coordinate System.

name Name of the surface.

filename Filename of a grayscale bitmap file (.bmp) containing the desired momentum distribution.

xres Normalized x-momentum change per pixel.

yres Normalized y-momentum change per pixel.

When a particle passed through a ‘scatterbitmap’ surface, the normalized horizontal and vertical momenta are changed according to the probability function given in filename. This can be used, for example, to model a diffraction process where the bitmap contains white-values representing the angular probability function for the diffraction process under investigation. In the example below, we use a simple bitmap containing the text ‘test’ in white.

Example: GPT inputfile diffracting a 1x1 mm square input beam off a 'test' bitmap.

1. # setparticles("beam", 10000, me, qe, 0) ;
2.
3. setxdist("beam", "u", 0, 1e-3) ;
4. setydist("beam", "u", 0, 1e-3) ;
5.
6. setGdist("beam", "u", 1.2, 0) ;
7.
8. scatterbitmap("wcs", "I", "diffract", "test.bmp", 0.001, 0.001) ;
9. scatterplate("wcs", "z", 0.01, 1, 1) scatter="diffract" ;
10.
11. tout(0, 1e-9, 0.01e-9) ;
11.

![](images/3028727b2561147fee56a1d25c278fb3202c9c188e227055311d049692dbe005.jpg)

<details>
<summary>scatterplot</summary>

| x [mm] | y [mm] |
| ------ | ------ |
| -3     | 0      |
| -2     | 1      |
| -1     | 0      |
| 0      | 0      |
| 1      | 0      |
| 2      | 0      |
| -7     | 4      |
| -6     | 4      |
| -5     | 4      |
| -4     | 4      |
| -3     | 4      |
| -2     | 4      |
| -1     | 4      |
| 0      | 4      |
| 1      | 4      |
| 2      | 4      |
| 3      | 4      |
| 4      | 4      |
</details>

## 4.9.4 ScatterCone

scattercone(ECS,z1,R1,z2,R2) scatter="sm"; Cone-shaped scattering surface.

![](images/729e03081daa3bd35ebeee6c0c58c70e9c83d71c737ee453c23deea6dd72ba12.jpg)

<details>
<summary>text_image</summary>

Y
X
ECS
Z
R1
R2
Z1
ECS Z2
Z
</details>

ECS Element Coordinate System.

z1 z-position [m] of radius R1.

R1 Radius [m] of cone at z=z1 position.

z2 z-position [m] of radius R2.

R2 Radius [m] of cone at z=z2 position.

sm Scatter model to be used.

New particles are generated when an incident particle passes through the infinitely thin cone surface. The particles are scattered according to the scattering model.

The equation for the cone boundary is given by:

$$
x ^ {2} + y ^ {2} - \left(\mathbf {R 1} + \frac {\mathbf {R 2} - \mathbf {R 1}}{\mathbf {z 2} - \mathbf {z 1}} (z - \mathbf {z 1})\right) ^ {2} = 0 \tag {4.168}
$$

Example: GPT inputfile with cone surface, 50% forward scattering probability. Plot zx.

1. # Demonstration inputfile for cone scattering element  
2. setstartline("beam", 50, -2.5, 0, 0, 2.5, 0, 0, 0, 0, 1);  
3.  
4. forwardscatter("wcs", "I", "scat", 0.5);  
5. scattercone("wcs", "I", 1, 0.5, 2.0, 1.5) scatter="scat";  
6.  
7. tout(0, 6/c, 0.06/c);

## 4.9.5 ScatterIris

scatteriris(ECS,Rin, Rout) scatter="sm";

Iris- or disk-shaped scattering surface.

![](images/81b444be0c93e639975f640bcbdb6b540d212422159493b95c5064654bff2c4a.jpg)

<details>
<summary>text_image</summary>

Y
X
Rout ECS
Z
Rin
Y
X
Rout ECS
Z
Rin
</details>

ECS Element coordinate system.

Rin Inner radius [m] of disk.

Rout Outer radius [m] of disk.

sm Scatter model to be used.

New particles are generated when an incident particle passes through the infinitely thin plate surface around the opening. The particles are scattered according to the scattering model. The normal of the disk is the z-axis.

The description of the plate boundary is given by:

z=0 if r > Rin and r < Rout

Example: GPT inputfile with iris surface, particles are removed. Plot zx.

1. # Demonstration inputfile for iris scattering element

2. setstartline("beam", 50, -2.5, 0, 0, 2.5, 0, 0, 0, 0, 1);

3.

4. forwardscatter("wcs", "I", "remove", 0);

5. scatteriris("wcs", "z", 1, 0.5, 2) scatter="remove";

6.

7. tout(0, 4/c, 0.04/c);

5.

## 4.9.6 ScatterPipe

scatterpipe(ECS,z1,z2,R) scatter="sm";

Pipe-shaped scattering surface.

![](images/6b8d301424c51cc3dfc9d7028db3297a5b937bd6682dbcfbd35a418fa3392c9e.jpg)

<details>
<summary>text_image</summary>

R
Y
X
ECS
Z
Z1 ECS Z2 Z
</details>

ECS Element Coordinate System.

z1 z-position [m] where the pipe begins.

z2 z-position [m] where the pipe ends.

R Radius [m] of pipe.

sm Scatter model to be used.

New particles are generated when an incident particle passes through the infinitely thin pipe surface. The particles are scattered according to the scattering model.

The description of the cone boundary is given by:

$$
x ^ {2} + y ^ {2} - \mathbf {R} ^ {2} = 0 \tag {4.169}
$$

Example: GPT inputfile with pipe surface, 50% scattering probability. Plot xy.

1. # Demonstration inputfile for pipe scattering element  
2. setstartline("beam", 50, -2, 2, 0, 2, 2, 0, 0, -1, 0);  
3.  
4. forwardscatter("wcs", "I", "scat", 0.5);  
5. scatterpipe("wcs", "I", -1, 1, 1) scatter="scat";  
6.  
7. tout(0, 4/c, 0.04/c);

## 4.9.7 ScatterPlate

scatterplate(ECS,a,b) scatter="sm";

Plate-shaped scattering surface.

![](images/f59d3bfb0db1f87c4085ee6ce6126a279aaddeae9966d2c4fbd1b510dbaf3ac4.jpg)

<details>
<summary>text_image</summary>

y
ECS
b
a
b
y
ECS
x
a
</details>

ECS Element Coordinate System.

a Total plate length in x-direction.

b Total plate length in y-direction.

sm Scatter model to be used.

New particles are generated when an incident particle passes through the infinitely thin plate surface. The particles are scattered according to the scattering model. The normal of the plate is the z-axis.

The description of the plate boundary is given by:

$$
z = 0
$$

Example: GPT inputfile with plate surface, particles are removed. Plot xy.

```txt
1. # Demonstration inputfile for plate scattering element
2.
3. setparticles("beam", 1000, me, qe, 0.0);
4. setxdist("beam", "u", 0, 2);
5. setydist("beam", "u", 0, 2);
6. setGdist("beam", "u", 10, 1);
7.
8. forwardscatter("wcs", "I", "remove", 0.0);
9. scatterplate("wcs", "z", 1, 1, 1) scatter="remove";
10.
11. tout(2/c);
```

## 4.9.8 ScatterSphere

scattersphere(ECS,R,[a1,a2]) scatter="sm";

Sphere-shaped scattering surface.

![](images/c5050c97b06c25ca04bcab5c40dcfb658e3b88c863a799d44fc02b894e739ade.jpg)

<details>
<summary>text_image</summary>

α2
α1
ECS
Z
R
α2
α1
ECS
Z
R
</details>

ECS Element Coordinate System.

R Radius of sphere.

a1 Start angle [rad] measured ccw from the z-direction in the zR-plane.

a2 End angle [rad] measured ccw from the z-direction in the zR-plane.

sm Scatter model to be used.

New particles are generated when an incident particle passes through the infinitely thin sphere surface. The particles are scattered according to the scattering model. The symmetry axis of the sphere is the z-axis.

The description of the sphere boundary is given by:

$$
x ^ {2} + y ^ {2} + z ^ {2} - \mathbf {R} ^ {2} = 0 \tag {4.170}
$$

Example: GPT inputfile with sphere surface, 50% scattering probability. Plot zx.

```txt
1. # Demonstration inputfile for an open sphere scatterin
2. setstartline("beam", 50, 2, 0, -2, 2, 0, 2, -1, 0, 0);
3.
4. forwardscatter("wcs", "I", "scat", 0.5);
5. scattersphere("wcs", "I", 1, pi/2, pi) scatter="scat";
6.
7. tout(0, 4/c, 0.04/c);
```

## 4.9.9 ScatterTorus

scattertorus(ECS, Rout, Rin, [a1, a2]) scatter="sm";

Torus-shaped scattering surface.

![](images/c3e98eaec05f69d37ea06281e5984dd73e7e17f5a6236b6a7f6c6c02be0304c1.jpg)

<details>
<summary>text_image</summary>

Technical diagram showing two 3D toroidal cross-sections with labeled axes (X, Y, Z) and directional arrows (α1, α2, Rout, Rin)
</details>

ECS Element Coordinate System.

Rout Outer radius [m] of torus.

Rin Inner radius [m] of torus.

a1 Start angle [rad] measured ccw from the z-direction in the zr-plane.

a2 End angle [rad] measured ccw from the z-direction in the zr-plane.

sm Scatter model to be used.

New particles are generated when an incident particle passes through the infinitely thin torus surface. The particles are scattered according to the scattering model.

The description of the torus boundary is given by:

$$
a ^ {4} - 2 a ^ {2} (x ^ {2} + y ^ {2} - z ^ {2} + b ^ {2}) + (x ^ {2} + y ^ {2} + z ^ {2} - b ^ {2}) ^ {2} = 0 \tag {4.171}
$$

where $a$ is the outer radius and $b$ is the inner radius of the torus.

Example: GPT inputfile with torus surface, 50% scattering probability. Plot zx.

1. # Demonstration inputfile for torus scattering element  
2. setstartline("beam", 50, 3, 0, -2, 3, 0, 2, -1, 0, 0);  
3.  
4. forwardscatter("wcs", "I", "scat", 0.5);  
5. scattertorus("wcs", "I", 1.1, 1.0, 0, pi/2) scatter="scat";  
6.  
7. tout(0, 4/c, 0.04/c);

## 4.10 Remove particles

The elements listed in this section remove particles when inside a specific volume. No scattered particles are generated.

4.10.1 Aperture 222  
4.10.2 Gminmax 222  
4.10.3 Multislit 223  
4.10.4 Rmax....223  
4.10.5 StdXYZmax 223  
4.10.6 XYmax 224  
4.10.7 Zminmax....224

An alternative to these elements is to use the boundary elements of section 4.9 to define a boundary and use forwardscatter with a probability of 0 to remove the particle without generating a scattered particle.

## 4.10.1 Aperture

aperture(ECS, radius | rx, ry | filename.bmp, [xres, yres] );

Models an infinitely thin circular, elliptical or custom shaped aperture.

<table><tr><td>ECS</td><td>Element Coordinate System where the z=0 plane defines the plane of the aperture.</td></tr><tr><td>radius</td><td>Radius of the aperture [m].</td></tr><tr><td>rx</td><td>Ellipse size in x-direction [m].</td></tr><tr><td>ry</td><td>Ellipse size in y-direction [m].</td></tr><tr><td>filename.bmp</td><td>Filename of the grayscale bitmap defining the shape of the aperture.</td></tr><tr><td>xres</td><td>Optional pixel size in x-direction [m].</td></tr><tr><td>yres</td><td>Optional pixel size in y-direction [m].</td></tr></table>

This element models an infinitely thin aperture at the z=0 plane of the specified Element Coordinate System (ECS). The key feature of the aperture element is its precision: All particle coordinates are polynomially interpolated to the z=0 plane, analogously to the screen command. Particles that do not pass the specified aperture shape are removed at the end of the timestep $^{12}$ . The shape of the aperture can be either a circle, an ellipse, or a custom shape defined as a grayscale bitmap.

A circular aperture is specified by its radius whereas an elliptical aperture is specified by the 'radius' in the x- and y-direction using the rx and ry parameters respectively. An ellipse that is not aligned with the x- and y-axis can be constructed by rotating the ECS about the z-axis. For example:

aperture("wcs", "zZ", 1, 45/deg, 1e3, 2e3);

creates an elliptical aperture at the z=1 m plane that is rotated by 45 degrees having primary axis of 1 and 2 mm in length.

Arbitrary aperture shapes can be modelled by providing the filename of a grayscale bitmap. This bitmap is interpreted such that particles passing through white pixels are allowed to pass whereas particles passing through black pixels will be removed. The bitmap itself must be a 256-color grayscale bitmap in MS-Windows format. If desired, the pixel size can be adjusted using the optional xres and yres parameters. Please note that these parameters define the size of an individual pixel in units of meters, i.e. not the size of the entire bitmap and neither the number of pixels per meter. When xres and yres are not specified, the dpi setting specified in the bitmap file is used.

## 4.10.2 Gminmax

Gminmax (ECS, L, Gmin, Gmax) ;

Removes all particles with a Lorentz factor outside the specified range.

ECS

Element Coordinate System.

<table><tr><td>L</td><td>Length of the element [m].</td></tr><tr><td>Gmin</td><td>Minimum Lorentz factor.</td></tr><tr><td>Gmax</td><td>Maximum Lorentz factor.</td></tr></table>

This element is only active when $|z| < \frac{1}{2}\mathbf{L}$ . In that range, it removes all particles with a Lorentz factor outside the range bracketed by the specified Gmin and Gmax.

## 4.10.3 Multislit

multislit(ECS,a,b,L,d,N) ;

Removes a particle if it does not pass through an opening of a multiple slit.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>a</td><td>Width of a slit opening [m] (in x-direction).</td></tr><tr><td>b</td><td>Height of a slit opening [m] (in y-direction).</td></tr><tr><td>L</td><td>Length of the element [m] (in z-direction).</td></tr><tr><td>d</td><td>Distance between the centers of two slit openings [m].</td></tr><tr><td>N</td><td>Number of slits.</td></tr></table>

This element simulates a multiple slit. The particles can only pass through the openings of the slit, all other particles are removed if $|z| < \frac{1}{2}\mathbf{L}$ . This element is local.

## 4.10.4 Rmax

rmax(ECS,R,[L]);

Removes a particle when it is too far from the axis.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>R</td><td>Maximum radius [m].</td></tr><tr><td>L</td><td>Length of the element [m]. If not specified,  $\infty$  is assumed.</td></tr></table>

The particle is removed when: $x^{2} + y^{2} > \mathbb{R}^{2}$ and $|z| < \frac{1}{2}\mathbf{L}$ .

Although $\mathbf{L}$ can be specified, this element is global.

## 4.10.5 StdXYZmax

stdxyzmax(Nstdx,Nstdy,Nstdz);

Removes particles too far off the center of the bunch.

<table><tr><td>Nstdx</td><td>Allowed number of standard deviations in x. Ignored when zero.</td></tr><tr><td>Nstdy</td><td>Allowed number of standard deviations in y. Ignored when zero.</td></tr><tr><td>Nstdz</td><td>Allowed number of standard deviations in z. Ignored when zero.</td></tr></table>

Every particle located at least Nstdx, Nstdy or Nstdz standard deviations away from the average x-, y- or z-coordinate of the bunch is removed.

This element is intended to ‘clean up’ the simulation by removing all outliers, all the particles located too far from the center of the bunch. This can be used to solve the following problems:

- Outliers can affect the GDFA data analysis routines and cause unrealistic values for bunch length, energy spread etc.  
- Outliers can significantly increase the simulation time for a variety of reasons.

Typical values for Nstdx, Nstdy and Nstdz are between 4 and 6.

Particle $i$ is removed if one of the following conditions is true:

$$
\mathbf {N} \mathbf {s t d x} \neq 0 \land (x _ {i} <   \bar {x} - \mathbf {N} \mathbf {s t d x} \operatorname{stdx} \lor x _ {i} > \bar {x} + \mathbf {N} \mathbf {s t d x} \operatorname{stdx})
$$

$$
\mathbf {N} \text {stdy} \neq 0 \wedge (y _ {i} <   \bar {y} - \mathbf {N} \text {stdy} \text {stdy} \vee y _ {i} > \bar {y} + \mathbf {N} \text {stdy} \text {stdy}) \tag {4.172}
$$

$$
\mathbf {N} \text {stdz} \neq 0 \wedge (z _ {i} <   \bar {z} - \mathbf {N} \text {stdz} \text {stdz} \vee z _ {i} > \bar {z} + \mathbf {N} \text {stdz} \text {stdz})
$$

where

$$
\mathrm{stdx} = \sqrt {\overline {{(x - \bar {x}) ^ {2}}}}
$$

$$
\operatorname{stdy} = \sqrt {\overline {{(y - \bar {y}) ^ {2}}}} \tag {4.173}
$$

$$
\mathrm{stdz} = \sqrt {\overline {{(z - \bar {z}) ^ {2}}}}
$$

## 4.10.6 XYmax

xymax(ECS, a, b, [L]);

Removes a particle when it is too far from the axis.

ECS Element Coordinate System.

a Maximum x-deviation [m].

b Maximum y-deviation [m].

L Length of the element [m]. If not specified, $\infty$ is assumed.

The particle is removed when: $|x| > \frac{1}{2} a$ or $|y| > \frac{1}{2} b$ if $|z| < \frac{1}{2} L$

Although $\mathbf{L}$ can be specified, this element is global.

## 4.10.7 Zminmax

zminmax(ECS, zmin, zmax) ;

Removes all particles in front of zmin or behind zmax.

ECS Element Coordinate System.

zmin Minimum z-coordinate [m].

zmax Maximum z-coordinate [m].

The particle is removed when $z < \mathbf{zmin}$ or $z > \mathbf{zmax}$ .

## 4.11 Miscellaneous

This section contains all built-in elements not easily placed in any of the other categories.

4.11.1 CCS....225  
4.11.2 CCSflip 225  
4.11.3 Collision 225  
4.11.4 Drift 226  
4.11.5 Gravity 226  
4.11.6 Overlaptest....226  
4.11.7 Randomize....226  
4.11.8 Run 227  
4.11.9 SetRlimit 227  
4.11.10 Viscosity 227

## 4.11.1 CCS

ccs (ECS, CCSname) ;

Defines a Custom Coordinate System.

ECS The coordinate system transform.

CCSname The name of the Custom Coordinate System.

See section 1.4.3 for the description of Custom Coordinate Systems.

## 4.11.2 CCSflip

ccsflip(ECS, CCSname) ;

Refer all particles to another axis.

ECS The coordinate system transform.

CCSname The name of the Custom Coordinate System to transfer the particle to.

All particle coordinates are referred to the axis named CCSname when z>0 in the specified ECS.

See section 1.4.3 for the description of Custom Coordinate Systems.

## 4.11.3 Collision

collision();

Detect particle-particle collisions and start a new ‘combined’ particle.

At the end of every successful timestep collisions between two particles are detected when:

$$
\left| \mathbf {r} _ {i} - \mathbf {r} _ {j} \right| ^ {2} <   R _ {j} ^ {2} \tag {4.174}
$$

When a collision is detected, both particles are removed and a new particle is created. The new position is equal to the mass-weighted average position. The new momentum is the sum of the moments of the initial particles:

$$
\mathbf {r} _ {\mathrm{new}} = \left(n _ {i} m _ {i} \mathbf {r} _ {i} + n _ {j} m _ {j} \mathbf {r} _ {j}\right) / \left(n _ {i} m _ {i} + n _ {j} m _ {j}\right)
$$

$$
\mathbf {p} _ {\text {new}} = \mathbf {p} _ {1} + \mathbf {p} _ {2} \Rightarrow \gamma \beta_ {\text {new}} = \left(n _ {i} m _ {i} \gamma \beta_ {i} + n _ {j} m _ {j} \gamma \beta_ {j}\right) / \left(n _ {i} m _ {i} + n _ {j} m _ {j}\right) \tag {4.175}
$$

The new mass and charge are the sum of the mass and charge of the original particles as given by:

$$
n _ {\mathrm{new}} = n _ {i} + n _ {j}
$$

$$
q _ {\text { new }} = \left(n _ {i} q _ {i} + n _ {j} q _ {j}\right) / n _ {\text { new }} \tag {4.176}
$$

$$
m _ {\mathrm{new}} = \left(n _ {i} m _ {i} + n _ {j} m _ {j}\right) / n _ {\mathrm{new}}
$$

## 4.11.4 Drift

drift(ECS,L,[R]);

Drift section.

ECS Element Coordinate System.

L Length of the drift section [m].

R Radius [m]. When this parameter is specified, the particle is removed when $x^{2} + y^{2} > \mathbf{R}^{2}$ .

This element is ‘active’ when $|z| < \frac{1}{2}L$ . It does nothing except optionally remove a particle when it is too far from the axis. If your set up has large sections without elements it is recommended to use drift. It can speed up calculation time because all the other local elements on the axis don't have to be checked each timestep.

Although this element can be replaced by a rmax, it is recommended to use drift when possible because it is local and therefore faster.

## 4.11.5 Gravity

gravity(gx,gy,gz) ;

Calculates uniform relativistic gravity force

gx Gravitational acceleration $[m/s^{2}]$ in x-direction.

gy Gravitational acceleration $[m/s^{2}]$ in y-direction.

gz Gravitational acceleration $[m/s^{2}]$ in z-direction.

For non-relativistic velocities, the gravitational field is simply given by:

$$
\mathbf {F} = m \mathbf {g} \tag {4.177}
$$

where $\mathbf{g}$ is the gravitational acceleration. For relativistic particles however, the more complicated equation from the general theory of relativity must be used:

$$
\mathbf {F} = \gamma m [ (1 + \boldsymbol {\beta} ^ {2}) \mathbf {g} - (\boldsymbol {\beta} \cdot \mathbf {g}) \boldsymbol {\beta} ] \tag {4.178}
$$

The equation is derived from the relativistic gravity force of a spherically symmetric object with mass M given by:

$$
\mathbf {F} = - G M \frac {E}{c ^ {2}} \frac {(1 + \boldsymbol {\beta} ^ {2}) \mathbf {r} - (\boldsymbol {\beta} \cdot \mathbf {r}) \boldsymbol {\beta}}{| r | ^ {3}} \tag {4.179}
$$

where $G$ is the gravitational constant and $E$ is the particle energy $\gamma mc^2$ . When the particle displacement is much smaller than $r$ , the spherical field can be approximated by a uniform field using $\mathbf{g} = -GM\mathbf{r}/|r|^3$ .

## 4.11.6 Overlaptest

overlaptest();

Tests if local elements overlap on-axis.

As described in section 1.4.1, the GPT kernel does not allow local elements to overlap beyond neighbouring centers. This element can be added to the inputfile to run an on-axis test to see if local elements erroneously overlap. In case of a modeling error, an error with detailed information is printed and GPT does not start tracking.

When GPT is run with the -v option, this element prints the boundaries of all local elements.

## 4.11.7 Randomize

randomize([seed]);

Initialize the GPT random-number generator.

seed Number indicating the starting point in the sequence of random numbers generated by GPT. The system time is used when omitted.

Without randomization, all pseudorandom sequences will reproduce from run to run. Using randomize you can specify a different seed for a different, but reproducing, sequence. When seed is not specified, the system time is used to assure every GPT run uses a different sequence.

When randomize is used in combination with the random-ordering specification ( $\sim$ ) of the initial particle distributions, please make sure it appears before the corresponding set...dist element(s).

## 4.11.8 Run

run(program, [param1, param2, ...]);

Runs an external command.

program Command to be executed.

paramN Optional parameter(s).

Using run, any external program can be executed that doesn't require interactive (keyboard) input. When additional parameters are specified, they are separated by spaces and passed to the program. For example, the following lines will delete the file filename in the current directory.

run("del", "filename"); # Windows

run("rm", "filename"); # Linux

Variables, expressions and the redirection operators ‘<’, ‘|’ and ‘>’ work as usual. For example the following code fragment runs program -2 3.141592653589793 /options and writes the output to the file program.log.

1. a = -2 ;  
2. b = pi ;  
3. run("program ",a,b, "/options", ">program.log")

Obviously, when specific Linux or DOS commands are specified, the GPT inputfile is not portable anymore. Furthermore, only command-line programs are supported by the GPTwin graphical user interface.

## 4.11.9 SetRlimit

setrlimit(resource, soft, hard) ;

Limits the use of system resources.

resource Must be any of: "CORE" (maximum size of the core file [bytes]), "CPU" (Time limit in [s]), "DATA" (maximum size [bytes] of the data segment) or "FSIZE" (largest size [bytes] for any file written).

soft The soft limit for the resource, implemented for the resource "CPU" only.

hard The hard limit for the resource, implemented for all resources.

This element limits the use of system resources, in particular CPU time. It is primarily used to prevent GDFMGO/GDFSOLVE from wasting CPU time on unrealistic input parameters. This element is only implemented for the Linux/Mac version of GPT.

Setting the "CPU" limit instructs GPT to try to finish the current timestep and close all outputfiles after the soft limit is reached. When the hard-limit is reached for any resource, the program is terminated regardless of the state of the outputfile. This may result in corrupt and unreadable outputfiles. The following example sets a soft limit of 1000 and a hard limit of 1200 seconds:

setrlimit("CPU",1000,1200);

The implementation of setrlimit is a 1:1 mapping to the setrlimit function of the underlying operating system. Please consult your system documentation for technical details as they tend to differ slightly.

## 4.11.10 Viscosity

viscosity(eta) ;

Calculates viscosity forces.

eta viscosity [Pa s]: $\eta$ .

This element adds a linear viscosity force as function of particle velocity. The viscosity force acts on all particles and is given by:

$$
\mathbf {F} = - 6 \pi \eta R \boldsymbol {\beta} c \tag {4.180}
$$

The radius of the particles R can be set using the setrmacrodist keyword. Typical eta values are $17.1 \times 10^{-6}$ for air and $1.00 \times 10^{-3}$ for water at standard pressure and room temperature.

## 4.12 Free Electron Laser (FEL), Wakefields, and CSR

This section describes elements for particle-radiation interaction, i.e. the simulation of Free Electron Lasers (FELs), wakefields and Coherent Synchrotron Radiation (CSR) effects.

4.12.1 GLmm 229  
4.12.2 Undueqfo 232  
4.12.3 Unduplan 233  
4.12.4 Wakefield 233

The FEL module allows multi-mode, multi-pass FEL simulations, with emphasis on phase-space evolution of the electron bunch during passage through the undulator. This is an expert element for expert users. If you plan to use GPT for serious design work on FELs, please contact us for additional advice.

The wakefield element calculates the fields of longitudinal and transverse wakefields in a 1D approximation. The wakefunctions are read from an external tabulated file and this file needs to be precomputed using other software. The implementation for the wakefields is not based on a series of kicks, but the wakefields themselves are added to the equations of motion. This is more natural and more accurate in a time-domain code, but please note that the units of the wakes are different compared to most other codes.

The CSR module is a full-featured CSR model based on 1D segmentation of the bunch in 3D space. The fields are directly evaluated from the Liénard–Wiechert potentials, based on the stored history of the bunch. This allows for example for microbunching studies in a series of magnets close together where the entrance and exit effects are crucial.

## 4.12.1 GLmm

GLmm(ECS, wo, Lc, fmin, fmax, Nm, alpha, pmax, lmax) ;

Includes FEL interaction with a combination of longitudinal and transverse Gauss-Laguerre modes.

<table><tr><td>wo</td><td>Waist size [m]</td></tr><tr><td>Lc</td><td>Total length of the element [m]</td></tr><tr><td>fmin</td><td>Minimum frequency [Hz]</td></tr><tr><td>fmax</td><td>Maximum frequency [Hz]</td></tr><tr><td>Nm</td><td>Number of longitudinal modes. The specified number of longitudinal modes must be larger than (fmax-fmin) times the expected pulse duration of the produced radiation. For performance reasons the given number is rounded upwards to the nearest multiple of 16.</td></tr><tr><td>alpha</td><td>Damping [ $s^{-1}$ ]. Must be zero for SASE operation.</td></tr><tr><td>pmax</td><td>Number of radial modes</td></tr><tr><td>lmax</td><td>Number of azimuthal modes</td></tr></table>

The GLmm element models self-consistently the interaction between particles and a radiation pattern consisting of a large number of longitudinal and transverse Gauss-Laguerre modes in free space. Both the effect of the electromagnetic waves on the particle trajectories and the effect of the particles on the wave amplitudes and phases are included in the simulation. This element can be used to simulate Free Electron Lasers (FELs) without waveguides.

Gauss-Laguerre modes are TEM modes that satisfy the paraxial Helmholtz equation. They form a complete orthogonal set, and any radiation pattern where the direction of propagation is close the z-axis can be described as a sum of Gauss-Laguerre modes. All modes are assumed to have a polarization in the x-direction.

## 4.12.1.1 Equations

The orthogonal set of modes used in this element is represented by longitudinal index j, and by two transverse indices p and l. Each mode has a certain shape $\psi_{j,pl}$ and a complex amplitude $A_{j,pl}$ , where the sum of the modes defines the electromagnetic fields as observed by the particles. In this section we first describing the shapes of the individual modes, followed by an explanation of how the amplitudes of all the modes are affected by the particle trajectories.

In order to describe the overall shape of a single mode, we first define the Rayleigh length $z_{R}$ , beam size $w_{j}(z)$ and Gouy phase shift $\phi_{pl}(z)$ as usual as:

$$
z _ {R} = \frac {1}{2} k _ {j} w _ {0} ^ {2}
$$

$$
w _ {j} (z) = w _ {0} \sqrt {1 + (z / z _ {R}) ^ {2}} \tag {4.181}
$$

$$
\phi_ {p l} (z) = N _ {\perp} \tan^ {- 1} (z / z _ {R})
$$

where $N_{\perp} = (|l| + 2p + 1)$ is the transverse order of the mode. The pattern for a single mode $\psi_{j,pl}(x,y,z,t)$ can subsequently be interpreted as the product of a normalization term, a transverse dependency $\mathrm{GL}_{pl}(x,y)$ , and a phase factor given by:

$$
\psi_ {j, p l} (x, y, z, t) = \frac {w _ {0}}{w _ {j} (z)} \mathrm{GL} _ {p l} \left(\frac {x}{w _ {j} (z)}, \frac {y}{w _ {j} (z)}\right) \exp \left(i c k _ {j} t - i k _ {j} z \left(1 + \frac {1}{2} \frac {r ^ {2}}{z ^ {2} + z _ {R} ^ {2}}\right) + i \phi_ {p l} (z)\right) [ 4. 1 8 2 ]
$$

where the normalization $w_{0}/w_{j}(z)$ term ensures that $\iiint\psi_{j,pl}^{2}dxdydz=w_{0}^{2}$ Lc with Lc the length of the element.

For each longitudinal index $j$ , the modes are represented by an entire set of transverse Gauss-Laguerre $(\mathrm{GL}_{pl})$ polynomials. The radial dependence $\mathrm{GL}_{pl}(r)$ of these modes is given by

$$
\mathrm{GL} _ {p l} (r) = \sqrt {\frac {2 p !}{\pi (p + | l |) !}} \left(\sqrt {2} r\right) ^ {| l |} \exp (- r ^ {2}) L _ {p} ^ {| l |} (2 r ^ {2}) \tag {4.183}
$$

where $r = \sqrt{x^{2} + y^{2}}$ and where $L_{p}^{l}(x)$ is the associated Laguerre polynomial. The azimuthal dependence for $\varphi = \tan^{-1}(y/x)$ is by convention defined for negative, zero and positive values of l as:

$$
l <   0 \colon \mathrm{GL} _ {p l} (r, \varphi) = \sqrt {2} \mathrm{GL} _ {p l} (r) \sin (- l \varphi)
$$

$$
l = 0 \text {:} \mathrm{GL} _ {p l} (r, \varphi) = \mathrm{GL} _ {p l} (r) \tag {4.184}
$$

$$
l > 0 \colon \mathrm{GL} _ {p l} (r, \varphi) = \sqrt {2} \mathrm{GL} _ {p l} (r) \cos (l \varphi)
$$

where the normalization is such that $\iint \mathrm{GL}_{pl}(r)\mathrm{GL}_{p'l'}(r)rdr d\varphi = \delta_{pp'}\delta_{ll'}$ .

The zeroth order mode, having p = l = 0, is just a cylindrically symmetric Gaussian given by $\mathrm{GL}_{00}(x, y) = \sqrt{2/\pi} \exp(-x^{2} - y^{2})$ . All other p, l combinations describe increasingly wild transverse shapes of the beam. The first few modes of this orthogonal set are depicted in Figure 4-23 shown below.

![](images/dd6c8dc67e583dc7967318f5281412b8029f65a3c59f58a22d365b883173a402.jpg)

<details>
<summary>heatmap</summary>

| p   | l=-3 | l=-2 | l=-1 | l=0 | l=1 | l=2 | l=3 |
|-----|------|------|------|-----|-----|-----|-----|
| 0   | Green | Red    | Green | Green | Green | Green | Green |
| 1   | Green | Red    | Green | Green | Green | Green | Green |
| 2   | Green | Red    | Green | Green | Green | Green | Green |
| 3   | Green | Red    | Green | Green | Green | Green | Green |
</details>

Figure 4-23: Graphical representation of Gauss-Laguerre modes $\mathrm{GL}_{pl}(r,\varphi)$ with $-3\leq l\leq3$ and $0\leq p\leq3$ .

## 4.12.1.2 Number of modes

The longitudinal wave numbers $k_{j} = \frac{2\pi}{c} f_{j}$ are chosen such that the corresponding frequencies $f_{j}$ are equidistant between the given fmin and fmax in Nm equidistant steps. The total number of longitudinal modes in the given structure is however given by

$$
N _ {/ /} = \frac {2 \mathrm{Lc} (\mathrm{fmax} - \mathrm{fmin})}{c} \tag {4.185}
$$

and this number can be very different from the specified number of longitudinal modes $\mathbf{Nm}$ . Consequently, every mode in the simulation represents $\Delta N$ actual modes where $\Delta N$ is given by the ratio of actual and specified number of modes:

$$
\Delta N = \frac {N _ {/ /}}{\mathbf {N m}} \tag {4.186}
$$

Later we will see that this factor is crucial in the equations, and that it cannot be chosen arbitrarily large. For each longitudinal mode every combination of transverse modes is included having p and $|l|$ below the specified pmax and lmax respectively. This brings the total number of modes to $Nm \cdot pmax \cdot (2\ lmax - 1)$ .

## 4.12.1.3 Electromagnetic fields

The total electromagnetic field of all modes combined is given by:

$$
\mathbf {E} _ {x} (x, y, z, t) = \sum_ {l = - 1 \max + 1} ^ {\text { lmax } - 1} \sum_ {p = 0} ^ {\text { pmax } - 1} \sum_ {j = 1} ^ {\text { Nm }} A _ {j, p l} \psi_ {j, p l} (x, y, z, t) \tag {4.187}
$$

$$
\mathbf {B} _ {y} (x, y, z, t) = \frac {\mathbf {E} _ {x} (x , y , z , t)}{c} \tag {4.188}
$$

where $A_{j,pl}$ represents the complex amplitude of the mode represented by indices j, p and l. These fields are observed by the particles, and energy gain/loss by the particles or any other trajectory displacement due to the fields is automatically included in GPT. The next section describes how the amplitudes for all the modes are calculated.

## 4.12.1.4 Particle wave interaction

Interaction between particles and modes is self-consistently based on conservation of energy: All kinetic energy lost by the particle is gained in field-energy of the mode, and vice versa. A single mode has total stored energy $W_{j,pl}$ given by:

$$
W _ {j, p l} = \frac {1}{2} \iiint \varepsilon_ {0} \mathbf {E} ^ {2} + \frac {1}{\mu_ {0}} \mathbf {B} ^ {2} = A _ {j, p l} ^ {2} \varepsilon_ {0} w _ {0} ^ {2} \mathbf {L c} \tag {4.189}
$$

Each particle i with charge $Q_{i}$ and velocity $v_{i}$ gains kinetic energy with a rate of $dW/dt = Q_{i} v_{i} \cdot E$ where the electric field E is given by [4.187]. Because the GL modes form an orthogonal set, we can apply conservation of energy to each mode individually. This results in the final differential equation for the amplitudes of the modes:

$$
\frac {d A _ {j , p l}}{d t} = - \Delta N \sum_ {i} \frac {Q _ {i}}{2 \varepsilon_ {0} w _ {0} ^ {2} \mathbf {L c}} \mathbf {v} _ {i} \cdot \hat {x} \psi_ {j, p l} (x _ {i}, y _ {i}, z _ {i}, t) - \textbf {a l p h a} A _ {j, p l} \tag {4.190}
$$

where the prefactor $\Delta N$ stems from the fact that every mode in the simulation represents $\Delta N$ actual modes. The damping factor alpha can be used to simulate actual mirrors with finite reflectivity at $z = \pm\frac{1}{2}Lc$ .

For performance reasons it is tempting to set the value for $\mathbf{Nm}$ as low as possible, but please note that this strategy has its limits: With $\Delta N = 1$ there is sufficient numerical precision to model exactly one optical pulse over the entire length of the structure $\mathbf{Lc}$ . Typically, that is massive overkill, and we can safely increase $\Delta N$ by orders of magnitude by significantly reducing $\mathbf{Nm}$ . However, Fourier logic implies that the pulse will start repeating itself $\Delta N$ times over the length $\mathbf{Lc}$ and this goes catastrophically wrong when neighboring pulses start to overlap with our particles. It is the responsibility of the user to make sure that that doesn't happen by choosing $\mathbf{Nm}$ sufficiently large. A good rule of thumb is:

$$
\mathrm{Nm} > (\mathrm{fmax} - \mathrm{fmin}) \Delta t \tag {4.191}
$$

where $\Delta t$ is the expected pulse duration in [s] and where a safety margin of a factor of 2 is typically sufficient.

## 4.12.1.5 Waist size and location

Although the GL modes form a complete set, this is no guarantee that the set converges rapidly. The fact is that the GL set converges very slowly when the waist size is chosen incorrectly. The code prints a warning message when the radiation produced has a relatively large $GL_{10}$ term compared to the $GL_{00}$ term, as this is an indication that the waist has been set incorrectly. There also is a warning message when the location of the waist, being the center of this element, is positioned incorrectly. Both warnings provide suggestions for better values, but these suggestions should not be taken too seriously: They are merely an indication that you should double check the used settings.

## 4.12.1.6 Implementation details

Despite the apparent complexity of equations [4.183] and [4.184], the underlying Gauss-Laguerre modes are in fact simple polynomials in $x$ and $y$ , multiplied by $\mathrm{GL}_{00}(x,y) = \sqrt{2 / \pi}\exp (-x^2 -y^2)$ . They are quickly evaluated using the following recursion relations:

$$
\mathrm{GL} _ {0, l + 1} (r) = \frac {\sqrt {2} r \mathrm{GL} _ {0 , l} (r)}{\sqrt {l + 1}}
$$

$$
\mathrm{GL} _ {p + 1, l} (r) = \frac {(1 + l + 2 p - 2 r ^ {2}) \mathrm{GL} _ {p , l} (r) - \sqrt {p (l + p)} \mathrm{GL} _ {p - 1 , l} (r)}{\sqrt {(1 + p) (1 + l + p)}} \tag {4.192}
$$

Furthermore, the $\sin(l\varphi)$ and $\cos(l\varphi)$ terms in [4.184] and the Gouy phase shift are evaluated using goniometric addition rules. What remains are mostly fully vectorizable fma (fused multiply add) instructions, where the vectorization is over the longitudinal index j. The number of longitudinal modes Nm is rounded up to a multiple of 16 in order to assist the vectorization and to ensure proper memory alignment $^{13}$ .

To increase performance even further, the GLmm element has dedicated routines for a selected number of commonly used pl-combinations including for example all cases having both $p_{max} \leq 4$ and $l_{max} \leq 4$ . These dedicated routines are substantially faster than their generic counterparts because most loop-overhead is eliminated. Dedicated routines also exist for some selected values for either $p_{max}$ or $l_{max}$ . Table 4-L list all special combinations with performance advantages.

Table 4-L: Special implementations for selected combinations of pmax and lmax: Dark blue represents dedicated code for the unique combination of both indices, light blue represents dedicated code for the lowest single index.

<table><tr><td></td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>...</td><td>16</td><td>...</td><td>20</td><td>...</td><td>pmax</td></tr><tr><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>2</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>3</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>4</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>5</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>6</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>7</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>8</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>9</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>10</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>...</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>16</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>...</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>20</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>...</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>lmax</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

## 4.12.2 Undueqfo

undueqfo(ECS, Nu, lamu, Bu, trim1, trim2) ;

Double focusing undulator with equal focusing in $x$ and $y$ .

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>Nu</td><td>Total number of undulator periods.</td></tr><tr><td>lamu</td><td>Undulator period [m]</td></tr><tr><td>Bu</td><td>Undulator field amplitude [T].</td></tr><tr><td>trim1</td><td>First matching coefficient (usually  $\frac{1}{4}$ ).</td></tr><tr><td>trim2</td><td>Second matching coefficient (usually  $\frac{3}{4}$ ).</td></tr></table>

The B field generated by this element is given by:

$$
\mathbf {B} = \mathbf {B u} F _ {s} \left( \begin{array}{c} \sinh \left(\frac {k _ {u}}{\sqrt {2}} x\right) \sinh \left(\frac {k _ {u}}{\sqrt {2}} y\right) \sin (k _ {u} z) \\ \cosh \left(\frac {k _ {u}}{\sqrt {2}} x\right) \cosh \left(\frac {k _ {u}}{\sqrt {2}} y\right) \sin (k _ {u} z) \\ \sqrt {2} \cosh \left(\frac {k _ {u}}{\sqrt {2}} x\right) \sinh \left(\frac {k _ {u}}{\sqrt {2}} y\right) \cos (k _ {u} z) \end{array} \right) \tag {4.193}
$$

where $k_{u}=\frac{2\pi}{1amu}$ and $F_{s}=trim1,trim2,1,1,\ldots,1,1,trim2,trim1$ for each half undulator period.

To import realistic undulator fields, please see the MAP3D\_B element.

## 4.12.3 Unduplan

unduplan(ECS, Nu, lamu, Bu, trim1, trim2) ;

Planar undulator.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>Nu</td><td>Total number of undulator periods.</td></tr><tr><td>lamu</td><td>Undulator period [m].</td></tr><tr><td>Bu</td><td>Undulator field amplitude [T].</td></tr><tr><td>trim1</td><td>First matching coefficient (usually  $\frac{1}{4}$ ).</td></tr><tr><td>trim2</td><td>Second matching coefficient (usually  $\frac{3}{4}$ ).</td></tr></table>

The B field generated by this element is given by:

$$
\mathbf {B} = \mathbf {B u} F _ {s} \left( \begin{array}{c} 0 \\ \cosh (k _ {u} y) \sin (k _ {u} z) \\ \sinh (k _ {u} y) \cos (k _ {u} z) \end{array} \right) \tag {[4.194]}
$$

where $k_{u} = \frac{2\pi}{1\mathrm{amu}}$ and $\mathrm{F_s}$ is the shaping function for the first and the last half undulator period.

The dimensionless undulator strength K can be obtained using:

$$
K = \left| \frac {q \textbf {B u l a m u}}{\sqrt {8} \pi m c} \right| \tag {4.195}
$$

To import realistic undulator fields, please see the MAP3D\_B element.

## 4.12.4 Wakefield

wakefield(ECS,L,b1,wakefile.gdf,z,Wx,Wy,Wz,[options,...]);

Include 1D longitudinal and/or transverse wakefield(s)

<table><tr><td>ECS</td><td>Element coordinate system.</td></tr><tr><td>L</td><td>Length of element [m]</td></tr><tr><td>b1</td><td>Fringe parameter  $[m^{-1}]$ </td></tr><tr><td>wakefile.gdf</td><td>Filename containing the wake potentials</td></tr><tr><td>z</td><td>Name of the column containing the lag [m]. All coordinates must be positive.</td></tr><tr><td>Wx</td><td>Name of the column containing the transverse x-wake  $[V/C/m^{2}]$ . Can be en empty string.</td></tr><tr><td>Wy</td><td>Name of the column containing the transverse y-wake  $[V/C/m^{2}]$ . Can be an empty string.</td></tr><tr><td>Wz</td><td>Name of the column containing the longitudinal wake  $[V/C/m]$ . Can be an empty string.</td></tr><tr><td>options</td><td>A list of further options that affect the model, see below.</td></tr></table>

This element includes 1D transverse and longitudinal wakefields in the range $-L / 2 < z < L / 2$ . The wakes are a convolution of the 1D current profile of the bunch with the specified wake function(s). The fields are defined by:

$$
\begin{array}{l} E _ {x} (z) = A (z) \int_ {z ^ {\prime} = z} ^ {\infty} B (z ^ {\prime}) I (z ^ {\prime}) W _ {x} (z ^ {\prime} - z) \bar {x} (z ^ {\prime}) d z ^ {\prime} \\ E _ {y} (z) = A (z) \int_ {z ^ {\prime} = z} ^ {\infty} B (z ^ {\prime}) I (z ^ {\prime}) W _ {y} (z ^ {\prime} - z) \bar {y} (z ^ {\prime}) d z ^ {\prime} \tag {4.196} \\ E _ {z} (z) = A (z) \int_ {z ^ {\prime} = z} ^ {\infty} B (z ^ {\prime}) I (z ^ {\prime}) W _ {z} (z ^ {\prime} - z ^ {\prime}) d z ^ {\prime} \\ \end{array}
$$

where a 1D longitudinal segmentation of the beam is used to estimate the line-current $I(z)$ and the average transverse positions $\bar{x}(z)$ and $\bar{x}(z)$ . The additional shape functions $A(z)$ and $B(z')$ are described below.

Wakefields can be interpreted as upstream particles emitting a wake that is subsequently received by the downstream particles. The wake functions $W_{x}(z)$ , $W_{y}(z)$ and $W_{z}(z)$ define the amount of interaction as function of the distance between the emitting and receiving particles. All wakefields scale linearly with the amount of charge of the emitting particles, and the transverse wakes also scale linearly with the transverse offset of the receiving particles.

The $A(z)$ function describes the $z$ -range for the receiving particles, and this range coincides with the location of this element: The function $A(z)$ is unity in range $-L/2 < z < L/2$ and zero elsewhere, where for performance reasons a smooth transition region must be specified by the b1 parameter. The exact equation for $A(z)$ is an Enge function given by:

$$
A (z) = \frac {1}{1 + e ^ {b 1 (- z - L / 2)}} + \frac {1}{e ^ {b 1 (+ z - L / 2)}} - 1 \tag {4.197}
$$

where we note that the dimensions of $\mathbf{b1}$ are inverse meter and where $\int_{-\infty}^{\infty} A(z) dz = L$ .

Default $B(z) = 1$ and this implies that emitting particles can contribute to the wake even if they are outside the boundaries of this element. When this is not desired, the "LimitZemission" option can be used to limit the range of emission to the same range as the location of this element, including the transition region. Setting this option implies $B(z) = A(z)$ .

The segments of the 1D profile are calculated using anisotropic meshing analogous to the spacecharege3Dmesh and CSR1D models: Smaller segments are created at higher line charge density, but such that low charge regions will not result in excessively large segments. The wake function(s) are user defined in the file wakefields.gdf, tabulated using the z, wx, wy and wz columns. If one of these columns is not present, or not desired, an empty string must be specified.

Please note that the convolution is over the longitudinal coordinate, and the column specifying the lag behind the test-particle must be given in units of meters, not seconds. This matches a time-domain simulation code such as GPT, but it is not following the usual convention for how wakes are specified. Another difference with some codes is that GPT calculates fields over the entire element, not an integrated effect at the very end. To aid debugging wakefields, the normal time output of GPT can be used to plot these fields.

The code is implemented using a combination of openMP and MPI and performs well on both multi-core and/or multi-node machines. Further options to affect the meshing and to adjust the fields are given below.

<table><tr><td>Option</td><td>Default</td><td>Description</td></tr><tr><td>&quot;MeshNfac&quot;,Nfac</td><td>1</td><td rowspan="2">The total number of segments  $N_{seg}$  in the 1D profile is given by the equation  $N_{segs}=Nfac * N^{Npow}$  where  $N$  is the total number of particles.</td></tr><tr><td>&quot;MeshNpow&quot;,Npow</td><td>0.5</td></tr><tr><td>&quot;MeshAdapt&quot;,adapt</td><td>0.5</td><td>The length of the 1D-segments is adjusted to 1D line charge density raised to the power adapt. Consequently, setting adapt to 0 creates segments of equal length while a value of 1 gives segments that are two times longer when the current is half.</td></tr><tr><td>&quot;FieldFactorWx&quot;,fac</td><td>1</td><td>Multiply transverse x-wakes by fac</td></tr><tr><td>&quot;FieldFactorWy&quot;,fac</td><td>1</td><td>Multiply transverse y-wakes by fac</td></tr><tr><td>&quot;FieldFactorWz&quot;,fac</td><td>1</td><td>Multiply longitudinal wakes by fac</td></tr><tr><td>&quot;Gminmax&quot;,Gmin,Gmax</td><td>1, $\infty$ </td><td>Only consider emitting particle having a Lorentz factor between Gmin and Gmax.</td></tr><tr><td>&quot;LimitZemission&quot;</td><td>false</td><td>Only consider emitting particles that are within the range of this element.</td></tr></table>

## 4.12.4.1 Example

Below is an example, admittedly a bit fabricated, to visualize the effect of the overall length of the structure. We show the effect of a longitudinal wake with exponential decay on a Gaussian bunch, where the bunch is in the center of the structure at z=1 m. The decay of the wake is of the order of the length of the structure, and so is the bunchlength. This leads to the following inputfile:

1. # Set particles  
2. setparticles("beam",10000,me,qe,-1);  
3. setzdist("beam", "g", 1, .3, 3, 3);  
4.  
5. # Wakefield  
6. wakefield("wcs", "z", 1, L, 50, "testwaves.gdf", "z", "", "", "Wz");  
7.  
8. # Output  
9. tout(0) ;

The results for L=1 and L=10 m are shown below. Due to the nature of wakefields, the maximum field amplitude trails behind the peak in line density at z=1 m. However, the shorter structure reduces the interaction with the front and back of the bunch is two ways: Firstly, particles upstream the end of the structure have reduced interaction, leading to a lower overall field amplitude. Secondly, particles downstream the end of the structure observe lower fields. These are two different effects, causes by the two different A(z) expressions in the field equations.

![](images/60e8b6db23f2551dc6ca3325f023576a3bee45939b736637e5522aaec327d478.jpg)

<details>
<summary>line chart</summary>

| z [m] | Wz [V/C/m] |
|-------|------------|
| 0.0   | 1.0        |
| 0.2   | 0.7        |
| 0.4   | 0.5        |
| 0.6   | 0.3        |
| 0.8   | 0.2        |
| 1.0   | 0.1        |
| 1.2   | 0.05       |
| 1.4   | 0.0        |
</details>

![](images/7d8e2d16184ea1c7d4c2dc6db8505d00cc6dacb47e1895eef7095ad7009b738b.jpg)

<details>
<summary>line chart</summary>

| z [m] | fEz [V/m] |
|-------|-----------|
| 0.2   | -0.15     |
| 0.4   | -0.35     |
| 0.6   | -0.40     |
| 0.8   | -0.40     |
| 1.0   | -0.35     |
| 1.2   | -0.20     |
| 1.4   | -0.05     |
| 1.6   | 0.00      |
| 1.8   | 0.00      |
</details>

Left: Longitudial wake with exponential decay, read using an ASCII table and converted to GDF using GDF2A. Right: Longitudinal electric field of a Gaussian test-bunch, centered at z=1 m with $\sigma=0.3$ m. The two different lines represent a structure with an overall length of 1 and 10 meter.

## 4.13 Obsolete elements

This section contains variables and elements maintained for backward compatibility. Please use the indicated alternatives when creating a new GPT inputfile.

4.13.1 Bend....236  
4.13.2 Bz....236  
4.13.3 Ezcell 237  
4.13.4 Gauss00mf 238  
4.13.5 m....240  
4.13.6 q....240  
4.13.7 SetXYdistbmp 241  
4.13.8 SetCathode 241  
4.13.9 Setrmacro 242  
4.13.10 StartCathode 242  
4.13.11 Start 243  
4.13.12 Startcyl....244  
4.13.13 Startgrid 245  
4.13.14 Startpar 245  
4.13.15 StartpGB 246

## 4.13.1 Bend

bend(fromCCS,toCCS,R,Bfield);

Bending magnet.

Obsolete element, please use sectormagnet instead.

![](images/c91cf4e18885e9a5c853b4c4c9f524d220f259bd9118f35602cdffd3be21c783.jpg)

<details>
<summary>text_image</summary>

From-axis
R
To-axis
From-axis
R
To-axis
</details>

fromCCS Name of the CCS the particles start on.

toCCS Name of the CCS the particles are bended to.

R Radius of the bend [m].

Bfield B field in the bending magnet [T]. Normally this is $\pm mc\gamma\beta/qR$ .

This element is an idealized bending magnet with a B field perpendicular to the z-directions of both the fromCCS and toCCS. The geometry is that of a wedge with the two straight sides perpendicular to the z-directions of the axes. When the axes do not intersect or when they are parallel, this element can not be used.

We define d and e as the z-directions and C as the intersection of the fromCCS and toCCS. The B field generated by this element $^{14}$ is given by:

$$
\mathbf {B} = \left\{ \begin{array}{l l} \mathbf {B f i e l d} \frac {\mathbf {d} \times \mathbf {e}}{| \mathbf {d} \times \mathbf {e} |} & \text { if } \mathbf {r} \cdot \mathbf {d} - \mathbf {C} \cdot \mathbf {d} > - \frac {| \mathbf {d} \times \mathbf {e} |}{1 + \mathbf {d} \cdot \mathbf {e}} \mathbf {R} \text { and } \mathbf {r} \cdot \mathbf {e} - \mathbf {C} \cdot \mathbf {e} > - \frac {| \mathbf {d} \times \mathbf {e} |}{1 + \mathbf {d} \cdot \mathbf {e}} \mathbf {R} \\ 0 & \text { otherwise } \end{array} \right. \tag {4.198}
$$

In other words: It is the CCS specification that defines the geometry of the magnet, not the magnetic field.

## 4.13.2 Bz

bz (ECS, filename, I) ;

Axial global Bz-field.

Obsolete element: Please use map1D\_B instead.

ECS Element Coordinate System.

filename File with $B_{z}$ samples of the B field along the z-axis in [T]. The file must have the following layout:

<table><tr><td colspan="2"># Comment</td><td>Optional</td></tr><tr><td colspan="2">N</td><td>Number of given Bz samples</td></tr><tr><td> $\mathbf{z}_{1}$ </td><td> $\mathbf{Bz}_{1}$ </td><td>z: z positions of samples</td></tr><tr><td> $\mathbf{z}_{2}$ </td><td> $\mathbf{Bz}_{2}$ </td><td>Bz: B field in z direction at (0,0,z)</td></tr><tr><td> $\mathbf{z}_{3}$ </td><td> $\mathbf{Bz}_{3}$ </td><td></td></tr><tr><td> $\vdots$ </td><td> $\vdots$ </td><td></td></tr><tr><td> $\mathbf{z}_{\mathrm {N}}$ </td><td> $\mathbf{Bz}_{\mathrm {N}}$ </td><td></td></tr></table>

I Multiplication factor for B.

The $B_{z}$ samples along the z-axis are specified in an external file. The B field generated by this element is given by:

$$
\mathbf {B} = \mathbf {I} \left(- \frac {x}{2} \frac {d B _ {z}}{d z}, - \frac {y}{2} \frac {d B _ {z}}{d z}, B _ {z}\right) \tag {4.199}
$$

These fields are only correct near the z-axis of the element. A so-called ‘natural cubic spline’ is calculated from the given $(z,Bz)$ points. It is recommended to specify more points at positions where the first derivative fluctuates significantly.

## 4.13.3 Ezcell

ezcell(ECS, filename, Ezef, phi, w) ;

Standing wave resonant cavity.

Obsolete element: Please use map1D\_TM instead.

ECS Element Coordinate System.

filename File with $E_{z}$ samples of the E field along the z-axis. The file must have the following layout:

<table><tr><td colspan="2"># Comment</td><td>Optional</td></tr><tr><td colspan="2">N</td><td>Number of given Ez samples</td></tr><tr><td> $\mathbf{z}_{1}$ </td><td> $\mathbf{E}\mathbf{z}_{1}$ </td><td>z: z-positions of samples</td></tr><tr><td> $\mathbf{z}_{2}$ </td><td> $\mathbf{E}\mathbf{z}_{2}$ </td><td>Ez: E field in z-direction at (0,0,z)</td></tr><tr><td> $\mathbf{z}_{3}$ </td><td> $\mathbf{E}\mathbf{z}_{3}$ </td><td></td></tr><tr><td> $\vdots$ </td><td> $\vdots$ </td><td></td></tr><tr><td> $\mathbf{z}_{\mathrm{N}}$ </td><td> $\mathbf{E}\mathbf{z}_{\mathrm{N}}$ </td><td></td></tr></table>

Ezef Multiplication factor.

phi Phase factor: $\varphi$ in radians.

w Angular frequency: $\omega$ in $[s^{-1}]$ .

This element can be used to simulate a standing wave resonant cavity where the actual $E_z$ field is known. It has been designed to simulate a single-cell prebuncher.

The fields generated by this element in cylindrical coordinates are given by:

$$
E _ {z} = \mathbf {E z E z e f} \cos (\omega t + \varphi)
$$

$$
E _ {r} = - \frac {r}{2} \frac {d \mathbf {E z}}{d z} \mathbf {E z e f} \cos (\omega t + \varphi) \tag {4.200}
$$

$$
B _ {\varphi} = \frac {r \omega \mathbf {E z}}{2 c ^ {2}} \mathbf {E z e f} \sin (\omega t + \varphi)
$$

The fields are only correct near the z-axis of the element. A so-called ‘natural cubic spline’ is calculated from the given $(\mathbf{z},\mathbf{E}\mathbf{z})$ points. It is recommended to specify more points at the positions where the first derivative fluctuates significantly.

Combining the Maxwell equations in vacuum $\nabla \times E = -\partial B/\partial t$ and $\nabla \times B = \mu_{0}\varepsilon_{0} \partial E/\partial t$ imposes the following restriction on the sampled electric field profile on axis: $\omega^{2}Ez + c^{2}Ez'' = 0$ . Previous implementations of ezcell used the second derivative to obtain the $B_{\varphi}$ field, producing less accurate results.

## 4.13.4 Gauss00mf

gauss00mf(ECS, w0, L, fmin, fmax, Nm, Ain, dz, alpha, LVset);

Multiple first order Gaussian modes in free space.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>w0</td><td>Radius of waist [m].</td></tr><tr><td>L</td><td>Total cavity length [m].</td></tr><tr><td>fmin</td><td>Minimum frequency [Hz].</td></tr><tr><td>fmax</td><td>Maximum frequency [Hz].</td></tr><tr><td>Nm</td><td>Number of modes to be included in the simulation.</td></tr><tr><td>Ain</td><td>Initial field amplitude [V/m] for all modes.</td></tr><tr><td>dz</td><td>Initial translation of center pulse [m].</td></tr><tr><td>alpha</td><td>Damping [ $s^{-1}$ ].</td></tr><tr><td>LVset</td><td>Name of the set containing ‘Litvinenko’ particles. To disable this option, an empty string &quot;&quot; must be specified.</td></tr></table>

The gauss00mf element of GPT models a radiation pattern consisting of a (large) number of first-order Gaussian waves propagating in free space $[25]$ . Both the effect of the waves on the particle trajectories and the effect of the particles on the wave amplitudes and phases are included.

There is a separate GPT version that includes an updated version of this element including transverse modes and MPI capabilities. Please contact us for details.

## 4.13.4.1 Equations

The Gaussian waves included in the simulation are all assumed to have a polarization in the x-direction. The total electromagnetic fields of all modes $j$ , each with amplitude $A_{j}$ and phase $\varphi_{j}$ , is then given by:

$$
\begin{array}{l} E _ {x} = \sum_ {j} A _ {j} \frac {w _ {0}}{w _ {j} (z)} e ^ {- \frac {r ^ {2}}{w _ {j} ^ {2} (z)}} \cos \left(\omega_ {j} t - k _ {j} z - \frac {k _ {j} r ^ {2} z}{2 \left(z ^ {2} + z _ {0 , j} ^ {2}\right)} + \arctan \left(\frac {z}{z _ {0 , j}}\right) + \varphi_ {j}\right) \\ B _ {y} = E _ {x} / c \end{array} \tag {4.201}
$$

where

$$
w _ {j} (z) = w _ {0} \sqrt {1 + z ^ {2} / z _ {0 , j} ^ {2}}
$$

$$
z _ {0, j} = \frac {1}{2} k _ {j} w _ {0} ^ {2}
$$

$$
\omega_ {j} = k _ {j} c \tag {4.202}
$$

$$
k _ {j} = (n \pi - \arctan (2 L ^ {2} / n \pi w _ {0} ^ {2})) / L
$$

and n is the mode number, r is the radial position of a particle and z the longitudinal position. The sign of both the electric and the magnetic field is reversed for all particles in the Litvinenko set.

The total stored energy of mode $j$ in length $L$ is given by:

$$
W _ {j} = \frac {1}{2} A _ {j} ^ {2} \pi \varepsilon_ {0} w _ {0} ^ {2} L \tag {4.203}
$$

The differential equations for the amplitudes and phases of all modes are derived by first separating each wave $j$ in two orthogonal waves with amplitudes $u$ and $v$ :

$$
E _ {x, j} = u _ {j} T _ {j} \cos (\theta_ {j}) - v _ {j} T _ {j} \sin (\theta_ {j}) \tag {4.204}
$$

where

$$
\begin{array}{l} u _ {j} = A _ {j} \cos (\varphi_ {j}) \\ v _ {j} = A _ {j} \sin (\varphi_ {j}) \\ T _ {j} = \frac {w _ {0}}{w _ {j} (z)} e ^ {- \frac {r ^ {2}}{w _ {j} ^ {2} (z)}} \tag {[4.205]} \\ \end{array}
$$

$$
\theta_ {j} = \omega_ {j} t - k _ {j} z - \frac {k _ {j} r ^ {2} z}{2 (z ^ {2} + z _ {0 , j} ^ {2})} + \arctan (z / z _ {0, j})
$$

The total number of modes $N_{all}$ in the specified frequency range fmin to fmax is given by:

$$
N _ {\text { all }} = \frac {2 L}{c} (\mathbf {f m a x} - \mathbf {f m i n}) \tag {4.206}
$$

In the simulation only a specified limited number of modes $\mathbf{Nm}$ is included. The mode spacing $\Delta N$ can be calculated from:

$$
\Delta N = \frac {N _ {\text { all }}}{\mathbf {N m}} \tag {4.207}
$$

The most accurate simulation, with $\Delta N = 1$ , includes all modes in the simulation. When $\Delta N$ is 2, every other mode is included. In other words, every simulated mode represents not only itself but also its neighboring mode. With typical FEL parameters with high frequencies and large cavities, a $\Delta N$ parameter of more than one thousand is normal, indicating that every simulated mode represents over a thousand actual modes.

The mode numbers $n_{j}$ used in the simulation are uniformly distributed between the specified frequencies by:

$$
n _ {j} = \frac {2 L \mathbf {f m i n}}{c} + \left(j - \frac {1}{2}\right) \Delta N, j = 1 \dots \mathbf {N m} \tag {4.208}
$$

Because both $\Delta N$ and n must be integers, the specified Nm is adapted to model the simulated frequency range properly between fmin and fmax.

The energy lost by each macro-particle $i$ , with charge $Q_{\mathrm{i}}$ , contributes to an increase in stored energy in all $\Delta N$ modes represented by mode $j$ :

$$
\frac {d W _ {j}}{d t} = - \Delta N \sum_ {i} Q _ {i} \mathbf {v} _ {i} \cdot \mathbf {E} _ {j} \tag {[4.209]}
$$

The differential equations solved by this element can be derived from the orthogonality of the modes and conservation of energy. An additional frequency independent damping term is added to account for outcoupling and mirror losses. The equations are solved for each mode individually and given by:

$$
\frac {d u _ {j}}{d t} = - \sum_ {i} \frac {Q _ {i} \Delta N}{\varepsilon_ {0} \pi w _ {0} ^ {2} L} v _ {x, i} T _ {j} \cos (\theta_ {j}) - \mathbf {a l p h a} u _ {j}
$$

$$
\frac {d v _ {j}}{d t} = + \sum_ {i} \frac {Q _ {i} \Delta N}{\varepsilon_ {0} \pi w _ {0} ^ {2} L} v _ {x, i} T _ {j} \sin (\theta_ {j}) - \mathbf {a l p h a} v _ {j} \tag {4.210}
$$

The sign of the first term, not the damping, is reversed for all particles in the Litvinenko set.

The boundary conditions of the differential equations, the amplitudes and phases of all modes at t=0, are given by:

$$
A _ {j, t = 0} = \mathbf {A i n} \Delta N
$$

$$
\varphi_ {j, t = 0} = k _ {j} \mathbf {d z} \tag {4.211}
$$

The initial pulse is created in the center of the cavity. In order to overlap the radiation pulse with an electron bunch, the dz parameter can be used to translate the initial pulse. For example, for a cavity between z=0 and z=L the pulse at t=0 can be moved to z=0 by specifying dz=-L/2.

## 4.13.4.2 Frequency domain output

At every time output of GPT, the G00mf element writes the amplitude, phase, frequency and wavelength of each mode in the GPT outputfile:

A00 Array of amplitudes of all modes [V/m]. Can be plotted as function of phase, frequency or wavelength.

phi00 Array of phases of all modes [rad].

freq00 Array of frequencies of all modes [Hz].

1am00 Array of wavelengths of all modes [m].

The amplitude and phase of mode j written in the GPT outputfile are calculated from:

$$
\mathbf {A 0 0} _ {j} = A _ {j} / \Delta N = \sqrt {u _ {j} ^ {2} + v _ {j} ^ {2}} / \Delta N
$$

$$
\mathbf {p h i 0 0} _ {j} = \arctan \left(\frac {v _ {j}}{u _ {j}}\right) \tag {4.212}
$$

The division by $\Delta N$ for the amplitude compensates the multiplication by $\Delta N$ in the interaction strength. This makes the amplitude of the output spectrum independent of the number of modes.

The total energy in the pulse is also written in the outputfile:

w00 Total energy in the pulse [J].

$$
\mathbf {w 0 0} = \frac {\pi \varepsilon_ {0} w _ {0} ^ {2} L}{2 \Delta N} \sum_ {j} A _ {j} ^ {2} \tag {4.213}
$$

The total energy in the pulse is equal to the energy lost by the particles:

$$
W _ {0 0} = \Delta \gamma m c ^ {2} \frac {Q _ {t o t}}{q _ {e}} \tag {4.214}
$$

## 4.13.4.3 Time-domain output

When $\mathbf{Nm} \neq 1$ , at every time output of GPT, the G00mf element writes the time-structure of the Gaussian modes to the GPT outputfile in the following arrays:

At00 Array of amplitudes [V/m], to be plotted as function of t00.

Pt00 Array of power [W], to be plotted as function of t00.

t00 Array for the time-axis [s].

The time-domain output is defined by the Fourier transform of the frequency domain. When all modes are included in the simulation, $\Delta N = 1$ , the time-domain output repeats itself after round-trip time 2L/c. A mode spacing of $\Delta N$ in frequency domain is equivalent to N identical pulses in the round-trip time. As a result, all relevant time output is defined in the interval $\Delta t$ given by:

$$
\Delta t = \frac {2 L}{c \Delta N} \tag {4.215}
$$

The time-structure is calculated by the discrete Fourier transformation of the frequency spectrum at z=0 using:

$$
\mathsf {t 0 0} _ {k} = t _ {k} = \left\{- \frac {1}{2} \Delta t, d t - \frac {1}{2} \Delta t, 2 d t - \frac {1}{2} \Delta t, \dots , \frac {1}{2} \Delta t \right\}
$$

$$
\mathbf {A t 0 0} _ {k} = A t _ {k + k o f f s e t} = \sum_ {j} A _ {j} \cos \left(\omega_ {j} t _ {k} + \varphi_ {j}\right) \tag {4.216}
$$

$$
\mathbf {P t 0 0} _ {k} = \frac {1}{2} \pi \varepsilon_ {0} w _ {0} ^ {2} c \mathbf {A t 0 0} _ {k} ^ {2}
$$

where the spacing in time domain dt is given by:

$$
d t = \frac {1}{7 \mathbf {f} \max} \tag {4.217}
$$

To ease the interpretation of the results, koffset is chosen such that the pulse is centered around $t = 0$ . This is implemented by a robust minimalization of $\sigma$ from:

$$
\sigma = \sum_ {k} | A t _ {k + k o f f s e t} | \cdot | t _ {k} | \tag {4.218}
$$

All arrays for both frequency and time output can be visualized directly with GPTwin, or analyzed with the standard GPT analysis tools like GDFA.

## 4.13.5 m

m=expression ;

Specifies the mass of an elementary particle.

Obsolete element: Please use setparticles instead.

expression Particle mass in kg. If not specified, the mass of an electron, 9.10953e-31 kg, is taken.

## 4.13.6 q

q=expression ;

Specifies the charge of an elementary particle.

Use setparticles instead.

expression Particle charge in Coulomb. If not specified, the charge of an electron, -1.6021892e-19 C is taken.

## 4.13.7 SetXYdistbmp

setxydistbmp(set, filename, [xres, yres]);

Sets the xy-projection of the initial particle distribution based on a grayscale bitmap image

Obsolete: Please use set2Ddistbmp described in section 4.2.4.5 where we note that the xres and yres parameters are inverted

set    Particle set.

filename Name of the grayscale bitmap file.

xres Horizontal resolution [pixels/meter].

yres Vertical resolution [pixels/meter].

This element sets the xy-projection of the initial particle distribution according to the specified grayscale bitmap image. Each pixel of the image is treated as a rectangular surface area with a uniformly distributed chance of emitting particles, given by the pixel color. Black pixels have zero chance of emitting particles, white pixels have maximum chance and grayscale values are linearly interpolated in between. This element is very convenient for the simulation of photoemission in for example an rf-photogun, where an actual image of the laser focus on the cathode plane can be used to set the initial particle distribution.

The filename must be a grayscale, 8-bit per pixel, uncompressed MS-Windows bitmap file, typically having extension bmp or dib. Reverse row order is supported, but RLE compression is not. A variety of other image formats such as TIFF can easily be converted to grayscale MS-Windows bitmaps with image processing software such as Adobe® Photoshop® or ImageMagic.

The pixel size, as stored in the bitmap file, can be overruled with the xres and yres parameters. The bitmap is placed with its center in the origin. The horizontal and vertical axes of the image are aligned with the x- and y-axis respectively. To move the center and/or change the alignment, please use the settransform element after setxydistbmp.

## 4.13.8 SetCathode

setcathode (set, Ra, Rc, kT) ;

Modify a particle set according to a spherical cathode.

Obsolete element: Please use the new particle-set functions instead.

set    Particle set.

Ra Aperture [m].

Rc Curvature radius [m]. Specify zero for a flat surface.

kT Temperature [eV], not yet implemented. Please use the general start elements.

This element modifies a particle distribution for the simulation of a spherical cathode as shown in Figure 4-24.

![](images/9bbcf786008db2527728515d215da98f175fa5deca7f768bf6d0e196d8f2ab2c.jpg)

<details>
<summary>text_image</summary>

Rc<0
Ra
Z=0
Rc=0
Rc>0
Ra
Z=0
</details>

Figure 4-24: Spherical cathode for negative, zero and positive Rc.

The particle coordinates in real space are modified by:

$$
z _ {i} = z _ {i} \pm \left(\sqrt {\mathbf {R c} ^ {2} - r _ {i} ^ {2}} - \sqrt {\mathbf {R c} ^ {2} - \mathbf {R a} ^ {2}}\right) \tag {4.219}
$$

where the + indicates a positive Rc, the - indicates a negative Rc. All particles with a radius larger than Ra are removed from the particle set.

The startcathode element must be used to generate the particles as function of time. When startcathode is not used, all particles will be started at t=0.

## 4.13.9 Setrmacro

setrmacro(set, radius) ;

Sets the radius of the macro-particles in a set.

Obsolete element: Please use setrmacrodist instead.

set    Particle set.

radius Radius of particles [m].

This element can be used to specify the radius of the particles in a set.

## 4.13.10 StartCathode

startcathode (ECS, set, Ra, Rc, Lc, dzdt, dtmax) ;

Continuously add particles emerging from a spherical or flat surface during the simulation. For photo-cathode simulations, a curved laser front can be taken into account.

Removed element: Please use the SetCurvature element instead.

ECS Element Coordinate System.

set    Particle set.

Ra Aperture [m].

Rc Cathode curvature radius [m]. Specify zero for a flat surface. When not zero, the setcathode element must be used before.

Lc Laser curvature radius [m]. Specify zero for a flat laser front or when not applicable.

dzdt Linear transformation between z-position and time in [m/s], may be negative.

dtmax Maximum allowed extrapolation [s]. Specify 0 to start all particles one-by-one. A larger value speeds up the simulation, at the cost of accuracy.

This element can be used for the simulation of a spherical cathode or a continuous beam. It starts particles during the simulation according to a distribution, as defined using the regular start and set elements. However, the z-coordinate is used as time coordinate by dividing by dzdt. When simulating a spherical cathode, the previous element must be setcathode, with identical Ra and Rc parameters. When a photo-cathode is simulated, an optional curvature of the laser front, Lc, can be specified to account for the difference in arrival time between the center and the edge of the laser pulse on the cathode.

The 2.4 spacecharge routine should never be used in combination with startcathode. Instead, use spacecharge3D in the following way:

1. setrmacro(macro-particle-radius);

2. spacecharge3D();

For a flat surface and laser front, all particles emerge at the z=0 plane of the ECS of startcathode, but only one particle is started at t=0. The other particles follow at later times $t_{i}$ , depending on their z-distribution and dzdt, the transformation between position and time:

$$
t _ {i} = \frac {z _ {\max} - z _ {i}}{\mathbf {d z d t}} \tag {4.220}
$$

The energy of an individual particle will not influence the moment that it is added to the simulation. It is as if the previously specified bunch moves with constant longitudinal velocity dzdt towards the cathode. When a particle crosses the boundary, it emerges with the specified velocities. When a particle is added to the simulation, a small extrapolation is performed to compensate for the fact that timesteps normally don't coincide with precise plane boundaries:

$$
\Delta t _ {i} = t - t _ {i}
$$

$$
x _ {i} = x _ {i} + \Delta t _ {i} c \beta x _ {i}
$$

$$
y _ {i} = y _ {i} + \Delta t _ {i} c \beta y _ {i} \tag {4.221}
$$

$$
z _ {i} = \Delta t _ {i} c \beta x _ {i}
$$

Finally r and $\beta r$ are transformed to the ECS of startcathode.

When the laser front is not flat, i.e. Lc is not zero, startcathode accounts for the different arrival time of the light, as shown in Figure 4-25. A positive Lc indicates that the center of the beam is illuminated first and a zero Lc indicates a flat laser front. The equations are modified accordingly:

$$
t _ {i} = \frac {z _ {\max} - z _ {i}}{\mathbf {d z d t}} \mp \frac {\left(\sqrt {L c ^ {2} - r _ {i} ^ {2}} - \sqrt {L c ^ {2} - L a ^ {2}}\right)}{c} \tag {4.222}
$$

The equations for a spherical cathode are analogous to those of a flat surface. The only difference is that particles are not positioned at the $z = 0$ plane of the ECS of startcathode, but at the spherical cathode boundary:

$$
z _ {i} = \pm \left(\sqrt {R c ^ {2} - R a ^ {2}} - \sqrt {R c ^ {2} - r _ {i} ^ {2}}\right) \tag {4.223}
$$

$$
t _ {i}
$$

$$
= \frac {(z _ {\max} - z _ {i}) \mp \left(\sqrt {R c ^ {2} - r _ {i} ^ {2}} - \sqrt {R c ^ {2} - R a ^ {2}}\right)}{\mathbf {d z d t}}
$$

$$
\mp \frac {\left(\sqrt {L c ^ {2} - r _ {i} ^ {2}} - \sqrt {L c ^ {2} - L a ^ {2}}\right) - \left(\sqrt {R c ^ {2} - r _ {i} ^ {2}} - \sqrt {R c ^ {2} - R a ^ {2}}\right)}{c}
$$

where the signs of Rc and the final z-coordinates are identical, as shown in Figure 4-25.

![](images/9da351b17718ce06a98377d91dff4ec6678fd612be06c0b44dfe64d740fa0eda.jpg)

<details>
<summary>text_image</summary>

Rc<0
Ra
Z=0
Rc=0
Rc>0
Ra
Z=0
Z=0
Lc<0
</details>

Figure 4-25: Spherical cathode for negative, zero and positive Rc.

## 4.13.11 Start

start(ECS, startfile) ;

Reads the initial coordinates of the macro-particles from a file. Particles are added to the particle set "beam".

Obsolete element: Please use setfile instead.

ECS

Element Coordinate System. The coordinates of the particles are interpreted relative to the ECS specified here. If no transformation is needed, the identity transformation must be specified: "wcs", "I".

startfile

File with the initial coordinates of the particles. If the file is a GPT outputfile with a tout(t); statement, this group must be specified by a time=t; statement above start. If the file is an ASCII file it must have the following layout:

<table><tr><td colspan="6"># Comment</td><td>Optional</td></tr><tr><td colspan="6">N</td><td>Number of particles</td></tr><tr><td> $\mathbf{x}_1$ </td><td> $\mathbf{y}_1$ </td><td> $\mathbf{z}_1$ </td><td> $\beta x_1$ </td><td> $\beta y_1$ </td><td> $\beta z_1$ </td><td>Particle 1</td></tr><tr><td> $\mathbf{x}_2$ </td><td> $\mathbf{y}_2$ </td><td> $\mathbf{z}_2$ </td><td> $\beta x_2$ </td><td> $\beta y_2$ </td><td> $\beta z_2$ </td><td>Particle 2</td></tr><tr><td> $\mathbf{x}_3$ </td><td> $\mathbf{y}_3$ </td><td> $\mathbf{z}_3$ </td><td> $\beta x_3$ </td><td> $\beta y_3$ </td><td> $\beta z_3$ </td><td>Particle 3</td></tr><tr><td> $\vdots$ </td><td> $\vdots$ </td><td> $\vdots$ </td><td> $\vdots$ </td><td> $\vdots$ </td><td> $\vdots$ </td><td></td></tr><tr><td> $\mathbf{x}_N$ </td><td> $\mathbf{y}_N$ </td><td> $\mathbf{z}_N$ </td><td> $\beta x_N$ </td><td> $\beta y_N$ </td><td> $\beta z_N$ </td><td>Particle N</td></tr></table>

The initial positions of the particles are read from an external file. This can be the outputfile of a previous run or an ASCII file. The position and velocity are interpreted relative to the specified Element Coordinate System.

The correct way to instruct GPT to restart using the outputfile of a previous run is shown in Listing 4-3 and Listing 4-4.

Listing 4-3: file1.in: First inputfile writing output at t=3 to file1.gdf

1. startgrid( ... )  
2. ...  
3. tout(3) ;

Listing 4-4: file2.in: Second inputfile, reading the particle coordinates from file1.gdf

5. time=3 ;

6. start("wcs", "I", "file1.gdf");

7. ...

Outputfiles created by MR can also be used. Either use MR again with exactly the same parameter sweep or specify var=value above start to specify which group has to be used.

## 4.13.12 Startcyl

startcyl(ECS, nps, E0, Emod, sigE, R, div, divspr, Dmod, sigz/psi, [omega])];

Specifies the initial distribution in real and velocity space of a cylindrical set of macro-particles. Particles are added to the particle set "beam".

Obsolete element: Please use the new particle-set functions instead.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>nps</td><td>Number of macro-particles.npsis truncated to enable a smooth distribution in xy-space. Possible values are 1, 7, 19, 37, 61, 91, 127, 169, 217, 271, 331, 397, 469, 547, ...</td></tr><tr><td>Eo</td><td>Mean total energy in eV.</td></tr><tr><td>Emod</td><td>String that determines the energy distribution function.Emodcan be &quot;Uniform&quot; or &quot;Gaussian&quot;.</td></tr><tr><td>sigE</td><td>Energy spread in fraction ofEo. Total spread for a uniform distribution and 1/efor a Gaussian distribution.</td></tr><tr><td>R</td><td>Maximum beam radius.</td></tr><tr><td>div</td><td>Linear divergence with particle radius. A negative value is allowed.</td></tr><tr><td>divspr</td><td>Divergence randomly distributed among the particles.</td></tr><tr><td>Dmod</td><td>String that determines the density distribution function. Dmodcan be &quot;Uniform&quot;, &quot;Gaussian&quot; or &quot;Class-C&quot;.</td></tr><tr><td>sigz</td><td>Bunch length: Total for a uniform distribution and 1/efor a Gaussian distribution.</td></tr><tr><td>psi</td><td>Half conduction angle for Class-C modulation.</td></tr><tr><td>omega</td><td>Modulation angular frequency for Class-C modulation.</td></tr></table>

The parameters represent a bunch as produced by an electron gun. The default gun orientation is in the z-direction but can be reoriented using the ECS.

The longitudinal velocity distribution can be chosen so that the energy distribution is either "Uniform" or "Gaussian". The corresponding probability density functions are respectively given by:

Uniform $^{15}$ : $\left\{\begin{array}{ll}\frac{N}{\sigma_{E}} & \text{if}-\frac{1}{2}\sigma_{E}\leq E-E_{0}\leq\frac{1}{2}\sigma_{E}\\0 & \text{otherwise}\end{array}\right.$

Gaussian: $\frac{N}{\sqrt{2\pi}\sigma}\exp \left(-\frac{z^2}{2\sigma^2}\right)$

The transverse distribution in real space is a homogeneous cylinder with radius $\mathbf{R}$ .

The transverse distribution in velocity space consists of two independent divergences:

- A divergence $\mathbf{div}$ linear to the radius of the particle: $vr = \mathbf{div}(\mathbb{R}/r)$ . It only rotates the phase-space ellipse and therefore does not contribute to the emittance.  
- A divergence uniformly distributed in the range $[0, \text{divspr}]$ which is randomly assigned to the particles.  
The resulting bunch will have an emittance of R divspr.

The longitudinal spatial distribution can be "Uniform" (equidistant), "Gaussian" or "Class-C". The corresponding probability density functions are respectively given by:

Uniform $^{15}$ : $\left\{\begin{array}{ll}\frac{N}{\sigma_{z}} & if-\frac{1}{2}\sigma_{z}\leq z\leq\frac{1}{2}\sigma_{z}\\0 & otherwise\end{array}\right.$

Gaussian: $\frac{N}{\sqrt{2\pi}\sigma_z}\exp \left(-\frac{z^2}{2\sigma_z^2}\right)$

Class-C $^{16}$ : $\left\{\begin{array}{c}\frac{Nk_{b}(\cos(k_{b}z)-\cos(\psi))}{2(\sin(\psi)-\psi\cos(\psi))}\quad\text{if}-\frac{\psi}{k_{b}}\leq z\leq\frac{\psi}{k_{b}}\\0\quad\text{otherwise}\end{array}\right.$ $k_{b}=\omega_{gun}v_{z}$

This element does not position the particles (pseudo) randomly. The used algorithm positions the particles as homogeneous as possible in both real and phase space. Therefore much fewer particles are needed to obtain the same statistics as when using randomly distributed particles. This generally saves GPT a considerable amount of CPU time.

## 4.13.13 Startgrid

startgrid(ECS,Lx,dx,Ly,dy,Lz,dz,[Bx,By,Bz]);

Starts the macro-particles in a rectangular grid with equal velocity. Particles are added to the particle set "beam". Obsolete element: Please use setstartxyzgrid instead.

ECS Element Coordinate System. The coordinates of the particles are interpreted relative to the ECS specified here. If no transformation is needed, the identity transformation must be specified: "wcs", "I"

Lx Length of array in x-direction. This length may be zero.

dx Spacing in x-direction.

Ly Length of array in y-direction. This length may be zero.

dy Spacing in y-direction.

Lz Length of array in z-direction. This length may be zero.

dz Spacing in z-direction.

Bx Velocities/c of the particles in x-direction. Default 0.

By Velocities/c of the particles in y-direction. Default 0.

Bz Velocities/c of the particles in z-direction. Default 0.

The particles start in a rectangular grid centered around the origin. The grid extends from -Lx/2, -Ly/2, -Lz/2 to Lx/2, Ly/2, Lz/2 with spacing dx, dy, dz. The orientation and origin can be modified using the ECS.

It is simple to instruct GPT to initialize billions of particles using this keyword. Since GPT has no built-in limit for the number of particles, it must rely on the operating system to indicate an ‘out of memory’ condition. On some virtual memory machines, this error message can come too late, causing either GPT or the complete system to crash.

## 4.13.14 Startpar

startpar(ECS,x,y,z,Bx,By,Bz);

Specifies the initial position and velocity of a single macro-particle. Particles are added to the particle set "beam". Obsolete element: Please use setstartpar instead.

ECS Element Coordinate System. The coordinates of the particle are interpreted relative to the ECS specified here. If no transformation is needed, the identity transformation must be specified: "wcs", "I".

x x-coordinate of the particle.

y y-coordinate of the particle.

z z-coordinate of the particle.

Bx Velocity/c of the particle in the x-direction.

By Velocity/c of the particle in the y-direction.

Bz Velocity/c of the particle in the z-direction.

The ECS is obsolete here because the x,y,z and Bx,By,Bz parameters are sufficient to specify any position and any velocity. It is introduced for compatibility with other start functions.

## 4.13.15 StartpGB

startpargb (ECS, x, y, z, GBx, GBy, GBz) ;

Specifies the initial position and velocity of a single macro-particle. Particles are added to the particle set "beam".

Obsolete element: Please use setstartpar instead.

<table><tr><td>ECS</td><td>Element Coordinate System. The coordinates of the particle are interpreted relative to the ECS specified here. If no transformation is needed, the identity transformation must be specified: &quot;wcs&quot;, &quot;I&quot;.</td></tr><tr><td>x</td><td>x-coordinate of the particle.</td></tr><tr><td>y</td><td>y-coordinate of the particle.</td></tr><tr><td>z</td><td>z-coordinate of the particle.</td></tr><tr><td>GBx</td><td>Momentum  $\gamma\beta$  of the particle in the x-direction.</td></tr><tr><td>GBy</td><td>Momentum  $\gamma\beta$  of the particle in the y-direction.</td></tr><tr><td>GBz</td><td>Momentum  $\gamma\beta$  of the particle in the z-direction.</td></tr></table>

## References

1 H. Niederreiter, Random Number Generation and Quasi-Monte Carlo Methods, SIAM Philadelphia, 1992.  
2 J.D. Jackson, Classical Electrodynamics, John Wiley & Sons, New York, $3^{\mathrm{rd}}$ edition, 1998.  
3 William H. Press, Brian P. Flannery, Saul A. Teukolsky and William T. Vetterling, Numerical Recipes, The Art of Scientific Computing, Cambridge University Press, 2nd edition, 1992.  
4 Francis F. Chen, Introduction to plasma physics and controlled fusion, Plenum Press, New York, 1984, Section 2.3.3.  
5 J.H. Billen, L.M. Young, POISSON SUPERFISH, Los Alamos National Lab. Report LA-UR-96-1834.  
6 M. Borland, A Self-Describing File Protocol for Simulation Integration and Shared Postprocessors, Proceedings of the PAC 1995 Conference.  
7 S. Ramo, J.R. Whinnery, T. van Duzer, Fields and waves in communication electronics, John Wiley & Sons, 2 $^{nd}$ edition, 1984, pp. 493.  
8 G. Saxon, Private communication.  
9 J.D. Jackson, Classical Electrodynamics, John Wiley & Sons, New York, $3^{\mathrm{rd}}$ edition, 1998, pp 130.  
10 J. Barnes, P. Hut, A hierarchical $O(N \log N)$ force-calculation algorithm, Nature 324, 1986, p. 446.  
11 J.E. Barnes, A modified tree code: Don't laugh; It runs, J. Comp. Phys 87, 1990, p. 161.  
12 W.J. Duffin, Electricity and magnetism, McGraw-Hill Book Company, 4 $^{th}$ edition, 1990, Chapter 7.10.  
13 Bas van der Geer, Bruno Muratori, Marieke de Loos, Tracking Through Analytic Quadrupole Fringe Fields With GPT, EPAC 2015.  
14 Ximen Jiye, Aberration Theory in Electron and Ion Optics, Academic Press, 1986, pp. 18.  
15 M. Berz, B. Erdélyi, K. Makino, Fringe field effects in small rings of large acceptance, PRST-AB 3, 2000, 124001 and references therein.  
16 Thanks to Bruno Muratori, Daresbury Laboratory, UK.  
17 J.D. Jackson, Classical Electrodynamics, John Wiley & Sons, New York, 2 $^{nd}$ edition, 1975.  
18 W.L. Briggs WL, H. van Emden and S. McCormick, A Multigrid Tutorial, SIAM Philadelphia, 2 $^{nd}$ edition, 2000.  
19 W. Hackbusch, Multi-Grid Methods and Applications, Springer, Berlin, 1985.  
20 J. Barnes, P. Hut, A hierarchical $O(N \log N)$ force-calculation algorithm, Nature 324, 1986, p. 446.  
21 J.E. Barnes, A modified tree code: Don't laugh; It runs, J. Comp. Phys 87, 1990, p. 161.  
22 P. Gibbon, G. Sutmann, Long-Range Interactions in Many-Particle Simulation, published in Quantum Simulations of Complex Many-Body Systems: From Theory to Algorithms, J. Grotendorst, D. Marx, A. Muramatsu (Eds.), John von Neumann Institute for Computing, Jülich, NIC Series, Vol. 10, ISBN 3-00-009057-6, 2002, p. 467.  
23 C.A.J. van der Geer, ‘FELIX design and instrumentaion’, Thesis 1999, ISBN 90-386-0787-3, pp 23-25.  
24 J.L.H. Jonker, Philips Res. Rep., 12, 1957, p. 249.  
25 M.J. de Loos, C.A.J. van der Geer, S.B. van der Geer, A.F.G. van der Meer, D. Oepts, R. Wünsch, Proc. of the 24 $^{th}$ Int. Free Electron Laser Conference 2002, Argonne, USA.

## Index

## A

abs....125

accelerating structures ..... 157

acceptance 148

accuracy.... 26, 66, 149

acos....125

acosh....125

adaptive mesh.... 204

addGoscillation.... 140

addGzoscillation.... 142

addtdist 146

addXdiv 143

addYdiv 143

addzdist....137

addZdiv....144

addzoscillation.... 137

and 124

angle of incidence.... 32

Aperture....222

ASCI2GDF 89, 185

ascii....89

asin....125

asinh....125

aspect ratio.... 207

associativity 124

ASTRA....90

ASTRA2GDF 90

atan 125

atanh 125

AutoCAD.... 53,95

averages.... 102

avg 51

avgBx....102

avgBy....102

avgBz.... 102

avgfBx 102

avgfBy 102

avgfBz 102

avgfEx 102

avgfEy 102

avgfEz.... 102

avgG 102

avgp 102

avgr....102

avgspinphi 85,102

avgspinx.... 85, 102

avgspiny.... 85, 102

avgspinz.... 102

avgt 102

avgx 102

avgy 102

avgz 102

## B

backtracking 36

barmagnet 170

batch file 45

beamloading....163

bend....236

bitmap 144, 216, 222

Bmultipole....171

boundary conditions......205

boundary elements ...... 31

bounding box 203

bounding-box 31

Broydens method ...... 37

buncher....161, 163, 237

Bx....28, 152, 153, 154

By....28, 152, 153, 154

bz....236

Bz....28, 152, 153, 154

bzgauss......172

bzsolenoid 173

## C

c....125

cathode 129

cbrt 125

ccs 225

CCS 12

ccsflip....225

ceil....125

circlecharge....165

Coherent Synchrotron Radiation
......See CSR

collector....215

design with GPT 31

scattering......See scatter

Collision 225

concatenation 124

cone 217

constants in inputfile....125

coordinate systems

custom....12

element 10

world....10

copperscatter 215

cos 125

cosh 125

cosine distribution....22

Courant Snyder parameters.....105

cputime....29, 106

limit....227

CSalphax 105

CSalphay 105

CSalphaz 105

CSbetax 105

CSbetay 105

CSbetaz 105

CSgammax....105

CSgammay 105

CSgammaz 105

CSR 229

CST MW-studio....195

Ctrl-C 9

curved

cathode 129

laser front 129

Custom Coordinate System....CCS

## D

dBx 50 106

dBy\_50 106

dBz\_50....106

defined 125

deg 125

del 227

Delta error indicator 26

delta function 20

dipole 177

Dirichle boundaries ...... 206

distribution

ascending order 24

cosine 22

delta....20

descending order 24

file 23

Gaussian 20

Hammersley order.... 24

linear 21

pseudorandom 24

quadratic....22

random order 24

sphere 22

uniform....20

double precision 199

drift 226

dt\_50....106

dtmax 150

dtmaxt 150

dtmin.... 150

dtstart 150

dx 50....106

DXF 95

DXF export.... 95

dy\_50 106

dz\_50 106

## E

e 125

eccentricity 106

ECS....10

specifying.... 10

ecyl 165

ehole 166

Einzel lens 166

electrostatic elements 165

elegant 154

Element Coordinate System ... ECS

else.... 124

emittance 103

Enge function 180

Enhanced Metafile.... 53

environment variable...... 126

eps0.... 125

erect 167

erf....125

erfc.... 125

exp 125

exp2 125

expm1 125

exporting graphics 52

ezcell.... 237

ezgauss.... 167

## F

factorial.... 124

fBx 28,154

fBy 28,154

fBz 28,154

FEL....229,238

fEx 28,154

fEy 28,154

fEz 28,154

field maps ...... 185

file distribution 23

FINT 181

FISH 91

FISH2GDF 91, 185

FISHFILE 93

floor 125

floorplan 154

forwardscatter.... 32, 215

Free Electron Laser .....See FEL

fringe fields.... 180

functions in inputfile ..... 125, 126

## G

G....28, 152, 153, 154

gap 179

gaussian modes 238

gauss00mf.... 238

Gaussian distribution...... 20

gaussian profile.... 167, 173

Gauss-Laguerre 229, 230

GDF 30

GDF2A 47,94

GDF2DXF 95

GDF2GDF 96

GDF2HIS....97

GDF2SDDS 98

GDF2VTP 99

GDFA 46, 51, 101

averages.... 102

Courant Snyder parameters. 105

Emittance 103

Robust estimates ...... 105

standard deviations...... 103

GDFFLATTEN 108

GDFMGO.... 33, 39, 61, 109

optimize.... 111

options.... 110

output 112

variables 111

GDFSELECT 114

GDFsolve

optimizer 38

root finder 34

GDFSOLVE 33, 57, 115

constraints....116

optimize....117

options ...... 116

output......117

variables....116

GDFTRANS ....46, 51, 119

Geer, S.B. van der....ii

General Particle Tracer .....See GPT

genetic optimization....39

getenv....126

g-factor 25

GLmm 229

global element......10, 11

Gminmax....222

## GPT

commandline 7

equations of motion 25

errors....9

output......28

Runge-Kutta 26

running....7

stopping 9

verbose....7

warnings 9

GPT Datafile Format...... See GDF

GPTLICENSE....7, 46

GPTwin 48

GPU....214

gravity 226

groupname....151

## H

h....26, 150

Hammersley ...... 18, 145

help....48

Hessian....38

Histograms 97

## I

ID 28,152,154

if statement....124

initial particle distribution..17, 127

inputfile 44

intersection point....32

iris 218

isectormagnet 173

## J

Jacobian....36

## L

laser front 129

lgamma....125

license ...... See GPTLICENSE

linac....161, 163

linear distribution....21

linecharge....168

linecurrent 175

Litvinenko 238

local element ......10, 11, 226

log 125

log10 125

log1p 125

log2 125

longitudinal emittance ..... 104

Loos, M.J. de ...... ii

Low discrepancy sequence...... 18

## M

m.... 125, 240

ma 125

MAD....181

magdipole 176

magline 176

magnetic
charge.... 170

scalar potential 170

magnetostatic elements...... 170

magnets.... 170

magplate 176

magpoint.... 177

map1D\_B.... 186

map1D\_E.... 187

map1D TM 188

map25D\_B....192

map25D\_E....191

map25D\_TM 91, 192

map2D B.... 91, 188

map2D\_E....80, 83, 91, 189

map2D Er 83

map2D Et....190

map2D\_V 191

map2Dr\_E 80, 91, 190

map3D\_B....197

map3D E....193

map3D\_Ecomplex 195

map3D\_Hcomplex.... 196

map3D\_remove 198

map3D\_TM 194

map3D\_V 196

max 51

max-min....51

me 125

Mean 105

medianBx.... 106

medianBy.... 106

medianBz...... 106

mediant 106

medianx 106

mediany 106

medianz 106

mesh.... 199

adaptive 204

charge density 205

number of lines 203

position of lines.... 204

Metafile 53

mgorank.... 112

mgoviolations 112

Microwave studio 195

min....51

miscellaneous elements ...... 225

mixed precision 199

mp 125

mpi.... 109, 121

MR....54,120

mu0 125

multi-core 109, 121

multi-dimensional.....See MR

multigrid 200, 206

multiple run ......See MR

multislit.... 223

## N

N....51

nemirrms.... 107

nemix 107

nemix100 104

nemix90 104, 105

nemixrms.... 103, 105, 142

nemiy 107

nemiy100 104

nemiy90 104, 105

nemiyrms 103, 105, 142

nemiz100 104

nemiz90 104, 105

nemizrms 104

Neumann boundaries.... 206

Newton-Raphson 34

normalization.... 103

notcontinue 151

number......126

numpar.... 106

## o

obsolete elements ...... 236

offset.... 131

open boundaries.... 206

operators in inputfile 124

optimization.... 56, 57

genetic 39

multi-objective 61

root-finder 59

scanning with MR 60

single-objective 57

using derivatives 38

or....124

outliers 223

output control 148

outputCCS 151

outputvalue 150

overlaptest 226

## P

PANDIRA 91

parameter file.... 120

parameter scan.... 120

ParaView 99

particle distribution...... 17, 127

periodic boundaries ...... 206

photo-cathode 75

photoemission.... 144

pi....125

pipe 218

pitch 12

plate 219

platecharge.... 168

pointcharge 168

pointchargeset...... 169

Poisson....200

POISSON 91

pp 151

precedence of operators...... 124

pseudorandom 24, 145

## Q

q....125, 240

Q....106

qe....125

quadratic distribution ......22

quadrupole....45,177

## R

radius....133

random 125

randomize....226

Range 105

RAW2GDF 122, 185

rectcoil....178

rectmagnet....179

Remove particles....222

rest-frame 200, 202

rm 227

rmacro 133

rmax 106,223

RMS Emittance....103

Robust estimates ...... 105

roll....12

root finder....34, 59

round 125

run 49,227

Runge-Kutta....26

rxy 28

## S

S....26, 151

safety 26,151

scan 120

scat Ein....32

scat Enet....32

scat Eout....32

scat\_inp 32

scat nnd 83,93

scat\_nnE....82, 83, 93, 107

scat\_nnEor....83,93

scat nnphi 83,93

scat nnQ 82, 83, 93, 107

scat nnQor....83, 93

scat \_nnr....93

scat nnrphi....93

scat nnx 93

scat nny 83,93

scat nnz....93

scat Qin 32

scat\_Qnet....32

scat\_Qout 32

scat x 32

scat\_y 32

scat z....32

scatter 215

angle 32

boundaries....31, 215

elements....31, 32

FISHFILE 93

GDFA statistics ...... 106

unrolled coordinates .....93

scatterbitmap 216

scattercone....217

scattering....31

scatterInn....83, 107

scatteriris 218

scatterpipe 218

scatterplate 219

scatterplot 49

scatterPnn 83,107

scattersphere 220

scattertorus.... 220

screen....54,151

SDDS....98

sectormagnet.... 179

Set2Ddistbmp 144

setcathode 241

setcharge2Dcircle 212

setcopy.... 129

setcurvature 129

setellipse 138

setextrapolate.... 130

setfile 90,130

setGBphidist 140

setGBRxydist.... 141

setGBthetadist 141

setGBXdist 141

setGBXemittance.... 141

setGBYdist 142

setGBYemittance.... 142

setGBZdist.... 142

setGdist....140

setmove.... 131

setoffset 131

setparticles 45, 132

setphidist.... 45, 139

setphiGBphidist 145

setreduce....132

setrlimit.... 113, 227

setrmacro 242

setrmacrodist 133

setrxydist 45,139

setscale.... 133

setshuffle 134

setspinphidist 146

setspinsdist.... 146

setspinthetadist 146

setspinxdist 84, 147

setspinydist 147

setspinzdist 147

setstartline.... 134

setstartpar.... 134

setstartxyzgrid 135

setTcopy 135

setTdist 76,146

settotalcharge.... 210

settransform 136

setXdist....139

setxydistbmp.... 241

setYdist....139

setZdist 139

sextupole.... 183

SF7....91

sin 125

single precision.... 199

Singular Value Decomposition See SVD

sinh 125

slit ......See multislit

snapshot 45, 152

solenoid 68, 183

spacecharge 14, 199

spacecharge2Dcircle...... 210

spacecharge2Dline.... 212

spacecharge3D...... 209

spacecharge3Dclassic 210

spacecharge3Dmesh 199

spacecharge3Dtree.... 208

sphere.... 220

sphere distribution 22

spin

accuracy 149

enable on commandline ..... 7

equations 25

initial distribution.... 146

sping 28

spinx 28

spiny 28

spinz....28

spline 186, 187, 188

sqrt....125

standard deviations 103

start 243

start elements.... 17

startcathode...... 242

startcyl 244

startgrid.... 245

startpar 245

startpgb 246

statistics 50

std 51

stdBx....103

stdBy....103

stdBz....103

stderr 7

stdG 103

stdin 7

stdout 7

stdspin.... 85, 103

stdspinx....103

stdspiny....103

stdspinz....103

stdt 103

stdx 103

stdxy....103

stdxyzmax 223

stdy....103

stdz 103

stepsize....26

stop....49

string 126

concatenation....126

sum....51

SUPERFISH 91, 93

SVD....36

## T

t 28,152

tan....125

tanh....125

tcontinue....80, 153

TE011cylcavity 157

TE011gauss......157

TE110gauss......158

templates 52

TErectcavity 158

TeX 53

tgamma....125

time 153

time distribution....75

timestep control......148, 155

tlen....80, 82, 107

TM010cylcavity......159

TM010gauss......160

TM110cylcavity....159

TM110gauss....159

tmax....153

TMrectcavity......160

torus....220

tout 153

trajectories....51, 119

transverse emittance....103

trunc 125

trwcell 161

trwlinac 161

trwlinbm 163

## U

undueqfo 232

unduplan 233

uniform distribution...... 20

unrolled coordinates .... 81, 93

## V

viscosity.... 227

VTP export 99

## W

wakefield 229, 233

WCS 10

Windows Metafile 53

World Coordinate System ..... WCS

writeelegant 154

writefloorplan 154

writeset 155

writesteps.... 155

## X

x....28, 152, 153, 154

xymax 224

## Y

y....28,152,153,154

YACC....124

yaw 12

## Z

z 28, 152, 153, 154

Zcol....80

zminmax 224