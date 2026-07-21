# General Particle Tracer

![](images/52c4e5b64e1d3b8dc95cda82a6238cc6884209f7c297ed13be6afef51466c833.jpg)

<details>
<summary>natural_image</summary>

3D rendered image of spheres with reflective surfaces, no text or symbols present
</details>

# Boundary Element Method

# Version 3. 54

# About GPT

The General Particle Tracer GPT is developed, written and maintained by:

Dr. S.B. van der Geer

Dr. M.J. de Loos

If there are any questions about GPT, please contact:

Pulsar Physics tel.: +31 40 2930585

Burghstraat 47 info@pulsar.nl

NL-5614 BC Eindhoven www.pulsar.nl

The Netherlands

# Preface

The functionality of the General Particle Tracer (GPT) code can be extended using the Boundary Element Method (BEM) package. This package can compute electrostatic and magnetostatic fields with extreme precision for complex 3D geometries such as nano-tips and lens arrays. Its primary use is the design of electron microscopes and related devices. The GPT-BEM extension consists of a separate set of executables and functions in GPT, and they are all described in this manual.

To be able to read this manual, experience with using GPT is strongly recommended. For information about the use of GPT, we refer to the GPT User Manual.

# Table of contents

# Preface iii

# Table of contents iv

# Introduction 1

# 1. BEMdraw 3

1.1 Polylines and cross-sections... .4   
1.2 Precision.. .6   
1.3 Notation.. .8   
1.4 Creating 3D objects.. .11   
1.5 3D modifiers . ..16   
1.6 Coordinate transforms. ..21   
1.7 Built-in shapes..... .22   
1.8 Boolean operations.... .25   
1.9 Import and export. .25   
1.10 Examples... ..28

# 2. BEMmesh 33

# 3. BEMsolve 35

3.1 Electrode mesh. ..35   
3.2 Magnetostatic coils .... ..36   
3.3 Dielectric materials . ..36   
3.4 Image charges . ..37   
3.5 Solver and precision. .38   
3.6 Performance and symmetry . .38   
3.7 Output..... ..39   
3.8 Multipole analysis. ..40   
3.9 Debug output.. ..44   
3.10 Equations.. ..45

# 4. GPT elements 47

4.1 BEMcharges... ..47   
4.2 Map1D\_E\_Ylm. ..48   
4.3 Map1D\_B\_Ylm.. ..49   
4.4 Scattermesh . ..49

# 5. GDFA programs 51

5.1 dr\_50 .. ..51   
5.2 Eccentricity .. ..51   
5.3 Virtual source size. ..51

# 6. Example: Einzel lens array 53

6.1 Geometry.... .53   
6.2 Meshing and solving BEM equations . .54   
6.3 Inspecting the BEM solution.. ..54   
6.4 Field output .. .56   
6.5 Multipole analysis. ..57   
6.6 Tracking with GPT.. .57   
6.7 Aberration analysis . .59   
6.8 Dielectrics . ..63

# References 67

# Index 69

# Introduction

The Boundary Element Method (BEM) solver in the General Particle Tracer (GPT) code can be used to model and calculate electrostatic fields in complex geometries, assuming perfectly conducting surfaces at fixed potentials. It is especially useful when the geometry contains features of different length scales such as a sharp tip or small apertures in a large volume. The current BEM implementation in GPT has support for magnetostatics and for linear isotropic dielectrics.

The BEM solver in the General Particle Tracer (GPT) code consists of several components: A drawing package, a mesh generator, the BEM solver itself, and a GPT element that can be used to import the calculated electrostatic fields. This document proves a technical reference for most of these individual components.

The first step in the BEM process is the creation of the geometry, i.e. the 3D shapes of the individual electrodes. This can be done with the BEMdraw program, a fully parametric ASCII-based modeler that is described in a separate manual. The output of BEMdraw is an .stl (stereolithography) file for each individual electrode. Please note that this is a widely supported file format, and consequently the output of BEMdraw can be visualized with standard software such as ParaView or Meshlab. There is no built-in support in GPT for visualizing meshes.

After having created the electrode shapes, the next step in the overall workflow is the creation of a proper mesh using the BEMmesh program described in section 2. This is necessary because BEMdraw creates a visualization mesh, typically having many very pointy triangles, whereas the BEM process works best with a triangulation with (almost) equilateral triangles that gradually change in size. The BEMmesh program can be used to convert the visualization meshes one by one into meshes suitable for solving. BEMmesh automatically performs mesh refinement for electrodes that are nearly touching when the adjacent electrodes are listed on the command-line.

There are two alternative workflows possible for interfacing with external CAD software: Either apply BEMmesh directly on an .stl file produced by external software, or import the external geometry in .step format in BEMdraw. Typically, the last option works better since it allows the imported geometry to be slightly modified using the powerful editing capabilities of BEMdraw.

When all electrodes are meshed using BEMmesh, they are combined into the BEMsolve program described in section 3. The result of BEMsolve are the equivalent surface-charge densities on all surface-triangles for unit potential per electrode. A special feature of BEMsolve is that the program solves the geometry in such a way that and the actual voltages can be set in a later stage. This makes fine-tuning settings, for example to obtain a focus at a desired position, very efficient. Hundreds of thousands of surface triangles can be solved with relatively modest computational power to ppm precision. This is achieved by a zero-storage matrix inversion process based upon the fast-multipole method.

![](images/1b5900963a5e0b825276721ae652c9dfb2678f05833d287a9840ac5cadc25af0.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a turbine impeller with visible blades and fan blades (no text or symbols)
</details>

The BEMsolve solution can be imported into GPT using the BEMcharges element described in section 4.1. This element acts as a normal GPT beamline component, where in the GPT inputfile the actual voltages for each electrode need to be specified. The electrostatic solution can be combined with other GPT componente such as magnetoststic fields-maps, rf-cavities, spacecharge, etc. This is further described in the GPT User Manual and many different usecases are possible once the fields are imported into GPT using the BEMcharges element. However, as a first step we recommend to not perform any tracking and instead just start an array of ‘observer’ particles. The output will be the electrostatic fields at the particle positions, and these fields can be visualized using ParaView using the GDF2VTP converter. Once the fields are deemed correct, it is time to start tracking and/or calculating Aberration coefficients. The latter procedure is described in the example section at the end of this manual

# 1. BEMdraw

BEMdraw [-hHv] script.geom [param=value ...]

Geometric ASCII-based script processor for creating complex 3D surface meshes

-h Give short help and quit.

-H Give long help and quit.

-v Verbose mode. Progress and file statistics are shown.

script.geom Script to be executed

The BEMdraw program is an ASCII-based geometric script processor for creating complex three-dimensional shapes. The target application is electrostatic field calculations using the Boundary Element Method (BEM). The language for script.geom is fully parametric in order to automatically optimize geometric shapes such as multipoles, lens arrays and nanotip-geometries.

BEMdraw is not limited to the creation of closed solids because the BEM method often requires manipulation of individual surfaces. For example, the outer face of a thin conductor can often be removed from the computational domain without affecting the on-axis fields. This not only reduces triangle count, it also significantly reduces the condition number of the matrix to be inverted. We therefore constructed BEMdraw such that it supports 3D surfaces analogously to 3D solids.

Complicated 3D geometries can be created in BEMdraw in a variety of ways, but the first step is typically constructing a cross-section as an open or closed polyline. A polyline consists of a sequence of 2D or 3D vertices, connected by straight or curved segments. There is built-in support for chamfering and filleting corners in polylines even in case the connecting segments are curved.

A 3D object can be constructed from a polyline by extruding or revolving it around an axis. In the case of a closed polyline this produces a 3D solid, whereas non-closed polylines or closed wires create 3D surfaces. Individual 3D objects can be scaled, repositioned and rotated whereas multiple solids can be combined using boolean operations. Newly formed creases as a result of boolean operations can be rounded and multiple occurrences of the same geometry can be made using rectangular or polar array operations. For fine control of the BEM method it is possible to extract the outer shell of a solid and subsequently modify the individual faces.

The script language for script.geom encourages the use of intermediate variables to define the geometry. Apart from strings, integers, floating point numbers and 2D/3D vertices, supported data types include polylines, coordinate transforms, solids and surfaces. Mathematical operators are defined for the basic types, but also for the geometric types. Consequently, subtracting an array of cylinders from a brick, with a simple minus sign, drills a series of holes. This makes the language extremely compact and powerful. Variables can also be defined on the command-line for boolean, integer, floating point and string datatypes. To facilitate debugging, all intermediate variables can be printed including geometric variables that can be ‘printed’ as STL meshes in separate files.

The typical output of BEMdraw is a visualization mesh in STL format. To use this mesh for particle tracking it first needs to be remeshed using the BEMmesh program, and subsequently BEM equations can be solved with the BEMsolve program. The result of BEMsolve can be used in GPT to track particles through the correct fields of the defined geometry.

Apart from creating complex 3D objects from scratch, BEMdraw can also read externally defined solids from STEP format. Such solids can be modified with the exact same operations, making it possible to drill additional holes, extract the shell, scale and transform, apply symmetry, combine them with other shapes, etc.

BEMdraw is not suitable for modeling class-A freeform surfaces and sculpture.

# 1.1 Polylines and cross-sections

The first step in creating a solid in BEMdraw is typically creating a cross-section represented by a polyline. In a later stage such cross-sections can be extruded or revolved to create 3D geometries. A polyline is a two-dimensional chain of vertices connected by either straight or curved segments. Both vertices and segments may have additional properties such as rounding and curve information. Polylines are either drawn in the xy-plane using 2D coordinates, or in the xyz-plane using 3D coordinates. Entire polylines can be repositioned using coordinate transforms.

# 1.1.1 Basic syntax: line, close and closewire

The basic syntax for a polyline with straight edges is concatenating a number of (x,y) vertices and linear segments with arrow notation. For example, the filled rectangle shown at the right can be drawn as:

$$
\begin{array}{r l}\text { poly }&= \{- 1, 1 \} \rightarrow \text { line } \rightarrow \{- 1, 3 \} \rightarrow \text { line } \rightarrow\\&\quad \{1, 3 \} \rightarrow \text { line } \rightarrow \{1, 1 \} \rightarrow \text { line } \rightarrow \text { close }\end{array}
$$

![](images/921ec6cce5025834d54599c580dedc4a06863f7cddfd8fb2bec718be619cd96c.jpg)

where the last close indicates that the last segment connects to the first vertex of the polyline, and that the polyline should be interpreted as a filled surface. As linear

segments are very common and don’t contain additional information BEMdraw assumes linear segments when line segments are omitted. The previously mentioned rectangle can therefore be simply specified as follows:

$$
\text { poly } = \{- 1, 1 \} \rightarrow \{- 1, 3 \} \rightarrow \{1, 3 \} \rightarrow \{1, 1 \} \rightarrow \text { close }
$$

It is important to note that omitting the last close will not result in an error condition. Instead, the last edge from (1,3) to (1,1) closing the polyline will simply not be present, resulting in the figure shown at the right:

$$
\text { poly } = \{- 1, 1 \} \rightarrow \{- 1, 3 \} \rightarrow \{1, 3 \} \rightarrow \{1, 1 \}
$$

This polyline is an open wire, and such wires are perfectly valid objects that can be extruded and revolved. This can be very helpful in modelling BEM surfaces where the outer face of a conducting thin electrodes can typically be omitted.

![](images/6512b7aa664fc1b4cdd19cf1736053d07fb3b716f1c8baced1ff1020efb678cf.jpg)

In some special cases one could wish to close the polyline without filling it, as shown at the right. The notation to use is closewire instead of close:

$$
\text { poly } = \{- 1, 1 \} \rightarrow \{- 1, 3 \} \rightarrow \{1, 3 \} \rightarrow \{1, 1 \} \rightarrow \text { closewire }
$$

The underlying logic is that such a closed -but not filled- polyline results in a hollow structure when extruded or revolved, without volume. This functionality has some overlap with the outershell command that creates a volumeless shell from the outer faces of a solid.

![](images/ff6fe8c438bf2f3c0a698c685a6c21fc5823e4d960702a63038ff9d381e5e259.jpg)

The writeWIRES command, described in section 1.9.8, can be used to write any polyline to an external file for further visualization. A closed polyline describes a surface and this surface can be written to an external file using for example the writeSTL command described in section 1.9.5.

# 1.1.2 Curved segments: arc

Curve information can be added to segments between the adjacent vertices in a polyline. For example, to make the side-edge of the previous polyline a circular arc via point q=(1.5,2), the following notation can be used:

$$
\mathbf {q} = \{1. 5, 2 \}
$$

p = {-1,1} -> {-1,3} -> {1,3} -> arc via q -> {1,1} -> close where we make use of the ability to define intermediate variables representing (x,y) points.

![](images/2649331e23566025e4fcbe7d6f79dbb637c14eaca787c5ba2051babd81800d2e.jpg)

Alternative curve specifications are listed below in Table 1-A

Table 1-A: Curved polyline specifications. 

<table><tr><td>Curve specification</td><td>Description</td></tr><tr><td>arc via {x,y}</td><td>Circular arc via the specified (x,y) point</td></tr><tr><td>arc start tangent angle</td><td>Circular arc, starting in the direction given by angle</td></tr><tr><td>arc end tangent angle</td><td>Circular arc, ending in the direction given by angle</td></tr><tr><td>arc bezier start,end,weight</td><td>Bezier curve with given weight that starts in direction start, and ends in direction end.</td></tr><tr><td>arc parabolic start,end</td><td>Parabolic arc that starts in direction start and ends with direction end.</td></tr><tr><td>arc elliptic start,end,via</td><td>Elliptic arc that starts in direction start, ends in direction end, and passes via point via.</td></tr><tr><td>arc hyperbolic start,end,via</td><td>Hyperbolic arc that starts in direction start, ends in direction end and passes via point via.</td></tr></table>

All directions can be specified either as unnormalised {x,y} vectors, or as angles in degrees measured counter clockwise starting from the x-axis.

# 1.1.3 Rounding and cutting corners: chamfer and fillet

Smoothing the geometry is for electrostatic applications so common that we introduce built-in support: All vertices can be postfixed by chamfer d or fillet r to specify a chamfer distance d or filleting radius r respectively. Please note that these operations affect both edges adjacent to the vertex and they are meant for relatively small modifications of the shape. The result is a polyline that passes close, but not precisely through the specified vertex.

Corners in a polyline can be cut at distance d using the chamfer d command. The specified distance d implies the corner to be cut by a straight line, where the endpoints of the line are located a distance d from the vertex. The notation is adding chamfer d after each vertex to be chamfered. For example:

p = {-1,1} -> {-1,3} -> {1,3} -> {1,1} chamfer 0.5 -> close results in the polyline shown at the right.

Rounded corners with fixed radius of curvature r can be created using the fillet command. The notation is specifying fillet r after each vertex to be rounded. For example:

p = {-1,1} -> {-1,3} -> {1,3} -> {1,1} fillet 0.5 -> close results in the polyline shown at the right.

The combination of curved segments and rounded corners is also possible, as shown on the right where one of the corners of a curved edge is filleted using:

q = {1,1} fillet 0.5

p = {-1,1} -> {-1,3} -> {1,3} ->arcvia {1.5,2} -> q -> close where we make use of the fact that filleting and chamfering information is part of the vertex and can be stored in a variable alongside the (x,y) coordinates.

![](images/ac8373e3736a6f8fc6bfb30aaaa9cd9ab6743c73f7b6d76f9a8febf2cda60ff6.jpg)

![](images/b14b97dc18ca0ccb7b518aee7d885014583a1ab945622a4b76c13292b75e730d.jpg)

![](images/89ff1c5e48b029f79ed6132a124102ca462f07cef0f8979b25081962b19ee5c3.jpg)

A side-effect of rounding corners is that this forces a mesh with small triangles at edges, and this in turn can significantly increase numerical precision for electrostatic applications. The is because surface charge density changes rapidly near edges, and this can only be captured with small triangles.

Often it is best to perform chamfer and fillet operations by adjusting the polyline as described above. However, sometimes this is very inconvenient and this is plain impossible when the edge to be modified is a 3D curve. Please see sections 1.5.5 and 1.5.4 for a description of chamfer and fillet operations on 3D edges of solids.

# 1.1.4 Concatenating polylines

For complex geometries it is possible to concatenate individually defined polylines with the same -> notation.

poly1 = a -> b -> c -> d

poly2 = e -> f -> g

poly = poly1 -> poly2 -> close

# 1.2 Precision

BEMdraw is a numeric geometric modeler and consequently it has limits in terms of achievable precision. Many operations involve comparisons between floating point numbers, for example to determine if a face of one geometry overlaps with another face in the same geometry. BEMdraw has limits both in absolute and relative precision.

# 1.2.1 Absolute precision

The internal precision, or confusion as it is often named, in BEMdraw is fixed at 10-7 . This implies that all vertices, faces or volumes that lie within this distance are considered to overlap.

For good numerical precision, all drawing should be done in units that are natural to the smallest feature size of the object. Typically, this is millimeters but for FEG-tip design it could be that micrometers or even nanometers are a better match. It is important to never scale such a nano-geometry to units of meters in any intermediate step, as this will cause a total loss of precision. Instead, the output routines such as writeSTL should be called correctly by specifying the intended units. Only the output routines can scale micrometer-sized features to units of meters.

Please see the examples below, where extrude creates a nanometer-sized solid from a polyline by extending its height perpendicular to the plane of the polyline.

```txt
BADpoly = {1e-9,1e-9} -> {1e-9,3e-9} -> ... # STOP! Never do this 
```

STOP! This will never work because geometric features smaller than 10-7 are used. There is zero need to continue this example since this will never work, regardless of the following steps. Do not do this.

```erlang
poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close
solid = poly -> extrude 1 -> scale 1e-9. # STOP! Never do this 
```

Although the polyline is nicely specified in ‘natural’ units, as is the extrude command, there still is a total loss of precision by scale because the result after scaling has a feature size below 10-7 . This is arguably worse than the first example since the numerical mistake is harder to spot. Furthermore, please note that even scaling the resulting solid up again to units of nanometers does not recover the original shape: The numerical damage has been done. This is bad.

```txt
poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close
solid = poly -> extrude 1
writeSTL(solid -> scale 1e-9,"correct.stl",5) # STOP! Never do this 
```

Nope, the scale inside writeSTL still ruins it all. Just writing the same mistake on a different line will not make the problem disappear. Just do not scale below feature sizes below 10-7 , ever.

```txt
poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close
solid = poly -> extrude 1
writeSTL(solid in nm, "correct.stl", 5) 
```

YES! This is the one and only way to design geometries in nanometers without loss of precision. It instructs BEMdraw to scale down the STL file assuming the correct units, while still being able to make use of sensible confusion settings during all numerical comparisons that occur during modelling.

# 1.2.2 Relative precision and imprint

Due to a bug in a previous version of the underlying OpenCascade modeler that BEMdraw is based upon, triangles with aspect ratio’s larger than 1:1000 were positioned incorrectly. This problem seems to be solved, but we keep the description of the workaround in case it resurfaces under different conditions.

An example where this error occurred in the past is meshing a disk with a very large outer radius having one or more tiny apertures in the center. As shown in the image at the right, the apertures were incorrectly meshed and are not even circular.

```txt
rmin = 0.1 ; rmax = 5000
zmin = -0.1 ; zmax = +0.1
cyl = cylinder({0,0,zmin},{0,0,zmax},rmax)
holes = cylinder({0,0,zmin},{0,0,zmax},rmin)
-> carry 3,{3*rmin,0,0} -> carry 3,{0,3*rmin,0}
writeSTL(cyl-holes, "error.stl", 10) 
```

![](images/80bae61e20f85ca8dfa75248c3c55f0fac3de75c4f42a43250739e90e1956397.jpg)

<details>
<summary>natural_image</summary>

Abstract geometric pattern with radial lines and a central diamond-shaped cluster (no text or symbols)
</details>

The triangulation of small features in large geometries always carries the risk that one or more triangles will end up in the wrong place. We therefore created the imprint command to localize small features. This causes the small features to be triangulated without accessing the large geometry that they are part of, thereby preventing any potential aspect ratio issues. The before mentioned small apertures can be better meshed by imprinting a sphere around the small apertures.

$$
\text {   roi   } = \text {   sphere   } (\{0, 0, 0 \}, 1)
$$

$$
\text { writeSTL(cyl - holes   ->   imprint   roi,   "corrected.stl",   10)}
$$

Please note that in the above example imprinting other shapes around the apertures would have produced similar results. Shown at the right is for example the result of imprinting an axis aligned box:

$$
\text { roi } = \text { aabox } (\{-. 7, -. 7, z \min \}, \{. 7,. 7, z \max \})
$$

Although many shapes can be imprinted we recommend using spheres because they prevent meshes being formed where a large number of edges all go to the same vertex. The latter makes it easier for BEMmesh to create a proper mesh for solving BEM equations.

![](images/917a4fbd27dce01bde3f6898ea07e057de61da8ee83a72107f89bc7628be9068.jpg)

<details>
<summary>natural_image</summary>

Abstract geometric pattern with radial lines and a central grid of white circles (no text or symbols)
</details>

![](images/10c2e613c0db48e36580b3a1e26ca96075ecdb070d50c38f3264c6fb0eb776e5.jpg)

<details>
<summary>natural_image</summary>

Symmetrical geometric pattern with a central grid of white circles and radiating lines, no text or symbols present.
</details>

# 1.3 Notation

BEMdraw parses an ASCII file with a relatively simple expression language with the usual variables and data-types. For example, the first polyline in the previous section could also have been defined as:

```erlang
a = { 1,1}
b = { 1,3}
c = {-1,3}
d = {-1,1}
poly = a -> b -> c -> d -> close 
```

Furthermore, intermediate variables can not only be specified, they can be calculated in order to construct something like the following that gives the exact same result:

```txt
dx = 2
dy = 2
center = {0,2}
a = center + { dx/2, -dy/2}
b = center + { dx/2, dy/2}
c = center + {-dx/2, dy/2}
d = center + {-dx/2, -dy/2}
poly = a -> b -> c -> d -> close 
```

Variables can be printed with a print statement:

```txt
print dx
print a 
```

will print 2 and {1,1} to the terminal respectively. Printing a shape can be useful for diagnostic purposes, and in that case a brief description of the shape type and its bounding box are given.

Points can be vectorially added and subtracted, the usual mathematical expressions such as sin and sqrt are defined in the normal way, parenthesis are supported, and so forth and so on. The following sections describe in more detail supported data types, operations and functions. The latter includes geometrical functions such as the computation of the volume of a 3D object.

# 1.3.1 Data types: Boolean, integer, float, string, vertex, shape, …

All data-types supported by the parser are provided in Table 1-B below. The rules regarding data-types are slightly more strict compare to the C-language, and for example an integer being not-zero does not automatically equal ‘true’ in an if-statement. In that specific case, if(expression!=0) should be used where we make use of the != operator defined in section 1.3.2.

Table 1-B: Data-types are supported by the parser. 

<table><tr><td>Type</td><td>Description</td></tr><tr><td>Booleans</td><td>True or false</td></tr><tr><td>Integers</td><td>Signed 64-bit</td></tr><tr><td>Floating point values</td><td>64-bit IEEE 754</td></tr><tr><td>Strings</td><td>ASCII string</td></tr><tr><td>xy-point</td><td>Two floating point values</td></tr><tr><td>xyz-point</td><td>Three floating point values</td></tr><tr><td>Coordinate transform</td><td>Position, orientation, scale and mirror</td></tr><tr><td>Polyline</td><td>Vertices with rounding information and connecting edges</td></tr><tr><td>Shape</td><td>Any 3D geometry</td></tr></table>

# 1.3.2 Operators: +, -, /, etc

Most operations are defined for each datatype whenever reasonable. The list of supported operators is shown in Table 1-C below where we would like to emphasize one major difference with the C-language regarding integer division: Integer by integer division gives a floating-point value whereas a double forward slash must be used to force truncated integer division. Consequently:

3/2 yields 1.5 and the result is not truncated to 1 as is done in C and related languages.

3//2 yields 1 (as integer)

The reason for this deviation is that we encourage drawings to be made in ‘natural’ units, and often this results in integer values for distances specified in millimeters. In our view an 11 mm diameter pipe should have an 11/2 mm radius, and this only works with the above operator definition.

Another noticeable difference with the C-language is that an exponential operator is available as ^. Analogously to the division operator, the result is always a floating-point value even if both arguments are positive integers. This prevents overflows, and round(a^b) can be used in the rare case where an integer result is needed.

Table 1-C: List of supported operators including associativity rules. 

<table><tr><td>Symbol</td><td>Description for numeric types</td><td>Associativity</td><td>Notes</td></tr><tr><td>()</td><td>Parenthesis (grouping)</td><td>Left-to-right</td><td></td></tr><tr><td>+, -</td><td>Unary plus, minus</td><td></td><td></td></tr><tr><td>^</td><td>Exponential</td><td>Right-to-left</td><td></td></tr><tr><td>*, / //</td><td>Multiplication, division truncated integer division</td><td>Left-to-right</td><td></td></tr><tr><td>+, -</td><td>Addition, subtraction</td><td>Left-to-right</td><td>String concatenationBoolean operation for geometries</td></tr><tr><td>&lt;, &lt;= &gt;, &gt;=</td><td>Relational less than (or equal to)Relational greater than (or equal to)</td><td>Left-to-right</td><td></td></tr><tr><td>!=, ==</td><td>Relational is not equal to/is equal to</td><td>Left-to-right</td><td></td></tr><tr><td>and, &amp;&amp;</td><td>Logical AND</td><td>Left-to-right</td><td>Boolean operation for geometries</td></tr><tr><td>or, ||</td><td>Logical OR</td><td>Left-to-right</td><td></td></tr><tr><td>? :</td><td>Ternary conditional</td><td>Right-to-left</td><td></td></tr><tr><td>-&gt;</td><td>Sequence</td><td>Left-to-right</td><td></td></tr><tr><td>=</td><td>Assignment</td><td>Right-to-left</td><td></td></tr></table>

# 1.3.3 Built-in functions: sqrt, sin, cos, …

The list of functions for simple datatypes like integers and floating point values is given in Table 1-D. It is the usual set, with the additional of random number generators for either uniform or normal distributions. Functions for computational geometry are defined in section 1.3.4.

Table 1-D: Supported functions for numeric datatypes. 

<table><tr><td>Name</td><td>Description</td></tr><tr><td>defined(x)</td><td>true if x is defined, false otherwise</td></tr><tr><td>sin(x)</td><td>sine of x in radians</td></tr><tr><td>cos(x)</td><td>cosine of x</td></tr><tr><td>tan(x)</td><td>tangent of x</td></tr><tr><td>asin(x)</td><td> $sin^{-1}(x)$  in range  $[-π/2, π/2], x ∈ [-1,1]$ </td></tr><tr><td>acos(x)</td><td> $cos^{-1}(x)$  in range  $[0, π], x ∈ [-1, 1]$ </td></tr><tr><td>atan(x)</td><td> $tan^{-1}(x)$  in range  $[-π/2, π/2]$ </td></tr><tr><td>sinh(x)</td><td>hyperbolic sine of x</td></tr><tr><td>cosh(x)</td><td>hyperbolic cosine of x</td></tr><tr><td>tanh(x)</td><td>hyperbolic tangent of x</td></tr><tr><td>asinh(x)</td><td>Area (inverse) hyperbolic sine of x</td></tr><tr><td>acosh(x)</td><td>Area (inverse) hyperbolic cosine of x</td></tr><tr><td>atanh(x)</td><td>Area (inverse) hyperbolic tangent of x</td></tr><tr><td>log(x)</td><td>Natural (base-e) logarithm of x.</td></tr><tr><td>log10(x)</td><td>Common (base 10) logarithm of x.</td></tr><tr><td>log2(x)</td><td>Binary (base-2) logarithm of x</td></tr><tr><td>log1p(x)</td><td>High precision version of  $\log(1+x)$  for small x</td></tr><tr><td>exp(x)</td><td>Base-e exponential of x</td></tr><tr><td>exp2(x)</td><td>Base-2 exponential of x</td></tr><tr><td>expml(x)</td><td>High precision version of  $\exp(x) - 1$  for small x</td></tr><tr><td>sqrt(x)</td><td> $\sqrt{x}, x ≥ 0$ </td></tr><tr><td>cbrt(x)</td><td> $x^{1/3}$ </td></tr><tr><td>abs(x), |x|</td><td>|x|</td></tr><tr><td>ceil(x)</td><td>Smallest integer $^{1}$  not less than x</td></tr><tr><td>floor(x)</td><td>Largest integer $^{1}$  not greater than x</td></tr><tr><td>round(x)</td><td>Integer nearest to x</td></tr><tr><td>round(x,n)</td><td>Round x to n digits of precision</td></tr><tr><td>trunc(x)</td><td>Round x towards zero</td></tr><tr><td>erf(x)</td><td>Error function  $\frac{1}{\sqrt{\pi}}\int_{0}^{x}e^{-t^{2}}dt$ </td></tr><tr><td>erfc(x)</td><td>Complimentary error function 1-erf(x)</td></tr><tr><td>tgamma(x)</td><td>Gamma function of x</td></tr><tr><td>lgamma(x)</td><td>Natural logarithm of the absolute value of the Gamma function of x</td></tr><tr><td>random()</td><td>Pseudorandom number from uniform distribution between 0 and 1</td></tr><tr><td>random(a,b)</td><td>Pseudorandom number from uniform distribution between a and b</td></tr><tr><td>randomint(a,b)</td><td>Pseudorandom integer between a and b, inclusive.</td></tr><tr><td>randomgauss(c,s)</td><td>Pseudorandom number from normal distribution with center c and width s</td></tr></table>

Please note that the trigonometric functions assume their parameters to be specified in radians, whereas most drawing commands such as revolve assume the angle parameter to be specified in degrees.

# 1.3.4 Geometric computation

A separate set of functions is provided for geometrical variables, see Table 1-E. The set includes for example functions to calculate the volume of an object, or a test to see if two shapes overlap. For example:

```txt
brick = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close->extrude 0.5
cyl = cone({1,2,0},{1,2,1},0.5,0.2)
print connected(brick,cyl)
print volume(brick-cyl)
print area(brick-cyl) 
```

prints true, 1.85666 and 11.6869 respectively.

![](images/5540464a63d2bf00cd4351473b7ef8d15b3e30f589a042be3a328e67dbe4012e.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a rectangular block and a conical cone (no text or symbols)
</details>

Table 1-E: Functions for geometrical computations 

<table><tr><td>Name</td><td>Description</td></tr><tr><td>isempty (x)</td><td>true if x is empty, false otherwise</td></tr><tr><td>connected (g1, g2)</td><td>True if there is any overlap between geometries g1 and g2, false otherwise</td></tr><tr><td>in (g1, g2)</td><td>True if g1 is completely inside g2, false otherwise</td></tr><tr><td>distance (g1, g2)</td><td>Nearest distance between geometries g1 and g2.</td></tr><tr><td>distance (g, {x, y, z})</td><td>Nearest distance between geometry g and given point (x, y, z)</td></tr><tr><td>volume (g)</td><td>Total volume of the outershell of geometry g.</td></tr><tr><td>area (g)</td><td>Total surface area of geometry g.</td></tr></table>

The target relative precision for the volume and area calculations is set to $1 0 ^ { - 6 } .$

# 1.4 Creating 3D objects

Solids and 3D surfaces are typically created by extruding or revolving a polyline. More complex shapes can be created by smoothly connecting shapes using a loft operation or sweeping a cross-section along a path. The windings of a coil can be created analogously to a sweep where the cross-section is first subdivided.

<table><tr><td><img src="images/2a38a1f319738ec91715f14cdd0be7fb6b4eaf5dac0ce5766251c460d9f44f1b.jpg"/></td><td><img src="images/0b4d94e3331e82bea69788c8dd59abf8130e34e021a0f09744aa42ddf622bfd0.jpg"/></td><td><img src="images/3033b3967f59fa00551a3a521f75a278231c8ba3059007a350cd21df878bf8d5.jpg"/></td></tr><tr><td>extrude</td><td>revolve</td><td>loft</td></tr><tr><td><img src="images/54a445978ce8c40616228662a55cabc358e07124962895a1cdb38c8113cc28a3.jpg"/></td><td><img src="images/782cbbd1fa4b065ebb6a17f15c9c3608800bfc6ebcf2268dd8b8e98171259167.jpg"/></td><td><img src="images/3b650fd85781fa2c6637cb0b40a7ebe18dd60746b1658b3f40c8e144613bd4a5.jpg"/></td></tr><tr><td>sweep</td><td>coilwires</td><td>subdivide</td></tr></table>

# 1.4.1 Extrude

solid = polyline -> extrude height solid = polyline -> extrude {a,b}

Create a solid by extending the height of the polyline to h or between a and b.

The extrude command creates a solid by extending the height of a polyline in the direction perpendicular to the plane of the polyline. If the polyline is not rotated, this is the z-direction. If only the height h is provided, the resulting object runs from 0<z<h, otherwise it runs from a<z<b where a and b must be enclosed in curly braces.

For example, the following script creates a solid with height of 0.5. poly = {-1,3} -> {-1,1} -> {1,1} -> {1,3} -> close solid = poly -> extrude 0.5

If the polyline being extruded is not closed, or if it is a closed wire, the same extrude commands can be used. The result however will be a ‘vertical’ surface following the shape of the wire, without volume. For example:

poly = {-1,3} -> {-1,1} -> {1,1} -> {1,3} -> closewire solid = poly -> extrude 0.5

![](images/cc0d8644e5b0b905df41f4874fb1b03f04a44d4b1b16e13a68ca1df7ec13ff44.jpg)

![](images/3db42511640930f6eab2a735f3487820e7b2583b22102bf2213394228dd6aa4d.jpg)

# 1.4.2 Revolve

solid = poly -> revolve {ax,ay,az} [origin {ox,oy,oz}] solid = poly -> revolve {ax,ay,az},b [origin {ox,oy,oz}] solid = poly -> revolve {ax,ay,az},{a,b} [origin {ox,oy,oz}]

Create a solid by rotating a polyline around given axis {ax,ay,az} over 360 degrees, from zero to b degrees, or over an angle between a and b. All of the above options can include an optional origin (ox,oy,oz) of rotation.

The revolve command creates (part of a) cylindrically symmetric object by revolving a polyline along a given axis. This axis does not need to be normalized, but it must always be specified. The basic version of revolve rotates 360 degrees:

poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close solid = poly -> revolve {1,0,0}

A limiting rotation angle a can be specified, revolving the polyline from zero to b degrees counterclockwise. For example:

solid = poly -> revolve {1,0,0},15

Alternatively, a pair of angles can be specified analogous to the extrude command to also specify the starting rotation angle.

![](images/6377e6810dd9da0b0793d72a5abc423767e04ce51e38834014574174a0e1ce5c.jpg)

<details>
<summary>natural_image</summary>

3D rendered image showing a cylindrical object and a square block, both without any text or symbols.
</details>

If the polyline being extruded is not closed, the wires will be swept around the given axis creating a curved 3D surface. If the polyline is a closed wire, the result will be a hollow structure and in case the angle of revolution is less than 360 degrees it will have no end-caps.

```erlang
poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> closewire
solid = poly -> revolve {1,0,0}, 15 origin {0,1,0} 
```

If the origin of rotation of the polyline to be rotated is not (0,0,0) it is possible to translate the polyline to the correct origin as explained in section 0, revolve, and translate back again. The shorthand notation for this is to specify the origin {ox,oy,oz} as last parameter. Setting the origin to the edge of our polyline gives for example:

```txt
solid = poly -> revolve {1,0,0}, 15 origin {0,1,0} 
```

![](images/942cdf9e6b50febc9fbe77a28bce993acaa92149214d05b563d37903368fbf2f.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a gray rectangular frame with no text or symbols
</details>

![](images/71d9cc209b4659e00b68dd4fb5257918e82274c8d6a55dce572369b2804dc8c3.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a flat, wedge-shaped object with a small green and white coordinate axis indicator (no text or symbols)
</details>

# 1.4.3 Loft

```txt
solid = loft(surface, surface)
surface = loft(polyline, polyline) 
```

Gradually adjust the shape of the given surfaces or polylines from one to the other.

Gradual transitions form one shape into another shape can be created using a loft operation. If the source operands are faces, the resulting shape is a solid that smoothly connects the given faces. An example is given at the right connecting a circle at the top with a squarish base using the following lines:

```erlang
c1 = circle({0,0,0},.5) -> translate {0,0,0.5}
c2 = fdcircle(1,{0,0},{0,0},{0,0},{0,0.2})
cloft = loft(c1,c2) 
```

The same procedure operated on the edges of the faces results in a surface smoothly connecting these edges, instead of a solid connecting the faces. This is shown in the example at the right created using:

```erlang
c1 = circle({0,0,0},.5) -> closewire -> translate {0,0,0.5}
c2 = fdcircle(1,{0,0},{0,0},{0,0},{0,0.2}) -> closewire
cloft = loft(c1,c2) 
```

![](images/b44bbde473f5fdd6e41d62319ac85b90fb1c0b51c6c702f74ff25762314b2df0.jpg)

<details>
<summary>natural_image</summary>

3D rendered geometric shape resembling a truncated cone or frustum (no text or symbols)
</details>

![](images/c730d7d5ca5a83e2c456785e6680194b48b629cd1fb310b916f3d0990ed01bff.jpg)

<details>
<summary>natural_image</summary>

3D rendered geometric shape resembling a conical frustum or truncated cone (no text or symbols)
</details>

Due to the complicated nature of the lofting process the target precision is set at 10-6 .

# 1.4.4 Sweep

```julia
solid = sweep(section, spine [, rail]) 
```

Creates a pipe like geometry by sweeping the given section along the spine, optionally oriented by given rail.

The sweep command creates 3D pipes with constant cross section where the overall path of the pipe is given by the spine. The spine itself can be any open or closed path in 3D space. It is recommended, but not enforced, that the spine either intersect the section or lies at an edge or corner point of the section.

The sweep procedure is schematically outlined at the right, where the leftmost plot shows the section and the spine and where the rightmost plot shows the resulting shape. The plots were created by sweeping an axis-aligned rectangle along a filleted polyline using the following commands:

```erlang
section = aarect({-1,-1},{1,1})
spine = {0, 0,0} ->
{0, 0,10} fillet 3 ->
{0,10,10} fillet 3 ->
{10,10,10}
skin = sweep(section,spine) 
```

![](images/c7a22c11c8e977bc79de65f04b73d8a7e1185acdeb93a4a044bcf72e440752fd.jpg)

<details>
<summary>natural_image</summary>

Two 3D-rendered metal structural elements: a curved bracket and a rectangular L-shaped block (no text or symbols)
</details>

There is some guesswork involved to determine the orientation of the section along the spine. For simple geometries this typically works just fine, but for more complex geometries it is often needed to explicitly define the orientation of the section using the rail parameter. This rail be either be a 3D curve, or a surface touching the spine. In the first case the orientation of the section follows the direction between the spine and the rail. In the latter case, it is the surface normal at the location of the spine that defines the orientation. Further explanation is given below.

# 1.4.4.1 Rail defined by a wire

A curved wire that runs alongside the spine at some distance can be used to guide the sweeping process. The rail defines the orientation of the cross section, whereas the spine defines the location. An example of a curved rail being used to modify the orientation of the cross section is shown at the right. The left plot shows the spine as a thick tube, being a circle with a small octupole

![](images/4604548a1453173560c23403e6c8c877620ab948674353636a039a2d0ae56656.jpg)

<details>
<summary>natural_image</summary>

Two 3D-rendered mechanical or architectural cutouts, one wireframe and one smooth, with no visible text or symbols.
</details>

component in the plane of the circle. The rail is shown as a thin tube being a circle with a modification out of this plane. The right plot shows the resulting wobbly shape, including spine and rail.

Because of the complex nature of the example, the distance between the spine and the rail is not constant. The example is constructed to show what happens in such cases: Initially both the spine and the rail touch one corner of the rectangular cross section. However, where the spine keeps lying at an edge of the resulting geometry, the rail is only used for the orientation and it does not become a boundary of the resulting shape.

The following commands were used to create the plots.

```txt
section = aarect({-0.4,0.4},{0,0}) -> xy2zx -> translate {1,0,0}
spine = frcircle(1.0,{0,0},{0,0},{0,0},{0.0,-0.04}) -> closewire
rail = fzcircle(1.4,{0,0},{0,0},{0,0},{0.0,0.12}) -> closewire
skin = sweep(section,spine,rail) 
```

Please note that in the above example the spine needs to be converted to a wire using closewire since the frcircle command used to create the shape creates a surface. For reasons of readability we also do this for the rail, whereas it is not strictly needed since fzcircle already produces a wire.

# 1.4.4.2 Rail defined by a surface

Another method to define the orientation of the section during a sweep operation is by providing a surface that touches the spine. In that case it is the normal of the surface, at the location of the spine, that is used to orient the cross section. The remainder of the surface is ignored. An example is given at the right, where the large curved surface is the rail, the tube touching the rail surface is the spine and the blue area is the cross section to be swept.

The image at the right shows the resulting shape after the sweep command, including the spine and the rail for reference. The code itself to produce this shape is slightly more complicated compared to the other simpler cases shown before, so let’s go through this step by step. First, we define some basic parameters so that we can easily use the same code with different settings.

```ini
# Parameters
zin = 12
zout = 15
rin = 10
rout = 12
angle = 120
rfill = 2 
```

![](images/b526492cc308903b691017e7315d61ff46996681b51863c687e7e9188df74a57.jpg)

<details>
<summary>natural_image</summary>

3D rendered model of a curved metallic object with a small blue object on top (no text or symbols)
</details>

![](images/5f71b0ab5d7a8a7a36ac7f20962f42097712719540a1d6ddaba5c10174ebee8e.jpg)

<details>
<summary>natural_image</summary>

3D rendered metallic object with curved and straight sections, no visible text or symbols
</details>

Subsequently we define a few common subexpressions

```txt
# Common subexpressions
zmid = (zin+zout)/2
rmid = (rin+rout)/2
da = (180/pi) * atan((zout-zin) / rout) 
```

The next step defines basic shape as shown at the right. This shape is created by subtracting two revolved rectangles, and subsequently filleting the inner edges. The reason for the latter is that we wanted to create a nice curved geometry without any sharp corners. A dedicated region-of-interest (roi) is used to select the inner edges to be filleted.

```coffeescript
# Basic Geometry
rev1 = aarect({-zout, rin}, {zout, rout}) -> xy2zx -> 
```

![](images/cba79a97ef69c2dd4e1157f87f1375fd7007d0056b30052d7cc0154c194231cf.jpg)

<details>
<summary>natural_image</summary>

3D rendered image of a gray curved mechanical component with two notches (no text or symbols)
</details>

```erlang
revolve {0,0,1}, {-90,90}
rev2 = aarect({-zin ,rin},{zin ,rout}) -> xy2zx ->
revolve {0,0,1}, 0.5*{-angle+da, angle-da}
roi = ({-zmid, rmid} -> {zmid, rmid}) -> xy2zx ->
revolve {0,0,1}, 0.5*{-angle, angle}
shape = rev1-rev2 -> fillet overlap roi, rfill 
```

Our basic shape contains all components that we need, apart from the section that we define separately. The top face of our basic shape is used as rail, whereas the spine is subsequently selected as the inner edge of the rail surface. Both selections are done using the components command. However, please note that for this to work the topology of the shape first has to be changed to a collection of faces and wires using the outershell and wireframe commands respectively.

![](images/dbd7e2d9991f6b151491e25927f494673a13f8f24c44b38cb9c2b6078d122a2e.jpg)

```txt
# Create sweep from components
section = aarect({zin, rin},{zout, rout}) -> xy2zx
rail = shape -> outershell -> component nearest {rout, 0, zmid}
spine = rail -> wireframe -> component nearest {rout, 0, zin}
skin = sweep(section, spine, rail) # -> duplicate mirrorplane {1, 0, 0} 
```

# 1.4.5 Coilwires

wires = coilwires(section -> subdivide 2^n,spine [,rail])

Creates 2N closed wires in the given section swept around the spine, optionally oriented by given rail

The coilwires command can be used to create the wires of a coil with constant cross section. The inner workings are analogously to the sweep command described in section 1.4.4, and we refer to that section for a description of the section, spine and rail parameters. The crucial difference with the sweep command however is that instead of creating an outer skin the coilwires command creates a large number of wires evenly distributed inside the structure. It relies on the subdivide command described in section 1.4.6 to distribute the wires evenly across the section. Each wire is located at the center of mass of the subdivisions.

Continuing the example of the sweep command described in section 1.4.4.2 where a surface is used as rail, we can create 32 inside wires using the following command: wires = coilwires(section -> subdivide 2^5,spine,rail)

![](images/60ddda9151d6c308f0c3d3f3a32a8cc465a132821b1d8c155e6190413e7ad9ea.jpg)

Subsequently, the wires can be written to be used as a coil in BEMsolve using: writeWIRES(wires,"wires.gdf",5) or written to file for further visualization in ParaView using: writeWIRES(wires,"wires.vtp",5)

# 1.4.6 Subdivide

surfaces = surface -> subdivide N

Subdivides given face into N subfaces each having the same area

This command splits the given surface into N smaller surfaces in such a way that the small surfaces all have the same area. This is an intermediate step in the construction of coils with uniform current density. Here the equal-area subdivide assures that each wire represents the same amount of current.

The subdivide procedure repeatedly cuts each surface into two equal-sized halves, until the final number of N surfaces is reached. This approach requires the number of subdivisions N to be a power of 2. A simple subdivided rectangular example is shown at the right. It was constructed using:

aarect({-3,-2},{3,2}) -> subdivide 2^6

where the 2^6 notation emphasizes that the N must be a power of 2.

![](images/4908c882ff183b34cfed1985589d18c6228288584cb5ed92b708d73ecb12d091.jpg)

<details>
<summary>natural_image</summary>

Blank grid pattern with uniform squares (no text or symbols)
</details>

Non-rectangular shapes can be subdivided as well, as shown in the image at the right. It was constructed using:

```txt
p = {-3,-2} fillet 1.2 ->
{ 3,-2} fillet 1.2 ->
{ 3, 2} fillet 1.2 ->
{-3, 2} fillet 1.2 -> close
faces = p -> subdivide 2^6 
```

![](images/4ae92b5a6ecd15548039e5b7b2b52ac87e043bfeb316751e187a8ec256496df2.jpg)

<details>
<summary>natural_image</summary>

Abstract geometric pattern with interlocking rectangular tiles forming a wavy, grid-like structure (no text or symbols)
</details>

Creating equal-area splits allows for example the optimizations of coil-sections based upon Fourier circles. An example is shown at the right where a somewhat triangular cross-section is subdivided using:

$\mathbf { f d c i x c l e } \ ( 2 \ , \ \{ 0 \ , 0 \} \ , \ \{ 0 \ , 0 \} \ , \ \{ \overline { { { 0 \ . 3 \ , 0 \ } } } \ , \ 0 \ \} ) \ \ \mathbf { \Sigma } \ \to \ \mathbf { s u b d i v i d e } \ 2 \ \hat { \mathbf { \Sigma } } 6 \ \mathbf { \Sigma }$

Splitting more complicated shapes is a relatively time-consuming process and it is normal that it takes many seconds to create thousands of subfaces. However, usually far less than hundred sub-faces are sufficient for an accurate coil description.

The internal algorithm requires the cross-section to be convex because otherwise cutting a surface in two halves might accidentally create three subfaces instead of two. However, we see in practice that this constraint is relatively forgiving. As shown on the right, all mildly concave surface will typically be subdivided without problems.

![](images/2a7a5eb8bd6d517d6f0a35660153f679d5df8fcaec5515121d47d7434db6b790.jpg)

# 1.5 3D modifiers

Once a 3D object is created or imported, it can be modified in several ways. The following commands are described in this section:

<table><tr><td>Command</td><td>Section</td><td>Description</td></tr><tr><td>outershell</td><td>1.5.1</td><td>Creates a hollow shell from the outer faces of a solid</td></tr><tr><td>array</td><td>1.5.2 and 1.5.3</td><td>Creates multiple copies of an object in a linear or polar pattern</td></tr><tr><td>fillet</td><td>1.5.4</td><td>Rounds all or a selection of the edges of a solid</td></tr><tr><td>chamfer</td><td>1.5.5</td><td>Slices all or a selection of the edges of a solid</td></tr><tr><td>component</td><td>1.5.6</td><td>Selects one or more nonconnected objects from a solid</td></tr><tr><td>slice</td><td>1.5.7</td><td>Slices off part of a solid at one side of a plane</td></tr><tr><td>wireframe</td><td>1.5.8</td><td>Collapses the topology of a solid or surface to its edges</td></tr><tr><td>defeature</td><td>1.5.9</td><td>Removes selected features from a solid</td></tr><tr><td>offset</td><td>1.5.10</td><td>Create a surface or solid at a distance from an existing geometry</td></tr><tr><td>complement</td><td>1.5.11</td><td>Reverses the normal of all surfaces</td></tr></table>

Please note that boolean operations that describe methods to combine several solids are described separately in section 1.8.

# 1.5.1 Outershell

surface = solid -> outershell

Creates a hollow shell from the outer faces of a solid

The outershell command creates a volumeless shape of only the outer faces of a solid. Care should be taken about the correct order of operations, and this is demonstrated in the following example containing a rectangular solid brick with a hole in the center. It is drawn and converted into a shell using:

```erlang
poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close
brick = poly -> extrude 0.5
hole = cylinder({0,2,-1},{0,2,2},0.5)
surface = (brick-hole) -> outershell 
```

![](images/25aadf254272f1e2b99e7b2e915a2cb9ff2d0f5a2a65b556c0ebc41899551733.jpg)

The visualization of the end result is exactly the same as not performing the outershell command at all. This is because only the outer faces of a solid are visible, and these remain. For the same reason also the STL output is unmodified.

Although there is no direct visual feedback, the outer edges versus the entire solid are fundamentally different. This becomes apparent if we subsequently select only one quarter of the geometry using the boolean and operation with a quarter slice:

```erlang
slice = {1,3} -> {-1,3} -> {0,2} -> close -> extrude 0.5
faces = surface and slice 
```

Without the outershell operation the result would be a solid with end caps.

If we change the order of operations, and first convert the box to a shell, and subsequently subtract the cylinder, the result is different. In BEMdraw the instructions for the reverse order can be summarized as:

```txt
faces = ((brick->outershell) - hole) and slice 
```

and the result does not contain the edges of the hole. This follows from the logic of the operations: After the outershell command the brick has no inside volume anymore. Subtracting a cylinder will consequently only subtract from the top and bottom faces.

![](images/cce4c58acc91ae9f507d5a76843f68d2128887c3900fff419ee11c3693d0af15.jpg)

![](images/d29a8d706f8d15cf530aa2e35354bb6cd40a9b1f242d84692605dc9364e7c68f.jpg)

In summary, there is a crucial difference between the following two lines:

```txt
faces = ((brick-hole) -> outershell) and slice
faces = ((brick->outershell) - hole) and slice 
```

This difference is by design, and follows from the logic of the operations. Typically, the entire solid must be constructed before the outershell operation should be used, but in some cases the reverse is true. Be careful.

# 1.5.2 Linear array

```txt
geometries = geometry -> array n, {dx, dy, dz}
geometries = geometry -> carray n, {dx, dy, dz} 
```

Create a one-dimensional array of specified geometry containing n items with spacing (dx,dy,dz).

The array command duplicates the specified geometry n times, and positions the end result in equal steps of (dx,dy,dz). The final locations of the geometries are i\*(dx,dy,dz) with i=0,1,2,…,n−1. As an example, a stack of five infinitely thin squares can be created using:

```erlang
poly = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close
stack = poly -> array 5,{0,0,0.2} 
```

![](images/a73f2674b4294d34710c935eb1ca97e4a26183364098c8373cb207379ccc866d.jpg)

<details>
<summary>natural_image</summary>

Stacked beige sheets of paper or document, no text or symbols visible
</details>

When adjacent items overlap in 3D space, the result is a single solid where the individual items are fused together.

The centered array version, named carray, copies the same number of items with the same spacing, but the result is centered around the original position. The final locations are i\*(dx,dy,dz) with i=−(n−1)/2,…,(n−1)/2 when n is odd, and i=−n/2,…,n/2 when n is even. It is just a convenience function for array followed by translate.

# 1.5.3 Polar array

```txt
geometries = geometry -> parray [{dx,dy,dz},] n [,angle] [origin {ox,oy,oz}]
geometries = geometry -> pcarray [{dx,dy,dz},] n ,angle [origin {ox,oy,oz}] 
```

Create a polar array of specified geometry containing n items. Additional optional parameters of the polar array are the direction of the axis {dx,dy,dz}, to be specified before the number of items, angle, the angular spacing between the items in degrees, and the origin or rotation {ox,oy,oz}.

The parray command multiplies the given geometry n times, while rotating subsequent copies of the input-shape around the specified axis. The angle between successive items is given by angle in degrees. When no angle is specified, the total number of items homogeneously fill the full 360 degrees. Natural defaults for direction and origin of the axis are (0,0,1) and (0,0,0) respectively. When adjacent items overlap in 3D space, the result is a single solid where the individual items are fused together.

The importance of the polar array is shown in the following the example in which a shape is defined by drawing only a fraction of it:

```erlang
poly = {6,-1} -> {6,1} -> {0,3} -> {0,-3} -> close
star = poly -> extrude {-1,1} -> parray 6 
```

Here we actually take advantage of the fact that the elements of an array are combined into a single shape.

The polar centered array, called with the instruction pcarray, is a centered version of the polar array: the items are distributed symmetrically in angle with respect to the original shape. Consequently, the original shape is integral part of the resulting array only when the number of items is odd.

# 1.5.4 Fillet

newsolid = solid -> fillet [selection ,] radius

Rounds edges in selection of a solid with specified radius of curvature

Round edges can often be created by appending fillet to the definition of a vertex in a polyline. This is described in section 1.1.3 and this is the recommended procedure. However, when edges need to be filleted after a solid has been constructed, this can be done by applying the fillet command to the entire solid. Without selection, all edges are filleted with specified radius. Typically only a few edges need to be filleted, and this can be specified using one of the selection clauses listed in Table 1-F below.

Table 1-F: Fillet and chamfer options to select edges on 3D solids 

<table><tr><td>No specification</td><td>Select all edges</td></tr><tr><td>overlap geometry</td><td>Select all continuing edges that touch or are at any point inside the given geometry</td></tr><tr><td>in geometry</td><td>Select only continuing edges that are completely inside the given geometry</td></tr><tr><td>nearest geometry</td><td>Select the edge nearest to the given geometry</td></tr><tr><td>nearest {x,y,z}</td><td>Select the edge nearest to the given vertex at location {x,y,z}</td></tr></table>

Filleting off-center holes, or filleting holes in a non-cylindrically symmetric geometry are examples where it is convenient to filleted edges in a later stage. For example, a circular hole in a brick given by

brick = aabox({-1,1,0},{1,3,0.5})

hole = cylinder({0,2,-1},{0,2,2},0.5)

solid = brick – hole

can be filleted using:

solid -> fillet overlap hole,0.1

Please note that without the overlap specification, all edges are filleted giving the result shown at the right. Typically, this is not desired and often an intermediate solid that was used to construct the solid being filleted can be used to guide the filleting process.

![](images/db9aa5a4f4d1a9b5dacc50dcd8f636aa5d84153d1ee6aad9c60847fd5dee222c.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a rectangular block with a circular recess on top (no text or symbols)
</details>

![](images/040a664492a336adfd4b2bbd2c169e9d2cf4032bc0bb1db2ebb06ac719c0c00d.jpg)

# 1.5.5 Chamfer

newsolid = solid -> chamfer [selection ,] distance

Chamfers edges in selection of a solid at specified distance

Chamfered edges can often be created by appending chamfer to the definition of a vertex in a polyline. This is described in section 1.1.3 and this is the recommended procedure. However, when edges need to be chamfered after a solid has been constructed, this can be done by applying the chamfer command to the entire solid. In that case all edges are chamfered at the specified distance. Typically, only a few edges need to be chamfered and this can be specified using one of the selection clauses listed in Table 1-F on page 17.

Chamfering off-center holes, or chamfering holes in a non-cylindrically symmetric geometry are examples where it is convenient to chamfer edges in a later stage. For example, a circular hole in a brick given by

brick = aabox({-1,1,0},{1,3,0.5})

hole = cylinder({0,2,-1},{0,2,2},0.5)

solid = brick – hole

can be chamfered using:

solid -> chamfer overlap hole,0.1

![](images/c8f49e8f71c994ac440857618a4cd2f6f06533efb9239b1c3bb9e8cf68b1aec3.jpg)

# 1.5.6 Component

newsolid = compound -> component n

newsolid = compound -> component selection

Select component number n or a selection of components in a solid that contains several separate objects

The component command selects one or more unconnected components in a compound that contains several objects separated by empty space. Unlike the Boolean operations described in section 1.8, the individual components are never modified: They always end up in the result as a whole, or not at all. The component n command can be used to select the nth unconnected component, where the number n can only be found using trial and error. Alternatively, one of the selection modes listed in Table 1-G can be used to specify a detailed selection.

Table 1-G: Options to select individual components 

<table><tr><td>overlap geometry</td><td>Select all components that touch or are at any point inside the given geometry</td></tr><tr><td>in geometry</td><td>Select all components that are completely inside the given geometry</td></tr><tr><td>nearest geometry</td><td>Select the component nearest to the given geometry</td></tr><tr><td>nearest {x,y,z}</td><td>Select the component nearest to the given vertex at location {x,y,z}</td></tr></table>

A typical example of the use of the components command is the selection of individual parts of a larger geometry imported by readSTEP. Another example is selecting a subset of the result of one of the array commands.

The example below creates a 2D array of cylinders in the variable arr, but only the cylinders that overlap the region of interest roi are kept in the final selection.

cir = circle({0,0,0},0.4) -> extrude 1

arr = cir -> carray 10,{1,0,0} -> carray 10,{0,1,0}

roi = circle({0,0,0},4.5) -> extrude 1

sel = arr -> component overlap roi

This selection is subsequently subtracted from an axis aligned box to have a plate with apertures

box = aabox({-9,-9,0},{9,9,1})

![](images/b602dca946aa214d15a8eb981b551396729ab56854f80e0e61341564d863a1ea.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a square perforated metal plate with uniform holes, no text or symbols visible
</details>

result = box-sel

# 1.5.7 Slice

newsolid = solid -> slice p,normal

Create a new solid by slicing a solid with an infinite plane

The slice command can be used to remove all parts of a solid that are on one side of a cutting plane. The plane must be provided by a point p and a normal, and all material in the positive direction of the normal will be removed.

The example below slices part of the northern hemisphere off a sphere. sphere({0,0,0},1) -> slice {0,0,0.5},{0,0,1}

This command is particularly useful for creating of tip-geometries having integer value for the cristal directions. In that case, the slice command can be used repeatedly to slice off as many faces as needed 2 .

![](images/2f05d3111e2e39302c5e256b1ed2f224e657b438ee40eb623545c456026f61c4.jpg)

<details>
<summary>natural_image</summary>

3D rendered dome-shaped object with a small coordinate axis indicator (x, y) in the corner, no text or symbols present.
</details>

# 1.5.8 Wireframe

wires = geometry -> wireframe

Collapses the topology of a solid or surface to its edges only

The wireframe command converts individual faces of a surface or solid into a structure containing the outer edges of each surface only. The typical use of this command is as intermediate step of selecting an inner or outer edge from a surface. In that case the final step is the use of the component command, see section 1.5.6, to select the desired edge.

# 1.5.9 Defeature

simplification = solid -> defeature selection

Removes selected feature(s) from given solid

Most of the commands described in this manual increase the complexity of a solid, for example using boolean operations or by chamfering or filleting edges. Sometimes however the geometry at hand is overly complex and needs to be simplified. This is typically the case when a STEP file is imported that contains construction details irrelevant for numerical simulations. The defeature command is designed to simplify the task of removing unnessesary features.

The defeature command removes all faces from a solid listed in the given selection. The remaining gap is closed by extending the uv-coordinates of the surrounding faces. This implies that an aperture inside a curved surface will correctly be filled as shown in the following example: First we create an aperture in a pipe using:

```txt
cout = cylinder({ 0,0,-2},{0,0,2},2. )
cin = cylinder({ 0,0,-2},{0,0,2},1.5)
pipe = (cout-cin) -> slice {0,0,0},{1,0,0}
geom = pipe - cylinder({-5,0, 0},{5,0,0},1) 
```

The aperture can be completely removed using:

simp = geom -> defeature nearest {-1.5,0,0}

where the results is shown at the right.

![](images/a29eb6828299e9e9d98c08ec1c7dc55293d7beef9bbb04360e8328b81ceebd07.jpg)

<details>
<summary>natural_image</summary>

3D rendered mechanical part with a curved cutout and a hole, shown in perspective view (no text or symbols)
</details>

![](images/5075bc73a042dce3a53c544f295577a0af1a333823175013fa172f0af46a5c35.jpg)

<details>
<summary>natural_image</summary>

3D rendered mechanical part with curved and straight surfaces, no text or symbols visible
</details>

In the example we used the nearest keyword to remove the feature nearest to the given vertex. The complete list of selection methods is shown in Table 1-H below.

Table 1-H: Defeature options to select one or more faces on 3D solids to be removed. 

<table><tr><td>overlap geometry</td><td>Select all faces that touch or are at any point inside the given geometry</td></tr><tr><td>in geometry</td><td>Select only faces completely inside the given geometry</td></tr><tr><td>nearest geometry</td><td>Select the edge nearest to the given geometry</td></tr><tr><td>nearest {x,y,z}</td><td>Select the edge nearest to the given vertex at location {x,y,z}</td></tr></table>

Apart from ‘undrilling’ apertures, the defeature command can also be used to remove fillets and chamfers from edges and to remove arbitrarily shaped indentations from flat or curved surfaces. The input shape must be a solid, and currently there is no support for defeaturing shells or polylines.

# 1.5.10 Offset

offsetobject = geometry -> offset distance

Creates a surface or solid at the specified distance from the given geometry

The offset command creates a geometry at the specified distance from the given geometry. If the initial geometry is a solid, a positive distance lets the geometry grow by the given amount whereas a negative distance makes it shrink. If the initial geometry is a surface, a positive distance creates an offset surface in the direction of the normal of the surface whereas a negative distance creates an offset surface on the opposite side.

Shown at the right is a cube with an edge length of 1 in blue, and a new solid with a positive offset of 0.5. It was created using:

aabox({0,0,0},{1,1,1}) -> offset 0.5

As can be seen in the illustration, the new surface has rounded edges which are typical for solids that grow in size.

![](images/85bdac091f9aa1c714957399f04190fe32674090668f61254290a84c5dc3ac44.jpg)

<details>
<summary>natural_image</summary>

3D-rendered gray cube with a centered white square, no text or symbols present
</details>

When the specified geometry is a singe face and when a positive distance is specified, an offset face is created at the side of the geometry pointed to by the normal. Alternatively, a new face on the opposite side of the normal is created for a negative distance.

A single face or a geometry being the outer shell, or a part thereof, of a solid can also be offset. This is because in that case all faces automatically have a consistent normal. This is shown at the right, where two sides of a unit cube are offset, both with a positive and a negative distance. First the two sides of the cube, shown in blue at the right, are selected using:

plates = aabox({-1,-1,-1},{1,1,1}) -> outershell -> component overlap aabox({0,0,-0.1},{2,2,0.1})

![](images/5bdc04a151d0d1a80722573491debee909782d8eaad4409314c40fce5cffc58d.jpg)

Subsequently two offset faces are created using:

plates -> offset +0.1

plates -> offset -0.1

The negative offset creates a smaller geometry, and the resulting geometry has a sharp edge. The positive offset, analogously to the box example shown above, has a filleted edge.

A geometry consisting of a touching faces with opposing normals can be creates using the + operator. This was not a good idea in the first place, and offsetting such a shape will not yield any useful results. As demonstrated in the example above, the best way to have consistent normals is creating the outershell of a solid, and subsequently removing undesired (parts of) faces.

If the shape normals are consistently wrong, for example after a STEP import, it is possible to flip the sign of the offset to still get the desired result. This however is confusing, and a better solution is to use the complement command described in 1.5.11to correct the normals and subsequently use a sign that makes sense.

# 1.5.11 Complement

newshape = shape -> complement

Reverses all surface normal in the given shape

The complement command reverses the normals of all faces of a given shape. The direction of the normal is crucial for modelling dielectrics as it must point from high to low permittivity. The best approach is using the outershell of a solid to get normals that consistently point outwards, and in that case there simply is no need to use this command. That’s the aim. But sometimes, for example after a STEP import and some adjustments, the normals can end up being plain wrong. It happens, and complement is a quick fix for those special cases.

# 1.6 Coordinate transforms

Coordinate transforms are essential to position and align objects, to change units of imported geometries, or to anisotropically scale objects in order to study the effect of small deformations. The following coordinate transforms are provided in BEMdraw: Translation, Rotation, Mirroring and Scaling. The exact syntax is provided in Table 1-I shown below.

Coordinate transforms can be combined in any order, but the ordering is unlike the typical mathematical convention. Coordinate transforms must be specified after the shape or polyline, and they read from left to right. Consequently, in the following example newsolid is created by first translating solid over the vector (1,2,3) and subsequently it is rotated 90 degrees around the x-axis:

```erlang
newsolid = solid -> translate {1,2,3} -> rotate {1,0,0},90 
```

The arrow notation is meant as a reminder of the ordering of the sequence of operations.

Table 1-I: Coordinate transforms. 

<table><tr><td>Coordinate transform</td><td>Description</td></tr><tr><td>translate {dx,dy,dz}</td><td>Linearly translate geometry over vector (dx,dy,dz). Note that 3D vectors can also be translated using the + operator.</td></tr><tr><td>rotate {ax,ay,az},d [origin {ox,oy,oz}]</td><td>Orthogonally rotate geometry around arbitrary axis (ax,ay,az) over d degrees with optional origin (ox,oy,oz). The rotation axis does not need to be normalized to unit length.</td></tr><tr><td>mirrorpoint {px,py,pz} mirrorplane {nx,ny,nz} [origin {ox,oy,oz}]</td><td>Mirror geometry in a point {px,py,pz} or in a plane specified by normal (nx,ny,nz) with optional origin (ox,oy,oz)</td></tr><tr><td>scale f [origin {ox,oy,oz}] scale {fx,fy,fz} [origin {ox,oy,oz}]</td><td>Scale geometry isotropic by the given factor f, or anisotropic by (fx,fy,fz), with optional origin (ox,oy,oz)</td></tr></table>

If a chain of coordinate transforms becomes too long or cumbersome, a newline is permitted after the -> in order to continue on the next line. Furthermore, it is possible to define intermediate variables for coordinate transforms. For example, the following is equivalent to the one shown above:

```txt
mytransform = translate {1,2,3} -> rotate {1,0,0},90 
```

```coffeescript
newsolid = solid -> mytransform 
```

Sometimes one needs both the original and the transformed geometries. In that case, it is possible to prepend duplicate to the coordinate transform, instructing BEMdraw to keep the untransformed original. For example:

```txt
twosolids = solid -> duplicate translate {1,2,3} 
```

```txt
or based upon a stored coordinate transform 
```

```txt
twosolids = solid -> duplicate mytransform 
```

A very common coordinate transform is a transformation from the xy-plane, to the zx-plane because polylines are drawn in the xy-plane, whereas beam physics simulations prefer the z-axis as axis of propagation. This coordinate transform is predefined as xy2zx and it is given by:

```txt
xy2zx = rotate {0,1,0}, -90 -> rotate {0,0,1}, -90 
```

Anisotropic scaling, i.e. a scale transformation with different fx, fy and fz scale factors, will typically change the underlying geometry. A 2D example of such a geometric change is a circle turning into an ellipse. In 3D it typically converts a relatively simple surface of revolution into a complicated NURBS surface. Anisotropic scaling is very useful when the effect of small deformations is to be studied, but performance might be reduced because of the complexity of the anisotropically scaled shape.

Please note that the internal precision of BEMdraw is fixed at 10-7 . Scaling down to feature sizes smaller than the internal precision will result in unpredictable behavior.

# 1.7 Built-in shapes

For convenience several polylines and solids with built-in shapes are predefined. They are graphically shown in Table 1-J below. All of these objects can also be drawn using the basic commands, but some of them will turn out to be a considerable challenge to create.

Table 1-J: Stock polylines and solids. Note that the fzcircle is actually a curved wire in 3D space, but for visualization purposes it is shown extended to a ground circle. 

<table><tr><td><img src="images/2d91663fd5399e5c3fb59dabad062ae91f484d0589a711682ef7439a0bb0f601.jpg"/></td><td><img src="images/eefc4b444fd24c77c1f8cf2b29dd3cb52084e95ece85a774a8fea8c9b0e035f2.jpg"/></td><td><img src="images/b0eaf57cef358d7f3a16f49d3be5cebac48bb5ddebae35a2518514cda10ac624.jpg"/></td><td><img src="images/be4277c5a54e91b19b8e4be896a4b1e0ba5fb5049950915f6a6b732093faf8cd.jpg"/></td><td><img src="images/6f2d2c8fa46dfe8320e63a6bd931ae2d430d4d961f0d308e9917524df15869c2.jpg"/></td></tr><tr><td>circle</td><td>fdcircle</td><td>aarect</td><td>cone</td><td>sphere</td></tr><tr><td><img src="images/73c0d3e43b007c4b03e44b535f0cbd1c3088d5bc99edeeeb311e59cfe44fb4cb.jpg"/></td><td><img src="images/5e8a9b3b9676d34fbd83826b9bdfa434894ee6650d2e4094d5cd783828dda0a5.jpg"/></td><td><img src="images/f6200f5be5280a2e87e20686b0402042531cdd39c4b6f29c014bc9d5de2362a0.jpg"/></td><td><img src="images/f5f51d67745fc639b12a875dda1599b8bbd93854ff630efd945a8843cff1ed37.jpg"/></td><td></td></tr><tr><td>cylinder</td><td>fzcircle</td><td>aabox</td><td>torus</td><td></td></tr></table>

# 1.7.1 Axis aligned box

aabox(llb,urt)

Axis-aligned 3D box between lower-left-bottom (llb) and upper-right-top (urt) cornerpoints.

The coordinates in llb do not need to be smaller than the urt coordinates; The only requirement is that they specify opposing corners. Consequently, the following two lines create the exact same box shown at the right:

aabox({0,0,0},{3,2,1})

aabox({3,0,0},{0,2,1})

![](images/a5987b4462fabb98daed2f0f0e93b13401fddd850e4207e0bc4aa9977b266908.jpg)

# 1.7.2 Axis aligned rectangle

aarect(ll,ur)

Axis aligned 2D rectangle with given lower left (ll) and upper right (ur) corners

By default the rectangle is filled. To create a rectangular wire, please specify: aarect() -> closewire

![](images/2cd24b6b862763778977523ad7c79f4774d087d5e769f1d70cc5b1a7e92dc267.jpg)

It is impossible to modify the vertices of an aabox. This implies that the entire rectangle needs to be drawn as a polyline if for example one of the vertices needs to be chamfered.

# 1.7.3 Cylinder

cylinder(start,end,radius)

Cylinder between start- and end-coordinates with given radius

Typically, a cylinder is constructed by extruding a circle or by revolving a polyline. However, especially when the cylinder is not aligned with the x-, y- or z-axis, it is often very convenient to be able to use a cylinder when one needs a cylinder: cylinder({0,0,0},{1,1,1},1)

![](images/e3a1756379a80ec07efc838f553ac26b9c634fe0c27169cc0e4fe68cf0ad7c5a.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a gray cylinder with a small black dot nearby (no text or symbols)
</details>

# 1.7.4 Cone

cone(start,end,r1,r2)

Cone between start- and end-xyz-coordinates with given r1 and r2 as respective radii.

![](images/0ce0b34d6d5da20f526819f12d1384d4035fb6197e96e81107493e5692eae3d1.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a gray cone with a small symbol below (no text or labels)
</details>

Cones can be created by revolving a polyline, but this can become cumbersome when for example the axis of rotation is not aligned with the x-, y- or z-axis. Using a cone is in such cases a fast and less error-prone alternative and we invite the critical reader to confirm this by creating the shown cone without making use of a cone object: cone({0,0,0},{1,1,1},1,0.4)

# 1.7.5 Circle

circle(center,radius,[normal])

Circle at given center with given radius and optional normal

If the center position is specified as a 2D vector, the z-coordinate is assumed to be zero. If the optional normal is not specified, the z-axis is assumed.

![](images/5c19b95ec84a5670794e5076e226d18870790238dd8605af688eba6ef2301b90.jpg)

<details>
<summary>natural_image</summary>

Simple gray circle with a small arrow symbol on the left side (no text or labels)
</details>

By default the circle is filled. To create a circular wire, please specify: circle() -> closewire

# 1.7.6 fdcircle

fdcircle(radius,{A0r,A0i},{A1r,A1i},{A2r,A2i},{A3r,A3i},…)

Creates a 2D circular shape with given radius having shape modifications based on Fourier coefficients

The shapes produced by fdcircle are an easy way to model any flat circular shape based on Fourier decomposition. The shape itself is given by the following parametric curve

![](images/af1c88ac9d36e7b11375b9ff624bb3d175a53bb22bff72cb5bc216015341ae87.jpg)

<details>
<summary>natural_image</summary>

Simple gray irregular shape with no text or symbols
</details>

$$
\binom {x} {y} = \left( \begin{array}{l} r \cos (\alpha) + \sum_ {n} + A _ {n} r \cos (n \alpha) + A _ {i} c \sin (n \alpha) \\ r \sin (\alpha) + \sum_ {n} - A _ {n} r \sin (n \alpha) + A _ {i} c \cos (n \alpha) \end{array} \right) \tag {1.1}
$$

with ? ∈ [0,2 ?] and where r is the given radius.

The table below gives the shapes that one obtains by setting all shape parameters to zero, and only one of the A’s to 10% of the radius. The A0r and A0i parameters provide just an offset (hardly visible) in the x- and y-direction respectively, whereas the A1 components create elliptical shapes. The A2 provide triangular modifications, whereas the A3 result in a more squarish circle.

<table><tr><td><img src="images/af3fe16f5dd920d6c333f68dbf37d09a444ec681fa388f895c46fa8cd8d89f59.jpg"/></td><td><img src="images/9bed53c16304314b049c837181c7808e2fe81d004788f492e64e2a781088b034.jpg"/></td><td><img src="images/725710e89a449a3870b05ec28135f01f7c96b75b9a166e03d657f8ab023bdf2c.jpg"/></td><td><img src="images/7255b6be8bac12bd46a3a851a0b81bf2d6de3d0e3fa4528ef5a0a801e5294815.jpg"/></td><td><img src="images/ff0330ed1618d398b83706b5f8aaa34ebb1edf54840f25d260c09397e3edfa6f.jpg"/></td><td><img src="images/b265bf99223924a1d97e6b9cfac17478b95449ae662da6f9579ae4aca65cb982.jpg"/></td></tr><tr><td>A0r</td><td>A1r</td><td>A2r</td><td>A3r</td><td>A4r</td><td>A5r</td></tr><tr><td><img src="images/cf3182ab21507d21eba7ae1bb5481b8c6cceea792608d8aa5e9923b9e8c6d285.jpg"/></td><td><img src="images/40a38d798bc56d8fea9633582af0c6faae52cd4d4b71eb6de21674f7446fd877.jpg"/></td><td><img src="images/078df1b3ef7c1d237d39249e29bbbb4c482362c9a92fafad20bff6cb426da5ea.jpg"/></td><td><img src="images/5c64b9fc3b8f448810943ba393cebfda079594366b866c20074eb53f3e242ab1.jpg"/></td><td><img src="images/9f842917ff862b589b917ffc86243bf2c78a4d2a12707a87ffaaede4fc897e64.jpg"/></td><td><img src="images/b56ae26d9417fcb9b5eb982b588f9b807d71d7716c6ad59887f1bb025b4b17a1.jpg"/></td></tr><tr><td>A0i</td><td>A1i</td><td>A2i</td><td>A3i</td><td>A4i</td><td>A5i</td></tr></table>

Any smooth circular shape can be created using this element by combining the parameters. For example, the shape shown in the introduction was produced using: fdcircle(1,{0,0.0},{0,0.1},{0,0.1})

The resulting shape behaves as a closed polyline, and it becomes a volume when extruded or revolved. If only the edge of the shape is desired, the -> closewire operation can be used to select the outer edge only.

The shapes produced by the i versions are rotated $2 \pi / { ( n + 1 ) }$ radians counterclockwise in the xy-pane compared to the r versions. In complex notation they specify the real and the imaginary component of the respective Fourier coefficient.

# 1.7.7 fzcircle

fzcircle(radius,{cenx,ceny},{A0r,A0i},{A1r,A1i},{A2r,A2i},{A3r,A3i},…)

Creates a 3D circular shape with given radius having height modifications based on Fourier coefficients

The shapes produced by fzcircle can be used to model perfect circles in the xyplane, with smoothly varying height in the z-direction. The shape itself is given by the following parametric curve

![](images/80709e606fd542fe8e0731fbc057c19da21f3436232dad0c07c4c4012f59ace9.jpg)

<details>
<summary>natural_image</summary>

3D rendered ribbon or helical object with smooth curved surfaces (no text or symbols)
</details>

$$
\binom {x} {y} _ {z} = \left( \begin{array}{c} r \cos (\alpha) \\ r \sin (\alpha) \\ \sum_ {n} A _ {n} r \cos ((n + 1) \alpha) + \sum_ {n} A _ {n} c \sin ((n + 1) \alpha) \end{array} \right) \tag {1.2}
$$

with ? ∈ [0,2 ?] and where r is the given radius.

The produced shape by fzcircle is a non-filled wire that can be extruded, revolved or lofted to create a surface. The example above was created by lofting an fzcircle to a normal circle with the same radius:

$$
\text { fzdemo } = \text { fzcircle } (1, \{0, 0. 0 \}, \{0, 0. 1 \}, \{0, 0. 1 \})
$$

$$
\text { base } = \text { circle } (\{0, 0, - 0. 3 \}, 1);
$$

$$
\text { loft } (f z d e m o, \text { base })
$$

The Fourier coefficients are analogous to the coefficients used in fdcircle described in section 1.7.6, where the deflection is applied to the z-direction instead. The table below gives the shapes that one obtains by setting all shape parameters to zero, and only one of the Ar’s to 15% of the radius. For visualization purposes all shapes are lofted to a ground circle. The A0r and A0i parameters provide a slope in the x- and y-direction respectively, whereas the A1 components create two distinct bumps. The A2 provides three bumps, the A3 four, and so on.

<table><tr><td><img src="images/0698466e51ba504a420b227475e2991008c4bf79cd65bb058217ff75eb4f0c47.jpg"/></td><td><img src="images/8796369e0e830d27cbe77dbcf80232cb53a99356fd01cf210c401d1a29c0bfd2.jpg"/></td><td><img src="images/039a64767f06109fd6c5a0b88b74a5bcc82f136eb5d7801ff2441fbee7ba0281.jpg"/></td><td><img src="images/999e4c19ee10c268d11b70768ecc3e0e0da995b8e2ce7454ff199a8964386ff3.jpg"/></td><td><img src="images/0c734052408dbd36d8cff17582e52d443816615443246fafe5a45a7ebb7ab0ae.jpg"/></td><td><img src="images/75b1ab6abc8bac38f39f5eba7c772ac7758e0f0301df72966eef307cab2d1f28.jpg"/></td></tr><tr><td>A0r</td><td>A1r</td><td>A2r</td><td>A3r</td><td>A4r</td><td>A5r</td></tr></table>

The shapes produced by the i versions are rotated 2?/(? + 1) radians counterclockwise in the xy-pane compared to the r versions. In complex notation they specify the real and the imaginary component of the respective Fourier coefficient.

# 1.7.8 Sphere

sphere(center,radius)

A 3D sphere at given center with given radius.

Please note that anisotropic scaling can be used to transform a sphere into an ellipsoid.

# 1.7.9 Torus

torus(center,radius,radius\_tube,[normal])

Creates a 3D torus at given center with given radii and optional normal

When the normal is not specified, the z-axis is assumed.

![](images/c0699e28e23b1569a1bca470e2626f7e3914ae7fa75e912839310b5ffea5d0c5.jpg)

# 1.8 Boolean operations

```ini
union = solid1 + solid2
cut = solid1 - solid2
intersect = solid1 and solid2 
```

Boolean operations providing the union, difference and overlap between given solids.

An essential ingredient in solid modeling are boolean operations. Implemented are union, cut and intersection, and they are implemented using the +, - and and operators respectively with infix notation. Given a brick and a cone given by:

```erlang
brick = {1,1} -> {1,3} -> {-1,3} -> {-1,1} -> close -> extrude 0.5
cyl = cone({1,2,0},{1,2,1},0.5,0.2) 
```

we can use the following operations:

<table><tr><td>brick + cyl</td><td>brick - cyl</td><td>brick and cyl</td></tr></table>

The above operations also work on (closed) surfaces and shells, in any combination. For example, a circular hole can be subtracted from a surface by subtracting a 3D cylinder.

# 1.9 Import and export

The output of BEMdraw is typically a visualization mesh in STL format. It is written using the writeSTL command described in section 1.9.5, with user-selectable precision and unit conversion. The BEMmesh program, described in a separate manual, can be used to convert this mesh into a mesh suitable for BEM calculations.

In case (parts) of the geometry are already drawn in other software, or in case the capabilities of BEMdraw are insufficient, it is possible to import an existing geometry from an external file in STEP3 format. Once imported, the resulting geometry can be modified by BEMdraw in the same way as had it been created with built-in BEMdraw commands. It is also possible to export to STEP format using writeSTEP and in order to aid debugging there are also import/export facilities to the BREP format, the internal format of the underlying OpenCascade modeler.

Wires in a coil created using the coilwires command can be exported using writeWIRES. The same command can also be used to write a wireframe to file, for example for visualization purposes.

Table 1-K shown below shows a summary of all import/export options:

Table 1-K: Import export options. 

<table><tr><td>Read</td><td>Write</td><td>Surfaces</td><td>Edges</td><td>Notes</td></tr><tr><td>readSTL (1.9.4)</td><td>writeSTL (1.9.5)</td><td>Triangulated</td><td>X</td><td>Input for BEMmesh/BEMsolve</td></tr><tr><td>readSTEP (1.9.2)</td><td>writeSTEP (1.9.3)</td><td>Analytical</td><td>Analytical</td><td>Open Standard</td></tr><tr><td>readBREP (1.9.6)</td><td>writeBREP (1.9.7)</td><td>Analytical</td><td>Analytical</td><td>OpenCascade internal format</td></tr><tr><td></td><td>writeWIRES (1.9.8)</td><td>X</td><td>Discretized</td><td>Input for BEMsolve magnetic</td></tr></table>

If needed, imprint described in section 1.9.1 can be used to locally enhance the meshing procedure.

# 1.9.1 Imprint

geometry -> imprint solid

Create additional edges on given geometry where its faces intersect with the faces of the given solid

The result of an imprint operation is the exact same geometry, but with additional edges on its surface. These edges are positioned where the faces of the geometry intersect with the solid to be imprinted. Neither the 3D shape of the original geometry, nor its surface area, nor its volume, thereby changes. However, the newly created edges are considered in the meshing process such that none of the surface triangles crossed an edge. Consequently, the imprint command can be used to force a local mesh around small features by imprinting for example a sphere around these features. This is further described in section 1.2.2.

Since the additional edges created by imprint are not needed to describe the geometry, they quickly disappear. For example, a boolean fuse (add) operation automatically detects unneeded edges, and it cannot distinguish edges that have been imprinted and edges that become obsolete due to the fuse operation. The same is true for linear and polar arrays. The imprint command should therefore be given as the last operation before writing a mesh using writeSTL.

# 1.9.2 readSTEP

solid=readSTEP(filename,[precision])

Create a solid as defined in STEP format from filename.

After reading a solid from STEP format, it can be operated in BEMdraw just like any other solid. Below is an example of a vacuum cross, where the top half is removed before being rewritten to STL with 5 degree precision.

cross = readSTEP("Hositrad\_FX-16-19-Cross.STEP")

writeSTL(cross –> slice {0,0,0},{0,0,1},"cross.stl",5)

![](images/553a7e36f1604c534a2068e2ce876e70ebfc906f293438ae974318f980093a60.jpg)

Many STEP files contain adjacent surfaces that contain tiny leaks, i.e. they do not exactly touch each other. This is normal, and the STEP import routine typically glues them properly together by slightly extrapolating the disconnected surfaces. However, this process fails when the leaks are so large that it is not clear if this is an intentional gap between two surfaces or a numerical/import issue. In such cases, it is possible to specify a lower geometric precision, in the same units as the geometry, allowing larger gaps to be filled.

STEP files containing too many details can be simplified using the defeature command described in section 1.5.9.

# 1.9.3 writeSTEP

writeSTEP(solid,filename)

solid -> writeSTEP filename

Write solid to STEP format to given filename.

# 1.9.4 readSTL

solid=readSTL(filename)

Create a solid as defined in STL format from filename.

This will create a triangulated solid and there is no support to convert such a triangulated surface into a smooth surface. As a result, this command is of very limited use and if possible, it is much better to use the readSTEP command instead.

# 1.9.5 writeSTL

writeSTL(solid [in unit],filename,angle)

solid -> writeSTL filename,angle) [in unit]

Write solid to STL format to given filename with angular precision angle

This is the main export function of BEMdraw. It writes a 3D solid or 3D surface to an external file in STL format. This format is a triangulated representation of the surface and consequently there is inevitable loss of precision. The angle parameter must be used to define the angular resolution in degrees of the triangulation. Typical values for angle range from 1 to 20.

The unit parameter scales the solid to units of meters as required by BEMmesh, BEMsolve and scattermesh. Please note that this is the only place where scaling to nanometer-sized features is possible. Recognized units are m, mm, micron, nm and inch.

The output of writeSTL is a visualization mesh. This implies that it may contain triangles with high aspect-ratio and abrupt transitions in triangle size. A typical visualization mesh is shown at the right, using the brick+cyl example described in section 1.8 and assuming the drawing is made in units of millimeter. writeSTL(brick+cyl in mm,”file.stl”,5)

In order to create a mesh suitable for BEM calculations, the output of writeSTL must be fed into the BEMmesh program. This works best if the angle parameter of writeSTL is set lower than the -s option of BEMmesh. For example the above 5 degree resolution would produce a good input mesh for: BEMmesh -s 10 -o file\_r.stl file.stl

![](images/0fd6199d3f0da762cbaba29d1739dd4a83f2bcbec7e648a8f8186574de24a408.jpg)

<details>
<summary>natural_image</summary>

3D rendered geometric shapes including a rectangular prism and a meshed conical structure (no text or symbols)
</details>

![](images/d5db6ce72cd55c111d8afc2be13fadc5f5d3ff8be25a5830f1f7960da0c48b1f.jpg)

<details>
<summary>natural_image</summary>

3D rendered model of a meshed rectangular block and a conical cylindrical component (no text or symbols)
</details>

# 1.9.6 readBREP

solid=readBREP(filename)

Create a solid as defined in BREP format from filename

The Boundary REPresentation (BREP) format is the native to OpenCascade file-format and it can store an analytical description of solids, surfaces and edges. Consequently, importing a BREP file created by writeBREP results in no loss of precision.

# 1.9.7 writeBREP

writeBREP(solid,filename)

solid -> writeBREP filename

Write solid to BREP format to given filename

# 1.9.8 writeWIRES

writeWIRES(wires [in unit],filename.[txt|vtp|gdf],angle)

Writes all wires to given filename in txt, vtp or gdf format with angular precision angle

The primary use of this command is to write a discretized set of wires created by the coilwires command (see section 1.4.5) to an external file. Such a set of wires can be used to define a coil in BEMsolve and/or in the linecurrent command in GPT. In both use cases, the filename must end with .gdf as this instructs the code to write the correct binary file.

If the extension of the given filename is .vtp, the writeWIRES commands writes the discretized wires in a format such that they can easily be visualized in for example ParaView. This is very useful for testing the shape of polylines, where for example the shape at the right is visualized after specifying: poly = {0,0} -> {1,0} fillet 0.5 -> {1,1} writeWIRES(poly,"poly.vtp",5)

The writeWIRES command also works for 3D geometries, where for example the wireframe of a chamfered box can be shown using: brick = aabox({-1,-2,-1},{1,2,1}) -> chamfer 0.2 writeWIRES(brick,"brick.vtp",5)

The unit parameter scales the edges to units of meters as required by BEMsolve and linecurrent. Please note that this is the only place where scaling to nanometersized features is possible. Recognized units are m, mm, micron, nm and inch.

![](images/fdf56ae0662da37285c14e5a80133acf16a1edaf0ed1d7bded12ce0b2686eb67.jpg)

![](images/ea3400106b89fb23d6e0c4fc204d0e83ff17c0cdf3f2c8d4b6c904467f1d218b.jpg)

If the extension of the filename is .txt, the writeWIRES commands creates an ASCII file containing the sequential x, y and z coordinates of the given wires. Closed wires are written such that the last vertex of a wire is an exact copy of the start vertex. If there is more than one wire in the given geometry, all vertex coordinates of all wires are written sequentially. This file format is supported for reasons of backward compatibility.

# 1.10 Examples

This section contains three examples showing how the operation in BEMdraw can be used together to create complex geometries with just a few lines.

![](images/b665e58655a3e23e6d6b97c9b5663ee60986d4a2d8cda59f66c42745314b2740.jpg)

<details>
<summary>natural_image</summary>

3D mesh model of a conical surface with a spherical topography (no text or symbols)
</details>

Tip geometry

![](images/6a0433d5d0386fdca2700aadc391521499440ea0256a46ac8f18ac34a7d00c21.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a mechanical component with internal cavities and mounting holes (no text or symbols)
</details>

Einzel lens array

![](images/9799b6a2a12011dd08d5ddc3d0af952034765b48b81214d3a3da05301d7afb25.jpg)

<details>
<summary>natural_image</summary>

3D rendered model of a mechanical component with blue and gray mesh surfaces (no text or symbols)
</details>

Sextupole

# 1.10.1 Tip geometry

This example creates the boundary of a quarter of a cone with a rounded tip, positioned on a square plate with rounded edges. The end-result, after remeshing, is shown at the right. The overall drawing strategy is as follows: First, a solid is created by revolving the cross-section of the cone with rounded tip around the z-axis. Subsequently this cone is added to a box with rounded edges. Once the solid is completed, the boundaries are extracted and only the boundaries that lie within the symmetry volume are written to the outputfile.

![](images/057e57adf233fddf28bc0ff6a19c0b1b386cb8c5d6cc6ef19ae7223410265a30.jpg)

<details>
<summary>natural_image</summary>

Abstract geometric shape with blue mesh pattern, no text or symbols visible
</details>

The geometry script starts by defining the adjustable parameters of the geometry: the radius of curvature of the tip, the height of the cone, the slope of the cone and the radius of curvature of the edges of the square base.

# Parameters   
```toml
rtip = 0.01 # Radius of curvature [mm] for the tip
ztip = 1.5 # Total height of cone
slope = 20 * pi/180 # Slope of the cone [radians]
rf = 0.1 # Fillet radius of box [mm] 
```

Subsequently, the intermediate point P is calculated using trigonometric functions. This point P lies on the transition from curved tip to straight cone. We realize that there are many different ways to draw the polyline for the cone with rounded tip, but in our opinion using an analytically calculated point P is the simplest one. In our coordinate system the tip of the cone will be in the origin, and consequently Pz is slightly negative.

![](images/6ebdb439feefb95cce5bb9424018591c10efbd3bfb79ec463c62171d67bbac86.jpg)

<details>
<summary>natural_image</summary>

3D geometric shape resembling a truncated cone or wedge, with no text or symbols present
</details>

```txt
# Point P lies at the transition of the curved tip and the cone
Pz = rtip*(sin(slope) - 1)
Px = rtip* cos(slope) 
```

Once point P is defined, it is relatively simple to create a polyline for the tip by starting an arc from the origin in the vertical direction, via point P, to a point at the base of the cone taking into account the specified height and slope. In order to get a solid cone with the z-axis as symmetry axis, the polyline is first transformed from the xy to the zx plane using the built-in xy2zx transform, and subsequently it is revolved around the z-axis.

![](images/23a010fdf0d6155cf7e6138af610ab042ce047e604ea1527e6a0aaa98d601d8a.jpg)

```txt
# Create polyline for cone, extending slightly INSIDE the base
tippoly = {0,0} -> arc start tangent {0,1} -> {Pz,Px} ->
{-ztip+Pz,ztip*tan(slope)+Px} -> {-ztip+Pz,0} -> close
tipsolid = tippoly -> xy2zx -> revolve {0,0,1} 
```

The base is simply an axis aligned box with rounded edges. In a later stage we will remove the back faces such that only a square with rounded edges remains. Please note that the tipsolid defined above extends an amount |Pz| inside the box. That is intentional. It is trivial to calculate the radius of the cone at the position z=- ztip, but when 3D objects are added and subtracted it is always better to have some overlap to prevent numerical issues arising when two faces exactly coincide.

```txt
# Cone lies on a box, where we fillet the outer edges
box = aabox({-1,-1,-2},{1,1,-ztip}) -> fillet rf 
```

The overall boundary of the geometry is the outershell of the union of the tipsolid and the box. This is the main line creating the required surfaces. Parenthesis are not strictly required here given the operator precedence rules, but we prefer to emphasis that the + comes first. The boundary structure is hollow, but this is visually not detectable from the outside (yet).

```txt
# Create the boundaries of the union of the box and the cone boundary = (tipsolid+box) -> outershell 
```

Once the boundary of the geometry under investigation is defined, it is normal that some further processing is still required. In this example we want to select only ¼ of the geometry for symmetry reasons, and we want to remove sides of the box that will not affect the fields near the tip. To so do, we define a symmetry solid that defines which parts of the boundaries will remain in the final output. Please note that the solid extends too far in the positive z and x: This is intentional as coinciding faces are best avoided.

![](images/1a837f6d219df55fe6d8042f4de528c51fc9e565b3e989c809e40ad97593ff29.jpg)

![](images/673f068e5701fcffdfccb5e47478223cbb7c47f59bb575cd1ddcc8cfe69b7ccf.jpg)

![](images/4fc47e1c3c4b1c96f323d99bc49add6aea56a2f2d2e685972f95ae56c56a1ed7.jpg)

```erlang
# Symmetry volume: One quarter where we also cut the backside of the box
zleft = -ztip-2*rf
symmpoly = {zleft,0} -> {1,0} -> {1,2} -> {zleft,2} -> close
symmsolid= symmpoly -> xy2zx -> revolve {0,0,1},90 
```

Done. The boundaries we’re interested in are the overlap between the calculated boundary and the symmsolid, and they are written in units of mm. The image at the right shows the remeshed surface, showing a nice transition in triangle size from the rounded tip to the base of the cone. Much smaller tip-radii are also possible, resulting in varying triangle sizes spanning many orders of magnitude.

![](images/4daa65b49a0ae1f311dbee55a243f50a7a14d16ab933cbcdbad84673e19de779.jpg)

<details>
<summary>natural_image</summary>

3D rendered blue mesh structure resembling a folded panel or mesh component (no text or symbols)
</details>

```txt
# Write output in [mm]
writeSTL(boundary and symmsolid in mm, "tip.stl", 5) 
```

# 1.10.2 Einzel lens array

This example creates 1/8th of an Einzel lens array, fully parametric, containing three electrodes each containing an array of identical 3x3 apertures. Half of the geometry is shown at the right. We realize that the example is very compact, and that it could take a while to understand its inner logic. However, it also shows that with only a few lines in BEMdraw several STL files for different electrodes with relatively complicated shapes can be created.

The BEMdraw inputfile starts by defining several parameters in units of millimeter. This should match the in mm in the last writeSTL commands. We hereby note that instead of defining these parameters in the inputfile, BEMdraw also accepts parameters defined on the command-line.

![](images/05c914ef7c40cdcf68af9f248cb5981f471658b66c924078aea090b0178988b2.jpg)

<details>
<summary>natural_image</summary>

3D rendered mechanical component with internal cavities and mesh texture (no text or symbols)
</details>

# Parameters   
```txt
rout = 3.0 # Outer radius
rin = 0.5 # Inner radius
dplate = 1.0 # Thickness of plates
dspace = 1.0 # Spacing between plates
cin = 0.05 # Aperture chamfer
cout = 0.2 # Outer chamfer 
```

```python
napp = 3 # Number of apertures
pitch = 1.3 # Distance between apertures 
```

Once the main parameters are defined, the inner electrode is defined by revolving a closed polyline, where some corners of the polyline are filleted by specifying fillet directly after the vertex coordinate. The convention for particle tracking applications is that the z-axis is the axis of propagation. This causes a mismatch in coordinate systems because polylines are drawn in the xy-plane. In the example below the x-axis of the vertex coordinates of the polyline correspond to the z-axis in the final geometry. The mismatch is resolved by applying the predefined xy2zx coordinate transform before revolving around the z-axis. The revolve command has no angle parameter, and consequently it makes a full 360-degree sweep. In a later stage we will select 1/8th of that.

# Inner conductor   
```erlang
elecbase = {-dplate/2,0 } -> {-dplate/2,rout} fillet cout -> { dplate/2,rout} fillet cout -> { dplate/2,0 } -> close -> xy2zx -> revolve {0,0,1} 
```

The outer conductor is defined analogously to the inner conductor, but only half of the geometry is drawn. The final duplicate mirrorplane command adds the other half. The same procedure would have been possible for the inner electrode as well, but we opted not to do that because the simplicity of the inner electrode did not make it worthwhile.

# Outer conductor   
```erlang
zmax = 3*dplate/2+dspace
rmax = rout+dspace+dplate
grndbase = {-zmax,0} -> {-zmax,rmax} chamfer cout -> {0,rout+dspace+dplate} -> {0,rout+dspace} -> {-dplate/2-dspace,rout+dspace} chamfer cout -> {-dplate/2-dspace,0} -> close -> xy2zx -> revolve {0,0,1} -> duplicate mirrorplane {0,0,1} 
```

A single aperture is defined as a simple cylinder, and this cylinder is copied 3x3 times using centered arrays in the x-direction and subsequently in the y-direction. The idea is to subtract these cylinders from both electrodes using the boolean subtract operation.

# Apertures   
```txt
aperture = cylinder({0,0,-zmax},{0,0,zmax},rin)
apertures = aperture -> carray napp,{pitch,0,0} -> carray napp,{0,pitch,0} 
```

In addition to subtracting apertures, we also want to fillet the inner edges of the apertures. Had there been only one aperture in the center, it would have been possible to draw the entire structure as one revolved polyline and add fillet to the correct vertex coordinates. With a 3x3 aperture array however, this approach becomes very inconvenient and it is completely impossible for non-flat surfaces. Here we demonstrate how to fillet selected 3D edges in an already constructed 3D geometry where we note that the presented approach also works for non-circular and edges. The first step is defining a region of interested (roi), and this roi is the selection mechanism to indicate which edges to fillet. The next step is applying the fillet command only to the edges that overlap the specified roi. The last step in creating the electrodes is the outershell command in order to extract the edges only.

```erlang
roi = cylinder({0,0,-dplate-dspace},{0,0,dplate+dspace},rout-2*cout)
elec = (elecbase - apertures) -> fillet overlap roi,cin -> outershell
grnd = (grndbase - apertures) -> fillet overlap roi,cin -> outershell 
```

Now that the entire geometry is drawn, we select 1/8th for symmetry reasons to save computational time. This we accomplish by a boolean and operation between the outer faces of the geometry and the symm geometry defined as:

```erlang
symm = aarect({-zmax,0},{zmax,rmax}) -> xy2zx -> revolve {0,0,1},45 
```

All three electrodes are subsequently written to different STL files for further processing by BEMmesh and BEMsolve with a 5 degree precision.

# Output   
```txt
writeSTL(elec and symm in mm,"elec9-r5.stl",5)
writeSTL(grnd and symm in mm,"grnd9-r5.stl",5) 
```

# 1.10.3 Sextupole

This example creates the sextupole as shown on the right, with approximated hyperbolic pole-faces and rounded edges. The actual geometry written to file is only 1/6th for symmetry reasons.

The only parameter, for the sake of simplicity, is the total height of the structure in mm.

![](images/219994f344ad75b7881353e0b1a96726e9427556c351555c8f06eb071b1ee8d4.jpg)

<details>
<summary>natural_image</summary>

3D rendered abstract geometric shapes with blue and gray tones, no text or symbols visible
</details>

\# Parameters

th = 4 # Length of sextupole [mm]

Hyperbolic curves are not yet part of the BEMdraw language4 . Nevertheless, it is relatively simple to make a very good approximation of a hyperbolic shape using a few arcs. In order to do so, we analytically predefine the y-coordinates of our desired hyperbole for x=1.0, 1.1, 1.2, …, 1.5. Subsequently, we start an arc in (1.0,0) in vertical direction, and just keep constructing arcs with intermediate points to the end of our hyperbole at x=1.5. Finally, we add a straight segment to x=2.1, and close. The resulting polyline contains the upper half of the desired geometry.

![](images/e16f06836ea0215881c32012bb8ca97672a49db8b56c74136710b9bddc64c312.jpg)

\# Intermediate points for pole-face

```julia
y10 = 0
y11 = sqrt( (1.1^3-1)/(3*1.1) )
y12 = sqrt( (1.2^3-1)/(3*1.2) )
y13 = sqrt( (1.3^3-1)/(3*1.3) )
y14 = sqrt( (1.4^3-1)/(3*1.4) )
y15 = sqrt( (1.5^3-1)/(3*1.5) ) 
```

\# Pole face polyline

```erlang
polepoly = {1.0,y10} -> arc start tangent {0,1} -> {1.1,y11} -> arc via {1.2,y12} -> {1.3,y13} -> arc via {1.4,y14} -> {1.5,y15} -> {2.1,1.1} -> {2.1,0} -> close 
```

The polyline for the pole-face only contained half the structure. Symmetry dictates that eventually this is the half that we want to keep, but still it is best to create the entire solid. The reason is that otherwise we might end up with a face coinciding with symmetry plane, and these faces are a real pain to remove later. So, let’s create the entire solid by adding a mirrored version to ourselves.

\# Pole face solid

halfpolesolid = polepoly -> extrude th polesolid = (halfpolesolid + (halfpolesolid -> mirrorplane {0,1,0}))

The next step is rounding the (approximated) hyperbolic curves. To do so, we first define a cylindrical region of interest, roi, such that it overlaps the entire geometry except the outer edges at x>2. Next we fillet only the edges that (partially) overlap this region.

```txt
# Round the edges in given region of interest
roi = cylinder({0,0,-1},{0,0,th+1},1.9)
roundedsolid = polesolid -> fillet overlap roi,0.2 
```

Once the solid is completed, it is time to calculate the boundaries using the outershell operation. In this example the backface is removed since this face will not affect the on-axis fields.

\# Calculate boundary without backface

backface = aarect({2.0,-2},{2.2,2}) -> extrude th poleboundary = (roundedsolid -> outershell) - backface

In order to create a proper sextupole, it may seem that we have to copy this boundary around a few times. However, this is a bit overdone actually, since the next step will be removing all these faces because of symmetry. Nevertheless, excessive copying doesn’t do much harm since all these operations are super-fast. Furthermore writing these intermediate files to STL can be a great debugging aid. So, we copy using a polar array.

```txt
# Polar arrays (give the full 360 degree geometry)
facesA = poleboundary -> parray 3
facesB = facesA -> rotate {0,0,1},60 
```

And, as promised, here we remove $5 / 6 ^ { \mathrm { t h } }$ of the geometry again, with a logical and operation, before writing the outputfile to STL. The removed part of the geometry is shown transparent at the right, whereas the remaining part is remeshed using BEMmesh.

```erlang
# Symmetry volume: 1/6 of the volume
symmpoly = {0,0} -> {th,0} -> {th,3} -> {0,3} -> close
symmsolid= symmpoly -> xy2zx -> revolve {0,0,1},60 
```

```txt
# Write output in [mm]
writeSTL(facesA and symmsolid in mm,"sextupoleA.stl",5)
writeSTL(facesB and symmsolid in mm,"sextupoleB.stl",5) 
```

![](images/7a64fb3c6703c5f1fc5c989da17e19d6a167ba384eb66b3e2f4c715406d9662b.jpg)

<details>
<summary>natural_image</summary>

Abstract 3D rendering of three geometric shapes with gradient shading, no text or symbols present
</details>

# 2. BEMmesh

BEMmesh [-dhHv] [-s angle] [-j nCPU] [-l min] [-u max] [-U crease] [-r ref.stl] -o out.stl mesh.stl [mesh2.stl ...]

Creates a mesh suitable for BEMsolve starting from a display mesh.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode. Progress and file statistics are shown.</td></tr><tr><td>-o out.stl</td><td>Write a mesh optimized for the BEMsolve program to out.stl</td></tr><tr><td>-d</td><td>Write additional debug output</td></tr><tr><td>-s angle</td><td>Maximum smooth angle [deg], default 20.</td></tr><tr><td>-j nCPU</td><td>Run multi-core on nCPU cores</td></tr><tr><td>-l min</td><td>Minimum global edge length.</td></tr><tr><td>-u max</td><td>Maximum global edge length</td></tr><tr><td>-U crease</td><td>Maximum edge length on creases</td></tr><tr><td>-r ref.stl</td><td>Reference shape is given by ref.stl</td></tr><tr><td>mesh.stl</td><td>Shape of electrode to be remeshed in ASCII STL (stereolitography) format.</td></tr><tr><td>meshN.stl</td><td>Shape of adjacent electrodes in ASCII STL (stereolitography) format.</td></tr></table>

The BEMmesh program converts a mesh that is optimized for visualization into a mesh that is optimized for BEMsolve, the Boundary Element Method (BEM) solver in GPT. The input of BEMmesh is one file per electrode, and this file must be given in.stl format. BEMmesh must be run individually for each electrode, converting them one by one. It is possible to consider neighboring electrodes for local mesh refinement by specifying the neighboring meshes on the command-line. An example of the input and the output of BEMmesh is shown in Figure 2-1.

![](images/40791cab48b763bb6c836a18d840198066a3b58ba0016f025e19951c5e9477d5.jpg)

<details>
<summary>natural_image</summary>

Two 3D toroidal mesh models showing different surface textures and structural details (no text or symbols)
</details>

Figure 2-1: Typical mesh optimized for visualization (left), and the output of the BEMmesh program (right).

The first step in the BEMmesh control flow is reading the input mesh.stl that must be given in ASCII - STL format. Subsequently, all edges and vertices are classified, based upon the -s option as follows: All angles between adjacent triangles that are larger than the given angle are considered to be creases, the other edges are smooth. Vertices having three adjacent triangles with a normal differing by more than angle are considered corners.

The main loop of BEMmesh is splitting edges, flipping edges, and moving vertices, until no edge has adjacent edges that are significantly different in size. If desired, the -l, -u and -U options can be used to enforce a global minimum edge length, a global maximum edge length and a maximum length on creases respectively.

The split/flip/move sequence of BEMmesh gradually improves the mesh quality, while staying as close to the original surface as possible. To achieve the latter, every new vertex location is projected onto the original surface: BEMmesh does not estimate the surface curvature and this in turn implies that the input STL file should have sufficient surface accuracy. If this is not the case, but if it is desired to start optimizing from a coarse mesh, it is possible to specify an independent reference mesh for these projections using the -r parameter.

BEMmesh automatically creates triangles that are not significantly larger than the thickness of the electrodes. Furthermore, meshes will be automatically refined in the neighborhood of adjacent electrodes, if these adjacent electrodes are specified as last parameters on the command-line.

Although BEMmesh runs multi-core, its performance does not scale very well to large numbers of cores. Sometimes limiting the number of cores using the -j option actually increases performance.

It should be noted that the official .stl file format states that all triangles must have positive x-, y- and zcoordinates. Some programs enforce this, AutoCAD is one of them, others such as Mathematica don’t. Neither BEMmesh nor BEMsolve enforce this restriction, but please be aware that it is possible that the CAD program exporting to STL shifts all triangles into the first octant. If that is the case, please note that you can unshift using the Element coordinate System (ECS) of the BEMcharges element

# 3. BEMsolve

BEMsolve [-hHmvz] [-j nCPU] [-p precision] [-d VTPfile] [-n nfold] [-s N] [-f path] [-r res.gdf] [-g ground.stl] [-l line.gdf] [-o outfile] [-a outfile] mesh1.stl [e1] mesh2.stl [e2] ... [coil1.gdf coil2.gdf ...] [charges1.gdf charges2.gdf ...] Solve the Boundary Element Mesh (BEM) equations for the given mesh(es).

-h Give short help and quit.
-H Give long help and quit.
-v Verbose mode. Progress and file statistics are shown.
-n fold Assume n-fold symmetry around the z-axis. Use -N fold for anti-symmetry.
-m Assume mirror symmetry in the zx-plane. Use -M for anti-symmetry.
-z Assume mirror symmetry in the xy-plane. Use -Z for anti-symmetry.
-j nCPU Run multi-core on nCPU cores.
-p precision Iteratively refine the solution until given precision is reached.
-d VTPfile Write mesh, solution and error estimates to VTPfile for further diagnostics.
-r res.gdf Restart solver from given res.gdf file.
-g ground.stl Assume electrode ground.stl to have fixed 0V potential.
-l line.gdf Write (on-axis) multipole information to line.gdf.
-L xyz.gdf Read locations for multipole information from xyz.gdf.
-s N Subdivide input triangles N times, resulting in 4N triangles. Default 0.
-f path Use given path as prefix to all meshfiles.
-o outfile Write output to outfile.
-a outfile Append output to outfile.
meshN.stl [e] Shape of electrode N in ASCII STL (stereolitography) format. The optional e argument implies that the given shape is a dielectric surface with e the ratio of the dielectric constants.
coilN.gdf Coil wires for coil N in GDF format.
chargesN.gdf Pointcloud N for image charge computation in GDF format.

This program solves the Boundary Element Method (BEM) equations for the given triangulated electrodes. The primary output of BEMsolve are the equivalent surface charge densities of each triangle, such that the potential at one electrode is 1 V, and the potential at all other electrodes is 0 V. The result can be used to compute static fields in 3D for any combination of voltages. Only the surfaces are considered in the computation, saving significant memory and CPU resources compared to methods relying on 3D meshes. The result of BEMsolve can be imported into GPT using the BEMcharges element, where the BEMsolve solution can be scaled to the actual potentials of the electrodes.

Advanced use of BEMsolve relaxes the concept of equipotential electrodes, and allows for arbitrary surfaces with user-specified voltages at each triangle. In addition, it is possible to include dielectrics and calculate on-axis multipole expansions for further analysis. Finally, support for magnetostatics and image charges is available.

# 3.1 Electrode mesh

BEMsolve reads the surface description of each electrode from individual files in ASCII STL format from the given files meshN.stl. The STL format is widely available, and the main reason we choose the ASCII and not the binary version is that the binary version only supports float (32-bit) precision vertex coordinates. Although the formal file format definition states that the entire mesh of an STL file must lie in the zeroth octant, BEMsolve, and most external software, happily ignore this restriction.

Meshing is an art and feeding BEMsolve a correct mesh sometimes is a challenge. The main diagnostic that can be used to create a good mesh is use of the debug -d output, and plot the errors in potential. This gives visual feedback where there are problems in the geometry. However, there are two common mistakes that should always be avoided: Very small triangles near very big triangles, and triangles with high aspect ratios. Both meshing errors cause an explosion of the condition number of the matrix to be inverted, thereby increasing the required number of iterations to achieve the desired precision. In severe cases the matrix cannot be converted at all. The BEMmesh program is designed to solve these meshing issues, but there are topological cases where this is impossible.

The input meshes are assumed to be an equipotential surfaces. However, it is possible to specify a varying potential at each and every point at the surface by providing an additional file with the same name as the .stl file, but having extension .V.gdf. This file must contain the columns x, y, z and V, specifying the voltage V at point (x,y,z). The current implementation uses per triangle the voltage corresponding to the point specified in this file that is nearest to the center of the triangle, and there is no interpolation between neighboring points.

The -s N option can be used to subdivide each original triangle in 4N triangles. The sub-triangles lie in the same plane as the original triangle and have the exact same shape, albeit smaller. This is a quick way to create a denser mesh, but please note it does not create a better approximation of the surface because the sub-triangles fill the same surface as the original one.

The -f path option can be used to specify the location of the mesh files. Please note that the given path must end with \ or / for windows or Linux respectively.

# 3.2 Magnetostatic coils

The magnetostatic version of BEMsolve can read coil information for one or more coils from the files coilN.gdf specified on the command line. Each file describes a single coil analogously to how each .stl file describes a single electrode. However, instead of surface triangles these coils describe wires carrying current, discretized as straight line segments. The coil files must contain (?, ?, ?) coordinates specified as “x”, ”y” and “z” columns, and these coordinates must form one or more closed loops. Here a loop is defined as a sequence of coordinates ending with the start coordinate. The idea behind these loops is that a coil with relatively large cross section can easily and accurately be modelled by a number of loops.

When coils are present, BEMsolve solves the electrodes with additional boundary conditions: The electrodes are solved with a magnetic scalar potential matching the scalar potential of the free current. The latter implies that the electrodes do not encircle a current loop, since that invalidates the existence of a scalar potential.

The output will contain the equivalent bound magnetic surface charge density for unit excitation per specified coil. Please note that this output is in addition to the usual electrostatic calculations.

# 3.3 Dielectric materials

BEMsolve is able to incorporate linear isotropic dielectric materials such as various plastics and ceramics. Dielectric surfaces are identical to electrodes in the sense that BEMsolve solves for the equivalent surface charge density on the triangulated surface to satisfy the boundary conditions. However, the boundary conditions themselves are very different: For electrodes the voltage at the surface is known, whereas dielectric surfaces have relations for the fields. For the exact equations we refer to section 3.10, and the remainder of this section describes how to use dielectrics in practice. As we will see, using dielectric materials deviates significantly from modelling electrodes.

The BEM equations define equivalent charge density at locations in space where material properties change. For perfect conductors and isotropic materials, that is by definition not inside the material. Consequently, only the boundaries of these materials need to be considered, hence the name Boundary Element Method.

Because different electrodes cannot touch each other, the boundary of an electrode is simply given by its outer surface. This simplicity however breaks down when dielectric materials are introduced, as is illustrated in Figure 3-1

![](images/8a6d59fb1f8afe3c0a0d6e8c0bf334e450da20fa7e688b7204d7f6acd4b55b57.jpg)

<details>
<summary>text_image</summary>

Electrode 1
A
eᵣ=2
B:
eᵣ=10
Electrode 2
</details>

Figure 3-1: Two touching dielectric materials (A and B) having different permittivity, enclosed between two electrodes (1 and 2).

The challenge modelling the two electrodes and the two dielectrics depicted in Figure 3-1 lies at the touching interfaces. These problematic interfaces are the upper and lower surface of the dielectrics that touch the electrodes, and the boundary in between the two dielectric materials. The problem at these interfaces is that we cannot have two different boundary conditions at the same location5 . This implies that we cannot model the electrodes and the dielectrics as solid objects, and just feed the surfaces of all these solids into BEMsolve because that would give overlapping surfaces with different boundary conditions. The modelling rules expected by BEMsolve are given below in Table 3-A.

Table 3-A: BEMsolve modelling rules for electrodes and dielectrics 

<table><tr><td>Situation</td><td>Modelling method</td></tr><tr><td>Electrode in free space</td><td>Just specify the outer surface to BEMsolve.</td></tr><tr><td>Dielectric in free space</td><td>Specify the outer surface to BEMsolve, followed by its relative permittivity having its normal pointing outwards.</td></tr><tr><td>Dielectric near electrode</td><td>Although dielectrics can touch electrodes, there should always be a small numerical gap between the dielectric surface and the electrode. Inside this gap the dielectric material is assumed to extend perpendicular to the electrode surface.</td></tr><tr><td>Electrode touches dielectric</td><td>Drop the overlapping surface from the dielectric and only provide the surface of the electrode to BEMsolve.</td></tr><tr><td>Dielectric touches dielectric</td><td>Create a new STL file for the interface where they touch with a normal pointing from the highest to the lowest permittivity. Provide this STL file to BEMsolve, followed by the ratio between highest and lowest permittivity (always &gt;1).</td></tr><tr><td>Electrode touches electrode</td><td>No, they don’t because if they do it is apparently the same electrode that should have been provided as a single STL file.</td></tr></table>

Applying the modelling rules to Figure 3-1 results in the following BEMsolve command line BEMsolve -o BEMresult.gdf 1.stl 2.stl A.stl 2 B.stl 10 AB.stl 5

where 1.stl and 2.stl are the outer surfaces of electrodes 1 and 2 respectively. The boundary A.stl is the left side of dielectric A, having its normal pointing to the left, and where a small gap is left between this surface and electrode 1 and 2. It is followed by a 2 on the command line to indicate that it is dielectric boundary with a relative permittivity of 2. The boundary B.stl is the analogous surface at the right side of dielectric B having a relative permittivity of 10. The in between surface AB.stl has its normal pointing to the left (from high to low permittivity) and the ratio between the two permittivities is 10/2=5.

The dashed lines in the figure represent the A.stl, B.stl and AB.stl boundaries with their normals indicated with arrows. They do not fully extend to the electrode surfaces because a small gap must remain. Inside this gap it is assumed they extend into the electrode with a 90° angle, which is the case here. For best performance we recommend choosing a gap size equal to the typical edge length of the triangles at these surfaces.

The example with three different boundaries for only two dielectric materials makes it clear that dielectrics cannot simply be modeled as the sum of the surfaces of solids. Correctly modelling complicated geometries can be a challenge and requires a focus on the actual interfaces. Using this approach however extends the advantages of BEM in terms of memory savings, precision and CPU time to linear isotropic dielectrics.

# 3.4 Image charges

BEMsolve can compute the induced surface charge density due to a 3D point charge distribution by providing this charge distribution on the command-line as chargesN.gdf. This file must contain the contain $\boldsymbol { \mathrm { r } } _ { i } = ( x _ { i } , y _ { i } , z _ { i } )$ coordinates of all charges i specified as “x”, ”y” and “z” columns, as well as the charges ?? itself specified as “q” column. If an optional “nmacro” column is present, the total charge is assumed to be the product of q and nmacro.

When additional charges are specified, BEMsolve solves the electrodes with different boundary conditions: The electrodes are solved as electrostatic electrodes with constant unit potential and the electrodes are solved with an electrostatic potential given by the specified charge distribution as:

$$
\mathrm{V} (\mathrm{r}) = - \frac {1}{4 \pi \epsilon_ {0}} \sum_ {i} \frac {q _ {i}}{| \mathrm{r} - \mathrm{r} _ {\mathrm{i}} |} \tag {3.1}
$$

The resulting surface charge density outputted by BEMsolve is equivalent to the effect of so-called ‘image’ or ‘mirror’ charges. However, please note that the analogy of a flat mirror quickly breaks down for complicated 3D geometries.

The file chargesN.gdf must contain the “x”, “y”, “z”, “q” and optional “nmacro” columns in the toplevel group. Consequently, the output of a tout(t) statement in GPT cannot directly be used as a charges.gdf file for BEMsolve. Either GDFselect or GDFflatten can be used to create an appropriate file.

Calculating the boundary condition is computationally prohibitive for millions of point charges each affecting millions of triangles. For this reason, the potential is approximated to very high precision using a $\mathbf { \bar { \boldsymbol { 6 } } ^ { \mathrm { t h } } }$ order multipole expansion of a hierarchically clustered charge distribution.

# 3.5 Solver and precision

The usual task of the BEM solver is to find surface charge densities such that the potentials on all electrodes is zero, except for one electrode having a potential of 1 V. This process is performed, in parallel, for each consecutive electrode having 1V potential. The actual voltages of the individual electrodes can be set and adjusted in a later stage.

Advanced mode of operation for the BEM solver are essentially aiming for different target potentials, either directly specified in an external file as user-defined voltages at the surface of the electrodes, or indirectly specified as magnetic scalar potential via free current. In all these cases, the BEMsolver simply runs as usual but with a different or additional set of desired potentials.

The BEM solver assumes that each triangle has constant surface charge density, and the solver solves the set of equations such that the centers of all triangles have the desired potential. The exact equations for the potential of a uniformly charged triangle are described in section 3.10, but the crucial observation is that there is a linear dependency between charge on the triangle and potential in 3D space. This allows us to write the entire system as a linear matrix equation to be solved as:

$$
\mathrm{V} = \mathrm{M} \sigma \tag {3.2}
$$

where V are the potentials at the centers of the triangles,  are the surface charge densities and matrix element $\mathbf { M } _ { \mathrm { i j } }$ gives the potential at Vi for a triangle j with unit surface charge density. The matrix M needs to be inverted by the BEM solver in order to obtain the surface charge densities given the target potentials. Because the BEM solver aims for very large triangle counts, the matrix M is never stored in full in memory. Instead, an iterative BiCGSTAB algorithm is used such that only the result of the matrix multiplication M is needed. The matrix multiplication itself uses the fast-multipole method to increase performance.

Consecutive iterations of the solver typically produce a better estimate for the surface charge densities. However, it is quite normal that sometimes the result of a new iteration is worse compared to the previous step. The process ends when all electrodes have reached the user-specified precision. The measure for precision is the residual $\varepsilon ,$ given as the rms-value of the difference between the desired and actual potentials:

$$
\varepsilon = \sqrt {\frac {1}{N} \sum_ {i} \left(\sum_ {j} M _ {i j} \sigma_ {j} - V _ {i}\right) ^ {2}} \tag {3.3}
$$

where N is the total number of triangles. The solver stops refining the solution when $\varepsilon \leq 1 0 ^ { - } { \tt p r e c i s i o n }$ . Typical values for precision are in range 4 to 6.

The accuracy at each step is guided by the so-called theta parameter, and this parameter is automatically adjusted to match the precision of the current solver iteration. A large theta value of the order of 1 indicates that we can group all nearby triangles and use the aggressive multipole expansion, whereas a small theta of the order of 0.01 indicates that we need to calculate the interaction with all nearby triangles individually. Typically, theta starts around unity during the first iterations, while gradually decreasing to 0.01 or less for ppm precision.

# 3.6 Performance and symmetry

Default, the solver runs on all cores available on the system. This can be overridden with the -j option. Multiple electrodes are solved simultaneously using SIMD instructions and a CPU dispatch mechanism is used to always use the number of SIMD lanes available on the target CPU.

The solver stops when the user-specified precision is reached. However, when the -d option is given, an additional iteration is performed with higher precision such that the debug output contains an accurate error estimate. Please note that this additional calculation with higher precision can cost significant extra solver time.

To speed up the simulation for symmetric systems, it is possible to specify n-fold symmetry around the z-axis using the -n fold option. This option assumes that the specified geometry only contains 1/nth of the actual geometry. When combined with mirror symmetry in the zx-plane, specified using the -m option, only 1/(2n) of the total geometry must be specified.

A previously obtained solution can be used as starting condition for a new run using the -r option. The previous solution must contain the exact same set of electrodes, with the same names, but the electrodes themselves do not need to have precisely the same shape. The typical use of the restart option is to calculate a higher precision solution starting from an existing solution obtained with lower precision. However, it is also possible to use a symmetric solution as starting condition for a misaligned or slightly deformed geometry. It is not wise to push the latter usecase to the limit because when too electrodes differ too much in shape the actual performance will decrease.

The -g option can be used to specify an optional ground electrode that is assumed to have a fixed 0V potential. This option reduces the number of variable-voltage electrodes by 1 resulting in a small performance gain.

# 3.7 Output

When the user-defined precision is reached, outfile is written. This file is in GDF format, and it contains the complete mesh information as triangles indexing vertex coordinates.

<table><tr><td>vx</td><td>Array of x-coordinates of all vertices.</td></tr><tr><td>vy</td><td>Array of y-coordinates of all vertices.</td></tr><tr><td>vz</td><td>Array of z-coordinates of all vertices.</td></tr><tr><td>t1</td><td>Array of vertex indices of first corner point for all triangles.</td></tr><tr><td>t2</td><td>Array of vertex indices of second corner point for all triangles.</td></tr><tr><td>t3</td><td>Array of vertex indices of third corner point for all triangles.</td></tr><tr><td>x</td><td>Array of x-coordinates of the centers of all triangles (for convenience).</td></tr><tr><td>y</td><td>Array of y-coordinates of the centers of all triangles (for convenience).</td></tr><tr><td>z</td><td>Array of z-coordinates of the centers of all triangles (for convenience).</td></tr></table>

Furthermore, the outfile contains separate groups for the storage of the results for each electrode, coil or pointcloud given on the command-line. For example, an electrode mesh given in the file aperture.stl will result in an "electrode" group with value "aperture.stl". Within this group the following information is provided:

<table><tr><td>q</td><td>Surface charge [C] at each triangle when the given mesh is at 1 V and all others grounded.</td></tr><tr><td>Vtarget</td><td>Target voltage or magnetic scalar potential at each triangle. This column can also be used to determine which triangle originated from which mesh.</td></tr></table>

The resulting file can be used in a GPT inputfile using the BEMcharges element to import the field. The output is constructed such that it is possible to rescale the field to any potential for any electrode. The voltage of the optional ground electrode cannot be adjusted.

When coils are specified, the q column contain the bound magnetic surface charge density corresponding to each loop in the corresponding coil carrying a current of 1 A. This allows the actual currents in the coils to be adjusted later, analogously to how the voltages of electrodes can be set later. However, the procedure to import the magnetostatic solution into GPT is slightly more complicated compared to the electrostatic case: The BEMcharges element must be used to model the polarization charges and the linecurrent element must be used to model the free current.

Dielectric materials are included in the output having a Vtarget of zero.

For a quick preview of the results, the x, y and z coordinates can be plotted directly in GPTwin, color coded on surface charge density. For detailed analysis of the results, we recommend using the -d option described in section 3.9.

# 3.8 Multipole analysis

The -l line.gdf option of BEMsolve6 calculates multipole coefficients up to $6 ^ { \mathrm { { t h } } }$ order and writes the results to a separate output file. This file contains the $6 ^ { \mathrm { { t h } } }$ order multipole components for unit excitation of each electrode and each coil in the system. The multipole coefficients in an actual device can be calculated by linear scaling and superposition of all individual contributions.

The multipole coefficients are computed using Clebsch–Gordan (CG) coefficients applied to the internal multipole representation of the BEM solver. This procedure avoids taking numerical derivatives thereby making it particularly useful for extracting higher-order coefficients with good precision.

The map1D\_E\_Ylm and map1D\_B\_Ylm elements, described in sections 4.2 and 4.3 respectively, can be used to very efficiently track through the multipole expansions created by the -l option of BEMsolve. This reduces tracking times typically by over an order of magnitude compared to using BEMcharges on the full 3D surface charge density output. However, care has to be taken that this approach is only valid sufficiently close to the axis.

Multipole analysis for coils includes both the bound surface charges and the free current.

Multipole analysis for point charges only includes the calculated ‘image’ charge density and does not include multipole analysis of the charges themselves.

If the -L xyz.gdf option is not given, multipole analysis is performance on-axis with a spacing inversely proportional to the nearest electrode. This automatically results in a significantly higher sampling rate near small apertures. If the -L option is provided, multipole analysis is performed at a set of user-specified xyz-locations. All multipole components are calculated and outputted in the world coordinate system.

Written by the -l option are:

x Multipole x-coordinate. Zero unless specified using the -L option.
y Multipole y-coordinate. Zero unless specified using the -L option.
y Multipole z-coordinate. Automatically determined or specified using the -L option.
dte Distance to nearest electrode [m].
a_n[ri]^ (m) m $^{th}$ derivative of multipole coefficient a with multiplicity n. Non-cylindrically symmetric fields include an r or i to distinguish the normal (real) or imaginary (skew) component respectively.
reYlm=1_m Same information as the a coefficients described above, but in terms of real-valued spherical harmonics.

In beam physics it is customary to write the on-axis potential of a stationary field as a polynomial of the form

$$
V (z) = a _ {0} (z) + a _ {1} (z) + a _ {2} (z) + a _ {3} (z) + \dots \tag {3.4}
$$

where $a _ { 0 } ( z )$ describes the on-axis potential, $a _ { 1 } ( z )$ describes the on-axis dipole component, $a _ { 2 } ( z )$ describes the onaxis quadrupole component, and so forth. For stationary fields it holds that $\nabla ^ { 2 } V ( r ) = 0$ , and this in turn results in a field expansion for the fields around the z-axis based upon the even derivatives of the $a _ { \nu }$ coefficients. For details we refer to [Rose], and here we only specify the final equation being:

$$
V _ {\nu} (z) = \sum_ {\lambda = 0} ^ {\infty} (- 1) ^ {\lambda} \frac {\nu !}{\lambda ! (\lambda + \nu) !} \left(\frac {w \bar {w}}{4}\right) ^ {\lambda} \operatorname{Re} \left(a _ {\nu} ^ {(2 \lambda)} (z) \bar {w} ^ {\nu}\right) \tag {3.5}
$$

where $w = x + i y$ and where $a _ { \nu } ^ { ( 2 \lambda ) } ( z )$ denotes the 2?’th derivative of $a _ { \nu } ( z )$ with respect to ?.

This results in a field expansion of the form:

$$
V _ {0} (r) = a _ {0} (z) - \frac {1}{4} a _ {0} ^ {\prime \prime} (z) (x ^ {2} + y ^ {2}) + \frac {1}{6 4} a _ {0} ^ {(4)} (z) (x ^ {2} + y ^ {2}) ^ {2} - \dots
$$

$$
V _ {1} (r) = a _ {1} (z) x - \frac {1}{8} a _ {1} ^ {\prime \prime} (z) x \left(x ^ {2} + y ^ {2}\right) + \frac {1}{1 9 2} a _ {1} ^ {(4)} (z) x \left(x ^ {2} + y ^ {2}\right) ^ {2} - \dots \tag {3.6}
$$

$$
V _ {2} (r) = a _ {2} (z) \left(x ^ {2} - y ^ {2}\right) - \frac {1}{1 2} a _ {2} ^ {\prime \prime} (z) \left(x ^ {2} - y ^ {2}\right) \left(x ^ {2} + y ^ {2}\right) + \dots
$$

where $V _ { 0 }$ describes the cylindrically symmetric fields, $V _ { 1 }$ the dipole fields, $V _ { 2 }$ the quadrupole fields and so on. All non-cylindrically symmetric components have an orientation, and the skew components are described by the imaginary part of the $a _ { n } ^ { m } ( z )$ coefficients denoted by an overbar. This yields:

$$
\bar {V _ {0}} (r) = 0
$$

$$
\bar {V} _ {1} (r) = \bar {a} _ {1} (z) y - \frac {1}{8} \bar {a} _ {1} ^ {\prime \prime} (z) y \left(x ^ {2} + y ^ {2}\right) + \frac {1}{1 9 2} \bar {a} _ {1} ^ {(4)} (z) y \left(x ^ {2} + y ^ {2}\right) ^ {2} - \dots \tag {3.7}
$$

$$
\overline {{V}} _ {2} (r) = \bar {a} _ {2} (z) 2 \textrm {x y} - \frac {1}{6} \bar {a} _ {2} ^ {\prime \prime} (z) \textrm {x y} (x ^ {2} + y ^ {2}) + \dots
$$

The output of the -l option provides all the $a _ { \nu } ^ { ( \mathrm { m ) } }$ coefficients on-axis or at specified locations, including analytical derivatives with respect $\tan z \boldsymbol { \mathsf { u p } }$ to $6 ^ { \mathrm { { t h } } }$ order. Although not specifically listed in the above expansion, odd derivates are provided as well. A graphical representation of the potentials in the xy-plane corresponding to the even derivatives is shown in Table 3-B.

Table 3-B: Graphical representation of the potential of the $a _ { \nu } ^ { ( \mathrm { m ) } }$ multipole components in the z=0 plane. The empty squares are not provided by the code as the order exceeds the maximum of 6. 

<table><tr><td></td><td> $\overline{a}_{6}^{(m)}$ </td><td> $\overline{a}_{5}^{(m)}$ </td><td> $\overline{a}_{4}^{(m)}$ </td><td> $\overline{a}_{3}^{(m)}$ </td><td> $\overline{a}_{2}^{(m)}$ </td><td> $\overline{a}_{1}^{(m)}$ </td><td> $a_{0}^{(m)}$ </td><td> $a_{1}^{(m)}$ </td><td> $a_{2}^{(m)}$ </td><td> $a_{3}^{(m)}$ </td><td> $a_{4}^{(m)}$ </td><td> $a_{5}^{(m)}$ </td><td> $a_{6}^{(m)}$ </td></tr><tr><td>m=0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>m=2</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>m=4</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>m=6</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

In addition to the $a _ { \nu } ^ { ( \mathrm { m ) } }$ coefficients, field-expansion coefficients are also provided in the form of spherical-harmonics $\mathrm { r e Y } _ { l m } ( r , \theta , \phi )$ given by7 :

$$
\operatorname{reY} _ {l m} (r, \theta , \phi) = \left\{ \begin{array}{c c} \sqrt {2} \sqrt {\frac {(l - | m |) !}{(l + | m |) !}} r ^ {l} P _ {l} ^ {| m |} (\cos (\theta)) \cos (m \phi) & m > 0 \\ r ^ {l} P _ {l} ^ {| m |} (\cos (\theta)) & m = 0 \\ \sqrt {2} \sqrt {\frac {(l - | m |) !}{(l + | m |) !}} r ^ {l} P _ {l} ^ {| m |} (\cos (\theta)) \sin (m \phi) & m <   0 \end{array} \right. \tag {3.8}
$$

where ? is the angle with respect to the z-axis, where $P _ { l } ^ { m }$ (cos (?)) is the associated Legendre polynomial, where ? is the counter-clockwise angle in the xy-plane and where $r = \sqrt { x ^ { 2 } + y ^ { 2 } + z ^ { 2 } }$ . These spherical harmonics describe the full 3D-field as polynomials with increasing order, analogously to the $a _ { \nu } ^ { ( \mathrm { m ) } }$ coefficients. For example, at l=2 the cases for $m { = } { - } 2 , 0$ and 2 describe a skew quadrupole, linear focusing and a normal quadrupole respectively. The l=4 case with the same m indices describes higher order versions of the same components. Conceptually the two representation are identical, where the only differences are the indexing and prefactors.

A graphical representation of the electrostatic potential represented by various r $\therefore Y _ { \mathrm { l m } }$ coefficients in the $z { = } 0$ plane is shown in Table 3-C. The empty squares having |?| < ? have zero potential in the ${ \boldsymbol { z } } { = } 0$ plane and correspond to longitudinal fields, see below.

Table 3-C: Graphical representation of the potential of the reYlm multipole components the z=0 plane. 

<table><tr><td>reYlm</td><td>m=-6</td><td>m=-5</td><td>m=-4</td><td>m=-3</td><td>m=-2</td><td>m=-1</td><td>m=0</td><td>m=1</td><td>m=2</td><td>m=3</td><td>m=4</td><td>m=5</td><td>m=6</td></tr><tr><td>l=0</td><td></td><td></td><td></td><td></td><td></td><td></td><td><img src="images/a566fa6d07bc20603849923ebbe4a9102c0408e3454b9f0804bb3d531581ab96.jpg"/></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>l=1</td><td></td><td></td><td></td><td></td><td></td><td><img src="images/d19dd912a5db87867af20db8fc44df0b2cdd5e14cf737cdf76c042fa0902404d.jpg"/></td><td></td><td><img src="images/58346dcfd782e3e70be2ae7b935bd3d2cc9d4a21c850434581066e75e9fe539f.jpg"/></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>l=2</td><td></td><td></td><td></td><td></td><td></td><td></td><td><img src="images/6ad6c23518cf05d49268c3a0c4533ecd64d48bbd001787273d7cc65853c0e8c0.jpg"/></td><td></td><td><img src="images/33019f22fc3761c29b00b3ee8f1db87961e5d9aa9a4cf205338afb646396ac2e.jpg"/></td><td></td><td></td><td></td><td></td></tr><tr><td>l=3</td><td></td><td></td><td></td><td></td><td></td><td><img src="images/b0dc5ba83b9571c62beee115069b077e05395ab1319cc1fb46e56a6e70a9967e.jpg"/></td><td></td><td><img src="images/15c46e22e61d337b1091a18d91e2e2b9c3ef0272e493fd1710a0f60401001e9f.jpg"/></td><td></td><td><img src="images/784ec8fcd6d653ea0c852d7e6d06638f24e06283dd1e3d657d7ef4ec38f579b1.jpg"/></td><td></td><td></td><td></td></tr><tr><td>l=4</td><td></td><td></td><td></td><td></td><td></td><td></td><td><img src="images/a8c681962da265433880b7aeff5207ff377dbb6a43e065895e09db98f6e6c389.jpg"/></td><td></td><td><img src="images/596bc7855a936381a178c71f35e34081b43581a1b1a77a03d9ef756940a54e09.jpg"/></td><td></td><td><img src="images/14f536c57a1353e159e036fc5667764d5f075fda137f62fc1bb1e5f2aa6df776.jpg"/></td><td></td><td></td></tr><tr><td>l=5</td><td></td><td></td><td></td><td></td><td></td><td><img src="images/cd83fe5e5faea90be6c370ec1519fc197137ba9d6ee65f92609c60f309e878b2.jpg"/></td><td></td><td><img src="images/c2dbbf5bf808f329071c58a2a0b88b5f0a7d4e3dd6816955293b39bcf9257a88.jpg"/></td><td></td><td><img src="images/a8d45009457751ed7eea1c18ded65b4b03b0d355f0bed4dbd684b8dc6438c339.jpg"/></td><td></td><td><img src="images/47ab786c3f0b44a21e7a41ab6f7eedcb352bad3ac3b11285e8e2107e3a000483.jpg"/></td><td></td></tr><tr><td>l=6</td><td></td><td></td><td></td><td></td><td></td><td><img src="images/05d6356189d2f08e37e647f691977b53be56f8f6ce7bd81bf780bfd8a9e78f41.jpg"/></td><td></td><td><img src="images/05d6356189d2f08e37e647f691977b53be56f8f6ce7bd81bf780bfd8a9e78f41.jpg"/></td><td></td><td></td><td><img src="images/0336ca52696b1addc2ad207adf0336bf114560c842662d87a9ec5a4c472f1372.jpg"/></td><td></td><td><img src="images/c825643483f8c72d828b0fff9d34ec65e578d41bacfd1b61b252db28e05991db.jpg"/></td></tr></table>

For reference, the potential and/or fields corresponding to the re $\mathrm { Y } _ { \mathrm { l m } }$ coefficients are provided in Table 3-D and Table 3-E in cartesian coordinates. The first table shows the coefficients producing in transverse fields, the second table provides longitudinal fields. The z-dependency is dropped from the shown equations in both tables because the multipole components are provided very densely spaced in the z-direction. Shown are all components up to $5 ^ { \mathrm { t h } }$ order, whereas the code provides all coefficients up to $6 ^ { \bar { \mathrm { t h } } }$ order. Equation [3.8] can be used to calculate higher orders and z-dependencies.

Table 3-D: Cartesian form of the transverse potential and fields of the real spherical harmonics written by the -l option of BEMsolve. Equations are valid in the z=0 plane. 

<table><tr><td>l</td><td>m</td><td>V(x,y)</td><td>V(x,y)</td><td> $E_x(x,y)$ </td><td> $E_y(x,y)$ </td></tr><tr><td>0</td><td>0</td><td><img src="images/a8d9b536e56ef23e12b157e6960735ae48086778c917b420ec63e66c10170cce.jpg"/></td><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>-1</td><td><img src="images/32b880c8446f47ab230b614ad0c314298aee7693257995118fbbd834341182ea.jpg"/></td><td>-y</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td><img src="images/05d64fcdf8578ecd448ba6fe4bb560f8eadac2a985f1f9202f3f367a58786535.jpg"/></td><td>-x</td><td>1</td><td>0</td></tr><tr><td>2</td><td>-2</td><td><img src="images/da57e836beea3835f4eb16642d23e42159992d2211a569d21b385597adf0aa14.jpg"/></td><td> $\sqrt{3}xy$ </td><td> $-\sqrt{3}y$ </td><td> $-\sqrt{3}x$ </td></tr><tr><td>2</td><td>0</td><td><img src="images/30e55bede8147873c117007a29d9118b5a8cad6b1f882e65b9ecd42432313387.jpg"/></td><td> $-\frac{1}{2}(x^2+y^2)$ </td><td>x</td><td>y</td></tr><tr><td>2</td><td>2</td><td><img src="images/2039de3118a1789280242146ce087c1321ab4d6e555526211e6bbdba2df82dd5.jpg"/></td><td> $\frac{1}{2}\sqrt{3}(x-y)(x+y)$ </td><td> $-\sqrt{3}x$ </td><td> $\sqrt{3}y$ </td></tr><tr><td>3</td><td>-3</td><td><img src="images/ccd4b0652ebeb60a432c04df916f5c7185f4aa6fb60aa047eec5897fb6d6a114.jpg"/></td><td> $\frac{1}{2}\sqrt{\frac{5}{2}}y(-3x^2+y^2)$ </td><td> $3\sqrt{\frac{5}{2}}xy$ </td><td> $\frac{3}{2}\sqrt{\frac{5}{2}}(x-y)(x+y)$ </td></tr><tr><td>3</td><td>-1</td><td><img src="images/c9a611542d8378da6af98f6e3c7b35eb488ceb1482fe6104de2c3a3b77def917.jpg"/></td><td> $\frac{1}{2}\sqrt{\frac{3}{2}}y(x^2+y^2)$ </td><td> $-\sqrt{\frac{3}{2}}xy$ </td><td> $-\frac{1}{2}\sqrt{\frac{3}{2}}(x^2+3y^2)$ </td></tr><tr><td>3</td><td>1</td><td><img src="images/2de8b15ff36f8a0d7a5cc9c2f1a8e9d60c1d69b11b5d73f039ff98c0f3164d45.jpg"/></td><td> $\frac{1}{2}\sqrt{\frac{3}{2}}x(x^2+y^2-4z^2)$ </td><td> $-\frac{1}{2}\sqrt{\frac{3}{2}}(3x^2+y^2-4z^2)$ </td><td> $-\sqrt{\frac{3}{2}}xy$ </td></tr><tr><td>3</td><td>3</td><td><img src="images/f8d3ef2053812c3dadac9f6dda6eef9bf9c2ddbe24ae839279fdac9fecf2c459.jpg"/></td><td> $-\frac{1}{2}\sqrt{\frac{5}{2}}x(x^2-3y^2)$ </td><td> $\frac{3}{2}\sqrt{\frac{5}{2}}(x-y)(x+y)$ </td><td> $-3\sqrt{\frac{5}{2}}xy$ </td></tr><tr><td>4</td><td>-4</td><td><img src="images/9c610f9051e43ea162d915bf479bda655faf28854e95e645881a9176e41d9ab9.jpg"/></td><td> $\frac{1}{2}\sqrt{35}x(x-y)y(x+y)$ </td><td> $\frac{1}{2}\sqrt{35}y(-3x^2+y^2)$ </td><td> $-\frac{1}{2}\sqrt{35}x(x^2-3y^2)$ </td></tr><tr><td>4</td><td>-2</td><td><img src="images/d3039a85aa46bcf711bef11d31e9fa4652f01e63a0f4a19afa94d218a2e0e289.jpg"/></td><td> $-\frac{1}{2}\sqrt{5}xy(x^2+y^2)$ </td><td> $\frac{1}{2}\sqrt{5}y(3x^2+y^2)$ </td><td> $\frac{1}{2}\sqrt{5}x(x^2+3y^2)$ </td></tr><tr><td>4</td><td>0</td><td><img src="images/790f9cb513d6e9a682d3522a5ed8b4533c190d8db3850d7a85ca43c88b34ff2d.jpg"/></td><td> $\frac{3}{8}(x^2+y^2)^2$ </td><td> $-\frac{3}{2}x(x^2+y^2)$ </td><td> $-\frac{3}{2}y(x^2+y^2)$ </td></tr><tr><td>4</td><td>2</td><td><img src="images/91ea4cd603d1d0be5522ccfdb4040f5a62eb102c336c0bd516712a7cfcef9552.jpg"/></td><td> $\frac{1}{4}\sqrt{5}(-x^4+y^4)$ </td><td> $\sqrt{5}x^3$ </td><td> $-\sqrt{5}y^3$ </td></tr><tr><td>4</td><td>4</td><td><img src="images/29a0045141540a4d26bc5ba5c2974ed8effaac2a9041d125a5f595324d338f7a.jpg"/></td><td> $\frac{1}{8}\sqrt{35}(x^4-6x^2y^2+y^4)$ </td><td> $-\frac{1}{2}\sqrt{35}x(x^2-3y^2)$ </td><td> $-\frac{1}{2}\sqrt{35}y(-3x^2+y^2)$ </td></tr><tr><td>5</td><td>-5</td><td><img src="images/8ae3a8c2076c6f42938cd89f52a6fb3b84e1d0fa03a52cd5f1f49123896f3d7c.jpg"/></td><td> $-\frac{3}{8}\sqrt{\frac{7}{2}}y(5x^4-10x^2y^2+y^4)$ </td><td> $\frac{15}{2}\sqrt{\frac{7}{2}}x(x-y)y(x+y)$ </td><td> $\frac{15}{8}\sqrt{\frac{7}{2}}(x^4-6x^2y^2+y^4)$ </td></tr><tr><td>5</td><td>-3</td><td><img src="images/efbda68b001efd862aabc66973a693971b78ff7c45cf9a422214c1a387b2cda1.jpg"/></td><td> $-\frac{1}{8}\sqrt{\frac{35}{2}}y(-3x^2+y^2)(x^2+y^2)$ </td><td> $-\frac{1}{2}\sqrt{\frac{35}{2}}xy(3x^2+y^2)$ </td><td> $-\frac{1}{8}\sqrt{\frac{35}{2}}(3x^4+6x^2y^2-5y^4)$ </td></tr><tr><td>5</td><td>-1</td><td><img src="images/f8c71a5fdd232c9b7a52d1e1ea8743ecfe6f9a210e06d494d932b3a432ea5e8b.jpg"/></td><td> $-\frac{1}{8}\sqrt{15}y(x^2+y^2)^2$ </td><td> $\frac{1}{2}\sqrt{15}xy(x^2+y^2)$ </td><td> $\frac{1}{8}\sqrt{15}(x^2+y^2)(x^2+5y^2)$ </td></tr><tr><td>5</td><td>1</td><td><img src="images/e1586ae07f5e9de713682359699a922cb5ec38a18e20cdf74edaa89f6ff7caf0.jpg"/></td><td> $-\frac{1}{8}\sqrt{15}x(x^2+y^2)^2$ </td><td> $\frac{1}{8}\sqrt{15}(x^2+y^2)(5x^2+y^2)$ </td><td> $\frac{1}{2}\sqrt{15}xy(x^2+y^2)$ </td></tr><tr><td>5</td><td>3</td><td><img src="images/5c419317e7306b67564b0340a382e10bbe896c144e4b94bc6c3ad55a93df0e8d.jpg"/></td><td> $\frac{1}{8}\sqrt{\frac{35}{2}}x(x^2-3y^2)(x^2+y^2)$ </td><td> $\frac{1}{8}\sqrt{\frac{35}{2}}(-5x^4+6x^2y^2+3y^4)$ </td><td> $\frac{1}{2}\sqrt{\frac{35}{2}}xy(x^2+3y^2)$ </td></tr><tr><td>5</td><td>5</td><td><img src="images/0a0a810ecb94cec16b00381199a16baff2dcf46bf526c86451509dda67609e3c.jpg"/><img src="images/2b836d935d2d0753efe20950ee0e1760e12bfd66d1a66ae116c31eb6f19692be.jpg"/></td><td> $-\frac{3}{8}\sqrt{\frac{7}{2}}x(x^4-10x^2y^2+5y^4)$ </td><td> $\frac{15}{8}\sqrt{\frac{7}{2}}(x^4-6x^2y^2+y^4)$ </td><td> $-\frac{15}{2}\sqrt{\frac{7}{2}}x(x-y)y(x+y)$ </td></tr></table>

Table 3-E: Cartesian form of the longitudinal fields of the real spherical harmonics written by the -l option of BEMsolve. Equations are valid in the z=0 plane. 

<table><tr><td>l</td><td>m</td><td> $E_{z}(x,y)$ </td><td> $E_{z}(x,y)$ </td></tr><tr><td>1</td><td>0</td><td><img src="images/e88b9fd69041d65a5b3de0ceddf4caa18817bc07a34f323ba5a7e4978d8d279d.jpg"/></td><td>-1</td></tr><tr><td>2</td><td>-1</td><td><img src="images/47c61e589740ca8c6d30df824b23cc18e0ff5aa68a6d53fc92a1f3d5c5e565c1.jpg"/></td><td> $\sqrt{3}y$ </td></tr><tr><td>2</td><td>1</td><td><img src="images/735a6689b451224a4f60eeacfa085dac0838948901187976264cdaa0237ce389.jpg"/></td><td> $\sqrt{3}x$ </td></tr><tr><td>3</td><td>-2</td><td><img src="images/4564de73b55e522d4829bcb315194df8ce22529d2ea4a66e309e739097f52996.jpg"/></td><td> $-\sqrt{15}xy$ </td></tr><tr><td>3</td><td>0</td><td><img src="images/6f8c59dd41ab9c607d2d62f13414b7f38f8ab87780a18ff00afe01bfe3f2192c.jpg"/></td><td> $\frac{3}{2}(x^{2}+y^{2})$ </td></tr><tr><td>3</td><td>2</td><td><img src="images/a6a0aad5865ade1afaa1c2c3d0d51c4bd7adba135f57671d51777ecc8aefd931.jpg"/></td><td> $\frac{1}{2}\sqrt{15}(-x^{2}+y^{2})$ </td></tr><tr><td>4</td><td>-3</td><td><img src="images/ea6fe7c6c1382c84f8d240085e716b8c130b51c8ccb41e47cb869cc64d98105f.jpg"/></td><td> $-\frac{1}{2}\sqrt{\frac{35}{2}}y(-3x^{2}+y^{2})$ </td></tr><tr><td>4</td><td>-1</td><td><img src="images/6851c19b552b40243c4d669d11b1b9ec4d6ae71d3760c9dd77da89bc04dc1e20.jpg"/></td><td> $-\frac{3}{2}\sqrt{\frac{5}{2}}y(x^{2}+y^{2})$ </td></tr><tr><td>4</td><td>1</td><td><img src="images/9ff9631581a702b841cbf8e7fe17978312ffcbba333a7c17ab396b129c8c5562.jpg"/></td><td> $-\frac{3}{2}\sqrt{\frac{5}{2}}x(x^{2}+y^{2})$ </td></tr><tr><td>4</td><td>3</td><td><img src="images/fff6b5f3622be166d8351d239af61ec94dc99c288e0d6549e3f16fa08b150778.jpg"/></td><td> $\frac{1}{2}\sqrt{\frac{35}{2}}x(x^{2}-3y^{2})$ </td></tr></table>

<table><tr><td>l</td><td>m</td><td> $E_{z}(x,y)$ </td><td> $E_{z}(x,y)$ </td></tr><tr><td>5</td><td>-4</td><td><img src="images/c4769b1305be7c75a433eab448ec3fa4bc7927d6dc9feac4eb42539b779be833.jpg"/></td><td> $\frac{3}{2}\sqrt{35}xy(-x^{2}+y^{2})$ </td></tr><tr><td>5</td><td>-2</td><td><img src="images/af4151593c1ad40b5d5c80fc056b0d41a6f7a87083725b20673401c01bfae74a.jpg"/></td><td> $\frac{1}{2}\sqrt{105}xy(x^{2}+y^{2})$ </td></tr><tr><td>5</td><td>0</td><td><img src="images/9de04d72fca1e609a2500b23e66ed51ddeb7b3f87c73488a3754579f29670bd2.jpg"/></td><td> $-\frac{15}{8}(x^{2}+y^{2})^{2}$ </td></tr><tr><td>5</td><td>2</td><td><img src="images/c72e77fc76ebd75fb79b107bdb5aec71732a8eb4da1bdadc9906134f3c73442e.jpg"/></td><td> $\frac{1}{4}\sqrt{105}(x^{4}-y^{4})$ </td></tr><tr><td>5</td><td>4</td><td><img src="images/640453780f93696177d954bb490361115df53f604a6d406fa56b03fee2e56242.jpg"/></td><td> $-\frac{3}{8}\sqrt{35}(x^{4}-6x^{2}y^{2}+y^{4})$ </td></tr></table>

There is a linear relationship between the previously defined re $\mathrm { Y } _ { \mathrm { l m } }$ coefficients and the $a _ { \mathrm { n } } ^ { \mathrm { ( m ) } }$ coefficients:

$$
\mathrm{reY} _ {\mathrm{lm}} \propto a _ {| m |} ^ {(l - | m |)} \tag {3.9}
$$

where $m \geq 0$ corresponds to the real components described by $^ { a , }$ and where and $m < 0$ corresponds to the skew components described by ?̅. For convenience the conversion factors are shown below in Table 3-F.

Table 3-F: Conversion factors from $\operatorname { r e Y } _ { \ln }$ coefficients to on-axis multipole coefficients. The skew components with $m < 0$ have the same conversion factor for ?̅. 

<table><tr><td> $\text{reY}_{\text{lm}}$ </td><td>m=0</td><td>m=±1</td><td>m=±2</td><td>m=±3</td><td>m=±4</td><td>m=±5</td><td>m=±6</td></tr><tr><td>l=0</td><td> $a_0$ </td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>l=1</td><td> $a_0'$ </td><td> $-a_1$ </td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>l=2</td><td> $\frac{1}{2}a_0''$ </td><td> $\frac{-1}{3}\sqrt{3}a_1'$ </td><td> $\frac{2}{3}\sqrt{3}a_2$ </td><td></td><td></td><td></td><td></td></tr><tr><td>l=3</td><td> $\frac{1}{6}a_0^{(3)}$ </td><td> $\frac{-1}{12}\sqrt{6}a_1''$ </td><td> $\frac{2}{15}\sqrt{15}a_2'$ </td><td> $\frac{-2}{5}\sqrt{10}a_3$ </td><td></td><td></td><td></td></tr><tr><td>l=4</td><td> $\frac{1}{24}a_0^{(4)}$ </td><td> $\frac{-1}{60}\sqrt{10}a_1^{(3)}$ </td><td> $\frac{1}{15}\sqrt{5}a_2''$ </td><td> $\frac{-2}{35}\sqrt{70}a_3'$ </td><td> $\frac{8}{35}\sqrt{35}a_4$ </td><td></td><td></td></tr><tr><td>l=5</td><td> $\frac{1}{120}a_0^{(5)}$ </td><td> $\frac{-1}{360}\sqrt{15}a_1^{(4)}$ </td><td> $\frac{1}{315}\sqrt{105}a_2^{(3)}$ </td><td> $\frac{-1}{70}\sqrt{70}a_3''$ </td><td> $\frac{8}{105}\sqrt{35}a_4'$ </td><td> $\frac{-8}{21}\sqrt{14}a_5$ </td><td></td></tr><tr><td>l=6</td><td> $\frac{1}{720}a_0^{(6)}$ </td><td> $\frac{-1}{2520}\sqrt{21}a_1^{(5)}$ </td><td> $\frac{1}{2520}\sqrt{210}a_2^{(4)}$ </td><td> $\frac{-1}{630}\sqrt{210}a_3^{(4)}$ </td><td> $\frac{4}{150}\sqrt{7}a_4''$ </td><td> $\frac{-8}{231}\sqrt{154}a_5'$ </td><td> $\frac{16}{231}\sqrt{462}a_6$ </td></tr></table>

# 3.9 Debug output

When the -v option is present, debug output during initialization and during the solving process is written to the terminal. We strongly recommend using this option to get acquainted with the normal program flow.

When the -d option is present, detailed debug output is written to VTPfile and this file can be opened by ParaView for further inspection. The following information is written for each triangle and for each electrode:

Vtarget Target potential per triangle: 0 or 1 V for normal electrodes, magnetostatic potential for coils.

Verr Error in potential between the target and the value calculated based on the charges.

absVerr Absolute value of the above.

sigma Surface charge density, not including the 1/(40) prefactor.

Furthermore, the following information is written for each triangle:

<table><tr><td>matrix</td><td>The maximum off axis matrix coefficient per triangle, after preconditioning.</td></tr><tr><td>maxVerr</td><td>The maximum value of absVerr over all electrodes.</td></tr><tr><td>area</td><td>Surface area of the triangle.</td></tr><tr><td>aspect</td><td>Aspect ratio of the triangle.</td></tr></table>

Please note that some MS-Windows versions of ParaView have an unfortunate 2GB file-size limit. To overcome this limit it is possible to write a distributed vtp file by providing a filename with extension .vtpd (mind the d) after the -d option. In that case the same data is written as a collection of vtp files, where each individual file stays below the 2GB limit. Opening the accompanying .vtpd file in ParaView will automatically combine all vtp files as if it was a single file. An additional benefit of this option, also on other platforms, is that the individual vtp files are written in parallel thereby saving I/O time.

In case there is a convergence problem with the solver, we recommend the following procedure. First, restart BEMsolve with verbose output enabled (using the -v option), run with a relatively low precision (such as -p 0.01), and write the VTP file (using the -d file.VTP option). At lower target precision the solver will most likely converge even in case there is a problem with the mesh, and the problems faced at high precision are typically visible at low precision as well. After having made sure by reading the verbose output that there are no obvious errors such as incorrect naming of the meshfiles, it is time to plot the VTP file. Most likely there are either triangles with relatively large errors, or triangle with huge aspect ratios, or both. This can be visualized by plotting the triangles and color coding on absVerrN and aspect. Please note that triangles with relatively large errors are not necessarily the triangles causing the problem: Sometimes it is a large triangle in the neighborhood of a small triangle that causes the small triangle to fail. Another approach is to make a histogram of the absVerrN data to see if the error-distribution contains outliers. If this is the case, it will cause convergence problems at high precision because the rms-value of the error-distribution will be excessively large because of these outliers. The goal is to have a mesh such that the error-distribution has no outliers.

# 3.10 Equations

The main algorithm of BEMsolve calculates the equivalent surface charge density of each of the triangles of the triangulated electrodes such that the potential is 1 V on one electrode and 0 V on all other electrodes. The main advantage of the BEM method is that the computational domain is the surface of the conductors, instead of the 3D space in-between. This reduction of dimensionality has huge computational advantages, but it also comes at a price: Each of the surface elements affects the potentials at each and every other surface element, and as we will see this requires a dense matrix to be inverted.

Every triangle j with surface charge density j contributes to the potential at the location of all other triangles. The superposition theorem dictates that there is a linear relationship between charges and potentials. Consequently, the system of equations can be written as:

$$
V _ {i} = \sum_ {j} M _ {i j} \sigma_ {j} \tag {3.10}
$$

where $V _ { \mathrm { i } }$ is the potential measured at the center of triangle $i ,$ and where matrix element $M _ { \mathrm { i j } }$ gives the potential $V _ { \mathrm { i } }$ due to unit surface charge density on triangle j.

The off-diagonal matrix elements $M _ { \mathrm { i j } }$ are the Coulomb potential at the center $r _ { \mathrm { i } }$ of triangle i, integrated over the surface area of triangle $j \colon$

$$
M _ {i j} = \frac {1}{4 \pi \varepsilon_ {0}} \iint_ {\boldsymbol {r} _ {j} \in \Delta_ {j}} \frac {1}{\left| r _ {i} - \boldsymbol {r} _ {j} \right|} d S \tag {3.11}
$$

Inspired by [1], we calculate the diagonal elements, i.e. the self-interaction, $M _ { \mathrm { i i } }$ fully analytically using:

$$
M _ {i i} = \frac {4 \Delta_ {i}}{3} \left[ + \frac {1}{a} \tanh ^ {- 1} \left(\frac {3 a}{\sqrt {2 (a ^ {2} + b ^ {2}) - c ^ {2}} + \sqrt {2 (a ^ {2} + c ^ {2}) - b ^ {2}}}\right) \right.
$$

$$
+ \frac {1}{b} \tanh ^ {- 1} \left(\frac {3 b}{\sqrt {2 (b ^ {2} + c ^ {2}) - a ^ {2}} + \sqrt {2 (b ^ {2} + a ^ {2}) - c ^ {2}}}\right) \tag {3.12}
$$

$$
\left. + \frac {1}{c} \tanh ^ {- 1} \left(\frac {3 c}{\sqrt {2 (c ^ {2} + a ^ {2}) - b ^ {2}} + \sqrt {2 (c ^ {2} + b ^ {2}) - a ^ {2}}}\right) \right]
$$

where $\Delta _ { i }$ is the surface area of triangle i given by:

$$
\Delta_ {i} = \frac {1}{4} \sqrt {(- a + b + c) (a - b + c) (a + b - c) (a + b + c)} \tag {3.13}
$$

and where a, b, and c are the lengths of the sides of the triangle. Matrix coefficients of nearby triangles are evaluated using Gaussian quadrature with 4, 7, 12, 19, or 33 points, depending on the precision required [2]. Distant triangles are grouped together using a $6 ^ { \mathrm { { t h } } }$ order multipole scheme.

# 3.10.1 Dielectrics

The potential at the surface of a dielectric is not a-priory known, and a different set of equations needs to be solved for dielectric boundaries. For linear isotropic dielectrics, the boundary conditions at the surface are:

$$
E _ {2 / /} = E _ {1 / /}
$$

$$
\varepsilon_ {2} E _ {2 \perp} = \varepsilon_ {1} E _ {1 \perp} \tag {3.14}
$$

resulting in a surface charge density ? for triangle j given by:

$$
\sigma_ {i} = 2 \varepsilon_ {0} \frac {\frac {\varepsilon_ {2}}{\varepsilon_ {1}} - 1}{\frac {\varepsilon_ {2}}{\varepsilon_ {1}} + 1} \sum_ {j \neq i} \sigma_ {\mathrm{j}} \widetilde {\boldsymbol {E}} _ {j} (\boldsymbol {r} _ {i}) \cdot \hat {\mathrm{n}} \tag {3.15}
$$

where the normal ?̂ points from material 2 to 1. The electric field $\widetilde { \pmb { E } } _ { j } ( \pmb { r } _ { i } )$ is the electric field at the center of triangle i due to unit surface charge density at triangle j:

$$
\widetilde {\boldsymbol {E}} _ {j} (\boldsymbol {r} _ {i}) = \frac {1}{4 \pi \varepsilon_ {0}} \iint_ {\boldsymbol {r} _ {j} \in \Delta_ {j}} \frac {r _ {i} - \boldsymbol {r} _ {j}}{\left| r _ {i} - \boldsymbol {r} _ {j} \right| ^ {3}} d S \tag {[3.16]}
$$

Because this electric field is created by the surface charges of all other triangles, the above equation must be solved simultaneously with the equations for fixed potential electrodes. This adds the following components to the matrix M given in [3.10]:

$$
M _ {i j} = \left\{ \begin{array}{c c} 1 & j = i \\ - 2 \varepsilon_ {0} \frac {\frac {\varepsilon_ {2}}{\varepsilon_ {1}} - 1}{\frac {\varepsilon_ {2}}{\varepsilon_ {1}} + 1} \widetilde {\boldsymbol {E}} _ {i} (\boldsymbol {r} _ {j}) \cdot \hat {\mathbf {n}} & j \neq i \end{array} \right. \tag {3.17}
$$

and $V _ { i } = 0 .$

# 4. GPT elements

This section describes several GPT elements related to the Boundary Element Method (BEM) solver program described in section 3. They are to be used in the GPT inputfile, and they serve different purposes. The BEMcharges element, secribed in 4.1, can be used to import the entire 3D electrostatic solution from BEMsolve. It provides the least amount of assumptions and approximations, but it is relatively slow. Alternatively, the map1D\_E\_Ylm element, described in section4.2, can be used to read the on-axis multipole expansion provided by the -l option of BEMSolve. The advantage of this approach is that it is significantly faster, typically over an order of magnitude, but the fields are only correct near the axis.

When BEMsolve has been run for a geometry containing a coil in the vicinity of iron, it is possible to use map1D\_B\_Ylm analogously to map1D\_E\_Ylm in order to track efficiently through the magnetostatic multipole expansion. This works because the expansion provided by BEMsolve contains both the multipole decomposition of the free current and the multipole expansion of the magnetized iron. However, in order to track through the full 3D magnetostatic field, one needs to use the linecurrent element, described in the GPT User Manual, to model the free current and the BEMcharges element with the “Magnetostatic” option to model the field produced by the magnetized iron.

The different GPT elements that need to be used to import the BEMsolve solution are summarized in Table 4-A.

Table 4-A: GPT elements needed to import BEMsolve solutions 

<table><tr><td></td><td>Electrostatic</td><td>Magnetostatic</td></tr><tr><td>Full 3D</td><td>BEMcharges</td><td>BEMcharges with &quot;Magnetostatic&quot; option and linecurrent</td></tr><tr><td>Field expansion</td><td>map1D_E_Ylm</td><td>Map1D_B_Ylm</td></tr></table>

# 4.1 BEMcharges

BEMcharges(ECS,“BEMfile.gdf”,[options],”mesh1”,V1,”mesh2”,V2,...) ;

Import an electrostatic field calculated with the Boundary Element Method.

ECS Element Coordinate System

“BEMfile.gdf” Name of the outputfile produced by BEMsolve.

“mesh1” Name of the first electrode, such as “mesh1.stl”

V1 Potential of the first electrode

“mesh2” Name of the second electrode, such as “mesh2.stl”

V2 Potential of second first electrode

The BEMcharges element in GPT models the electrostatic field obtained by BEMsolve as a fixed set of point charges. Internally, BEMcharges uses the same Barnes&Hut (B&H) method [3] as is used in spacecharge3Dtree, the main difference being that the charges are fixed and not tracked. It is analogous to pointchargeset, but here the potentials on all electrodes can be specified in the GPT inputfile without having to rerun the solver.

The charges q are scaled by $\Sigma _ { N }$ meshN VN in order to get all potentials at the specified V. Default only one point charge is set at the center of each triangle but this number can be increased using the “Oversample” option that adds additional charges distributed uniformly over the triangles.

The following additional options can be given: 

<table><tr><td>Option</td><td>Parameter(s)</td><td>Default</td><td>Description</td></tr><tr><td>"Oversample"</td><td>N</td><td>1</td><td>Model each triangle with  $N^{2}$  points.</td></tr><tr><td>"Rplummer"</td><td>R</td><td> $10^{-15}$ </td><td>Use a soft-model for all points with a radius of R.</td></tr><tr><td>"BEMtheta"</td><td>theta</td><td>Final iteration BEMsolve</td><td>Overwrite the theta value that BEMsolve needed to reach the specified precision to the given theta.</td></tr><tr><td>“Zminmax”</td><td>Zmin, zmax</td><td>-∞,∞</td><td>Limit the fields provided by this element to the range zmin&lt;z&lt;zmax.</td></tr><tr><td>“Magnetostatic”</td><td>N/A</td><td></td><td>Enforce fields to be magnetostatic.</td></tr><tr><td>“Electrostatic”</td><td>N/A</td><td></td><td>Enforce fields to be electrostatic.</td></tr><tr><td>“Voutside”</td><td>V</td><td>0</td><td>Assume the potential to be v for particles outside the Zminmax region. This only affect the output, not the fields.</td></tr></table>

The B&H theta parameter is the final theta used in BEMsolve to reach the target precision, but we’ve seen that for many applications this results in unnecessarily high precision for tracking. The “BEMtheta” option can be used to force a lower precision for the tracking and it is good practice to see if the same results can be obtained with lower theta.

The Zminmax option is sometimes needed in combination with externally specified voltages in BEMsolve.

This element writes a column named Vbem to the outpufile representing the electrostatic potential at the particle positions. Also written is EkinVbem being the kinetic energy minus the potential energy due to the BEM charges. The latter can be used as an indication of energy gain/loss due to for example Coulomb interactions.

# 4.2 Map1D\_E\_Ylm

Map1D\_E\_Ylm(ECS,”line.gdf”,[electrode],fac,[options]) ;

Imports an electrostatic field using on-axis multipole coefficients up to 6th order

<table><tr><td>ECS</td><td>Element Coordinate System</td></tr><tr><td>&quot;line.gdf&quot;</td><td>Name of the file containing the on-axis multipole expansion as provided by BEMsolve.</td></tr><tr><td>electrode</td><td>Name of the electrode</td></tr><tr><td>fac</td><td>Overall multiplication factor for all field components, typically the voltage of the electrode.</td></tr></table>

This element quickly estimates electrostatic fields in 3D space based upon 6th order multipole coefficients specified on-axis. The typical use of this element is to directly use the output of the -l option of BEMsolve, as described in section 3.8. The fields are often surprisingly good, even at a substantial distance from the axis.

In case the output of BEMsolve contains the multipole coefficients for several electrodes, the name of the electrode must be provided. For example, if there are two electrodes named e1 and e2, the BEMsolve multipole-output obtained using for example -l line\_e1e2.gdf will consist of two sets of multipole coefficients. Each set describes the fields near the axis for that specific electrode at 1V, whereas the other electrode(s) are grounded. The fields corresponding to setting e1 to 100V and e2 to 250V can be imported using the following two lines:

map1D\_E\_Ylm("wcs","I", "line\_e1e2.gdf","e1.stl",100) ; map1D\_E\_Ylm("wcs","I", "line\_e1e2.gdf","e2.stl",250) ;

Additional options for the map1D\_E\_Ylm and map1D\_B\_Ylm elements are shown in Table 4-B. They fall into three categories:

Since the map1D\_E\_Ylm and map1D\_B\_Ylm elements are based on field-expansion, they will give unreliable results at large distance from the specified points. For this reason, it is possible to truncate the working range of these elements in z and in r using the Zmin, Zmax and Rmax options respectively. Please note that analogously to truncating a field-map, care must be taken to not truncate essential tails of magnetostatic structures.

The map1D\_E\_Ylm and map1D\_B\_Ylm elements allow individual field-components to be adjusted using the options that start with m\_. A typical example for using this feature is to test the hypothesis that an octupole component somehow and somewhere causes trouble. Instead of creating a geometry that lacks an octupole component, if possible at all, one can just switch the entire octupole component8 off using "m\_drop",3. This will automatically drop both $Y _ { l m } { = } Y _ { 3 3 }$ and Y53, and because the higher l-value will be dropped as well the resulting fields are fully Maxwell compatible. The ability to adjust field-components can save valuable time, and also provide insight that is hard to obtain otherwise. Using m\_select individual components can be selected by setting all other components to zero, whereas m\_drop sets the specified component to zero. For fine tuning, m\_scale can be used to specify scaling of an individual components on top of the overall scale factor fac.

The final set of options start with l\_ and they can be used to adjust the order of the expansion. If for example the consensus is that $\bar { 5 } ^ { \mathrm { t h } }$ order effects do not play a role, specifying "l\_max",4 can be used to validate that assumption. However, unlike the m\_ options, the l\_ options typically violate Maxwell’s equations and especially dropping intermediate orders is strongly discouraged except on Friday afternoons.

Table 4-B: Options for map1D\_E\_Ylm and map1D\_B\_Ylm. Options that are not Maxwell compatible should only be used for testing purposes. 

<table><tr><td>Option</td><td>Parameter(s)</td><td>Default</td><td>Maxwell</td><td>Description</td></tr><tr><td>&quot;Zmin&quot;</td><td>zmin</td><td> $-\infty$ </td><td></td><td>Set all fields to zero when  $z < \text{zmin}$ </td></tr><tr><td>&quot;Zmax&quot;</td><td>zmax</td><td> $+\infty$ </td><td></td><td>Set all fields to zero when  $z > \text{zmax}$ </td></tr><tr><td>&quot;Rmax&quot;</td><td>zmax</td><td> $+\infty$ </td><td></td><td>Set all fields to zero when  $x^{2} + y^{2} > \text{Rmax}^{2}$ </td></tr><tr><td>&quot;m_select&quot;</td><td>m</td><td></td><td>Yes</td><td>Set all  $Y_{lm}$  field components to zero having  $m \neq m$ </td></tr><tr><td>&quot;m_drop&quot;</td><td>m</td><td></td><td>Yes</td><td>Set all  $Y_{lm}$  field components to zero having  $m = m$ </td></tr><tr><td>&quot;m_max&quot;</td><td>m</td><td></td><td>Yes</td><td>Set all  $Y_{lm}$  field components to zero having  $|m| > m$ </td></tr><tr><td>&quot;m_scale&quot;</td><td>m,fac</td><td></td><td>Yes</td><td>Scale all  $Y_{lm}$  field components by fac having  $m = m$ </td></tr><tr><td>&quot;l_select&quot;</td><td>1</td><td></td><td>No</td><td>Set all  $Y_{lm}$  field components to zero having  $l \neq 1$ .</td></tr><tr><td>&quot;l_drop&quot;</td><td>1</td><td></td><td>No</td><td>Set all  $Y_{lm}$  field components to zero having  $l = m$ </td></tr><tr><td>&quot;l_max&quot;</td><td>1</td><td></td><td>Reduced</td><td>Set all  $Y_{lm}$  field components to zero having  $l > 1$ </td></tr><tr><td>&quot;l_scale&quot;</td><td>1,fac</td><td></td><td>No</td><td>Scale all  $Y_{lm}$  field components by fac having  $l = 1$ </td></tr><tr><td>&quot;lm_scale&quot;</td><td>1,m,fac</td><td></td><td>No</td><td>Scale all  $Y_{lm}$  field components by fac having  $l = 1$  and  $m = m$ .</td></tr></table>

The line.gdf file must contain the coefficients for the real spherical harmonics exactly as provided by the -l option of BEMsolve. Specifically, it must contain the following columns:

x, y, z On-axis (x,y,z) position. The given z-coordinates do not need to be equidistant, but they must be monotonically increasing.

```ini
reYlm=0_0 Coefficient for l=0, m=0
reYlm=1_-1 Coefficient for l=1, m=-1
reYlm=1_0 Coefficient for l=1, m=0
reYlm=1_+1 Coefficient for l=1, m=+ 
```

In total, 49 spherical harmonic coefficients named reYlm=l\_m need to specified, where l ranges from 0 to 6 and where m ranges from −l to l. The code is fixed at 6th order, and all coefficients must be provided. Prefactors for the coefficients are given in equation [3.8] on page 41.

# 4.3 Map1D\_B\_Ylm

Map1D\_B\_Ylm(ECS,”line.gdf”,fac) ;

Imports an magnetostatic field using on-axis multipole coefficients up to $6 ^ { \mathrm { { t h } } }$ order

The element is the exact magnetostatic analogy of the map1D\_E\_Ylm element, as described above, except for the fact that the name of a coil instead of the name of an electrode must be given. For further documentation, please see section 4.2 above.

# 4.4 Scattermesh

scattermesh(ECS,filename) scatter="sm" ;

Scattering surface defined by 3D model in STL format

ECS Element Coordinate System.

filename Name of the file that contains the 3D boundary in the form of an ascii STL file.. sm Scatter model to be used.

This element defines a 3D structure given in an external file as a scatter surface, for example to remove particles at complicated 3D boundaries. The structure itself needs to be passed as an ASCII STL file, in units of meters.

Internally a hierarchical data structure is created from the triangulated surface, providing very good performance for complicated geometries containing millions of triangles.

The STL file can be created by many software packages, including BEMdraw (using the writeSTL command). If a STEP file is available, this can be converted using the following BEMdraw script:

```txt
geom = readSTEP("file.step")
writeSTL(geom, "file.stl", 5) 
```

where care should be taken that the units of the final STL file are in meters. Please see the documentation of writeSTL in section 1.9.5 for more information about unit conversions.

It is tempting to use an optimized mesh created by BEMmesh for aesthetic reasons and because such a mesh is easier to hierarchically cluster. Nevertheless, we advise to use the direct output of writeSTL because we have not seen any benefit in practice. The reason is that BEMmesh optimizes for electrostatic calculations, and that is very different from collision detection.

# 5. GDFA programs

This section describes several GDFA programs indirectly related to the Boundary Element Method (BEM) solver program described in section 3.

# 5.1 dr\_50

This GDFA program calculates twice the median radius with centroid robustly subtracted, i.e.:

$$
\mathbf {d r} _ {5 0} = \left[ \sqrt {(x - x _ {50 \%}) ^ {2} + (y - y _ {50 \%}) ^ {2}} \right] _ {50 \%} \tag{5.1}
$$

It is interesting to note that the dr50 value exactly corresponds to the FWHM value for a cylindrically symmetric gaussian distribution in x and y.

# 5.2 Eccentricity

This GDFA program calculates the eccentricity (roundness) of the beam given by:

$$
\epsilon = \sqrt {1 - \frac {b ^ {2}}{a ^ {2}}} \tag {5.2}
$$

where a and b are the major and minor axes of an ellipse fitted to the beam shape in the xy-plane. All beam shapes have an eccentricity between 0 (perfect circle) and 1 (line), and the value is insensitive to the orientation. The measure is constructed such that it is a very sensitive measure to describe deviations from a perfect circle.

The eccentricity is calculated from the beam’s xy-coordinates as:

$$
\epsilon = \sqrt {\frac {2 t}{t + \overline {{x ^ {2}}} + \overline {{y ^ {2}}}}} \tag {5.3}
$$

where $t = { \sqrt { 4 ( { \overline { { x y } } } ) ^ { 2 } + \left( { \overline { { x ^ { 2 } } } } - { \overline { { y ^ { 2 } } } } \right) ^ { 2 } } }$ and where all x and y coordinates are relative the center of the beam.

# 5.3 Virtual source size

The virtual source size GDFA programs vss\_dx50, vss\_dy50 and vss\_dr50 calculate robust transverse beam sizes analogously to the dx\_50, dy\_50 and dr\_50 programs. However, the vss\_ versions calculate the transverse beam sizes in the so-called virtual source plane. This plane is defined as the z-location resulting in minimal transverse beam-size when the particle trajectories are linearly extrapolated.

The z-location of minimum extrapolated beam size corresponds to the backtracked source position in a field-free set-up. Since most set-ups are not completely field-free, the obtained source position typically does not match up with the actual source. Hence the name virtual.

A virtual source plane for a low-emittance beam has a simple geometric interpretation; It is the z-location where all particle trajectories (almost) cross when the trajectories are extrapolated with straight lines. The size calculated by the virtual source size programs corresponds to the transverse size of this virtual emitter. The product of virtual source size and its angular spread is a measure of transverse beam quality. This product is, apart from pre-factors and scaling with energy, identical to the transverse emittance of the beam.

The calculated virtual source sizes are insensitive to outliers and can be used for simulations that include stochastic interactions. This robust analysis is accomplished by disregarding the smallest and largest 25% of the distribution, analogously to the d\*50 programs. The numerical procedure and a full list of virtual source size programs follows below.

Each particle i has linearly extrapolated xy-coordinates at the virtual source plane located at $z = z _ { v s }$ given by:

$$
\binom {x _ {v s}} {y _ {v s}} _ {i} = \binom {x} {y} _ {i} + \binom {\beta_ {x} / \beta_ {z}} {\beta_ {y} / \beta_ {z}} _ {i} \cdot (z _ {v s} - z _ {i}) \tag {[5.4]}
$$

The vss\_dx50, vss\_dy50 and vss\_dr50 values at the virtual source plane are obtained by numerically finding the $z _ { \nu s }$ that minimizes the transverse size of the linearly extrapolated beam:

$$
\mathbf {v s s \_ d x 5 0} = \min _ {z _ {v s}} \left(x _ {v s, 75 \%} - x _ {v s, 75 \%}\right)
$$

$$
\mathbf {v s s \_ d y 5 0} = \min _ {z _ {v s}} \left(y _ {v s, 75 \%} - y _ {v s, 75 \%}\right)
$$

$$
\mathbf {v s s \_ d r 5 0} = 2 \min _ {z _ {v s}} \left(r _ {v s, 75 \%} - r _ {v s, 75 \%}\right) \tag{5.5}
$$

where $r _ { v s } = \sqrt { ( x _ { v s } - x _ { v s 5 0 \% } ) ^ { 2 } + ( y _ { v s } - y _ { v s 5 0 \% } ) ^ { 2 } }$ and where the subscript N% indicates the $N ^ { \mathrm { t h } }$ percentile of the distribution. Beams containing particles travelling in opposite z-direction or where particles have zero longitudinal velocity are fully disregarded. The obtained z-locations of the virtual source planes are available as vsz\_dx50, vsz\_dy50 and vsz\_dr50 respectively. Also available are the median x- and y-coordinates in the virtual source plane with a prefix of vsx\_ and vsy\_ respectively.

The complete list of virtual source size and position GDFA programs is shown below in Table 5-A.

Table 5-A: Virtual source size programs for dx\_50, dy\_50 and dr\_50. 

<table><tr><td>Program</td><td>Description</td></tr><tr><td>vss_dx50</td><td>Virtual source size for dx_50 [m]</td></tr><tr><td>vsx_dx50</td><td>Median x-coordinate corresponding to the virtual source plane for dx_50 [m]</td></tr><tr><td>vsy_dx50</td><td>Median y-coordinate corresponding to the virtual source plane for dx_50 [m]</td></tr><tr><td>vsz_dx50</td><td>Optimized z-coordinate corresponding to the virtual source plane for dx_50 [m]</td></tr><tr><td>vss_dy50</td><td>Virtual source size for dy_50 [m]</td></tr><tr><td>vsx_dy50</td><td>Median x-coordinate corresponding to the virtual source plane for dy_50 [m]</td></tr><tr><td>vsy_dy50</td><td>Median y-coordinate corresponding to the virtual source plane for dy_50 [m]</td></tr><tr><td>vsz_dy50</td><td>Optimized z-coordinate corresponding to the virtual source plane for dy_50 [m]</td></tr><tr><td>vss_dr50</td><td>Virtual source size for dr_50 [m]</td></tr><tr><td>vsx_dr50</td><td>Median x-coordinate corresponding to the virtual source plane for dr_50 [m]</td></tr><tr><td>vsy_dr50</td><td>Median y-coordinate corresponding to the virtual source plane for dr_50 [m]</td></tr><tr><td>vsz_dr50</td><td>Optimized z-coordinate corresponding to the virtual source plane for dr_50 [m]</td></tr></table>

Finding the virtual source plane is relatively CPU intensive because the robust 25-75% estimators for beam size are not continuously differentiable with respect to $z _ { \nu s } .$ . A dedicated set of algorithms is used when all particles have the same weight, and in that case there are usually no performance issues. However, when different particles have different weight factors, i.e. different nmacro, performance will drop significantly when calculating virtual source sizes for millions of particles.

# 6. Example: Einzel lens array

This example describes the process to model, calculate fields, and track particles through an Einzel lens array. We make no claims about the feasibility or usefulness of the shown device, it is simply meant to demonstrate the capabilities of the code. Basic experience with the use of GPT is assumed.

# 6.1 Geometry

The geometry of the Einzel lens array under investigation is shown in Figure 6-1 below. The dimensions are as follows: The thickness of the plates, the diameter of the apertures, and the spacing between the plates are all 1 mm. The outer radius of the center electrode is 3 mm. The apertures are filleted with a radius of curvature of 0.05 mm, whereas the outer corners are chamfered/filleted at a distance of 0.2 mm.

![](images/534a879555f6b5d3e56d137f4566ea07e8531e4e43a16db41e2d24dbeb2432e8.jpg)

<details>
<summary>natural_image</summary>

3D rendering of a mechanical component with layered structure and central vertical section (no text or symbols)
</details>

![](images/c352c7f6956bca49defb3c1e9992976f6109b6ac0fbc9d0784ff04b380c19a3c.jpg)

<details>
<summary>natural_image</summary>

3D CAD model of a mechanical component with internal cavities and holes (no text or symbols)
</details>

Figure 6-1: Schematic of the Einzel lens array under investigation.

For completeness we provide the self-explanatory BEMdraw code to create this lens below.

```ini
# Parameters
dplate = 1.0    # Thickness of plates [mm]
dspace = 1.0    # Spacing between plates [mm]
daperture = 1.0    # Diameter of apertures [mm]

Rout = 3.0    # Outer radius of center electrode [mm]
cout = 0.2    # Outer chamfer and fillet distance [mm]
cin = 0.05    # Aperture fillet radius [mm]

Naperture = 3    # Number of apertures in x direction
pitch = 1.3    # Distance between apertures [mm] 
```

```txt
# Inner conductor
elecbase = {-dplate/2,0} ->
{-dplate/2,Route} fillet cout ->
{ dplate/2,Route} fillet cout ->
{ dplate/2,0 } ->
close -> xy2zx -> revolve {0,0,1} 
```

```coffeescript
# Outer grounded conductor
zmax = 3*dplate/2+dspace
Rmax = Rout+dspace+dplate
grndbase = {-zmax,0} ->
{-zmax,Rmax} chamfer cout ->
{0,Rmax} ->
{0,Rmax-dplate} -> 
```

```txt
{-zmax+dplate,Rmax-dplate} chamfer cout ->
{-zmax+dplate,0} ->
close -> xy2zx -> revolve {0,0,1} ->
duplicate mirrorplane {0,0,1}

# Apertures
aperture = cylinder({0,0,-zmax}, {0,0,zmax}, daperture/2)
apertures = aperture -> carry Naperture,{pitch,0,0} -> carry Naperture,{0,pitch,0}
roi = cylinder({0,0,-dplate-dspace},{0,0,dplate+dspace},Rout-2*cout)
elec = (elecbase - apertures) -> fillet overlap roi,cin
grnd = (grndbase - apertures) -> fillet overlap roi,cin

symm = aarect({-zmax,0},{zmax,Rmax}) -> xy2zx -> revolve {0,0,1},45

# Output
writeSTL(elec -> outershell and symm in mm,"elec.stl",5)
writeSTL(grnd -> outershell and symm in mm,"grnd.stl",5) 
```

# 6.2 Meshing and solving BEM equations

Drawing, remeshing and solving can subsequently be done using the following commands.

```batch
BEMdraw einzel.geom
BEMmesh -v -s 10 -o elec_r.stl elec.stl
BEMmesh -v -s 10 -o grnd_r.stl grnd.stl
BEMsolve -v -d einzel.vtp -o einzel.gdf -n 4 -m -p 5 -g grnd_r.stl elec_r.stl 
```

We set the angular resolution of the writeSTL output to 5 degrees, whereas it is set at 10 degrees in the BEMmesh lines. These settings seem to work well for a wide range of applications as long as they have filleted or chamfered edges. Very small hard-edged apertures might require smaller angular precision in writeSTL and BEMmesh. The specified solver accuracy of 10-5 is sufficient for most applications but it can be useful to first solve with lower precision, inspect the result, and continue the iterative solve process using the restart -r option of BEMsolve.

Since in this specific case one of the electrodes is always grounded, we make use of the -g option to save computing time time. Howver, please note that for a device that contains more electrodes, they all need to be listed on the command line without listing the potentials: BEMsolve solves for the geometry and setting the individual voltages comes in a later stage.

# 6.3 Inspecting the BEM solution

Before starting any GPT simulations using the obtained BEM result, it is good practice to first plot the resulting diagnostic .vtp file specified by the -d option of BEMsolve. Often it is beneficial to do this with an intermediate low-accuracy step, for example solving to a precision of 10-2 using the -p 2 option. Solving to low precision can be done relatively quickly, and in our experience most problems that appear at high precisions are also visible at low precision. The most important things to check are the final mesh itself, the maximum error in obtained potential, and the surface charge density per electrode. Figure 6-2 and Figure 6-3 show a few examples of such visualizations at different scales.

The BEM method is particularly suitable for the study of features with different length scales, and this is nicely demonstrated by the adapted mesh in the left plots of Figure 6-2 and Figure 6-3. Both at large and at small scales the mesh has slow transitions from large to small triangles, and we don’t see any triangles with very high aspectratios. That’s a good start.

The center plot in Figure 6-2 shows the difference between the potential due to the calculated surface charge densities, and the target potential. It is this difference that BEMsolve tries to reduce to an acceptable level. From the plot it is clear that triangles with the largest error are found at the outer edges of the geometry. This is because by filleting the inner apertures we have a relatively large number of small triangles that can be easily solved with high-precision. This allows the code to solve the triangles in the outer parts of the geometry with less precision, and still reach the overall rms accuracy goal. Having somewhat larger errors further away from the beam is perfect here, so we can leave everything as it is.

But why not reduce the size of the outer triangles to improve the overall results? In our experience, refining triangles is often a race to the bottom: There are always a few triangles that need refinement, and this process never stops. The major flaw in the argument is that we focus on the few ‘bad’ triangles, failing to see that there are actually too many ‘good’ triangles. The psychological aspect of being preoccupied by ‘bad’ instead of ‘good’ aside, we would like to remind the reader that efficient simulations use the largest error that is still tolerable, not the smallest error that we can get. Consequently, if we insist on changing the error distribution in our Einzel lens array example, we should actually try to increase the size of the ‘good’ triangles near the apertures, for example by replacing the fillet with a chamfer.

![](images/19acffb1aa54afea3791f76955de02534853c56b3e236c4bafa6da9fd4d53f64.jpg)

<details>
<summary>natural_image</summary>

Three 3D technical diagrams showing cross-sectional views of a mechanical component with internal cavities and porous surfaces (no text or symbols)
</details>

Figure 6-2: From left to right: Final mesh, surface plot color coded on maximum error in potential (maxVerr), and surface plot color-coded on surface charge density when the inner electrode is set to 1V (sigma1).   
![](images/9e8cbda0bd1c932c21639e97d1edeb4cbd7227c82caf261c3f52221bfe424ac8.jpg)

<details>
<summary>natural_image</summary>

Two abstract 3D mesh models: one wireframe on a curved surface, the other with interlocking gears (no text or symbols)
</details>

Figure 6-3: Mesh detail and detail of a surface plot color-coded on surface charge density.

It takes some trial-and-error to get a feel for what can be done to improve the mesh, but it is always a good idea to consider filleted or chamfering 90 degree or sharper edges. Using BEMdraw this can be done in 2D (polyline), but also in 3D for very complicated edge shapes. When finetuning the parameters of these edge adjustments it is often more effective to increase the size of ‘good’ triangles instead of decreasing the size of ‘bad’ triangles.

The last step in visualizing the BEMsolve diagnostic output is checking the surface charge density, as shown in the right plots in Figure 6-2 and Figure 6-3. It is unlikely to spot an error when the mesh itself and the error distribution have already been verified to be correct. However, this last step is not so much about numerical issues, but merely about physics: Very high surface-charge densities at unexpected locations are good to know in advance.

After having inspected the diagnostic output of BEMsolve, we can further investigate the fields or start tracking particles through the BEM fields in GPT. These are the topics of the next sections.

# 6.4 Field output

As we have seen in the previous section, BEMsolve neither provides field-output nor can it produce equipotential lines. However, it is relatively straightforward to make 2D and 3D field visualizations using the BEMcharges element in GPT. This requires a purpose made GPT inputfile, and the resulting GPT output can be converted using the gdf2vtp tool to allow plotting in ParaView.

The simplest method to visualize electrostatic fields is by starting an equidistant array of observer particles in GPT using setstartxyzgrid. The advantage of such a grid is that it will be automatically converted to a rectilinear grid in ParaView allowing slices, 2D and 3D equipotential lines, etc. In the example shown below we position an equidistant grid of observer particles in the zx-plane only. Subsequently we import the BEM solution and set the desired potential(s) using BEMcharges. A final tout(0) statement writes all fields at the location of the observer particles to the outputfile without performing any tracking at all.

An example GPT inpufile named plotfields.in as shown below lists these steps:

\# Output Einzel lens electrostatic fields to be plotted in ParaView

```txt
# Position Einzel lens in ECS
BEMcharges("wcs", "I", "einzel.gdf", "Oversample", 3, "elec_r.stl", 1); # Fields are in LOCAL coordinate system of the lens
# BEM oversampling 
```

```txt
# Output fields at location of observer particles in zx-plane setstartxyzgrid("grid",10e-3,0.1e-3, 0,0, 5e-3,0.1e-3); tout(0); 
```

The GPT inputfile can be run and converted using:

gpt -o plotfields.gdf plotfields.in

gdf2vtp -v -o plotfields.vtr plotfields.gdf fEx fEy fEz Vbem

where the resulting plotfields.vtr file can be directly opened in ParaView allowing plots such as the one shown in Figure 6-4 to be made.

![](images/c05b88ef197bb9acf38a5de5b557fda08f8d027fce5ba3fbe52dd9017902186a.jpg)

<details>
<summary>natural_image</summary>

3D diagram of a mechanical component with internal channels and heat distribution visualization (no text or symbols)
</details>

Figure 6-4: Equipotential lines in a zx-slice of the Einzel lens fields. The plot is created by color coding on Vbem and creating contours also on Vbem.

# 6.5 Multipole analysis

Whereas the previous section focused on visualization of the BEM results, this section focuses on analysis in terms of on-axis multipole coefficients as described in section 3.8. The main difference with the aberration analysis described in section 6.7 is that multipole analysis is solely a description of the fields. In essence it is a Taylor expansion of the on-axis potential, both in terms of n-pole (dipole, quadrupole, sextupole, etc) and also in terms of nth derivative with respect to z. Because the analysis is performed in terms of spherical harmonics, slightly different prefactors are used compared to what is commonly used in beam physics literature and we refer to equation 3.8 on page 41 for the exact equations.

Multipole coefficients are produced by the -l option of BEMsolve, and the result is a separate outpufile that contains all multipole coefficients up to $6 ^ { \mathrm { { t h } } }$ order. Typical results for a few selected multipole components are shown in Figure 6-5. The first three coefficient can be associated with the on-axis potential and subsequent derivatives, the last one is the on-axis octupole component.

![](images/218b78b70d84a5721389108b193a2d52e752cc0a636bf5a73e40d0b10a614bf6.jpg)

<details>
<summary>line</summary>

| z [mm] | reYIm=0.0 |
| ------ | --------- |
| -5     | 0.0       |
| -4     | 0.0       |
| -3     | 0.0       |
| -2     | 0.0       |
| -1     | 0.5       |
| 0      | 1.0       |
| 1      | 0.5       |
| 2      | 0.0       |
| 3      | 0.0       |
| 4      | 0.0       |
| 5      | 0.0       |
</details>

![](images/e9d0e0983c36a7655847964f2ab0963b728742a4508b9282e1e8859c872e13b7.jpg)

<details>
<summary>line</summary>

| z [mm] | reYIm=1_0 |
| ------ | --------- |
| -5     | 0         |
| -4     | 0         |
| -3     | 0         |
| -2     | 0         |
| -1     | 750       |
| 0      | 0         |
| 1      | -750      |
| 2      | 0         |
| 3      | 0         |
| 4      | 0         |
| 5      | 0         |
</details>

![](images/af1c31d46cfdaf77edf758502e675254884c5bfe21a1e01c1ca4e727617e3be6.jpg)

<details>
<summary>line</summary>

| z [mm] | reYIm=2_0 |
| ------ | --------- |
| -5     | 0         |
| -4     | 0         |
| -3     | 0         |
| -2     | 0         |
| -1     | 6e+5      |
| 0      | -6e+5     |
| 1      | 6e+5      |
| 2      | 0         |
| 3      | 0         |
| 4      | 0         |
| 5      | 0         |
</details>

![](images/02dab9fb98ed19d9dde1616cfebcaf0e6b7aed18f6bf8601fa7765b8347a334a.jpg)

<details>
<summary>line</summary>

| z [mm] | reYIm=4 + 4 |
| ------ | ----------- |
| -5     | 0           |
| -4     | 0           |
| -3     | 0           |
| -2     | 0           |
| -1     | 1.0e+10     |
| 0      | -1.0e+10    |
| 1      | 1.0e+10     |
| 2      | 0           |
| 3      | 0           |
| 4      | 0           |
| 5      | 0           |
</details>

Figure 6-5: On-axis multipole coefficients according to equation 3.8 on page 41. Shown in reading order are reY00, reY10, reY20 and reY44.

# 6.6 Tracking with GPT

As we’ve seen in section 6.4, the surface charge densities for each electrode at unit-potential as calculated by BEMsolve can be imported into GPT using the BEMcharges element. Where section 6.4 focused on visualizing the field of the einzel lens itself as an individual beamline component itself in its own local coordinate system, here we shift it into position such that the Einzel lens is centered at z=3 mm. Because the total device is 5 mm long in zdirection, it ranges from z=0.5 mm to z=5.5 mm. Furthermore, the inner electrode is set to –3817 V for reasons described later.

Before we start tracking particles, we may want to verify that the fields imported into GPT are correct. As with all diagnostic steps, this step is obsolete when everything works just fine. However, a simple plot of the on-axis fields is surprisingly useful since it gives both the amplitude and location of the fields. For this we can simply position a line of observer particles, either on-axis or slightly off-axis to also sample the transverse fields, and disable all tracking. This gives field-information at the particle positions analogous to the field output described in section 6.4. The only difference is that in this case we use setstartline instead of setstartxyzgrid. This is demonstrated in the GPT inputfile below. The resulting on-axis potential (Vbem), and the electrostatic field (fEz) are shown below in Figure 6-6.

```txt
oversample = 3 ; # BEM oversampling 
```

# Position einzel lens   
```javascript
BEMcharges("wcs", "z", 3e-3, "einzel.gdf", "Oversample", oversample, "elec_r.stl", -3817); 
```

# Output   
```javascript
setstartline("wcs", 10000, 0, 0, -2e-3, 0, 0, 8e-3); tout(0); 
```

![](images/ae553f1da15bd07f45bad6c182631e2f5500a0a53dbcb8135585bb6c463dca3e.jpg)

<details>
<summary>line</summary>

| z [mm] | Vbem [kV] |
| ------ | --------- |
| -2     | 0.0       |
| 0      | 0.0       |
| 1      | -0.5      |
| 2      | -2.5      |
| 3      | -3.5      |
| 4      | -2.5      |
| 5      | -0.5      |
| 6      | 0.0       |
| 7      | 0.0       |
| 8      | 0.0       |
</details>

![](images/4d5e909c5377809e8295ad86bb1db0558d578fa839932ad14f55f62286281bdf.jpg)

<details>
<summary>line</summary>

| z [mm] | fZ [MV/m] |
| ------ | --------- |
| -2     | 0         |
| 0      | 0         |
| 1      | 0         |
| 2      | 3         |
| 3      | 0         |
| 4      | -3        |
| 5      | 0         |
| 6      | 0         |
| 7      | 0         |
| 8      | 0         |
</details>

Figure 6-6: On-axis potential (left) and Electrostatic field (right) of the Einzel lens.

Once we have verified that the field is correct, we can start tracking particles. At z = –20 mm a collection of 1000 sample particles is started with realistic launch conditions in terms of angular spread, transverse spread and energy spread. The voltage of the inner conductor is adjusted to get a focus at z = 6 mm. For completeness the selfexplanatory GPT inputfile is shown below. The inputfile contains aberration analysis, described in section 6.7.

# Einzel lens   
# Numerical parameters   
```ini
oversample = 3 ; # BEM oversampling
acc = 6 ; # Tracking accuracy 
```

# Define beam parameters   
```matlab
energy = 5000 ;
gamma = 1 - q*energy/(m*c*c) ;
beta = sqrt(1-gamma^-2) ; 
```

```txt
rbeam = 1e-6 ;
pr = 10e-3 * gamma * beta ;
dG = 1e-3 * (gamma-1) ; 
```

# Start initial beam   
```txt
setparticles("beam",1000,me,qe,0.0);
setrxydist("beam","u",rbeam/2,rbeam);
setphidist("beam","u",0,2*pi);
setGBrxydist("beam","u",pr/2, pr);
setGBphidist("beam","u",0,2*pi);
setGdist("beam","u",gamma,dG);
setzdist("beam","u",-20e-3,0); 
```

# Position einzel lens   
```javascript
BEMcharges("wcs", "z", 3e-3, "einzel-p5.gdf", "Oversample", oversample, "elec_r.stl", -3817); 
```

# Specify output   
```javascript
accuracy(acc);
dtmax = 0.01 / (beta*c); 
```

# Aberration analysis   
```javascript
aberrations(7,"MaxEnergyOrder",2,"Verbose"); screen("wcs","z",6e-3,0); 
```

For reference, the evolution of the rms beam size is given in Figure 6-7. The plot is created by replacing the single screen with multiple screens, using screen("wcs","I",-2e-3,8e-3,0.1e-3), and analyzing the tracking result with GDFA using:

gdfa -o avgs.gdf einzel.gdf position stdx

We see that the beam enters the Einzel lens slightly divergent due to the angular spread at launch at z=–20 mm. Subsequently, the beam is defocused when passing the first electrode at z=1 mm. The center electrode focuses the slightly enlarged beam sharply, whereas the last electrode at z=5 mm does not significantly affect the beam envelope anymore since the beam has reduced drastically in size.

![](images/31554f985025b05a106545e21d0db3a2604ebe2bd626292770c378eedfcab949.jpg)

<details>
<summary>line</summary>

| z [mm] | stdx [micron] |
| ------ | ------------- |
| -2     | 90            |
| 0      | 100           |
| 1      | 105           |
| 2      | 110           |
| 3      | 135           |
| 4      | 100           |
| 5      | 50            |
| 6      | 0             |
| 7      | 50            |
| 8      | 80            |
</details>

Figure 6-7: Evolution of the rms beam-size.

# 6.7 Aberration analysis

The crucial line for aberration analysis in the GPT inputfile shown in section 6.6 is the line containing the aberrations element. The line instructs GPT to calculate for each screen all aberration coefficients up-to 7th order (first parameter) where we refer to the separate Aberrations manual for the complete list of options. Since computing aberration coefficients takes time, it is tempting to fit to 5th order if we are interested in aberrations up to $5 ^ { \mathrm { t h } }$ order. However, the nature of the fitting process is such that even small 7th order aberrations can affect the $5 ^ { \mathrm { t h } }$ order values. As a rule of thumb, it is best to fit 2 orders above the order for which we want numerically stable values.

Initially the code starts with a total of 980 potential aberrations coefficients, considering the given restriction that the maximum order for the energy dependence is limited to 2 (by "MaxEnergyOrder"). After fitting and filtering, it turns out that 46 remain. This is a very useful reduction of the problem space, and a great example of the diagnostic capabilities of aberration analysis. However, before interpreting the results it is important to first check if the goodness of fit parameter $R ^ { 2 }$ is close to unity. This value is printed in the verbose output and it is written to the GPT outputfile as acAdjustedR2. The fit is suspicious if the value is below \~0.99 and in that case it might be needed to increase the tracking accuracy, increase the number of particles, or increase the maximum fit order.

In this example $R ^ { 2 }$ is printed in the verbose output as 1, indicating an almost perfect fit. With confidence we can therefore show the analysis results of the remaining coefficients, and the results are given in Table 6-A shown below. The magnification is -0.13584.

Table 6-A: Resulting aberrations with a blur of more than 1 nm for the set-up shown in sections 6.1 and 6.6. 

<table><tr><td>Parameter</td><td>Value/Magr</td><td>Rms-error</td><td></td><td>p</td><td>Blur</td><td>Remarks</td></tr><tr><td>C3</td><td>1.482e+02</td><td>2.32e-02</td><td>( 0%)</td><td>0.000</td><td>1.004e-05</td><td>Spherical aberration, also known as Cs</td></tr><tr><td>C5</td><td>6.686e+04</td><td>4.45e+02</td><td>( 1%)</td><td>0.000</td><td>3.692e-07</td><td>Higher order spherical aberration</td></tr><tr><td>C1</td><td>-3.648e-04</td><td>3.65e-07</td><td>( 0%)</td><td>0.000</td><td>3.499e-07</td><td>Defocus</td></tr><tr><td>A3r</td><td>-3.616e+00</td><td>1.91e-03</td><td>( 0%)</td><td>0.000</td><td>2.449e-07</td><td>Octupole effect</td></tr><tr><td>C1_1</td><td>-7.001e-01</td><td>3.80e-04</td><td>( 0%)</td><td>0.000</td><td>1.936e-07</td><td>Energy dependence of c1, known as Cc</td></tr><tr><td>Magr</td><td>1</td><td>8.10e-04</td><td>( 0%)</td><td>0.000</td><td>9.605e-08</td><td>Magnification, see below</td></tr><tr><td>C7</td><td>1.868e+08</td><td>2.58e+06</td><td>( 1%)</td><td>0.000</td><td>8.920e-08</td><td></td></tr><tr><td>Comar</td><td>6.408e+03</td><td>1.78e+01</td><td>( 0%)</td><td>0.000</td><td>7.960e-08</td><td>Coma</td></tr><tr><td>C3_1</td><td>-6.846e+02</td><td>5.41e+00</td><td>( 1%)</td><td>0.000</td><td>1.335e-08</td><td>Energy dependence of c3</td></tr><tr><td>U2310r</td><td>4.621e+06</td><td>1.15e+05</td><td>( 2%)</td><td>0.000</td><td>7.179e-09</td><td>Higher order coma</td></tr><tr><td>R5r</td><td>-1.868e+02</td><td>4.59e+00</td><td>( 2%)</td><td>0.000</td><td>5.265e-09</td><td>Higher order octupole</td></tr><tr><td>U0141i</td><td>-5.661e+22</td><td>2.22e+22</td><td>(39%)</td><td>0.011</td><td>3.139e-09</td><td></td></tr><tr><td>U0301r</td><td>-1.646e+02</td><td>2.94e+00</td><td>( 2%)</td><td>0.000</td><td>2.736e-09</td><td>See below</td></tr><tr><td>U0152i</td><td>4.252e+34</td><td>1.54e+34</td><td>(36%)</td><td>0.006</td><td>2.042e-09</td><td></td></tr><tr><td>Distr_1</td><td>-9.371e+13</td><td>1.22e+13</td><td>(13%)</td><td>0.000</td><td>1.837e-09</td><td></td></tr><tr><td>A7r</td><td>-2.911e+06</td><td>7.37e+04</td><td>(3%)</td><td>0.000</td><td>1.390e-09</td><td></td></tr><tr><td>U0130i</td><td>1.726e+10</td><td>7.73e+09</td><td>(45%)</td><td>0.026</td><td>1.172e-09</td><td></td></tr></table>

Before studying the remaining statistically relevant aberrations, we would like to note that Table 6-A only shows aberrations with a blur value exceeding 1 nm. We realize that it is tempting to eliminate aberrations causing insignificant blur altogether by adding “MinBlur”,1e-9 to the parameter list. However, just like the maximum order, here too applies the argument that higher order aberrations can be needed to get the lower order values correct. For this reason, we advise to use the “MinBlur” parameter carefully. The paragraphs below explain how to interpret the aberration result in descending blur order.

Most of the shown aberrations are the usual suspects that also occur for cylindrically symmetric lenses. From the blur values we see that in this case the spherical aberration C3 overwhelms all other aberrations, and if the aim was to focus more sharply with the same initial conditions, decreasing C3 and C5 would be our main goal.

The nonzero value for C1 and the accompanying blur indicates that our image plane is slightly out of focus. Apparently, the voltage on the inner electrode is not fully optimized. However, the discrepancy is very small, and consequently we can safely continue with the interpretation of the other aberration coefficients. Being able to ignore some nonzero aberrations, if we know the cause and the cure, is yet another very powerful feature of aberrations analysis: It is possible to continue the analysis even if some settings are off.

However, we also see that if we had some method to correct for these spherical aberrations, two completely different aberrations would start to play a role: A3r and C1\_1. The C1\_1 aberration is the first-order energy dependency of the defocus, in literature denoted as Cc. The A3r aberration is the first non-cylindrically symmetric aberration, being an octupole effect caused by the surrounding apertures.

The next “aberration” that is listed is a Magnification of 1. This value is unity by definition, because like all other aberrations it is scaled by magnification. The unscaled value for magnification is printed before the aberration list, and it is also written to the GDF output as acMagnification. The corresponding blur value is the rms-size of the object multiplied by the magnification.

We now have reached C7, a 7th-order cylindrically symmetric spherical aberration. Because the maximum aberration order was 7, the given value of C7 will be imprecise because there is no C9 included in the analysis.

Next on the list are Comar, a 3rd-order off-axis aberration causing a launch-angle dependent offset, and C3\_1, being the 1st-order energy dependency of the 3rd-order spherical aberration. Both values are expected to be reasonably accurate despite the fact that their blur is over hundred times below the dominant spherical aberrations.

![](images/8c39ede20d26ee278508103cceb991966db1f3d33aa1751bc45cf76bca9e491e.jpg)  
Figure 6-8: Additional aberrations for the set-up as shown in sections 6.1 and 6.6.

The octupole effect was to be expected given the symmetry in the geometry, and depending on the fill-factor of the apertures an R5r, a higher-order octupole, is also expected. Please note that going from A3r with jk=04 to R5r with jk=15 is an increase in ? + ? while keeping ? − ? constant. This gives the same overall shape but more pronounced at higher launch angles. For the same reason we see a higher-order Coma in the form of a U2310r. For reference, visualizations of the non-cylindrically symmetric aberrations are shown in Figure 6-8 below.

The following aberrations have blur values so small that they will most likely not play any role in the design process. Furthermore, it is to be expected that also numerical precision will suffer because the effect at the object plane is tiny in relation to the dominant aberrations. Nevertheless, it is useful to explain what it shown in the list. We see for example that U0141i, U0152i and U0130i all have huge error bars of the order of a few ten percent. Typically, such large error bars and nonzero p-values indicate that these aberrations are solely introduced by numerical inaccuracies. They often disappear altogether with higher BEMsolve accuracy, finer meshes, more particles and/or tracking with higher accuracy. However, this is not the case for U0301r and A7r because they have equally small blur values, but a relatively small error. This indicates that a small blur value does not imply small statistical significance. The conclusion for the latter aberrations is that most likely they will remain when increasing numerical accuracy, but the values will not be very stable as long as the dominant terms are not corrected for.

# 6.7.1 Aberration evolution

In the previous section we showed the values of the aberration coefficients at the target image location at z=6 mm. However, it is also possible to show the entire evolution of the aberration coefficients. The only change required to the GPT inputfile is adding additional screens, for example:

screen $( " ) { \bf \ddot { w } } { \bf C } { \bf S } ^ { \mathrm { \tiny ~ " ~ } } , { \bf \ddot { \omega } } { \bf T } ^ { \mathrm { \tiny ~ " ~ } } , - 2 { \bf \bar { e } } - 3 , 8 { \bf e } - 3 , 0 . 1 { \bf e } - 3 ) \quad ;$ ;

The usual definitions for aberration coefficients are the deflections divided by overall magnification M. This scaling can become very problematic when we are not in a focal plane because at intermediate planes the magnification can have any value, including zero. This scaling problem is demonstrated in Figure 6-9 shown below where the magnification (acMagnification) and $3 ^ { \mathrm { r d } }$ order spherical aberration (C3) are plotted as function of longitudinal position using:

gdfa -v -o avgs.gdf einzel.gdf position acMagnification C3

![](images/e9e0f0472f6725a9b3a3a85113388b06584d54fce21c2d3dc8f8a28797c45952.jpg)

<details>
<summary>line</summary>

| position [mm] | acMagnification |
| ------------- | --------------- |
| -2            | 1.0             |
| 0             | 1.0             |
| 1             | 1.0             |
| 2             | 1.0             |
| 3             | 1.0             |
| 4             | 0.5             |
| 5             | 0.0             |
| 6             | -0.5            |
| 7             | -1.0            |
| 8             | -1.5            |
</details>

![](images/756a4250d49c1a07b75e16329fa72e98d6e97769a36c973a99dd054f8d8c577d.jpg)

<details>
<summary>line</summary>

| position [mm] | C3     |
| ------------- | ------ |
| -2            | 0      |
| 0             | 0      |
| 2             | 0      |
| 4             | 0      |
| 5             | -200   |
| 5.5           | -600   |
| 6             | 600    |
| 7             | 100    |
| 8             | 0      |
</details>

Figure 6-9: Evolution of the magnification (left) and the C3 (right) component along the beamline. The huge excursions in C3 are the result of the magnification crossing zero.

Clearly, the C3 evolution plot has huge excursions between z=5 and 6 mm and we would like to emphasizes that this is not because some very drastic things happen there. The underlying reason is that C3 is, by definition, divided by M, and this becomes a division by zero where the magnification changes sign. Not good.

To avoid all potential divisions by zero, and to avoid wild excursions in aberration coefficients at locations where nothing actually happens, it is essential to plot the unscaled aberration coefficients when making evolution plots. These are the aberrations with an M prepended to the name, and they can be obtained using for example:

gdfa -v -o avgs.gdf einzel.gdf position MC1 MC3 MC5 MA3r

where we would like to note that we can add as many additional GDFA analysis programs as desired, including the usual built-in commands such as stdx and dx\_50.

As shown in Figure 6-10 plotting the unscaled values results in stable behavior for all aberration coefficients. The defocus (MC1) component goes through zero at our target plane location at ${ z } ^ { = 6 }$ mm, and this is in fact how we set the voltage for the inner electrode. We also see that all other aberrations are primarily introduced when the beam crosses the center electrode at z=3 mm.

![](images/c96ed2a97d2a97725cf17b0ca08ff423763a5ec7eb59a6f85594e69d602334eb.jpg)

<details>
<summary>line</summary>

| position [mm] | MC1    |
| ------------- | ------ |
| -2            | 0.018  |
| -1            | 0.019  |
| 0             | 0.020  |
| 1             | 0.021  |
| 2             | 0.023  |
| 3             | 0.025  |
| 4             | 0.018  |
| 5             | 0.010  |
| 6             | 0.002  |
| 7             | -0.005 |
| 8             | -0.015 |
</details>

![](images/e0b53c09c13c2672098452f63814c2adf39a57a967aeced49d6f3b6d5fca63b7.jpg)

<details>
<summary>line</summary>

| position [mm] | MC3  |
| ------------- | ---- |
| -2            | 0    |
| 0             | 0    |
| 1             | 0    |
| 2             | 0    |
| 3             | -5   |
| 4             | -10  |
| 5             | -15  |
| 6             | -20  |
| 7             | -25  |
| 8             | -30  |
</details>

![](images/ad1dfab7030c3e8cf1949a6855d8f6d2c8f53c3ea3f2ff552714832519de1c0e.jpg)

<details>
<summary>line</summary>

| position [mm] | MA3r |
| ------------- | ---- |
| -2            | 0.0  |
| -1            | 0.0  |
| 0             | 0.0  |
| 1             | 0.0  |
| 2             | 0.0  |
| 3             | 0.1  |
| 4             | 0.3  |
| 5             | 0.5  |
| 6             | 0.7  |
| 7             | 0.9  |
| 8             | 1.0  |
</details>

Figure 6-10: Evolution of selected unscaled aberration coefficients for the Einzel lens array example.

# 6.8 Dielectrics

BEMsolve has full support for linear isotropic dielectric materials, where only the interfaces between dielectric materials and vacuum (or between dielectric materials with different permittivity) need to be provided. Creating a mesh for these interfaces however is not trivial because of the following:

• Interfaces where the dielectric touches a conductor should not be provided   
• The normal of the interface must point outwards, i.e. from dielectric material to vacuum (or a material with lower permittivity)   
• A small gap must remain between the dielectric boundary and the conductor9

In this example we will add dielectric material to the Einzel lens array. Presented is a generic approach that works as follows: First we create the dielectric material as a solid, and subsequently we compute the outer shell. The shell of a solid always has outwards pointing normals10, and the remaining task is to remove the surface area that is either touching or too close to the electrodes. This we do by subtracting a slightly enlarged version of the electrodes from the outershell of the dielectric.

First, we create the base-shape for the dielectric material by revolving a polyline around the z-axis:

```txt
# Dielectrics
doverhang = 0.5    # Dielectric overhang [mm]
dielbase = {0, Rout-doverhang} ->
{-dplate/2, Rout-doverhang} ->
{-dplate/2-doverhang, Rout} ->
{-dplate/2-doverhang, Rmax-dplate} ->
{0, Rmax-dplate} ->
close -> xy2zx -> revolve {0, 0, 1} ->
duplicate mirrorplane {0, 0, 1} 
```

The resulting solid is shown in red in the figure at the right. It is clear that we are not done yet, because of two serious problems:

The outer face of the dielectric touches the outer electrode.   
The dielectric overlaps with the inner electrode.

We deal with the second issue first by subtracting the inner electrode from the dielectric material. In order to have a more

![](images/5d1d1fdaff7f94b3db4048a4f84cfa313d4bc2dd4d361e8f29c868a71df50c26.jpg)

<details>
<summary>natural_image</summary>

3D mechanical component diagram showing internal structure with blue and red components (no text or symbols)
</details>

interesting electrostatic result later, we also subtract a few apertures with chamfered edges. This we do with the following two lines:

```erlang
dielapertures = cylinder({Rout+dspace/2,0,-zmax},{Rout+dspace/2,0,zmax},0.2) -> parray 8
diel = dielbase - elec - dielapertures -> chamfer overlap dielapertures,cin 
```

The final shape for our dielectric material is shown below in figure Figure 6-11.

![](images/c94769ad04e4030fb2bcad73270bdb8b5764831d621ccbe65ef5f549dae3159e.jpg)

<details>
<summary>natural_image</summary>

3D rendered mechanical component with red structural elements and blue housing (no text or symbols)
</details>

![](images/928aafcdc6d1e6107f505a45931b7b884ead647960f1b0aee8899c846469dfab.jpg)

<details>
<summary>natural_image</summary>

3D rendered red mechanical part with mounting holes (no text or symbols)
</details>

Figure 6-11: Dielectric material touching both the inner and outer electrodes, shown in red.

The outer shell of the dielectric (red) material is not the surface to feed into BEMsolve, because all surfaces touching an electrode still need to be removed with a small safety margin. This we do by offsetting the electrodes by the safety margin dd, and subsequently subtracting these slightly larger electrodes from the outershell of the dielectric. The final result is written to the STL file “diel.stl”.

```python
dd = 0.025 # Numerical margin between dielectrics and conductors
offsetshape = (grnd+elec) -> offset dd
dielboundaries = (diel -> outershell) - offsetshape
writeSTL(dielboundaries and symm in mm,"diel.stl",5) 
```

The result are the actual dielectric boundaries to be fed into BEMsolve. They are shown in red in Figure 6-12 below. In this example the safety margin dd is set extremely small, hardly visible, at the cost of an increase in BEMmesh and BEMsolve time. It can be made much larger, especially in the early design stages.

![](images/57dad4d23a256fd5be103a79038f99dd3386cc4a1dfce6a19b46263e11137ae9.jpg)

<details>
<summary>natural_image</summary>

3D CAD model of a mechanical component with red structural elements, shown alongside a separate red curved bracket (no text or symbols)
</details>

Figure 6-12: Dielectric boundaries for BEMsolve. There is a tiny gap that is hardly visible between the dielectric material and the electrodes.

Meshing dielectric boundaries is analogous to meshing electrodes, where we add all electrodes/dielectrics that are close to the electrode/dielectrics to be meshed on the command line

```batch
BEMmesh -v -s 10 -o elec_r.stl elec.stl grnd.stl diel.stl
BEMmesh -v -s 10 -o grnd_r.stl grnd.stl elec.stl diel.stl
BEMmesh -v -s 10 -o diel_r.stl diel.stl elec.stl grnd.stl 
```

This we can subsequently solve with BEMsolve using:

BEMsolve -v -o einzel-p5.gdf -n 4 -m -p 3 -g grnd\_r.stl elec\_r.stl diel\_r.stl 10 where we assume that the dielectric material has a relative permittivity of 10. The result of the calculation is shown in Figure 6-13 using the field output procedure described in section 6.4. At the dielectric boundaries, shown in red, the transverse electric field is 10 times lower inside the dielectric material compared to the outside. The optical result is that dielectrics seem to ‘dislike’ equipotential lines running parallel to the surface. If you get a result that is the opposite, please check the normals of your boundaries!

![](images/892c63e9a4d81e6373de1a1ae624528e7eebd2af063f9d508bafd96fee7edd33.jpg)

<details>
<summary>natural_image</summary>

Cross-sectional diagram of a mechanical component with fluid flow visualization (no text or symbols)
</details>

Figure 6-13: Equipotential lines in a cross-section of the Einzel lens array when a dielectric material (red lines) is added.

When plotting equipotential lines or tracing particle trajectories only the electrode(s) need to be set at a specific potential. There is no need to independently specify anything for the dielectrics; They always are included if they are specified on the BEMsolve command-line.

# References

[1] T. Verduin, Master’s thesis, Computational Charged Particle Optics, Utrecht University, (2013).   
[2] Ferenc Glueck and Daniel Hilk, Electric potential and field calculation of charged BEM triangles and rectangles by Gaussian cubature, Progress In Electromagnetics Research B, Vol. 74, 1-21, (2017).   
[3] J. Barnes & P. Hut, A hierarchical O(N log N) force-calculation algorithm, Nature. 324 (4): 446–449, (1986).

# Index

# A

aabox.. .22

aarect. .22

abs ... .9

acos .

acosh .

and. 0

anisotropic scaling . ..see scale

arc . .4

area.. . 10

array .. .16

asin.

asinh.

atan.. 9

atanh..

# B

BEMdraw..

command line . .3

data types.. .8

operators .. .9

BEMmesh . 33

BEMsolve . .35

command line . . 35

Bezier curve . 5

boolean operations . . 25

BREP .27

# C

carray .. .16

cbrt ..

ceil. 0

chamfer (3D)... . 18

chamfer (polyline) . .5

circle . . 23

circular arc .. 5

close .. .4

closewire . .4

coil .. 14, 27

coils.. .36

coilwires.. . 14, 27

component. .18

cone. .22

connected . .10

coordinate transforms . ..21

cos .. .. 9, 10

cosh ..

cut . . 25

cylinder .. .22

# D

data types .... .8

defeature . 19

defined ..

dielectrics. .36

Dielectrics

equations . . 46

distance. . 10

dr\_50... . 51

# E

eccentricity . . 51

electrodes.. . 35

electrostatics . . 35

elliptic arc .. 5

erf.. . 10

erfc.. . 10

exp ... 9

exp2 . 9

expm1 .. 9

extrude. . 11

# F

fdcircle.. . 23

fillet (3D) ... . 17

fillet (polyline)... 5

floor .. 9

fzcircle . . 24

# G

Geer, S.B. van der . . ii

# H

hyperbolic arc . . 5

# I

image charges . . 37

imprint .. . 25

in 10

integer division . . 8

intersect . . 25

isempty . . 10

#

lgamma . . 10

line .. 4

linear array.. . 16

loft . . 12

log .. 9

log10... 9

log1p... 9

log2.. 9

Loos, M.J. de .. . ii

# M

magnetostatics . . 36

map1D\_B\_Ylm . . 49

map1D\_E\_Ylm.. . 48

rror . 21

mirrorplane .. . 21

mirrorpoint .. ..21

multipoles

analysis . ..40

tracking .. ..48, 49

# O

offset .. ..20

operators..

or . 9

outershell. .16

# P

parabolic arc.. 5

ParaView.. ..14, 27, 44

parray . .17

pcarray... .17

polar array .. 17

polyline . .4

precision. .6

# R

rail . ..12, 13, 14

random . .10

readSTEP . ..26

readSTL. ..26

remove features ..........see defeature

revolve.. .11

rotate . ..21

round . L

# S

scale.. ..21

scattermesh. ..49

sin. 9

sinh. 0

slice . .19

sphere .. ..24

spine .. ..12, 14

sqrt.. 9

STEP . ..26

STL . ...26, 49

subdivide. .14

sweep.. .12

# T

tan.. 9

tanh. L

tgamma. .10

torus.. ..24

translate . ..21

trunc 9

# U

union . ..25

V

virtual source size . .51

volume . .10

vtp . .. 27, 44

distributed.. . 45

W

wireframe.. . 19

writeBREP.. . 27

writeSTEP . . 26

writeSTL. . 26

writeWIRES. ..14, 27

X

xy2zx.. ..21