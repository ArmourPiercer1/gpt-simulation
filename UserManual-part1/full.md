## General Particle Tracer

![](images/f545643314f62ff1b8f6f1c7c516a0197853493accbc0a0b604c87cbe9314b09.jpg)

<details>
<summary>natural_image</summary>

3D rendered image of spheres with a light shadow, no text or symbols present
</details>

User Manual

Version 3. 55

## About GPT

The General Particle Tracer GPT is developed, written and maintained by:

Dr. S.B. van der Geer

Dr. M.J. de Loos

For questions about GPT, please contact:

Pulsar Physics tel.: +31 40 2930585

Burghstraat 47 info@pulsar.nl

NL-5614 BC Eindhoven www.pulsar.nl

The Netherlands

## Acknowledgements

The GPT code could never have matured without the constant flow of suggestions and constructive criticism of the GPT user community. It is slightly unfair to single out individuals, but it would be even more unfair not to mention anyone. We would like to express our thanks to Wim van Amersfoort and Andy Sessler for their confidence in and support of the first version of GPT. Furthermore, we would like to thank Gisela Pöplau for sharing her fast multigrid poisson solver and Marnix van der Wiel for his decade-long support of the GPT project as a whole. Many of the built-in components of GPT were originally developed by GPT users from universities, research institutions and the industry. We would like to take this opportunity to thank them all for generously sharing their work with us.

## Preface

Particle tracing is a very powerful tool in the design of charged-particle accelerators and beam lines. However, the computers used to be too slow to trace the number of particles needed to obtain reliable statistics in a reasonable amount of computing time. Therefore the particle tracing method was often abandoned and especially matrix/optical methods became popular. These alternative methods however are limited because they fail to simulate an actual beam. Most of these methods yield inaccurate results or cannot be applied at all when spacecharge effects are dominant and/or paraxial approximations can not be used.

Currently it is possible to trace millions of particles through complex electromagnetic fields. Because of the enormous advances in computer technology all 3D effects and space-charge forces can be taken into account. This offers much more accurate results compared to matrix and paraxial codes. The General Particle Tracer (GPT) code offers all of these capabilities in a user-friendly and easy-to-customize package.

In order to be able to read this manual, basic knowledge of electromagnetism theory and the special theory of relativity is required. Experience with accelerator or beam-line design is useful, but is not necessary. For information about how to write custom GPT code, we refer to the GPT Custom Elements documentation.

## Table of contents

## Preface iii

## Table of contents iv

## Introduction 1

## 1 The GPT code 5

1.1 The GPT inputfile.. . 5

1.2 Running GPT..

1.3 Error messages...... 9

1.4 Coordinate Systems ...... . 10

1.5 Space charge.... . 14

1.6 Initial particle distribution ..... . 17

1.7 Equations of motion ...... . 25

1.8 Runge-Kutta ...... ... 26

1.9 Output .... ... 28

1.10 GDF .. .. 30

1.11 Collector design.. ... 31

1.12 Automatic solving . .. 33

## 2 Tutorial 43

2.1 Quadrupole focusing . .. 44

2.2 The GPTwin user interface.. .. 48

2.3 Scanning the beam energy.. ... 54

2.4 Automatic solving . .. 56

2.5 Electrostatic accelerator.... .... 64

2.6 Accuracy... ... 66

2.7 Magnetic mirror...... .... 68

2.8 Element Coordinate System ..... .... 70

2.9 Initial particle distribution .. . 72

2.10 Photo-cathode, starting particles as function of time . ... 75

2.11 Collector design... .... 78

2.12 Spin tracking..... . 84

## 3 GDF 87

3.1 Basics.... .... 88

3.2 ASCI2GDF . .. 89

3.3 ASTRA2GDF. .. 90

3.4 FISH2GDF . ... 91

3.5 FISHFILE . .. 93

3.6 GDF2A .. ... 94

3.7 GDF2DXF . .. 95

3.8 GDF2GDF . .. 96

3.9 GDF2HIS. .. 97

3.10 GDF2SDDS. . 98

3.11 GDF2VTP.. . 99

3.12 GDFA . . 101

3.13 GDFFLATTEN . . 108

3.14 GDFMGO. . 109

3.15 GDFSELECT . . 114

3.16 GDFSOLVE . . 115

3.17 GDFTRANS. . 119

3.18 MR.. . 120

3.19 RAW2GDF. . 122

## 4 GPT Reference 123

4.1 Inputfile syntax .. . 124

4.2 Initial particle distribution ..... . 127

4.3 Timestep and output control.. .. 148

4.4 Accelerating structures . . 157  
4.5 Static electric fields .. . 165  
4.6 Static magnetic fields .... . 170  
4.7 Field maps ...... .. 185  
4.8 Spacecharge.. . 199  
4.9 Scattering .. . 215  
4.10 Remove particles . . 222  
4.11 Miscellaneous . . 225  
4.12 Free Electron Laser (FEL), Wakefields, and CSR .. . 229  
4.13 Obsolete elements..... .. 236

References 247

Index 247

## Introduction

The General Particle Tracer (GPT) code is a well-established simulation platform for the study of charged particle dynamics in electromagnetic fields. The code is completely 3D, including the space-charge model. GPT can be conveniently customized without compromising its ease of use, accuracy or simulation speed, because of its modern implementation.

The first chapter of this manual describes the GPT kernel in detail. The second chapter is a tutorial introduction to GPT where simplified but practical examples are discussed. Although we recommend reading the first chapter first, some may prefer to start directly with the tutorial. Chapter three gives an overview of all pre- and postprocessing commands, many of which are also covered in the tutorial. Chapter four describes all the built-in GPT elements and keywords that can be used in the inputfile.

Customizing GPT is the subject of a separate manual, the GPT Programmer’s Reference.

## Overview

The General Particle Tracer (GPT) is a software package developed to study 3D charged-particle dynamics in electromagnetic fields. Its purpose is to aid in the design of accelerators and beam lines by using modern, particle tracking techniques.

Over the past decade the GPT code has become a well-established simulation tool for the design of accelerators and beam lines. The General Particle Tracer (GPT) is based on 3D particle-tracking techniques, providing a solid basis for the study of all 3D and non-linear effects of charged-particles dynamics in electromagnetic fields. An embedded fifth order Runge-Kutta driver with adaptive stepsize control ensures accuracy while computation time is kept to a minimum. GPT provides various space-charge models, ranging from 1D interaction to fully 3D pointto-point calculations. Most standard beam-line components are represented in GPT. Users of GPT can easily extend the code to perform highly specialized calculations for specific applications. Hierarchical data analysis, automatic parameter scans and graphical output allow for fast and detailed interpretation of simulation results.

The GPT package consists of the GPT executable, which performs the actual calculations, and an extensive set of pre- and post-processing tools including data analysis tools and a graphical user interface.

## The GPT executable

A schematic of the GPT executable is shown in the figure below. The following subsections describe the individual components in detail.

![](images/27381353dd3b5b80c0f0a4e8a57eaa7460454d655da635cd51096f521be9f0bc.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  A["GPT inputfile"] --> B["Inputfile parser"]
  C["Additional parameters from MR/GDFsolve/GDFmgo"] --> B
  B --> D["Initial particle distribution"]
  D --> E["3D set-up description"]
  E --> F["Equations of motion"]
  F --> G["FEL interaction"]
  G --> H["Phase-space distribution"]
  H --> I["Time output"]
  H --> J["Screen output"]
  I --> K["GPT outputfile"]
  J --> K
    F <--> L["1D/2D/3D maps"]
    F <--> M["Built-in elements"]
    F <--> N["Custom elements"]
    F <--> O["Spacecharge"]
    F <--> P["Wakefields and CSR"]
    L <--> Q["Field-maps"]
    M <--> R["Source code"]
    N <--> S["Wakes"]
    O <--> T["External particle coordinates"]
    P <--> U["Mode amplitudes"]
    Q <--> V["Time output"]
    R <--> W["Screen output"]
```
</details>

Figure 1: Schematic of the GPT executable.

The GPT executable starts by reading one or more ASCII inputfile(s) describing the simulation to perform. The inputfile specifies the initial particle distribution, the 3D electromagnetic field configuration (set-up), the required accuracy of the calculations and the output method. Standard expressions, functions and user-defined variables can be used for convenience. Optionally, a MR file (Multiple Run) can be used to automatically scan any number of parameters.

The initial particle distribution consists of a number of macro-particles, each typically representing a large number of elementary particles. Hammersley sequences are employed to minimize statistical errors due to the finite number of particles. Each projection of the initial distribution can be specified using the built-in particle generators or can be read from an external file. Complicated particle distributions can consist of any number of separate particle distributions, e.g. a beam with a halo or a mixture of different ion species each having their own distribution in position-momentum space.

The set-up defines the 3D electromagnetic field configuration as generated by the beam-line components. It can be composed of any number of built-in elements, external 2D or 3D field maps and user-defined expressions in custom elements. There is no limit to the number, location and orientation of the elements. The field-map elements can read electromagnetic field configurations calculated by external programs like TOSCA and the SUPERFISH set of codes. Measured field information can be used in the calculations as well. Furthermore, GPT users can easily write their own elements for specific configurations. The interface for writing custom elements is very broad and covers the development of user-defined electromagnetic field configurations, custom initial particle distributions, interfaces to other codes and additional differential equations. All GPT elements are developed in their own coordinate system and written in separate source files. These files are platform independent and allow users to freely exchange elements with each other without having to modify the GPT kernel. When an element is positioned in 3D space, the GPT kernel takes care of all required coordinate transformations.

The self-fields of the particles often form a crucial part of the electromagnetic fields through which these particles are tracked. Space-charge effects can be calculated using various depending on the type of simulation. The 3D space-charge routines include a fully 3D relativistic point-to-point interaction model, a fast hierarchical model and a very fast mesh-based PIC routine based on solving Poisson’s equation in the rest frame of the bunch. For the simulation of (semi)continuous beams a 2D space-charge model can be used calculating relativistic point-to-ray interactions. Space-charge effects in cylindrical symmetric beams can be modeled using a relativistic 2D point-tocircle routine.

The equations of motion for the macro-particles are solved relativisticly in the time domain using a 5th order embedded Runge-Kutta integrator with adaptive stepsize control. The adaptive timestep mechanism modifies the stepsizes according to the gradients of the electromagnetic fields to ensure that all output satisfies the user-specified accuracy. The best achieved accuracy is of the order of 10–10. Optionally, the equations of motion are combined with additional differential equations. This mechanism can be used to self-consistently calculate beam-loading or FEL interaction.

In addition to solving the relativistic equations of motion, GPT is able to track particle spin coordinates using the generalized Thomas-BMT equation. For performance reasons the additional spin-functionality of GPT has to be specifically requested on the command-line. When requested, every macro-particle is created with an additional spin coordinate s. This spin vector s is similar to the particle position and momentum in the sense that it is part of the initial particle distribution, it is tracked in the laboratory frame, and it is written to the outputfile.

GPT has two available output modes: time and position output. Time output writes all particle coordinates at user specified time(s). Position output writes all particle coordinates passing any plane in 3D space. This output mode is also known as ‘nondestructive screen’ output. Time and position output can be freely mixed and any number of time and position outputs can be specified. Optionally, the electric and magnetic fields at the particle coordinates are also output, which greatly helps in understanding particle dynamics.

## Pre- and post-processing

Being able to simulate charged-particle dynamics in time-dependent 3D electromagnetic field configurations is usually far from sufficient for serious accelerator and beam-line design. The simulation data must be analyzed, parameters must be scanned and typically a comparison must be made between different scenarios. GPT is accompanied by a number of pre- and postprocessing programs as well as interfaces to other software packages to ease this step in the design process. These tools are combined with GPT and integrated into the MS-Windows graphical user interface, GPTwin. GPT on Linux machines uses command-line versions of these programs. The typical data flow within GPTwin is shown in Figure 2. The following subsections describe the individual components in detail.

![](images/bdae4217af60e7ca552efa0b182a4aba3afd56d7dccda4e3aee8a5922eace15f.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  A["Additional inputfiles"] --> B["Driver programs"]
  C["GPT inputfile"] --> D["GPT"]
  E["External codes"] --> F["ASCI2GDF FISH2GDF ..."]
  F --> G["Field-maps"]
  B --> H["MR: Parameter scan"]
  B --> I["GDFsolve: Root finder"]
  B --> J["GDFmgo: Genetic optimiser"]
  H --> K["GPT Particle tracking"]
  I --> K
  J --> K
  K --> L["GPT outputfile"]
  L --> M["G DFA"]
  L --> N["GDF2VTP"]
  L --> O["GDFTRANS"]
  L --> P["GDF2A"]
  L --> Q["GDF2HIS"]
  M --> R["Macroscopic quantities"]
  N --> S["ParaView output"]
  O --> T["Trajectories"]
  P --> U["Ascii output"]
  Q --> V["Histograms"]
```
</details>

Figure 2: Typical data flow within GPTwin.

GPTwin is the all-integrated MS-Windows user interface for GPT. It provides a standard editor with on-line help capabilities for editing the inputfile. Inputfiles can be run and combined with any number of pre- and postprocessing tools. GPTwin is able to directly plot the output of GPT as well as the results of data analysis tools like GDFA. Any number of plots can be shown in separate windows within the GPTwin user interface. When more windows show different views of the same outputfile, the hierarchy between the different views always remains synchronized.

The GPT results are written to a binary file for off-line analysis and interpretation. This file is written in the General Datafile Format (GDF), a multi-purpose, hierarchical file format specifically designed for efficiently storing large quantities of numerical data. It allows the post-processing components to easily extract information. The GDF format is used throughout the GPT kernel, the analysis tools and the GPT elements to keep the code compact and efficient. As shown in figure 2, various conversion utilities are available to convert to and from the GDF format.

The main analysis program for GPT output is GDFA. It calculates macroscopic beam parameters as function of simulation time, position or any scanned parameter. Typical macroscopic quantities like emittance, bunch length, average energy and beam radius can be obtained. GDFA is capable of calculating many other useful quantities as well. When needed, the list of GDFA programs can be extended with custom code to calculate the beam parameter of interest. GDFA maintains the original hierarchy in the GDF file when more parameters are simultaneously scanned simultaneously.

The MR and GDFSOLVE utilities can be used to instruct GPT to run a sequence of simulations with one or more parameters varying. The MR program scans over a pre-defined multi-dimensional parameter range while GDFSOLVE automatically optimizes a design until user-defined criteria are met. More complicated designs can be automatically optimized using the GDFMGO multi-objective genetic optmiser.

## 1 The GPT code

## 1.1 The GPT inputfile

The crucial part of every GPT simulation consists of an ASCII inputfile describing the simulation to be performed. Apart from describing the set-up, this file also specifies the initial particle distribution, the calculation accuracy and when/where to write output. If desired, the inputfile can be split separated into a number of individual files. The extension of a GPT inputfile is .in by convention. A typical inputfile is shown in Listing 1-1 sending a very basic 6 nC, 2 MeV bunch of electrons through a single solenoid. The formal specification of the GPT inputfile syntax is given in section 4.1.

Listing 1-1: Experi.in: A simple GPT experiment.  
1. # Basic beam parameters
2. Eo = 2e6 ;    # Energy [eV]
3. G = 1+|qe|*Eo/(me*c^2) ;    # Corresponding Lorentz factor G
4. Beta = sqrt(1-G^-2) ;    # Corresponding normalized velocity
5. rxy = 5e-3 ;    # Bunch radius [m]
6. zlen = 1e-3 ;    # Bunch length [m]
7. Qtot = -6e-9 ;    # Total charge in tlen [C]
8.
9. # Simulation parameters
10. nps = 50 ;    # Number of particles
11.
12. # Start bunch
13. setparticles("beam",nps,me,qe,Qtot) ;
14. setrxydist("beam","u", rxy/2,rxy) ;
15. setphidist("beam","u", 0, 2*pi) ;
16. setzdist("beam","u", 0, zlen) ;
17. setGdist("beam","u", G, 0) ;
18.
19. # Space-charge
20. if( Qtot!=0 ) spacecharge3D() ;
21.
22. # Set-up
23. solenoid("wcs","z",0.2, 0.1, 40000) ;
24.
25. # Output
26. tout(0,1.3e-9,0.02e-9) ;

The first section of this file defines the basic beam parameters. In this example, the bunch is cylindrically symmetric with an energy of 2 MeV. The bunch length is 1 mm, the beam radius is 5 mm and the total bunch charge is 6 nC. All parameters are in SI units, except when specified otherwise. None of the user variables have a special meaning; They are just for convenience to make the inputfile more readable.

The simulation parameters typically define the number of particles and the simulation accuracy. As the accuracy keyword, see section 4.3.2, is not specified in this case, the default timestep mechanism is used.

The electron bunch is started using the start elements as explained in section 1.6. The setparticles element fills the particle set "beam" with nps particles carrying a total charge Qtot. The predefined variables me and qe are the mass and charge of an electron respectively. After the particles are created, the following keywords each modify part of the real- or velocity-space of the set, allowing full control over the initial particle distribution. In this example, the real-space is defined as a uniform cylinder with a 5 mm radius and 1 mm longitudinal length. Transverse velocity is not defined here which means that this component is zero. Longitudinal velocity is introduced by setting the Lorentz factor ? without spread.

After the initial particle distribution is specified, the space-charge model must be chosen. In this case, a fully 3D treatment is requested with the spacecharge3D element as described in section 4.8.3. Because the beam is cylindrically symmetric, the spacecharge2Dcircle element, see section 4.8.6, could be used as an alternative. The if statement removes the space-charge calculation altogether if the total charge is set to zero.

This set-up consists of only one solenoid, see section 4.6.16, positioned at longitudinal position z=0.2 m. As explained in section 1.4.2 it is possible to position any element anywhere in 3D space in any orientation. A realistic set-up typically consists of more beam-line components, modeled as built-in elements, field maps or custom elements.

GPT is a time-domain particle tracer, as explained in section 1.7. Therefore, the most natural form of output is a list of all particle coordinates at specific times. This can be specified with a tout statement. Alternatively, interpolated particle coordinates can be calculated at specific positions using the screen element. Both forms of output are described in section 1.9.

## 1.2 Running GPT

The formal syntax of GPT is:

```shell
gpt [-hHsv] [-j nCPU] [-o outfile] infile [var=value] [GPTLICENSE=N]
```

-h Print a short usage line.

-H Print a usage line and a brief explanation of all options.

-v Verbose mode: Various information about the progress of the simulation is written to stderr. Furthermore, the following numbers are printed at each timestep:

The number of particles simulated in the current timestep.  
The simulation time t [s].  
The timestep h [s].

-s Enable spin tracking.

-j nCPU Run simultaneously over nCPU processors in a multi-processor system. When not specified, all cores in the system are used.

-o outfile Write the result of the calculations to outfile. If not specified output is written to stdout. We refer to sections 1.9 and 1.10 for more information about GPT outputfiles.

-a outfile Append to outfile. This option is for internal use only.

infile The name of the file that describes the experiment to be simulated. A dash - can be specified to force GPT to read from stdin. It is possible to list more than one inputfile.

var=value Assign a value to a variable used but not defined in the inputfile.

GPTLICENSE=N Sets the GPT license number to N. Linux and standalone MS-Windows only.

GPTwin, the MS-Windows-based user interface for GPT, allows users to run a batch file containing the instructions to run GPT. Error messages and diagnostic output are shown in the message window. Linux users are advised to create a shell script.

The GPT executable reads the ASCII inputfile(s) describing the initial particle distribution, the calculation accuracy, the locations and parameters of all beam-line components and when/where output is required. Inputfiles typically have extension .in. The output of GPT is in the General Data Format (GDF), an hierarchical binary database specifically developed for the GPT project. Outputfiles typically have extension .gdf.

For an experiment named experi, the GPT inputfile is typically named experi.in. The correct instruction to run GPT is:

gpt [-v] –o experi.gdf experi.in [GPTLICENSE=N]

where the bracket notation indicates that these parameters are optional.

The [-v] notation means that –v can be optionally specified. When specified, verbose output is written in the message window in GPTwin and written to the terminal on Linux machines.

On Linux machines it is recommended to specify your GPT license number in the GPTLICENSE environment variable. Alternatively, it can be listed on the GPT command-line. On MS-Windows machines the license number is automatically set by the graphical user interface.

Tracking spin requires additional computational resources such as CPU time, memory and storage for larger outputfiles. For many applications this is undesired, and for this reason the default mode of GPT does not track spin coordinates. Spin vectors for each particle will be tracked in addition to the relativistic equations of motion when the -s option is specified on the commandline of GPT.

The command to run GPT is typically placed in a batch file named experi.bat. GPTwin users can open the batch file and click the Run button on the toolbar. GPTwin does not allow GPT inputfiles to be run directly. Linux users specify sh experi.bat, or any other instruction to run a sequence of commands. Especially when pre- or post-processing tools are required, such a batch file or shell script is very convenient. For example, the above GPT command is typically followed by an instruction to calculate particle trajectories and average beam parameters as shown in Figure 1-1:

gpt –o experi.gdf experi.in

gdftrans –o traj.gdf experi.gdf time x y z G

gdfa –o avgs.gdf experi.gdf time avgr avgz avgG

![](images/083925bff8bcc4d81470fb37271cfd04401a6700b1f97e49197fa05fe9a1bb4c.jpg)

<details>
<summary>line chart</summary>

| z [mm] | x [mm] |
| ------ | ------ |
| 0      | -5     |
| 50     | -4     |
| 100    | -3     |
| 150    | -2     |
| 200    | -1     |
| 250    | 0      |
| 300    | 1      |
| 350    | 2      |
</details>

![](images/1d4ce13692872862a458a3804d34033e1e24a55cf4ba6fc3e704c9466b04b510.jpg)

<details>
<summary>line chart</summary>

| avgz [mm] | avgr [mm] |
| --------- | --------- |
| 0         | 3.3       |
| 50        | 3.4       |
| 100       | 3.6       |
| 150       | 4.0       |
| 200       | 3.5       |
| 250       | 1.0       |
| 300       | 2.5       |
| 350       | 5.0       |
| 370       | 5.0       |
</details>

Figure 1-1: Particle trajectories and average beam parameters for the experi.in file as plotted by GPTwin. The experiment is a very strong solenoid lens at z=200 mm. Strong aberrations are present.

It is possible to omit variables in the inputfile, and specify them on the command line instead. For example, if rxy would not have been definded in the inputfile, the following line would produce correct results:

gpt [-v] –o experi.gdf experi.in [GPTLICENSE=N] rxy=5e-3

It is also possible to pass string variables, for example to specify system dependent pathnames. For this to work, the string must be surrounded by double quotes escaped by a backslash: mystring=\"pathname\".

stderr is synonym for Standard error. This output is shown in the messages window of GPTwin. On Linux machines, it can be redirected using the operator >&. For example:

gpt -o test.gdf test.in >& logfile

stdout is Synonym for Standard output. This output is shown in the messages window of GPTwin, but can also serve as input to other applications using the operator |. For example:

gpt test.in | gdf2a

stdin is Synonym for Standard input. It can be the output of some other program using the operator | as shown in the example above.

## 1.3 Error messages

A message is displayed when something in the inputfile or in a datafile is incorrect. Such a message typically looks like one of the following lines:

filename(linenumber): Warning: warningmessage.

filename(linenumber): Error: errormessage.

GPT continues execution after a warning but terminates after an error (with exit code 1). The difference between warnings and errors is sometimes vague and we prefer to give an error during initialization and a warning during simulation. When the program displays nothing, there are no errors or warnings. No news is good news! Continuous information can be specified with the -v option as described before.

Linux users can stop GPT during the simulation by pressing the interrupt key, usually Ctrl-C. The current timestep is completed and the program terminates with exit code 2. Results up to that point are saved in the outputfile. If you don't have enough patience to wait for a timestep to be completed you can press the interrupt key again. The timestep is not completed and the outputfile may be corrupted.

MS-Windows users can stop GPT by clicking the Stop button in GPTwin, or by ending the process with the Task Manager. You can activate the Task Manager by pressing the Delete key while holding down Ctrl and Alt. The current timestep is not saved and the simulation results may be lost.

## 1.4 Coordinate Systems

## 1.4.1 Element Coordinate System (ECS)

Elements in the set-up need to be positioned. The parameters of a single-turn solenoid for example are obvious: the radius, the current and the location. The code for a solenoid however is location independent; It is centered around the origin with the z-axis as its normal. The GPT kernel handles all necessary coordinate transforms needed to interface between the code for a solenoid and the actual solenoid positioned in the set-up.

The base coordinate system of GPT, the World Coordinate System or WCS, is a standard orthonormal right-handed Cartesian coordinate system. The GPT kernel assigns a private coordinate system to all elements of the inputfile. This coordinate system, the Element Coordinate System or ECS, is also right-handed orthonormal Cartesian. The various methods to specify such a coordinate system are described in later sections. Because both WCS and ECS are Cartesian, their relation can be defined by an orthonormal matrix M and an offset o as follows:

$$
\mathbf {r} _ {\mathrm{WCS}} = \mathbf {M} \mathbf {r} _ {\mathrm{ECS}} + \mathbf {o} \tag {1.1}
$$

or

$$
\mathbf {r} _ {\mathrm{ECS}} = \mathbf {M} ^ {- 1} (\mathbf {r} _ {\mathrm{WCS}} - \mathbf {o}) \tag {1.2}
$$

where r is a coordinate measured in either WCS or ECS.

Because the base GPT coordinate system is WCS, all particle positions are stored relative to this coordinate system. To obtain the electromagnetic fields generated by an element, the following actions are needed:

Convert the particle coordinates to the ECS using [1.2].  
Calculate the electromagnetic fields using the code of the element.  
Transform these fields back to WCS.

To transform the fields to WCS, the following transformations are used:

$$
\mathbf {E} _ {\mathrm{WCS}} = \mathbf {M E} _ {\mathrm{ECS}}
$$

$$
\mathbf {B} _ {\mathrm{WCS}} = \mathbf {M B} _ {\mathrm{ECS}} \tag {1.3}
$$

Because of the superposition principle, the electromagnetic fields of all the elements in the set-up can be added to obtain the total field at the position of a particle. This can be a time-consuming process when hundreds of elements are present. Therefore, the kernel differentiates between two kinds of elements: global elements and local elements.

Global elements have a relatively long working range. The typical example is a large solenoid, possibly even around an eccelerator section. The fields of all the global elements are added to obtain the total field generated by the global elements.

Local elements however have a relatively short working range. Their ranges are required to not extend past the centers of neighbouring local elements, and this is used internally to speed up the tracking. The overlaptest element can be used to check if any local elements are violating the rules.

Beamline components are either local or global, sometimes based upon arbitrary decisions or having a specific application in mind. It is possible to overwrite this choice as part of the Element Coordinate System specification, as explained in the next section.

## 1.4.2 Specifying an Element Coordinate System (ECS)

The first parameter of almost all GPT elements is the Element Coordinate System (ECS). For example, the syntax of a solenoid is:

solenoid(ECS,R,I) ;

The specification of an ECS consists of the following three parts:

The name of the coordinate system relative to which the element is located. This is usually "wcs", but it can also be the name of a previously defined Custom Coordinate System, CCS, see section 1.4.3.  
• A coordinate transform that defines the offset o and matrix M as defined in [1.1].  
• An optional overwrite to force the beamline component to be either a local or a global element.

All ECS specifications start with the name of the base coordinate system, but various methods exist to specify the offset o and orientation M. The simplest coordinate transform is an identity transform, specified as an uppercase "I". The transformation most commonly used is the "z" transformation that moves an element in the z-direction without performing any rotations. The “x” and “y” transformation move an element in the x- and y-directions respectively whereas rotations about the x-, y- and z-axes are denoted by uppercase “X”, “Y” and “Z”. Rotations have an argument in radians measured counter clockwise when the rotation axis points towards the obsever. All basic methods available to specify the coordinate transform part of an ECS are listed in Table 1-A.

Table 1-A: Basic coordinate system specifications. All angles are in radians.

<table><tr><td>ECS specification</td><td>0</td><td>M</td></tr><tr><td>&quot;I&quot;</td><td>(0,0,0)</td><td>Identity</td></tr><tr><td>&quot;L&quot; (force element to be local)&quot;G&quot; (force element to be global)</td><td>N/AN/A</td><td>N/AN/A</td></tr><tr><td>&quot;x&quot;,ox&quot;y&quot;,oy&quot;z&quot;,oz</td><td>(ox,0,0)(0,oy,0)(0,0,oz)</td><td>IdentityIdentityIdentity</td></tr><tr><td>&quot;X&quot;,phi(rotation about x-axis)&quot;Y&quot;,oz(rotation about y-axis)&quot;Z&quot;,oz(rotation about z-axis)</td><td>(0,0,0)(0,0,0)(0,0,0)(0,0,0)</td><td> $\begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos(\text{phi}) & -\sin(\text{phi}) \\ 0 & \sin(\text{phi}) & \cos(\text{phi}) \end{pmatrix}$  $\begin{pmatrix} \cos(\text{phi}) & 0 & \sin(\text{phi}) \\ 0 & 1 & 0 \\ -\sin(\text{phi}) & 0 & \cos(\text{phi}) \end{pmatrix}$  $\begin{pmatrix} \cos(\text{phi}) & -\sin(\text{phi}) & 0 \\ \sin(\text{phi}) & \cos(\text{phi}) & 0 \\ 0 & 0 & 1 \end{pmatrix}$ </td></tr><tr><td>&quot;A&quot;,ux,uy,uz,phi(rotation about arbitrary axis)</td><td>(0,0,0)</td><td> $\begin{pmatrix} c + u_x^2c' & u_xu_yc' - u_zs & u_xu_zc' + u_ys \\ u_yu_xc' + u_zs & c + u_y^2c' & u_yu_zc' - u_xs \\ u_zu_xc' - u_ys & u_zu_yc' + u_xs & c + u_z^2c' \end{pmatrix}$ where  $c = \cos(\text{phi})$ ,  $s = \sin(\text{phi})$ ,  $c' = 1 - c$  and where the vector  $(u_x, u_y, u_z)$  is normalized to unit length.</td></tr><tr><td>ox,oy,oz,xx,xy,xz,yx,yy,yz</td><td>(ox,oy,oz)</td><td>To be avoided, see final remark of this section.</td></tr></table>

A simple example of a coordinate transform is a quadrupole positioned with respect to World Coordinate System (WCS), specified as “wcs”, that is shifted by 1 meter in the z-direction. The syntax is:

quadrupole(“wcs”,”z”, 1, L,G) ;

where L and G are the length and the gradient of the quadrupole respectively.

If either an “L” or a “G” is prepended to the ECS specification, the beamline component is forced to be local or global respectively. A useful example is a small deflector in a field free region that is modelled by a field-map. All fieldmap elements are global, but here an override is appropriate if the deflector field is localized and known to be not overlapping any other field. The resulting ECS specification, assuming that a shift in z is sufficient, is: “Lz”,zoffset.

Oftentimes a basic coordinate transform is insufficient to properly position and orient a beamline component. For example, misalignment studies require roll, pitch and yaw to be specified in addition to arbitrary xyz-offsets. Such coordinate transforms can be specified by concatenating the above basic transformations in the description string: Each letter in the string represents a basic transformation, where the parameters of each basic transformation follow the string in the same order as they are specified in the string. For example, a basic coordinate transform specification “z”,1 moves a beamline component 1 meter in the z-direction, whereas a combined “yz”,1,2 moves a beamline component 1 meter in the y-direction and 2 meters in the z-direction.

A simple practical example of a combined transform is a skew quadrupole, i.e. a quadrupole with 45 degrees roll angle. If positioned at z=1 meter relative to “wcs” it can be positioned as follows:

quadrupole(“wcs”,”zZ”, 1, 45/deg, L,G) ;

where L and G are the length and the gradient of the quadrupole respectively.

The above example however is deceptively simple, because it is one of the few practical cases where the result does not depend on the order of operations. Usually however, care must be taken to apply the coordinate transforms in the correct order. Although GPT does not impose any restrictions, we recommend the following procedure: First rotate beamline components to the desired orientation, and subsequently move them into position. Since coordinate transforms are read from right to left, this implies that an ECS specification such as “wcs”,“zX” is preferred, as opposed to $\mathbf { \ " } \mathbf { x } \mathbf { z } ^ { \prime \prime }$ , for a beamline component with a small rotation about the x-axis. This natural order is further explained in the following paragraph.

A sequence of two coordinate sytems, named 1 and 2 from left to right, are combined as follows:

$$
\mathbf {M} = \mathbf {M} _ {1} \mathbf {M} _ {2}
$$

$$
\mathbf {o} = \mathbf {M} _ {1} \mathbf {o} _ {2} + \mathbf {o} _ {1} \tag {1.4}
$$

where the result is used as in [1.1] and [1.2]. Having an offset transform in slot 1 with offset $\mathbf { 0 } _ { 1 }$ and having a purely rotational transform $\mathbf { M } _ { 2 }$ in slot 2 will result in the final orientation $\mathbf { M } = \mathbf { I } \mathbf { M } _ { 2 } = \mathbf { M } _ { 2 }$ with offset ${ \bf 0 } =$ $\mathbf { M } _ { 1 } ( 0 , 0 , 0 ) ^ { T } + \mathbf { 0 } _ { 1 } = \mathbf { 0 } _ { 1 }$ . In other word, there is no mixing between these two coordinate transforms. However, combining more than one rotation poses a challenge because the order of the individual rotations is important1 . To complicate things even further, some people work with left-handed coordinate systems and define one of the angles with the opposite sign. It is impossible to state the ‘correct’ order for rotations because there are too many options and conventions that all can work, but we would still like to provide some guidance: If you need several consequtive rotations, the roll, pitch and yaw terminology is well established, quite intuitive and it works very well for small misalignments. However, if angles become too large, of the order of 45 degree or more, it is better to first orient the beamline component to its nominal orientation, and subsequently apply roll, pitch and yaw as a perturbation.

You can position a quadrupole in terms of roll, pitch and yaw using the following coordinate transform: quadrupole(“wcs”,”zYXZ”, zoffset, yaw,pitch,roll, $\mathbf { L } , \mathbf { G } )$ ;

where we first roll, subsequently pitch and lastly yaw, in a coordinate system where the beam goes in the $\mathbf { Z } \mathbf { - }$ direction and where the zx-plane is the horizontal plane. The last operation shifts it in place along the z-axis.

All possible coordinate transforms can be created by combining the basic ones. In fact, there is an infinite number of ways to do so. You can even correct fieldmaps if they do not have the desired center by first moving them to the desired origin, subsequently rotate them to the correct orientation, and finally place them in the correct position. Combined coordinate transforms are all flattened during a preprocessing stage in GPT and longer sequences of transforms do not carry any performance penalty.

For backward compatibility, there also is the option to directly specify the offset and orientation of the ECS in terms of matrix coefficients. In that case the first three parameters are the offset, and the last six parameters represent the first two columns of the matrix M where we note that the columns of the matrix M are the unit vectors of the coordinate system to be specified. Those unit vectors, named x, y and $\mathbf { z } ,$ are calculated from the specified parameters by:

$$
\mathbf {x} ^ {\prime} = (\mathbf {x x}, \mathbf {x y}, \mathbf {x z})
$$

$$
\mathbf {y} ^ {\prime} = (\mathbf {y x}, \mathbf {y y}, \mathbf {y z})
$$

$$
\mathbf {x} = \frac {\mathbf {x} ^ {\prime}}{\left| \mathbf {x} ^ {\prime} \right|} \tag {1.5}
$$

$$
\mathbf {y} = \frac {\mathbf {y} ^ {\prime} - \mathbf {x} \cdot \mathbf {y} ^ {\prime}}{| \mathbf {y} ^ {\prime} - \mathbf {x} \cdot \mathbf {y} ^ {\prime} |}
$$

By normalizing the $\mathbf { x } ^ { \prime }$ to obtain the unit x-vector and by subtracting the x part from $\mathbf { y } ^ { \prime }$ while normalizing, the specified vectors need not to be of unit length nor orthogonal. The z-direction is calculated by the cross product:

$$
\mathbf {z} = \mathbf {x} \times \mathbf {y} \tag {1.6}
$$

## 1.4.3 Custom Coordinate System (CCS)

When a large set-up needs to be modeled, additional coordinate systems can be defined. Consider for example a number of beam-line components downstream a bending magnet. Determining the position and orientation of the elements after the first bending magnet is difficult in the WCS system. Especially in the design phase of a project when elements are relocated on a regular basis, specifying the element positions relative to a custom coordinate system can be convenient. In our example, the needed coordinate system would have a z-axis in the direction of the beam after the bend and an origin at the intersection of the axes.

For performance reasons, particles hold a reference to a Coordinate System, and only beamline components defined relative the particle’s coordinate system are visible. The initial Coordinate system for all particles is "wcs". Defining a new CCS and positioning beamline components relative to this CCS will result in invisible beamline components: Particles need to be transferred to this new CCS, and only the sectormagnet, and last-resort ccsflip , elements can do this.

Any number of additional coordinate systems can be defined provided they are orthonormal and Cartesian. The coordinate transformations relating the particle coordinates between WCS and a Custom Coordinate System, CCS, are similar to [1.1] and [1.2]. See section 4.11.1 for the reference of CCS.

The ECS to WCS transforms are calculated by the GPT kernel by multiplying the transform from WCS to CCS and the transform from CCS to ECS:

$$
\mathbf {M} = \mathbf {M} _ {\mathrm{CCS}} \mathbf {M} _ {\mathrm{ECS}}
$$

$$
\mathbf {o} = \mathbf {M} _ {\mathrm{CCS}} \mathbf {o} _ {\mathrm{ECS}} + \mathbf {o} _ {\mathrm{CCS}} \tag {1.7}
$$

They are used as in [1.1] and [1.2].

Because matrix-vector multiplications are costly in terms of CPU time, they are not performed for identity transformations. The code checks for these identity transformations during the initialization, thus eliminating the coordinate transformation overhead for straight beam-line sections completely.

## 1.5 Space charge

The GPT code has a number of built-in elements to calculate Coulomb interactions, each optimized for a different application. All routines have certain characteristics that make them suitable for a subset of parameter space, but they can be very inefficient or even wrong if used incorrectly. To obtain correct simulation results, it is important to understand the assumptions made in every routine before selecting one. A summary of all built-in space-charge models in GPT is listed in Table 1-B.

Reference section 4.8 of this manual describes the inputfile syntax and the equations of each routine individually. This section focuses on the differences between the various models and gives guidelines for selecting one. Independent on the model selected, we strongly advise to regularly scan the number of particles using the MR/GDFA program combinations and to test convergence by plotting the parameters of interest as function of the logarithm of the number of particles.

Table 1-B: Summary of all GPT space charge elements. Complexity is in terms of the number of particles N.

<table><tr><td>Name</td><td>Complexity</td><td>Granularity effects</td><td>Dim</td><td>Description</td></tr><tr><td>spacecharge3Dmesh</td><td> $\mathcal{O}(N^{~1.1})$ </td><td>No</td><td>3D</td><td>PIC in rest frame</td></tr><tr><td>spacecharge3Dtree</td><td> $\mathcal{O}(N\log N)$ </td><td>Yes</td><td>3D</td><td>Barnes-Hut in rest frame</td></tr><tr><td>spacecharge3D</td><td> $\mathcal{O}(N^2)$ </td><td>Yes</td><td>3D</td><td>All pair-wise relativistic interactions</td></tr><tr><td>spacecharge3Dclassic</td><td> $\mathcal{O}(N^2)$ </td><td>Yes</td><td>3D</td><td>All pair-wise interactions</td></tr><tr><td>spacecharge2Dcircle</td><td> $\mathcal{O}(N^2)$ </td><td>No</td><td>2D</td><td>Cylindrically symmetric</td></tr><tr><td>spacecharge2Dline</td><td> $\mathcal{O}(N^2)$ </td><td>No</td><td>2D</td><td>Continuous beam</td></tr></table>

All routines in GPT dealing with Coulomb interactions are derived from the electric field at the position of particle i due to Coulomb interaction with all particles j:

$$
\mathbf {E} _ {i} = \sum_ {j \neq i} \frac {q _ {j}}{4 \pi \varepsilon_ {0}} \cdot \frac {\mathbf {r} _ {j} - \mathbf {r} _ {i}}{\left| \mathbf {r} _ {j} - \mathbf {r} _ {i} \right| ^ {3}} \tag {1.8}
$$

Space charge is usually defined as the collective effect only, governed by long-range interactions with charge density. The summation hereby changes into an integration. This implies a smooth, fluidlike charge distribution, where the point-like nature of charge can be ignored. In that case, assuming the electrostatic case only, Coulomb interactions can be rewritten in terms of Poisson’s equation:

$$
- \nabla^ {2} V = \frac {\rho}{\varepsilon_ {0}} \tag {1.9}
$$

where $\rho$ is the charge density and V the electrostatic potential. This equation is numerically much easier to solve compared to the previous point-to-point calculation. However, it is plainly wrong in the case where granularity/stochastic effects play a significant role. For example, random emission processes start bunches with excess electrostatic potential energy, which is subsequently converted via Coulomb interactions into additional momentum spread (heat). This process is not included in Poisson’s equation. To determine if stochastic effects are important, one can use the following argument: A particle bunch with number density n [m–3 ] and no initial momentum will heat up to a temperature $\bar { T } _ { \mathrm { f } }$ given by:

$$
k T _ {f} = \frac {q ^ {2}}{4 \pi \varepsilon_ {0} a} \tag {1.10}
$$

where $a = ( 4 \pi n / 3 ) ^ { - 1 / 3 }$ is the Wigner-Seitz radius. This final temperature is reached on a timescale of the order of the inverse plasma frequency $\omega _ { \mathrm { p } } ^ { - 1 } = \sqrt { m \varepsilon _ { 0 } / n q ^ { 2 } }$ . Consequently, stochastic effects are important if the initial temperature of the bunch is below $T _ { \mathrm { f } } ,$ and if the total simulation time is larger than $\omega _ { \mathbf { p } } ^ { - 1 }$ . For typical thermionic and photo-emission processes this is typically not at all a concern.

Simulating stochastic effects can dramatically slow down the integration of the equations of motion due to inherent field singularities. To soften this effect, the stochastic spacecharge models in GPT represent each particle as a Plummer sphere with smoothing length R. The charge density, electrostatic field and potential of individual particles hereby change to:

$$
\rho (\mathbf {r}) = \frac {q}{4 \pi \varepsilon_ {0}} \frac {3 R ^ {2}}{(r ^ {2} + R ^ {2}) ^ {5 / 2}}
$$

$$
\mathbf {E} (\mathbf {r}) = \frac {q}{4 \pi \varepsilon_ {0}} \frac {\mathbf {r}}{(r ^ {2} + R ^ {2}) ^ {3 / 2}} \tag {1.11}
$$

$$
V (\mathbf {r}) = \frac {q}{4 \pi \varepsilon_ {0}} \frac {1}{(r ^ {2} + R ^ {2}) ^ {1 / 2}}
$$

where the integrated charge density equals the total charge q. The limiting case for $| r | \gg R$ are the well-known equations for point charges. The best value for R is as large as possible for performance reasons, but it should be significantly smaller than the typical distance between the particles to obtain correct results. It can be set with the setrmacrodist keyword as described in section 4.2.1.9:

setrmacrodist(set,"d",R) ;

where set is the particle set, for example "beam". The special-purpose spacecharge3Dcircle and spacecharge2Dline models make use of a softening distance analogously to the Plummer radius of the pointlike models. The fingerprint of an R value that is too large is that stochastic effects are underestimated whereas spacecharge effects (long range) are merely unaffected. When numerical performance is crucial, and if just setting R to a safe value such as $\mathrm { i } . \mathrm { e } . \leq 1 0 ^ { - 1 5 }$ m is unacceptable, one needs to make a scan of increasing R to see when numerial results start to deviate.

We realize that the title of this section is confusing because the term space charge is used to denote all Coulomb interactions, including stochastic effects. For historical reasons the confusion is also present in the names of the GPT elements, all having spacecharge in their names. Some of them include granularity effects, some don't. Below is an overwiew of the different models.

The spacecharge3Dmesh routine, see section 4.8.1, is GPT's workhorse space-charge routine. It is based on solving Poisson’s equation in 3D in the rest frame of the bunch. It is by far the fastest space-charge model in the GPT code, but unsuitable for the calculation of granularity/stochastic effects. The method scales $\mathcal { O } ( N )$ in terms of CPU time and allows millions of particles to be tracked on a normal PC due to a tailor-made non-isotropic multi-grid solver

A single Lorentz transformation is used to convert the calculated electrostatic fields in the co-moving frame into both electric and magnetic fields for the tracking engine. Consequently, the model cannot be used if there is so much energy spread that velocities in the zero-momentum frame approach the speed of light. This is very unusual.

The spacecharge3Dtree routine, see section 4.8.2, calculates all Coulomb interactions from first principles, thus including space charge and granularity effects. It employs a Barnes-Hut method to hierarchically group particles together. This reduces the computational effort from $\mathcal { O } ( N ^ { 2 } )$ to ?(? log ?) , but the prefactor is considerably larger compared to the mesh version described above. Use this routing if granularity effects are expected to be significant.

Analogous to the PIC spacecharge3Dmesh method, a single Lorentz transformation is used to calculate the magnetic field in the laboratory frame.

The spacecharge3D element also calculates all Coulomb interactions from first principles. However, spacecharge3D uses Lorentz transforms for each pair-wise interaction, where spacecharge3Dtree transforms the bunch as a whole (analogous to the PIC spacecharge3Dmesh method). This approach makes this routine the 'best' with respect to physics included, but the drawback is significant: The computational cost is $\mathcal { O } ( N ^ { 2 } )$ , compared to ?(? log ?) for spacecharge3Dtree, limiting the amount of particles that can be tracked in practice to the order of a few thousand. Use this routine for cases with several ten percent relative energy spread, where particles are relativistic in the co-moving frame. Because of its 'from-first-principles' approach, this routine provides a great benchmarking opportunity for both spacecharge3Dmesh and spacecharge3Dtree for people with patience.

The spacecharge3Dclassic routine, see section 4.8.4, models non-relativistic point-to-point interaction. Because this routine scales $\mathcal { O } ( N ^ { 2 } )$ in terms of CPU time its use is restricted to simulations with just a few particles. In all other cases, spacecharge3Dtree is the best choice.

The spacecharge2Dcircle routine, see section 4.8.6, is a cylindrically-symmetric version of spacecharge3D. It also scales $\mathcal { O } ( N ^ { 2 } )$ in terms of CPU time, but because it uses one dimension less, the number of particles required before convergence is reached is reduced significantly. Longitudinal Lorentz transformations are applied to every binary interaction, allowing bunches with very large longitudinal energy spread to be simulated correctly. Bunches with extremely high azimuthal velocity, or relativistic transverse velocities cannot be modeled.

The spacecharge2Dline routine, see section 4.8.8, is a version of spacecharge3D written for continuous beams. It also scales $\mathcal { O } ( N ^ { 2 } )$ in terms of CPU time, but far less particles are required compared to full 3D modeling with any of the other space-charge models. Although no Lorentz transformations are applied, the model is relativistically correct. Bunches with large longitudinal velocity spread and extreme divergence cannot be modeled.

The GPT Custom Elements documentation describes how to extend GPT with a custom space-charge model in case none of the built-in routines are suitable for your application.

## 1.6 Initial particle distribution

Before GPT can start tracking the particle trajectories, the initial particle distribution must be specified. The initial particle distribution contains the initial position, momentum, mass, charge and release time of all particles. When spin tracking is enabled, the initial spin vectors and g-factors are also part the initial particle distribution. The start elements provide a very flexible method to start all kinds of initial particle distributions, ranging from GeV positron beams to less than eV electrons leaving a photo-cathode surface. Different ion species with different phase-space distributions can be specified using the same elements. All space-charge calculations are compatible with multiple particle species.

The GPT code uses particle-sets to store any number of initial particle distributions. Each set contains a number of initial particles and each set can be freely manipulated by the start elements before the simulation starts. For example, particles can be added to a set and the initial positions of the particles in a set can be modified according to a specified distribution. Different sets can contain different particle species, providing precise control over the initial distribution per particle species.

The philosophy behind the start elements is to use a number of keywords to specify the initial particle distribution, where each keyword only sets a certain projection of the distribution. For example, setzdist modifies the zdistribution of the particles, withot affecting the xy-position coordinates and the velocity distribution.

It is possible to specify a uniform, Gaussian, linear, quadratic or cosine distribution for all one-dimensional projections of the initial phase-space distribution. Alternatively, if none of these distributions is applicable, it is possible to read the distribution from a separate file.

In two dimensions, a Gaussian distibution in the xy-plane can be obtained by specifying a Gaussian distribution in x with setxdist, followed by a Gaussian distribution in y with setydist. The result is shown in the left plot of Figure 1-2. However, in general a transverse distribution can not be set by setting the x- and y-projections independently. For example a uniform hard-edged cylinder in the xy-plane can not be produced by any combination of x and y-projections. Such transverse distributions require setrxydist to specify the distribution of particle radius and setphidist to set the angular distribution. To obtain a uniform distribution in the xy-plane, the radial distribution must be uniform between 0 and the beam radius, whereas the angular distribution must be uniform between 0 and 2?. The result is shown in the right plot of Figure 1-2.

It is important to note that a uniform transverse (Cyl) distribution differs from a uniform one-dimensional (1D) distribution. To obtain a uniform distribution in the xy-plane, a linearly increasing number of particles must be launched as function of radius. In both cases, the user must specify a uniform distribution, and GPT takes care of the difference.

![](images/a195f1c25334fde56c8fb9f3832d50c43bb349bdf43c7c1c1ac95d71b84457a0.jpg)

<details>
<summary>scatterplot</summary>

| x    | y    |
| ---- | ---- |
| -3   | 3    |
| -2   | 2    |
| -1   | 1    |
| 0    | 0    |
| 1    | -1   |
| 2    | -2   |
| 3    | -3   |
</details>

![](images/b33403730ea4edc03236fb6cec28071e1b55314bc53c6ac6fc3031f9574829e7.jpg)

<details>
<summary>scatterplot</summary>

| x    | y    |
| ---- | ---- |
| -2.0 | 0.0  |
| -1.5 | 0.5  |
| -1.0 | 1.0  |
| -0.5 | 1.5  |
| 0.0  | 2.0  |
| 0.5  | 1.5  |
| 1.0  | 1.0  |
| 1.5  | 0.5  |
| 2.0  | 0.0  |
| -2.0 | -1.5 |
| -1.5 | -1.0 |
| -1.0 | -0.5 |
| -0.5 | 0.0  |
| 0.0  | 0.5  |
| 0.5  | 1.0  |
| 1.0  | 1.5  |
| 1.5  | 2.0  |
| 2.0  | 1.5  |
| -2.0 | -2.0 |
| -1.5 | -1.5 |
| -1.0 | -1.0 |
| -0.5 | -0.5 |
| 0.0  | 0.0  |
| 0.5  | 0.5  |
| 1.0  | 1.0  |
| 1.5  | 1.5  |
| 2.0  | 2.0  |
| -2.0 | -2.5 |
| -1.5 | -2.0 |
| -1.0 | -1.5 |
| -0.5 | -1.0 |
| 0.0  | -0.5 |
| 0.5  | 0.0  |
| 1.0  | 0.5  |
| 1.5  | 1.0  |
| 2.0  | 1.5  |
| -2.0 | -3.0 |
| -1.5 | -2.5 |
| -1.0 | -2.0 |
| -0.5 | -1.5 |
| 0.0  | -1.0 |
| 0.5  | -0.5 |
| 1.0  | 0.0  |
| 1.5  | 0.5  |
| 2.0  | 1.0  |
| -2.0 | -3.5 |
| -1.5 | -3.0 |
| -1.0 | -2.5 |
| -0.5 | -2.0 |
| 0.0  | -1.5 |
| 0.5  | -1.0 |
| 1.0  | -0.5 |
| 1.5  | 0.0  |
| 2.0  | 0.5  |
| -2.0 | -4.0 |
| -1.5 | -3.5 |
| -1.0 | -3.0 |
| -0.5 | -2.5 |
| 0.0  | -2.0 |
| 0.5  | -1.5 |
| 1.0  | -1.0 |
| 1.5  | -0.5 |
| 2.0  | 0.0  |
| -2.0 | -4.5 |
| -1.5 | -4.0 |
| -1.0 | -3.5 |
| -0.5 | -3.0 |
| 0.0  | -2.5 |
| 0.5  | -2.0 |
| 1.0  | -1.5 |
| 1.5  | -1.0 |
| 2.0  | -0.5 |
| -2.0 | -5.0 |
| -1.5 | -4.5 |
| -1.0 | -4.0 |
| -0.5 | -3.5 |
| 0.0  | -3.0 |
| 0.5  | -2.5 |
| 1.0  | -2.0 |
| 1.5  | -1.5 |
| 2.0  | -1.0 |
| -2.0 | -4.5 |
| -1.5 | -4.0 |
| -1.0 | -3.5 |
| -0.5 | -3.0 |
| 0.0  | -2.5 |
| 0.5  | -2.0 |
| 1.0  | -1.5 |
| 1.5  | -1.0 |
| 2.0  \n + , = , GPT
</details>

Figure 1-2: Gaussian distribution in the xy-plane (left) and uniform distribution in the xy-plane (right) with Hammersley sequences.

It is apparent that the points in Figure 1-2 are not drawn randomly from the underlying distribution. The reason for this is the following: Typically, GPT is uses less particles in the simulations than are present in the actual experiment. Statistical fluctuations of a random creation process, also known as shot noise, scale as $N ^ { - 1 / 2 }$ with N being the number of particles. Consequently, if both the actual and the simulated particles are created randomly, then the statistical noise of the small number of simulated particles is much larger than the actual shot noise. This is not desirable and GPT uses Hammersley sequences [1] to artificially reduce the shot noise to 1/N. This results in ordered patterns that provide a good tradeoff between ‘smooth’ distributions in both real and Fourier space.

These low-discrepancy sequences reduce CPU time because less particles are needed compared to a random distribution for the same final accuracy.

It is important to realize that these Hammersley sequences should not be used when the number of macro-particles in the simulation matches the number of actual particles in the experiment. The combination of random starting conditions and one of the point-to-point space-charge models is essential for example for the investigation of disorder-induced heating, trajectory displacement and Boersch effect. To illustrate the difference, Figure 1-3 shows the same distributions as shown in Figure 1-2 but now without making use of Hammersley sequences.

![](images/ccf8a745366558d501ddb7a89114934aea30950315dca7c951b27f5448cd03c5.jpg)

<details>
<summary>scatterplot</summary>

| x    | y    |
| ---- | ---- |
| -2.5 | 0.5  |
| -1.8 | 1.2  |
| -0.9 | -0.3 |
| 0.7  | 0.8  |
| 1.5  | -1.1 |
| 2.3  | 1.7  |
| -2.1 | -0.6 |
| -0.5 | 0.4  |
| 0.2  | -0.9 |
| 1.1  | 0.6  |
| 2.0  | -1.3 |
| -1.6 | 0.7  |
| -0.3 | -0.8 |
| 0.4  | 0.2  |
| 1.8  | -1.5 |
| -2.4 | 0.9  |
| -1.2 | -0.4 |
| 0.1  | 0.5  |
| 1.3  | -1.0 |
| 2.5  | 0.3  |
| -1.9 | -0.7 |
| -0.7 | 0.6  |
| 0.6  | -0.2 |
| 1.6  | 0.9  |
| -2.7 | 0.4  |
| -1.4 | -0.5 |
| -0.2 | 0.3  |
| 0.8  | -0.6 |
| 1.9  | 0.7  |
| -2.6 | -0.8 |
| -1.1 | 0.8  |
| -0.4 | -0.1 |
| 0.5  | 0.4  |
| 1.7  | -1.2 |
| -2.8 | 0.6  |
| -1.3 | -0.3 |
| -0.1 | 0.5  |
| 0.9  | -0.7 |
| 1.4  | 0.8  |
| -2.9 | -0.9 |
| -1.5 | 0.2  |
| -0.6 | -0.4 |
| 0.3  | 0.6  |
| 1.2  | -1.1 |
| -2.5 | 0.5  |
| -1.6 | -0.6 |
| -0.3 | 0.7  |
| 0.7  | -0.8 |
| 1.5  | 0.4  |
| -2.4 | -1.0 |
| -1.2 | 0.3  |
| -0.5 | -0.2 |
| 0.6  | 0.5  |
| 1.3  | -1.3 |
| -2.7 | 0.7  |
| -1.4 | -0.5 |
| -0.2 | 0.8  |
| 0.4  | -0.6 |
| 1.6  | 0.6  |
| -2.6 | -1.2 |
| -1.3 | 0.4  |
| -0.4 | -0.3 |
| 0.8  | 0.7  |
| 1.4  | -1.4 |
| -2.9 | 0.9  |
| -1.7 | -0.8 |
| -0.6 | 0.5  |
| 0.2  | -0.7 |
| 1.1  | 0.8  |
| -2.8 | -1   |
| -1   | 0.6  |
| -0   | -0   |
| 0    | 0     |
| 1    | -1   |
| -2   | -1   |
| -1   | -2   |
| -0   | -3   |
| 0    | -4   |
| 1    | -5   |
| -2   | -6   |
| -1   | -7   |
| -0   | -8   |
| 0    | -9   |
| 1    | -10  |
| -2   | -11  |
| -1   | -12  |
| -0   | -13  |
| 0    | -14  |
| 1    | -15  |
| -2   | -16  |
| -1   | -17  |
| -0   | -18  |
| 0    | -19  |
| 1    | -20  |
| -2   | -21  |
| -1   | -22  |
| -0   | -23  |
| 0    | -24  |
| 1    | -25  |
| -2   | -26  |
| -1   | -27  |
| -0   | -28  |
| 0    | -29  |
| 1    | -30  |
| -2   | -31  |
| -1   | -32  |
| -0   | -33  |
| 0    | -34  |
| 1    | -35  |
| -2   | -36  |
| -1   | -37  |
| -0   | -38  |
| 0    | -39  |
| 1    | -40  |
| -2   | -41  |
| -1   | -42  |
| -0   | -43  |
| 0    | -44  |
| 1    | -45  |
| -2   | -46  |
| -1   | -47  |
| -0   | -48  |
| 0    | -49  |
| 1    | -50  |
| -2   | -51  |
| -1   | -52  |
| -0   | -53  |
| 0    | -54  |
| 1    | -55  |
| -2   | -56  |
| -1   | -57  |
| -0   | -58  |
| 0    | -59  |
| 1    | -60  |
| -2   | -61  |
| -1   | -62  |
| -0   | -63  |
| 0    | -64  |
| 1    | -65  |
| -2   | -66  |
| -1   | -67  |
| -0   | -68  |
| 0    | -69  |
| 1    | -70  |
| -2   | -71  |
| -1   | -72  |
| -0   | -73  |
| 0    | -74  |
| 1    | -75  |
| -2   | -76  |
| -1   | -77  |
| -0   | -78  |
| 0    | -79  |
| 1    | -80  |
| -2   | -81  |
| -1   | -82  |
| -0   | -83  |
| 0    | -84  |
| 1    | -85  |
| -2   | -86  |
| -1   | -87  |
| -0   | -88  |
|<fcel>-88   |
</details>

![](images/ea0f135bb871ea6f0b454bc62c4ee13cf76fb88ac163f19e5599e99dc215fc8f.jpg)

<details>
<summary>scatterplot</summary>

| x    | y    |
| ---- | ---- |
| -2.5 | 0.5  |
| -1.8 | 1.2  |
| -0.9 | -0.7 |
| 0.3  | 1.8  |
| 1.5  | -1.4 |
| 2.1  | 0.9  |
| -1.2 | -0.3 |
| 0.7  | 1.6  |
| -0.5 | -1.1 |
| 1.9  | 0.2  |
| -2.3 | -0.8 |
| 0.1  | 1.3  |
| 1.2  | -0.9 |
| -1.6 | 0.6  |
| 0.8  | 1.7  |
| -0.7 | -1.3 |
| 1.4  | 0.4  |
| -2.0 | -0.6 |
| 0.4  | 1.1  |
| -1.3 | -0.5 |
| 0.6  | 1.9  |
| -0.8 | -1.0 |
| 1.7  | 0.3  |
| -1.9 | -0.7 |
| 0.2  | 1.5  |
| -0.4 | -1.2 |
| 1.1  | 0.8  |
| -2.2 | -0.4 |
| 0.5  | 1.4  |
| -1.1 | -0.9 |
| 0.9  | 1.6  |
| -0.6 | -1.1 |
| 1.3  | 0.7  |
| -2.4 | -0.5 |
| 0.3  | 1.2  |
| -1.4 | -0.8 |
| 0.7  | 1.8  |
| -0.9 | -1.3 |
| 1.5  | 0.6  |
| -2.1 | -0.6 |
| 0.4  | 1.3  |
| -1.6 | -0.7 |
| 0.8  | 1.7  |
| -0.7 | -1.4 |
| 1.2  | 0.9  |
| -2.5 | -0.7 |
| 0.2  | 1.5  |
| -1.7 | -0.9 |
| 0.6  | 1.9  |
| -0.5 | -1.2 |
| 1.4  | 0.5  |
| -2.3 | -0.8 |
| 0.5  | 1.6  |
| -1.8 | -1.0 |
| 0.9  | 1.4  |
| -0.8 | -1.5 |
| 1.6  | 0.8  |
| -2.6 | -0.9 |
| 0.3  | 1.7  |
| -1.5 | -1.3 |
| 0.7  | 1.2  |
| -0.6 | -1.6 |
| 1.3  | 0.7  |
| -2.7 | -0.6 |
| 0.4  | 1.8  |
| -1.9 | -1.2 |
| 0.8  | 1.5  |
| -0.4 | -1.7 |
| 1.5  | 0.6  |
| -2.8 | -0.8 |
| 0.2  | 1.4  |
| -1.6 | -1   |
| 0.6  | 1   |
| -0.9 | -1   |
| 1   | 1   |
| -2   | -0   |
| 0    | 1   |
| -1   | -1   |
| 0    | -2   |
| -2   | -2   |
| 0    | -3   |
| -2   | -4   |
| 0    | -5   |
| -2   | -6   |
| 0    | -7   |
| -2   | -8   |
| 0    | -9   |
| -2   | -10   |
| 0    | -11   |
| -2   | -12   |
| 0    | -13   |
| -2   | -14   |
| 0    | -15   |
| -2   | -16   |
| 0    | -17   |
| -2   | -18   |
| 0    | -19   |
| -2   | -20   |
| 0    | -21   |
| -2   | -22   |
| 0    | -23   |
| -2   | -24   |
| 0    | -25   |
| -2   | -26   |
| 0    | -27   |
| -2   | -28   |
| 0    | -29   |
| -2   | -30   |
| 0    | -31   |
| -2   | -32   |
| 0    | -33   |
| -2   | -34   |
| 0    | -35   |
| -2   | -36   |
| 0    | -37   |
| -2   | -38   |
| 0    | -39   |
| -2   | -40   |
| 0    | -41   |
| -2   | -42   |
| 0    | -43   |
| -2   | -44   |
| 0    | -45   |
| -2   | -46   |
| 0    | -47   |
| -2   | -48   |
| 0    | -49   |
| -2   | -50   |
| 0    | -51   |
| -2   | -52   |
| 0    | -53   |
| -2   | -54   |
| 0    | -55   |
| -2   | -56   |
| 0    | -57   |
| -2   | -58   |
| 0    | -59   |
| -2   | -60   |
| 0    | -61   |
| -2   | -62   |
| 0    | -63   |
| -2   | -64   |
| 0    | -65   |
| -2   | -66   |
| 0    | -67   |
| -2   | -68   |
| 0    | -69   |
| -2   | -70   |
| 0    | -71   |
| -2   | -72   |
| 0    | -73   |
| -2   | -74   |
| 0    | -75   |
| -2   | -76   |
| 0    | -77   |
| -2   | -78   |
| 0    | -79   |
| -2   | -80   |
| 0    | -81   |
| -2   | -82   |
| 0    | -83   |
| -2   | -84   |
| 0    | -85   |
| -2   | -86   |
| 0    | -87   |
| -2   | -88   |
| 0    | -89   |
| -2   | -90   |
| 0    | -91   |
| -2   | -92   |
| 0    | -93   |
| -2   | -94   |
| 0    | -95   |
| -2   | -96   |
| 0    | -97   |
| -2   | -98   |
| 0    | -99   |
| +2* = U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U=U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U= U=<nl>

</details>

Figure 1-3: Gaussian distribution in the xy-plane (left) and uniform distribution in the xy-plane (right) drawn from a random distribution.

The Hammersley sequence samples N points with an r-dimensional uniform distribution quasi-randomly as:

$$
x _ {i} = \left\{\left(i - \frac {1}{2}\right) / N, \Phi_ {2} (i), \Phi_ {3} (i), \dots , \Phi_ {r} (i) \right\} \tag {1.12}
$$

where $i = 1 \ldots N$ . The function $\Phi _ { r } ( i )$ is the radical inversion function in the base of prime number r. It is obtained by first inverting the base r representation of an integer i, given as

$$
i = a _ {0} + a _ {1} r + a _ {2} r ^ {2} + \dots \tag {1.13}
$$

and then computing

$$
\Phi_ {r} (i) = a _ {0} r ^ {- 1} + a _ {1} r ^ {- 2} + a _ {2} r ^ {- 3} + \dots \tag {1.14}
$$

Each coordinate of a Hammersley sequence is uniformly distributed between 0 and 1. To prevent correlations, every GPT element modifying a particle distribution uses the next prime number for the generation of the Hammersley sequence. To further illustrate the Hammersley sequences, the top row of Figure 1-4 shows the particle histograms for a Gaussian distribution centered around 0 with a sigma of 1 sampled with 1000 particles. The first plot shows a distribution based on the first equidistant Hammersley sequence, resulting in a perfect histogram. The next plots show the next Hammersley sequences, calculated from the prime bases 3, 5 and 7. The bottom row of Figure 1-4 shows the corresponding correlation between particle position and particle ID. The first plot shows the ascending equidistant case. The next plots show the typical ‘interference’ pattern between position and particle ID, getting slowly more profound for each next sequence. For a particle tracking application with typically 6 or 7 dimensions, this poses no problem.

![](images/8c375c55de86b6f0185ad0a73825f1e868bb351052f3a3e048823a71038fe06a.jpg)

<details>
<summary>histogram</summary>

| z [m] | Count |
|-------|-------|
| -0.5  | 0.0   |
| -0.4  | 0.0   |
| -0.3  | 0.0   |
| -0.2  | 0.0   |
| -0.1  | 0.0   |
| 0.0   | 0.1   |
| 0.1   | 0.2   |
| 0.2   | 0.3   |
| 0.3   | 0.4   |
| 0.4   | 0.5   |
| 0.5   | 0.6   |
| 0.6   | 0.7   |
| 0.7   | 0.8   |
| 0.8   | 0.9   |
| 0.9   | 0.8   |
| 1.0   | 0.7   |
| 1.1   | 0.6   |
| 1.2   | 0.5   |
| 1.3   | 0.4   |
| 1.4   | 0.3   |
| 1.5   | 0.2   |
| 1.6   | 0.1   |
| 1.7   | 0.0   |
| 1.8   | 0.0   |
| 1.9   | 0.0   |
| 2.0   | 0.0   |
</details>

![](images/c9554c426dd22b5bb7e65ef96f53c6acb42d9b1edae00e40828a38d863fda159.jpg)

<details>
<summary>histogram</summary>

| z [m] | Count |
|-------|-------|
| -0.5  | 0.0   |
| -0.4  | 0.0   |
| -0.3  | 0.0   |
| -0.2  | 0.0   |
| -0.1  | 0.0   |
| 0.0   | 0.1   |
| 0.1   | 0.2   |
| 0.2   | 0.3   |
| 0.3   | 0.4   |
| 0.4   | 0.5   |
| 0.5   | 0.6   |
| 0.6   | 0.7   |
| 0.7   | 0.8   |
| 0.8   | 0.9   |
| 0.9   | 0.8   |
| 1.0   | 0.7   |
| 1.1   | 0.6   |
| 1.2   | 0.5   |
| 1.3   | 0.4   |
| 1.4   | 0.3   |
| 1.5   | 0.2   |
| 1.6   | 0.1   |
| 1.7   | 0.0   |
| 1.8   | 0.0   |
| 1.9   | 0.0   |
| 2.0   | 0.0   |
</details>

![](images/04451b1c06f802e2c9e72130c451c8036927cd0d8640100cdfaa19874d487d48.jpg)

<details>
<summary>histogram</summary>

| z [m] | Count |
|-------|-------|
| -0.5  | 0.0   |
| -0.4  | 0.0   |
| -0.3  | 0.0   |
| -0.2  | 0.0   |
| -0.1  | 0.0   |
| 0.0   | 0.1   |
| 0.1   | 0.2   |
| 0.2   | 0.3   |
| 0.3   | 0.4   |
| 0.4   | 0.5   |
| 0.5   | 0.6   |
| 0.6   | 0.7   |
| 0.7   | 0.8   |
| 0.8   | 0.9   |
| 0.9   | 0.8   |
| 1.0   | 0.7   |
| 1.1   | 0.6   |
| 1.2   | 0.5   |
| 1.3   | 0.4   |
| 1.4   | 0.3   |
| 1.5   | 0.2   |
| 1.6   | 0.1   |
| 1.7   | 0.0   |
| 1.8   | 0.0   |
| 1.9   | 0.0   |
| 2.0   | 0.0   |
| 2.1   | 0.0   |
| 2.2   | 0.0   |
| 2.3   | 0.0   |
| 2.4   | 0.0   |
| 2.5   | 0.0   |
</details>

![](images/3f328fe8114bac9e662fe40e8f9d68758555a3228f0bed627f1ab76d7d428c4d.jpg)

<details>
<summary>histogram</summary>

| z [m] | Count |
|-------|-------|
| -0.5  | 0.0   |
| -0.4  | 0.0   |
| -0.3  | 0.0   |
| -0.2  | 0.0   |
| -0.1  | 0.0   |
| 0.0   | 0.1   |
| 0.1   | 0.2   |
| 0.2   | 0.3   |
| 0.3   | 0.4   |
| 0.4   | 0.5   |
| 0.5   | 0.6   |
| 0.6   | 0.7   |
| 0.7   | 0.8   |
| 0.8   | 0.9   |
| 0.9   | 0.8   |
| 1.0   | 0.7   |
| 1.1   | 0.6   |
| 1.2   | 0.5   |
| 1.3   | 0.4   |
| 1.4   | 0.3   |
| 1.5   | 0.2   |
| 1.6   | 0.1   |
| 1.7   | 0.0   |
| 1.8   | 0.0   |
| 1.9   | 0.0   |
| 2.0   | 0.0   |
| 2.1   | 0.0   |
| 2.2   | 0.0   |
| 2.3   | 0.0   |
| 2.4   | 0.0   |
| 2.5   | 0.0   |
</details>

![](images/a29991ae5842e0fec7ab2c5e5a01786f646f948f280bb9ca927365cafc852257.jpg)

<details>
<summary>line chart</summary>

| z [m] | ID   |
|-------|------|
| 0     | 0    |
| 1     | 500  |
| 2     | 1000 |
</details>

![](images/649d2d4f4b465d99b0ecf4af57a15986c9d577afd30eb38e51cf739eca7c8cbb.jpg)

<details>
<summary>scatterplot</summary>

| z [m] | ID  |
|-------|-----|
| 0     | 0   |
| 1     | 500 |
| 2     | 1000|
</details>

![](images/75d935a9e0d3568b34cfd37715dd6d46a04d1fa8951cc19eead5af1940475686.jpg)

<details>
<summary>scatterplot</summary>

| z [m] | ID  |
|-------|-----|
| 0     | 0   |
| 0     | 500 |
| 0     | 1000|
</details>

![](images/b662d08689b86fb68040378f43008fc03790f890c122685a41a862c2da96cf46.jpg)

<details>
<summary>scatterplot</summary>

| z [m] | ID  |
|-------|-----|
| 0     | 0   |
| 0     | 500 |
| 0     | 1000|
| 1     | 0   |
| 1     | 500 |
| 1     | 1000|
| 2     | 0   |
| 2     | 500 |
| 2     | 1000|
</details>

Figure 1-4: Histograms (top) and position versus particle ID correlation (bottom) for a Gaussian distribution based on the first four Hammersley sequences. The first equidistant and the next sequences based on prime numbers 3,5 and 7 are shown.

## 1.6.1 Syntax

Before a specific particle distribution can be defined, first the number and type of particles must be specified using the setparticles keyword:

```txt
setparticles(set,N,m,q,Qtot) ;
```

The keyword setparticles defines a particle set name, for example "beam", and generates N particles with all initial coordinates at zero. The total charge Qtot is uniformly distributed among all particles. To start 1000 electron macro-particles at the origin without velocity having a total charge of 100 pC one could use the line:

```javascript
setparticles("beam", 1000, me, qe, -100e-12);
```

me and qe are built-in constants having the mass and charge of an electron in [kg] and [C] respectively.

After all these 1000 particles are initialized, the initial distributions can be specified. This is done using a number of keywords, each setting only a particular aspect of the distribution. For example the longitudinal particle distribution, the z-coordinates of the particles, can be specified using the setzdist keyword.

```txt
setzdist(set, distribution) ;
```

The particle set must be "beam" again to match the set parameter of setparticles. The distribution is specified as a character indicating the distribution type, followed by its specific parameters. Examples are:

```txt
setzdist("beam", "u", 1, 2) ; Uniform centered on z=1 m having width 2 m.
```

setzdist("beam","g",1,1,2,2) ; Gaussian centered on z=1 m, sigma=1 m and cut-off left and right at 2 sigma.

To switch off the Hammersley sequences, the distribution specifier must be prepended by a tilde \~ character. This results in a set of pseudo-random points, where it should be noted that each GPT run uses the same random number sequence. The randomize keyword must be used explicitly to instruct GPT to use a new random number sequence at each run.

The plots in Figure 1-2 are created using:  
```matlab
sigma=1 ;
setxdist("beam","g",0,sigma,3,3) ;
setydist("beam","g",0,sigma,3,3) ;
and
R=2 ;
setrxydist("beam","u",R/2,R) ;
setphidist("beam","u",0,2*pi) ;
```

The plots in Figure 1-3 are created using:  
```matlab
sigma=1 ;
setxdist("beam", "~g", 0, sigma, 3, 3) ;
setydist("beam", "~g", 0, sigma, 3, 3) ;
and
R=2 ;
setrxydist("beam", "~u", R/2, R) ;
setphidist("beam", "~u", 0, 2*pi) ;
```

Table 1-C lists the possible distribution types and their parameters. The columns 1D, Cyl and Sphere correspond to Cartesian, Cylindrical and Spherical coordinates used in some of the start elements.

Table 1-C: Distributions, availability and parameters

<table><tr><td>Specifier</td><td>Type</td><td>1D</td><td>Cyl</td><td>Sphere</td><td>Parameters</td><td>Shape</td></tr><tr><td>&quot;d&quot;</td><td>Delta</td><td>√</td><td>√</td><td>√</td><td>center</td><td>∞</td></tr><tr><td>&quot;u&quot;</td><td>Uniform</td><td>√</td><td>√</td><td>√</td><td>center, L</td><td>1</td></tr><tr><td>&quot;g&quot;</td><td>Gaussian</td><td>√</td><td>√</td><td></td><td>center, sigma, left, right</td><td> $e^{-x^2}$ </td></tr><tr><td>&quot;l&quot;</td><td>Linear</td><td>√</td><td>√</td><td></td><td>center, L, hstart, hend</td><td>x</td></tr><tr><td>&quot;q&quot;</td><td>Quadratic</td><td>√</td><td></td><td></td><td>center, L</td><td> $1 - x^2$ </td></tr><tr><td>&quot;c&quot;</td><td>Cosine</td><td>√</td><td></td><td></td><td>center, L, alpha</td><td>cos (x)</td></tr><tr><td>&quot;s&quot;</td><td>Sphere</td><td></td><td>√</td><td></td><td>center, R</td><td> $\sqrt{1 - x^2}$ </td></tr><tr><td>&quot;f&quot;</td><td>File</td><td>√</td><td>√</td><td></td><td>&quot;filename&quot;, &quot;x&quot;, &quot;P(x)&quot;, scale, offset</td><td>Tabulated</td></tr></table>

## 1.6.2 Delta function: "d", center

The delta function simply sets all values to the specified center.

"d" Delta function.

center Fixed value to be set.

The probability ? is given by:

$$
P = \left\{ \begin{array}{l l} \delta (x - \text { center }) & 1 \text { D   distribution   in } x \\ \frac {\delta (r - \text { center })}{2 \pi r} & \text { Cylindrical   distribution   in } r \\ \frac {\delta (\theta - \text { center })}{\sin (\theta)} & \text { Spherical   distribution   in } \theta \end{array} \right. \tag {1.15}
$$

where ?(?) denotes the Dirac delta function. No Hammersley prime number is consumed creating this distribution because all values are identical.

## 1.6.3 Uniform distribution: "u", center, L

The uniform distribution is independent on its variable in the interval: [center − 12 L, center + 12 L]

![](images/e66d5968036ba989baf294afe809ae29a6b90839ccab321ac201aaef64d3e299.jpg)

<details>
<summary>text_image</summary>

L
center
</details>

"u" Uniform distribution.

center Center of the distribution.

L Width of the distribution.

The probability ? is given by:

$$
P = \left\{ \begin{array}{c l} 1 / \mathbf {L} & \text { 1D   distribution   in } x \\ r / (\text { center } \mathbf {L}) & \text { Cylindrical   distribution   in } r \\ \frac {\sin (\theta)}{2 \sin (\text { center }) \sin \left(\frac {1}{2} \mathbf {L}\right)} & \text { Spherical   distribution   in } \theta \end{array} \right. \tag {1.16}
$$

in range [center − 12 L, center + 12 L] and 0 otherwise.

## 1.6.4 Gaussian distribution: "g", center, sigma, left, right

The Gaussian distribution models a truncated normal distribution in the interval:

[center − ? ∙ left, center + ? ∙ right]

![](images/8e598984239c1255cdde70be03d92275b8c1a5d86dd5892baa3848601faf0e8d.jpg)

<details>
<summary>text_image</summary>

σ
← σ
σ left center σ right
</details>

"g" Gaussian distribution.

center Center of the distribution.

sigma RMS width ? of the distribution.

left Left span of distribution relative to ?. A value of 10 effectively makes this parameter ∞. For cylindrical distributions this parameter must be set such that all radii are nonnegative, i.e. $\tt { 1 e f t 1 < }$ center/?.

right Right span of distribution relative to ?. A value of 10 effectively makes this parameter ∞.

The probability ? in the range [center − ? ∙ left, center + ? ∙ right] is given by

$$
P (x) = \frac {\sqrt {\frac {2}{\pi}} \exp \left(- \frac {(x - \text { center }) ^ {2}}{2 \sigma^ {2}}\right)}{\sigma \left(\operatorname{erf} \left(\frac {\text { left }}{\sqrt {2}}\right) + \operatorname{erf} \left(\frac {\text { right }}{\sqrt {2}}\right)\right)} \tag {1.17}
$$

for 1D distributions in x. For cylindrical distributions in r it is given by

$$
P (r) = \frac {r \exp \left(- \frac {(r - \mathbf {c e n t e r}) ^ {2}}{2 \sigma^ {2}}\right)}{\sigma^ {2} \left(\exp \left(- \frac {\mathbf {l e f t} ^ {2}}{2}\right) - \exp \left(- \frac {\mathbf {r i g h t} ^ {2}}{2}\right)\right) + \frac {\sqrt {2 \pi} \mathbf {c e n t e r} \sigma}{2} \left(\operatorname{erf} \left(\frac {\mathbf {l e f t}}{\sqrt {2}}\right) + \operatorname{erf} \left(\frac {\mathbf {r i g h t}}{\sqrt {2}}\right)\right)} [ 1. 1 8 ]
$$

where P is zero outside the given range.

## 1.6.5 Linear distribution: "l", center, L, hstart, hend

The linear distribution models a linearly increasing probability in the interval: $\begin{array} { r } { \left[ \mathsf { c e n t e r } - \frac { 1 } { 2 } \mathbb { L } , \mathsf { c e n t e r } + \frac { 1 } { 2 } \mathbb { L } \right] } \end{array}$

![](images/766a832fb855ac99cb55a16ef8d555cf65e80bf180c5a9a95c2d53c32eb3bd1a.jpg)

<details>
<summary>text_image</summary>

L
hstart
hend
center
</details>

"l" Linear distribution.

center Center of the distribution.

L Width of the distribution.

hstart Start value of the distribution at $\begin{array} { r } { x = \mathtt { c e n t e r } - \frac { 1 } { 2 } \mathtt { L } } \end{array}$

hend End value of the distribution at $\begin{array} { r } { x = \mathtt { c e n t e r } + \frac { 1 } { 2 } \mathtt { L } } \end{array}$

The probability ? is given by:

$$
P = \left\{ \begin{array}{l l} \frac {(2 x - 2 \mathsf {c e n t e r} + \mathsf {L}) \mathsf {h e n d} - (2 x - 2 \mathsf {c e n t e r} - \mathsf {L}) \mathsf {h s t a r t}}{\mathsf {L} ^ {2} (\mathsf {h e n d} + \mathsf {h s t a r t})} & \text {1D distribution in x} \\ \frac {6 r ((2 r - 2 \mathsf {c e n t e r} + \mathsf {L}) \mathsf {h e n d} - (2 r - 2 \mathsf {c e n t e r} - \mathsf {L}) \mathsf {h s t a r t})}{6 \mathsf {L} ^ {2} \mathsf {c e n t e r} (\mathsf {h e n d} + \mathsf {h s t a r t}) + \mathsf {L} ^ {3} (\mathsf {h e n d} - \mathsf {h s t a r t})} & \text {Cylindrical distribution in r} \end{array} \right. \tag {1.19}
$$

in range $\begin{array} { r } { [ \mathtt { c e n t e r - \frac { 1 } { 2 } L } , \ } \end{array}$ center $+ \textstyle { \frac { 1 } { 2 } } \mathbf { L } \big ]$ and 0 otherwise.

## 1.6.6 Quadratic distribution: "q", center, L

The quadratic distribution models a parabolic probability in the interval: [center $\begin{array} { r } { - \frac { 1 } { 2 } \bar { \bf L } , } \end{array}$ , center $+ \textstyle { \frac { 1 } { 2 } } \mathbf { L } \big ]$

![](images/93f63af1e5efcc9f3a6f60ab1ea0acd8184b7d0568ce4c4e814c02fb18b90c32.jpg)

<details>
<summary>text_image</summary>

L
center
</details>

"q" Quadratic (parabolic) distribution.

center Center of the distribution.

L Width of the distribution.

The probability ?(?) for 1D distributions is given by:

$$
P (x) = \frac {3}{2 \mathbf {L} ^ {3}} (\mathbf {L} ^ {2} - 4 (x - \text {center}) ^ {2}) \tag {1.20}
$$

in range [center $\begin{array} { r } { - \frac { 1 } { 2 } \mathbb { L } , } \end{array}$ center $+ \textstyle { \frac { 1 } { 2 } } \mathbf { L } \big ]$ and 0 otherwise.

## 1.6.7 Cosine distribution: "c", center, L, alpha

The cosine distribution models a cosine-shaped probability in the interval: $\begin{array} { r } { \left[ \mathsf { c e n t e r } - \frac { 1 } { 2 } \mathbb { L } , \mathsf { c e n t e r } + \frac { 1 } { 2 } \mathbb { L } \right] } \end{array}$

![](images/deaf9ad87f3dc71767cb59dd7f2a789d68287352828b8408f3aa90d8b177000f.jpg)

<details>
<summary>text_image</summary>

L
center
</details>

"c" Cosine distribution.

center Center of the distribution.

L Width of the distribution.

alpha Opening angle ? [rad] between 0 and 2? selecting which part of the cosine to use.

The probability ?(?) for 1D distributions is given by:

$$
P (x) = \frac {\cos \left(\frac {\alpha}{2}\right) - \cos \left(\frac {(x - \text {center}) \alpha}{\mathbf {L}}\right)}{\mathbf {L} \cos \left(\frac {\alpha}{2}\right) - \frac {2 \mathbf {L}}{\alpha} \sin \left(\frac {\alpha}{2}\right)} \tag {1.21}
$$

in range [center $\begin{array} { r } { - \frac { 1 } { 2 } \mathbb { L } , } \end{array}$ center $+ \textstyle { \frac { 1 } { 2 } } \mathbf { L } \big ]$ and 0 otherwise.

## 1.6.8 Sphere distribution: "s", center, R

The sphere distribution models a half-circle in the interval: [center − R, center + R].

![](images/88511ccb0097b157f7974595181cf35888ccca68a94ca315a4fde9cda4344895.jpg)

<details>
<summary>text_image</summary>

R
center
</details>

"s" Sphere (half circle) distribution.

center Center of the distribution, must be 0 in the current implementation.

R Radius of the distribution.

The probability ?(?) for cylindrical distributions is given by:

$$
P (r) = \frac {3 r}{\mathbf {R} ^ {2}} \sqrt {1 - \frac {r ^ {2}}{\mathbf {R} ^ {2}}} \tag {[1.22]}
$$

in the range 0 < r < R and 0 otherwise.

## 1.6.9 File distribution: "f","filename","x","P(x)", scale, offset

The file distribution reads a probability curve from a user-specified GDF file. This is particularly useful if the distribution can not be set by one of the built-in functions listed above.

![](images/7b932b2bcb4784de4df14ec9c28b78bda0c65d4e6b7a027f1e9ee5f7e7c14087.jpg)

<details>
<summary>text_image</summary>

P(x)
x
</details>

"f" File distribution.

"filename" Name of the GDF file containing the tabulated probability curve.

"x" Name of the array containing the x variables.

"P(x)" Name of the array containing the probability for each x value.

scale Scale for the x values. Typically 1.

offset Offset for the x values. Typically 0.

The probability distribution is interpolated linearly between the specified (x,Px) points on the probability curve. The x-coordinates are scaled by x·scale+offset to accommodate a parametric linear coordinate transform. If this is not desired, set scale to 1 and offset to 0.

The x array can be of arbitrary length, where all x values must be in ascending order. The probability P(x) array must be of equal length and negative probabilities are not allowed. It is the responsibility of the user to specify sufficient points to model the desired curve with sufficient accuracy.

The distribution is implemented for 1D distributions and cylindrical distributions.

The following example sets a triangular distribution between 4 and 8 for the initial z-coordinates. The first step is creating a GDF file containing the desired distribution. The easiest way to do so is to create an ASCII file containing the desired distribution dist.txt and subsequently convert this file to the GDF format. The latter can easily be done with the ASCI2GDF utility program in a batch file:

asci2gdf –o dist.gdf dist.txt

<table><tr><td>1.</td><td>z</td><td>Pz</td></tr><tr><td>2.</td><td>4</td><td>0</td></tr><tr><td>3.</td><td>5</td><td>1</td></tr><tr><td>4.</td><td>6</td><td>2</td></tr><tr><td>5.</td><td>7</td><td>1</td></tr><tr><td>6.</td><td>8</td><td>0</td></tr></table>

Listing 1-2: File dist.txt specifies a triangular distribution between z=4 and 8.

The produced dist.gdf can subsequently be used to set the desired distribution in a GPT inputfile:

setparticles("beam", ...) ;

setzdist("beam","f","dist.gdf","z","Pz",1,0) ;

## 1.6.10 Advanced syntax

To distribute a number of points along a given distribution f(x), first the cumulative distribution F(x) is defined by:

$$
\begin{array}{l} \mathrm{F} (x) \propto \int_ {x ^ {\prime} = - \infty} ^ {x} \mathrm{f} (x ^ {\prime}) d x ^ {\prime} \quad \text { For   1D   distributions } \\ \mathrm{F} (r) \propto \int_ {r ^ {\prime} = 0} ^ {r} \mathrm{f} (r ^ {\prime}) 2 \pi r d r ^ {\prime} \quad \text { For   cylindrical   distributions } \tag {1.23} \\ \mathrm{F} (\theta) \propto \int_ {\theta^ {\prime} = 0} ^ {\theta} \mathrm{f} \left(\theta^ {\prime}\right) \sin \left(\theta^ {\prime}\right) d \theta^ {\prime} \quad \text { For   spherical   distributions } \\ \end{array}
$$

In all cases, F is normalized by imposing F(∞) = 1. Statistically it can be shown that F–1 maps a homogeneous distribution in the interval between 0 and 1 to a distribution following f.

The default GPT approach is to apply $\mathrm { F } ^ { - 1 }$ to a Hammersley sequence between 0 and 1. This results in a quasirandom set of low discrepancy points, following the distribution f. Alternatively, $\mathrm { F } ^ { - 1 }$ can be applied to a number of points randomly distributed in the interval between 0 and 1. This results in a pseudorandom set of points, as can be obtained by prepending the distribution specifier with a tilde \~ in the GPT inputfile. These two options are shown in the top rows of Table 1-D, where a guassian distribution is approximated by 1000 points. Despite the low number of sample points, the Hammersley sequence results in a smooth histogram. The random distribution shows the actual fluctuations of 1000 randomly positioned particles.

Also shown in Table 1-D are three other methods to create a distribution. When a star \* is prepended to the distribution type, the distribution is created by applying $\mathrm { F } ^ { - 1 }$ to a randomized set of equidistant points. When a plus + respectively minus – sign is prepended to the distribution type, the same distribution is added in ascending respectively descending order. The latter two options result in either a monotonically rising or falling correspondence between the coordinate of interest and the particle number. The + order is identical to the first Hammersley sequence.

Table 1-D: Example of distribution modifiers.

<table><tr><td>10<img src="images/c09d048a5f73f390b678299a65ed7084f5e55afab766c2b08f0ec3823e8de376.jpg"/>z [m]</td><td><img src="images/5898b50866ebcffc3471e0cbbea3bc63dabeb10e1f093547346b53e2ec5c1e2f.jpg"/>z [m]</td><td>Specifier: h or noneExample:setzdist(&quot;beam&quot;,&quot;g&quot;,1,.5,3,3);Description: Hammersley order following a specified distribution.The 3rddsequence with prime base 5 is shown.</td></tr><tr><td>10<img src="images/3b0c15b6b72d3b1c61c3cf22373f08488fc4c89bc440952f134ab8605bd4e607.jpg"/>z [m]</td><td><img src="images/76e9ddea1695fcb30a83f8d11708b08218cab94b6207ea8dbbaa165ab7b168b2.jpg"/>z [m]</td><td>Specifier: ~Example:setzdist(&quot;beam&quot;,&quot;~g&quot;,1,.5,3,3);Description: Pseudorandom set of points following a specific distribution.</td></tr><tr><td>10<img src="images/c96e0ef9fec3efc09bbcbb92f7dd6cfb87556415c082115144df22c4b682f02f.jpg"/>z [m]</td><td><img src="images/150acbe007402fd6e39a940fd9c7b79b29973bd7b52dc1fcc2e234abb183aa64.jpg"/>z [m]</td><td>Specifier: *Example:setzdist(&quot;beam&quot;,&quot;*g&quot;,1,.5,3,3);Description: Random order of an optimized sequence of points following a specified distribution.</td></tr><tr><td>10<img src="images/0962e776eaa5395b7fe24ca43823f1631d1a69650d8501d67133478082754030.jpg"/>z [m]</td><td><img src="images/febb2c70e20eca3c753058d076863b334e8a37664ce94b4d5ee7c21204f31342.jpg"/>z [m]</td><td>Specifier: +Example:setzdist(&quot;beam&quot;,&quot;+g&quot;,1,.5,3,3);Description: Ascending order of an optimized sequence of points following a specified distribution.</td></tr><tr><td>10<img src="images/229f546dfac941fa3b92116bb84258b868cc466b880506b90c00cfaab55afbf4.jpg"/>z [m]</td><td><img src="images/2a7f8675f3884c4c3af418c1d2211c564ca1b5c384429eb1172cc97d63d89628.jpg"/>z [m]</td><td>Specifier: -Example:setzdist(&quot;beam&quot;,&quot;-g&quot;,1,.5,3,3);Description: Descending order of an optimized sequence of points following a specified distribution.</td></tr></table>

## 1.7 Equations of motion

The relativistic equations of motion of the individual macro-particles are solved by GPT. The position x and the momentum p = ??v are used as the coordinates of a particle. The equations of motion for particle i are given by:

$$
\begin{array}{l} \begin{array}{l} \frac {d \mathbf {p} _ {i}}{d t} = \mathbf {F} _ {i} \\ d \mathbf {x} _ {i} \end{array} \quad \mathbf {p} _ {i} c (1.24) \\ \frac {d \mathbf {x} _ {i}}{d t} = \mathbf {v} _ {i} = \frac {\mathbf {p} _ {i} c}{\sqrt {\mathbf {p} _ {i} ^ {2} + m _ {i} ^ {2} c ^ {2}}} (1.24) \\ \end{array}
$$

The force on particle i is calculated using:

$$
\mathbf {F} _ {i} = q \left(\mathbf {E} _ {i} + \mathbf {v} _ {i} \times \mathbf {B} _ {i}\right) \tag {1.25}
$$

These equations of motion can not be solved for each particle individually because, due to the spacecharge, the force on each particle depends on the position of all other particles. Therefore, we introduce the vector y(t) containing the six coordinates of all the particles as a function of time t. The equations of motion [1.24] can then be rewritten as:

$$
\frac {d \mathbf {y} (t)}{d t} = \mathbf {f} (t, \mathbf {y} (t)) \tag {1.26}
$$

where $\mathbf { f } ( t , \mathbf { y } ( t ) )$ is a combination of the equations [1.24] and [1.25] for every particle. The only boundary conditions are the initial particle coordinates at a specified time.

When additional differential equations are added, the variables are added to y(t) and the differential equations are added to f. The extra differential equations can be a function of all the particle coordinates, time and the variables of other differential equations. The boundary condition, the initial value of the variables, must be supplied for each value individually. Because GPT solves particles coordinates and extra variables simultaneously, the results are always self-consistent. The method used to solve [1.26] is described in the following section.

## 1.7.1 Spin tracking

When spin-tracking is enabled on the command-line, the following additional differential equation is solved for each particle i:

$$
\frac {d \mathbf {s} _ {i}}{d t} = \boldsymbol {\Omega} _ {i} \times \mathbf {s} _ {i} \tag {1.27}
$$

where

$$
\boldsymbol {\Omega} _ {i} = - \frac {q _ {i}}{m _ {i}} \left[ \left(a _ {i} + \frac {1}{\gamma_ {i}}\right) \mathbf {B} _ {i} - \frac {a _ {i} (\gamma_ {i} \boldsymbol {\beta} _ {i} \cdot \mathbf {B} _ {i})}{\gamma_ {i} + 1} \boldsymbol {\beta} _ {i} - \left(a _ {i} + \frac {1}{\gamma_ {i} + 1}\right) \frac {\boldsymbol {\beta} _ {i} \times \mathbf {E} _ {i}}{c} \right] \tag {1.28}
$$

This equation is known as the generalized Thomas-BMT equation derived in the Laboratory frame [2], where $\mathbf { \boldsymbol { s } } _ { i }$ is the particle spin coordinate, and $a _ { i } = g _ { i } / 2 - 1$ where $g _ { i }$ is the Landé $g _ { - }$ factor of the particle’s magnetic moment. Please note that these Landé g-values are typically positive, where the value for an electron is approximately given by: $g = 2 . 0 0 2 3 1 9 3 0 4 3 6 2 5 6$ .

When spin tracking is anabled, the spin g-factors must always be specified because it is an intrinsic property of the elementary particles analogously to mass and charge. This can be done using for example the setparticles or setfile elements. The g-factors cannot be omitted when spin tracking is anabled, neither can they be changed in a later stage.

Elementary particles have spin coordinates with unit length and this length will remain unity throughout the tracking process because the Thomas-BMT equations can only change the spin direction. The simplest mode of operation of GPT is therefore tracking particles with unit length spin coordinates, for example by initializing them in such a way or by normalizing them using setspinsdist. However, because GPT tracks macro-particles that potentially represent a large number of elementary particles it can be argued that a macro-particle itself can have an imperfect polarization. This additional degree of freedom can be expressed in terms of a spin length below unity. GPT-Spin supports this mode of operation, where the consequence is that users must be very careful to normalize the spin-coordinates if they do not want to make use of this additional feature.

## 1.8 Runge-Kutta

In this section we describe the method GPT uses to solve equation [1.26]. This method is known as fifth-order embedded Runge-Kutta with adaptive stepsize control. The algorithm is efficient and has the capability to specify the accuracy of the calculations. For a detailed description we refer to Numerical Recipes [3] but we will briefly explain the algorithm here.

Basically, the algorithm consists of a fifth-order Runge-Kutta step. It advances y(?) to y(? + ℎ) by performing the following steps:

$$
\begin{array}{l} \mathbf {k} _ {1} = h \mathbf {f} (t, \mathbf {y}) \\ \mathbf {k} _ {2} = h \mathbf {f} (t + a _ {2} h, \mathbf {y} + b _ {2 1} \mathbf {k} _ {1}) \\ \end{array}
$$

$$
\mathbf {k} _ {6} = h \mathbf {f} (t + a _ {6} h, \mathbf {y} + b _ {6 1} \mathbf {k} _ {1} + \dots + b _ {6 5} \mathbf {k} _ {5})
$$

$$
\mathbf {y} (t + h) = \mathbf {y} (t) + c _ {1} \mathbf {k} _ {1} + c _ {2} \mathbf {k} _ {2} + c _ {3} \mathbf {k} _ {3} + c _ {4} \mathbf {k} _ {4} + c _ {5} \mathbf {k} _ {5} + c _ {6} \mathbf {k} _ {6} + \mathcal {O} (h ^ {6})
$$

The values of the constants $^ { a , }$ b and c can be found in Table 1-E. To be able to monitor the accuracy of y(? + ℎ) each step is calculated again using an embedded fourth-order formula:

$$
\mathbf {y} ^ {*} (t + h) = \mathbf {y} (t) + c _ {1} ^ {*} \mathbf {k} _ {1} + c _ {2} ^ {*} \mathbf {k} _ {2} + c _ {3} ^ {*} \mathbf {k} _ {3} + c _ {4} ^ {*} \mathbf {k} _ {4} + c _ {5} ^ {*} \mathbf {k} _ {5} + c _ {6} ^ {*} \mathbf {k} _ {6} + \mathcal {O} (h ^ {5}) \tag {1.30}
$$

The error estimate ∆ is given by:

$$
\Delta \equiv \mathbf {y} (t + h) - \mathbf {y} ^ {*} (t + h) = \sum_ {i = 1} ^ {6} (c _ {i} - c _ {i} ^ {*}) \mathbf {k} _ {i} \tag {1.31}
$$

It is an indicator of the error made in the timestep. It is this difference that is kept to a specified degree of accuracy. Not too large, because this indicates an insufficient precision of the result. Not too small either, because a higher accuracy than needed is a waste of CPU time. Keeping the difference to the specified accuracy is done by adjusting the stepsize h.

∆ is a vector of all the coordinates of all the particles. The maximum absolute values for the position and momentum coordinates are defined as $x _ { \mathrm { m a x } }$ and ?? $\gamma \beta _ { \mathrm { m a x } }$ respectively. They are compared with $x _ { \mathrm { e r r } }$ and $\gamma \beta _ { \mathrm { e r r } } ,$ , set in the inputfile to define the desired accuracy. If spin tracking is enabled the maximum spin error and the desired spin accuracy, denoted as $S _ { \mathrm { m a x } }$ and $s _ { \mathrm { e r r } }$ respectively, are also taken into account.

The error indicator Λ is defined as the largest of the two, or three in case of spin tracking, ratios:

$$
\Lambda = \max \left(\frac {\gamma \beta_ {\max}}{\gamma \beta_ {\text {err}}}, \frac {x _ {\max}}{x _ {\text {err}}}, \left[ \frac {s _ {\max}}{s _ {\text {err}}} \right]\right) \tag {1.32}
$$

If $\Lambda > 1$ , thus $\gamma \beta _ { \mathrm { m a x } } > \gamma \beta _ { \mathrm { e r r } } \mathrm { o r } x _ { \mathrm { m a x } } > x _ { \mathrm { e r r } }$ , the step is not accepted and will be retried with:

$$
h _ {\text { new }} = \left\{ \begin{array}{l l} S \Lambda^ {\frac {1}{4}} h _ {\text { old }} & \text { if } S \Lambda^ {\frac {1}{4}} > 0. 1 0 \\ 0. 1 0 h _ {\text { old }} & \text { otherwise } \end{array} \right. \tag {1.33}
$$

where $h _ { \mathrm { n e w } }$ is chosen in such a way that for the next timestep Λ will approximately equal the safety parameter S. S is default set to 0.85. The timestep can decrease by no more than a factor of 10.

If $\Lambda \leq 1$ the step is accepted with y(t+h). The next timestep is performed with:

$$
h _ {\text { new }} = \left\{ \begin{array}{l l} S \Lambda^ {\frac {1}{5}} h _ {\text { old }} & \text { if } S \Lambda^ {\frac {1}{5}} <   5. 0 \\ 5 h _ {\text { old }} & \text { otherwise } \end{array} \right. \tag {1.34}
$$

This ensures that no more than a factor of 5 increase in the stepsize is possible.

Table 1-E: Cash-Karp constants for embedded Runge-Kutta method.

<table><tr><td>i</td><td>ai</td><td colspan="5">bij</td><td>ci</td><td>c* i</td></tr><tr><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td> $\frac{37}{378}$ </td><td> $\frac{2825}{27648}$ </td></tr><tr><td>2</td><td> $\frac{1}{5}$ </td><td> $\frac{1}{5}$ </td><td></td><td></td><td></td><td></td><td>0</td><td>0</td></tr><tr><td>3</td><td> $\frac{3}{10}$ </td><td> $\frac{3}{40}$ </td><td> $\frac{9}{40}$ </td><td></td><td></td><td></td><td> $\frac{250}{621}$ </td><td> $\frac{18575}{48384}$ </td></tr><tr><td>4</td><td> $\frac{3}{5}$ </td><td> $\frac{3}{10}$ </td><td> $-\frac{9}{10}$ </td><td> $\frac{6}{5}$ </td><td></td><td></td><td> $\frac{125}{594}$ </td><td> $\frac{13525}{55296}$ </td></tr><tr><td>5</td><td>1</td><td> $-\frac{11}{54}$ </td><td> $\frac{5}{2}$ </td><td> $-\frac{70}{27}$ </td><td> $\frac{35}{27}$ </td><td></td><td>0</td><td> $\frac{277}{14336}$ </td></tr><tr><td>6</td><td> $\frac{7}{8}$ </td><td> $\frac{1631}{55296}$ </td><td> $\frac{175}{512}$ </td><td> $\frac{575}{13824}$ </td><td> $\frac{44275}{110592}$ </td><td> $\frac{253}{4096}$ </td><td> $\frac{512}{1771}$ </td><td> $\frac{1}{4}$ </td></tr><tr><td colspan="2">j=</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td></td><td></td></tr></table>

## 1.9 Output

The output of GPT mainly consists of the position and normalized velocity coordinates of all the macro-particles and optionally the electromagnetic fields at the positions of the particles. The output is written in GPT Datafile Format, GDF, explained in detail in section 1.10. Three output mechanisms are currently implemented: Snapshot, Position and Field output.

The GPT code solves the differential equations of motion in time-domain. Consequently, the most efficient output mechanism is output at specific simulation times. This can be done with the snapshot keyword that writes the phase-space coordinates of all particles to the GPT outpfile at arbitrary simulation time. Because the snapshot keyword does not affect the stepsizes taken by the ODE solver it produces no overhead, apart from disk I/O, and it does not affect the overall accuracy. Its syntax is described in detail in section 4.3.11.

To obtain electromagnet field information, output can be generated with the tout keyword. This writes the electromagnetic fields at all particle positions to the outputfile. Internally, tout instructs the GPT ODE solver to decrease its stepsizes in such a way that the particle coordinates are calculated exactly at the specified times. The used algorithm looks ahead and starts to make small adjustments to the stepsizes ahead of the requested output time in order to end correctly. As a result, tout slows down the ODE solver. Furthermore, because stepsizes can be decreased but are never increased, tout increases the overall accuracy of the simulations. Relying on such a side-effect is not wise and we stongly suggest using the accuracy keyword to specify the overall simulation accuracy. For the exact syntax of the tout keyword please see reference section 4.3.15.

Position output can be requested using the screen keyword. The particle coordinates are recorded when they pass a specified non-destructive plane in 3D space. Any number of planes with any orientation can be specified. Starting from GPT version 3.10, the screen implementation in GPT is 'perfect' in the sense that the interpolation error is always smaller or equal compared to the tracking error. Screens need to buffer particle coordinates and involve high-order interpolations. Consequently, they are slower and more resource intensive compared to snapshots. For more information we refer to reference section 4.3.10.

The coordinates of all the particles and optionally the electromagnetic fields are written as individual arrays in the GPT outputfile. For example, x is an array of all the x-coordinates of all the particles. A description of the arrays written to the outputfile is given in Table 1-F.

Table 1-F: Description of the particle array columns in the GPT outputfile. The spin coordinates are only written to the outputfile when spin tracking is enabled.

<table><tr><td>Name</td><td>Snapshot</td><td>Screen</td><td>Tout</td><td>Description</td></tr><tr><td>ID</td><td>√</td><td>√</td><td>√</td><td>Particle identification numbers</td></tr><tr><td>x</td><td>√</td><td>√</td><td>√</td><td>x coordinate [m]</td></tr><tr><td>y</td><td>√</td><td>√</td><td>√</td><td>y coordinate [m]</td></tr><tr><td>z</td><td>√</td><td>√</td><td>√</td><td>z coordinate [m]</td></tr><tr><td>rxy</td><td>√</td><td>√</td><td>√</td><td>Distance to z-axis [m]</td></tr><tr><td>Bx</td><td>√</td><td>√</td><td>√</td><td>Normalized velocity βx</td></tr><tr><td>By</td><td>√</td><td>√</td><td>√</td><td>Normalized velocity βy</td></tr><tr><td>Bz</td><td>√</td><td>√</td><td>√</td><td>Normalized velocity βz</td></tr><tr><td>G</td><td>√</td><td>√</td><td>√</td><td>Lorentz factor γ</td></tr><tr><td>t</td><td></td><td>√</td><td></td><td>Time when particles cross the screen [s]</td></tr><tr><td>fEx</td><td></td><td></td><td>√</td><td>Ex field at the particle coordinates [V/m]</td></tr><tr><td>fEy</td><td></td><td></td><td>√</td><td>Ey field at the particle coordinates [V/m]</td></tr><tr><td>fEz</td><td></td><td></td><td>√</td><td>Ez field at the particle coordinates [V/m]</td></tr><tr><td>fBx</td><td></td><td></td><td>√</td><td>Bx field at the particle coordinates [T]</td></tr><tr><td>fBy</td><td></td><td></td><td>√</td><td>By field at the particle coordinates [T]</td></tr><tr><td>fBz</td><td></td><td></td><td>√</td><td>Bz field at the particle coordinates [T]</td></tr><tr><td>spinx</td><td>√</td><td>√</td><td>√</td><td>x-component of the spin vector</td></tr><tr><td>spiny</td><td>√</td><td>√</td><td>√</td><td>y-component of the spin vector</td></tr><tr><td>spinz</td><td>√</td><td>√</td><td>√</td><td>z-component of the spin vector</td></tr><tr><td>sping</td><td>√</td><td>√</td><td>√</td><td>Landé g-factor</td></tr></table>

Within a user element, the GPT kernel can be instructed to call a specified routine at every time output. Typically, this mechanism is used to write the parameters of custom differential equations in the outputfile, but it can also be very helpful for debugging purposes. For more information about this feature, we refer to the GPT Custom Elements documentation.

At the end of the simulation the variable cputime is written. It contains the CPU time, measured in seconds, between the previous and current time output. It can be used to track where most of the CPU time is spent. The variable cputime not listed in a time group is the total CPU time used by GPT.

How the outputfile is structured is explained in the next section.

## 1.10 GDF

The raw output of GPT consists of arrays containing the coordinates of the macro-particles and the electromagnetic fields. To efficiently accommodate additional output variables and parameter scans, the General Datafile Format (GDF) was developed. A GDF file consists of a number of GDF blocks, where every block contains binary data with a name. The x-coordinates of the particles for example are all written in a single block named x. Because all particle coordinates need to be written for every time output and every screen output, the GDF database is hierarchical. The blocks can be grouped together, where the groupname is itself a GDF block with name and data. For time output, the block name is time and the data is the simulation time itself. The GDF equivalent of such a structure is shown in Figure 1-5. Screen output is analogous, with block name position and the data the zcoordinate in the local coordinate system of the screen.

![](images/fea36d640e34c2dd9d92c6cb06a97568ecf4a03568b10fb143be7246c1b1271a.jpg)

<details>
<summary>text_image</summary>

time=1 ns
x={......} Bx={......} G={......}
y={......} By={......} etc={......}
z={......} Bz={......}
time=2 ns
x={......} Bx={......} G={......}
y={......} By={......} etc={......}
z={......} Bz={......}
</details>

Figure 1-5: GDF representation of the outputfile. The blocks represent a GDF-object and its data. The indentation represents the internal hierarchy.

Although studying particle coordinates at consecutive output times can be very useful, generally macroscopic quantities like bunchlength, emittance and standard deviations are needed as well. The GDFA program is written to extract such information directly from the GPT outputfile.

When the effect of any parameter needs to be studied, the Multiple Run (MR) facility can be used. MR instructs GPT to run with one varying parameter and creates one outputfile containing the results of all the simulations. Such an outputfile is schematically shown in Figure 1-6 where the effects of different settings for the variable phi are calculated.

![](images/1bb36b6ea5a51e4d10fb60c02bfa5f739f8188e12fedbe270605545b554eb9c5.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  A["time=1 ns"] --> B["phi=1 mrad"]
  C["time=2 ns"] --> D["Particles"]
  E["time=5 ns"] --> F["Particles"]
  B --> G["phi=2 mrad"]
  D --> H["Particles"]
  F --> I["Particles"]
  G --> J["...."]
  H --> K["...."]
  I --> L["..."]
  J --> M["phi=5 mrad"]
  K --> N["Particles"]
  L --> O["Particles"]
  M --> P["Particles"]
  Q["Particles"] --> R["..."]
  S["Particles"] --> T["..."]
  U["Particles"] --> V["..."]
```
</details>

Figure 1-6: MR Output when multiple time output is written for various settings of the parameter phi.

GDFA needs extra information before such a file can be processed. When for example the average z-coordinate versus the standard z deviation, a measure for bunch length, need to be studied, there are two possibilities.

1. For every value of phi: Calculate average z and bunchlength. Every point is calculated at a different time.  
2. For every time: Calculate average z and bunchlength. Every point is calculated for a different setting of phi. One option is not arguably better than/preferable over the other, as depends on what needs to be studied. Therefore GDFA needs an additional parameter, which is named group\_by. This parameters pecifies which level of hierarchy collapses. The first of the two options mentioned above groups by time, the second groups by phi. The group\_by parameter itself is always output as an array in the produced outputfile.

For a complete description of all the GDF programs we refer to chapter 3. Table 1-E lists the description of the names in the GPT outputfile

## 1.11 Collector design

GPT can be used for the design of collectors and other beam-line elements in which scattering on the surface has to be considered. The main difference between collector design and normal beam-line simulations is found in the fact that scattered particles, generated when a particle hits a surface, play an important role.

The scattering process is modeled as two separate steps in GPT:

Boundary elements calculate if, where and at what angle a particle hits a surface. Many basic surfaces like plates, cones, spheres, pipes, irises and toruses are built into GPT and custom shapes can be defined when needed.  
The physical properties of the surface material are defined by a scatter element. When a hit is detected, the corresponding scatter element removes the incident particle and optionally creates one or more new scattered particles with an energy and angle distribution as function of the incident energy and angle.

The separation between boundary elements and scatter elements allows the user to apply any material to any boundary.

The GPT kernel stores all raw scatter statistics to the GPT outputfile for subsequent analysis. The position, energy, charge and angle of incidence of both the incoming and scattered particle are recorded. For the design of a collector consisting of several plates, the FISHFILE program described in section 3.5 reads the raw scatter statistics and writes the statistics per collector plate. The electrostatic field inside the collector is typically calculated by Superfish and imported in GPT as a 2D field-map. To keep the GPT inputfile and the Superfish file consistent, it is possible to generate the boundary description required in the GPT inputfile automatically from the Superfish file.

## 1.11.1 Boundary elements

GPT boundary elements, like a hollow pipe or sphere, calculate 2D surfaces in 3D space. They determine if a particle trajectory crosses the boundary and, if so, calculate the intersection point, angle of incidence and interpolated momentum. The applied scatter model, as described in section 1.11.2, determines the fate of the incident particle. Typically it is removed and optionally (back) scattered particles are generated.

A 2D boundary in 3D space can be defined by:

$$
f (x, y, z) = 0 \tag {1.35}
$$

For example, the boundary of a hollow sphere with radius r is:

$$
f (x, y, z) = x ^ {2} + y ^ {2} + z ^ {2} - r ^ {2} = 0 \tag {1.36}
$$

All boundary elements implemented in GPT and their corresponding boundary equation are listed in section 4.9. The cone, iris, pipe, sphere and torus elements are used to model cylindrically symmetric geometries. The plate element can be used to model asymmetric geometries.

To detect if a particle trajectory crosses a boundary, the trajectory is first approximated by straight line segments between consecutive successful Runge-Kutta steps. As an optimization, the bounding-boxes of all elements are first used to determine if a line segment makes any chance of crossing the boundary. For example, a line segment running from $\left( \mathbf { x } _ { 1 } , \mathbf { y } _ { 1 } , \mathbf { z } _ { 1 } \right)$ to $\left( { \bf X } _ { 2 } , { \bf y } _ { 2 } , { \bf Z } _ { 2 } \right)$ with positive $\mathbf { Z } _ { 1 }$ and positive $\mathbf { Z } _ { 2 }$ can never intersect with a plate at ${ \boldsymbol { z } } { = } 0$ and a line with $\mathbf { \boldsymbol { X } } _ { 1 } > R$ and $\mathbf { \boldsymbol { X } } _ { 2 } { \ > } R$ can never intersect with a pipe with radius R. If the bounding-box tests does not rule out an intersection, the line segment is parameterized to a single variable ?:

$$
\mathbf {P} (\lambda) = \left( \begin{array}{l} x _ {1} + \lambda \Delta x \\ y _ {1} + \lambda \Delta y \\ z _ {1} + \lambda \Delta z \end{array} \right) \tag {1.37}
$$

where $\Delta = ( x _ { 2 } - x _ { 1 } , y _ { 2 } - y _ { 1 } , z _ { 2 } - z _ { 1 } )$ . To stay between the start- and endpoint of the line segments, ? must always be between 0 and 1. Solving the intersection point P(?) is identical to solving ? from:

$$
f (\mathbf {P} (\lambda)) = 0 \text {   where   } 0 <   \lambda <   1 \tag {1.38}
$$

In the case of a sphere, this yields the following second-order equation:

$$
a \lambda^ {2} + b \lambda + c = 0 \tag {1.39}
$$

where

$$
a = \Delta x ^ {2} + \Delta y ^ {2} + \Delta z ^ {2}
$$

$$
b = 2 \left(\Delta x x _ {1} + \Delta y y _ {1} + \Delta z z _ {1}\right) \tag {1.40}
$$

$$
c = x _ {1} ^ {2} + y _ {1} ^ {2} + z _ {1} ^ {2} - r ^ {2}
$$

We could have expected the boundary test for a sphere to be a second-order equation because a line and a hollow sphere can have a maximum of two intersections. Using the same argument, testing a plate intersection results in a first-order expression and a torus intersection test requires solving a fourth-order equation.

When more boundaries are present, they must all be tested. When more boundaries are crossed, the boundary with the smallest positive ? is the nearest and the one actually hit. When the intersection point of the nearest boundary is calculated, the surface normal n at the intersection point P is determined using the gradient of f:

$$
\mathbf {n} (x, y, z) = \nabla f \tag {1.41}
$$

When the surface normal is known, the angle of incidence ? is given by:

$$
\alpha = \cos^ {- 1} \left(\frac {\mathbf {n} \cdot \boldsymbol {\Delta}}{| \mathbf {n} | | \boldsymbol {\Delta} |}\right) \tag {1.42}
$$

## 1.11.2 Scatter elements

Whenever a boundary element detects a particle hitting its surface, the corresponding scatter element is called into action. This element defines the physical properties of the surface material. It is responsible for removing the incident particle and optionally generating one or more scattered particles. Just like regular GPT elements, a scatter element can have one or more parameters allowing a broader range of materials to be modeled using the same element.

Apart from removing the incident particles and optionally generating one or more scattered particles, scatter elements also write detailed information of every particle-boundary intersection to the GPT outputfile. These ‘hits’ are recorded for direct plotting, or for further analysis with the FISHFILE program described in section 3.5. Table 1-G gives the scatter arrays written in the GPT outputfile.

Table 1-G: Description of the scatter arrays in the GPT outputfile.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>scat_x</td><td>Array of the x coordinates of the ‘hits’ [m]</td></tr><tr><td>scat_y</td><td>Array of the y coordinates of the ‘hits’ [m]</td></tr><tr><td>scat_z</td><td>Array of the z coordinates of the ‘hits’ [m]</td></tr><tr><td>scat_Qin</td><td>Corresponding total charge of incident particle [C]</td></tr><tr><td>scat_Qout</td><td>Corresponding total charge of scattered particle(s) [C]</td></tr><tr><td>scat_Qnet</td><td>scat_Qin-scat_Qout</td></tr><tr><td>scat_Ein</td><td>Corresponding total kinetic energy of incident particle [J]</td></tr><tr><td>scat_Eout</td><td>Corresponding total kinetic energy of scattered particle (s) [J]</td></tr><tr><td>scat_Enet</td><td>scat_Ein-scat_Eout</td></tr><tr><td>scat_inp</td><td>Cos(angle of incidence)</td></tr></table>

The simplest GPT scatter element is forwardscatter, described in section 4.9.1. It scatters a particle in the forward direction with user-defined probability P. A reflected macro-particle is generated with the same energy as the incident particle in the forward direction. The new number of elementary particles this macro-particle represents is P\*N, where N is the number of elementary particles represented by the incident particle. When P\*N is smaller than a user-defined threshhold the new particle is not created to avoid the simulation running forever. A more realistic scatter element for a copper surface is described in section 4.9.2.

## 1.12 Automatic solving

Typical use of GPT is to use MR to scan a variable and use GDFA to aggregate the result. This allows plots of for example spotsize versus lens strength to be obtained fully automatically. The GDFsolve program goes one step further: It can for example automatically find the current that you need to get a desired spotsize. GDFMGO (Multiobjective Global Optimization) can do the same thing, but it can also show you tradeoffs between conflicting objectives such as spotsize and pulse-duration.

Both GDFsolve and GDFMGO are multi-dimensional solvers that can be used as a ’driver-programs’ for GPT simulations: Any number of variables in the GPT inputfile can be varied, and both GDFsolve and GDFMGO allow a non-equal number of variables and constraints as well as external boundary conditions for all variables. The objectives are all calculated by standard GDFA data-analysis, allowing both built-in and custom GDFA programs to be used.

To understand how to use these solvers we first need to distinguish between three different use cases. They are summarized below, where f(x) implies a GPT run with variables x1…xN.

<table><tr><td>Use case</td><td>Program</td><td>Description</td><td>Algorithm</td></tr><tr><td>Find multi-dimensional root with multiple objectives</td><td>GDFsolve</td><td>Solve x given f(x)=aSolve x given f(x)=a, g(x)=b, ...</td><td>Newton-Raphson</td></tr><tr><td>Find nearest minimum with multiple objectives</td><td>GDFsolve</td><td>Find x that minimizes f(x)Find x that minimizes a·f(x) + b·g(x) + ...</td><td>Powell</td></tr><tr><td>Find global minimum with multiple objectives</td><td>GDFMGO</td><td>Find x that minimizes f(x)Find tradeoff between f(x) and g(x)</td><td>Genetic evolution</td></tr></table>

GDFsolve, either used as a root-finder or as optimizer, assumes that the target objective(s) are smooth with respect to the variables. The program starts from a single point in variable space and calculates the derivate(s) by one ore more extra function evaluation at a fixed but finite distance away from the selected point. These derivatives are subsequently used to create a better initial estimate and the process is repeated until convergence. GDFMGO on the other hand does not make any assumptions about how the objectives relate to the variables. It does not start with a single point in variable space, but with a population of such points. The objectives are calculated for all these points, and the best ones are genetically combined to improve the population as a whole.

In theory GDFMGO is the best algorithm. It can solve, optimize, and it is not very sensitive to local minima. In practice however we need to take into account that GDFMGO is intrinsically slow. Although there is an MPI version that can launch thousands of GPT runs simultaneously, typically a few hundred iterations are needed before convergence. Consequently, wall-clock time is, even with a supercomputer at your disposal, at least the time it takes to run hundreds of GPT runs. GDFsolve on the other hand can be much faster, especially when used as rootfinder. The underlying Newton-Raphson algorithm doubles the number of significant digits at each iteration and given a good starting position it is possible to find roots in just a few iterations.

Our advice is to first try to cast a problem into a form that is suitable for the root-finder and provide good starting position(s) for the variable(s). In that case GDFsolve will be the fastest method.

For the optimization of a single objective, one should take into account that numerically calculating a derivative is sensitive to noise. Where the root-finder only needs the first derivative, the optimizer needs the second derivative to find the optimum. This makes it difficult to select the correct distance in variable space: On the one hand the stepsize should be rather large to prevent numerical noise, while on the other hand it should be quite small to get good accuracy. Finding the right balance can be tricky, but as long as the global optimization properties of GDFMGO are not needed using GDFsolve is recommended.

For the optimization of multiple objectives, we recommend the use of GDFMGO. It has been specifically designed to handle that case, and the result is a plot giving the tradeoff between the objectives known as the Pareto front. This gives much more information about the underlying problem than the single output of GDFsolve, and it is an ideal tool for decision making.

The following sections describe the internal algorithms of GDFsolve and GDFMGO. More practical information can be found in tutorial section 2.4 and reference sections 3.14 and 3.14 respectively.

## 1.12.1 Using GDFsolve as root finder

GDFsolve used as root finder tries to find a simultaneous solution to the following set of non-linear equations:

$$
f _ {1} (x _ {1}, x _ {2}, \ldots) - f t _ {1} = 0
$$

$$
f _ {2} (x _ {1}, x _ {2}, \dots) - f t _ {2} = 0 \tag {1.43}
$$

Or in vector notation:

$$
\mathbf {f} (\mathbf {x}) - \mathbf {f t} = 0 \tag {1.44}
$$

The very simple vector notation in [1.44] is misleading because the components of f can represent completely unrelated physical quantities. Solving them simultaneously is in general a very difficult problem.

When the dimensions of f and x are equal, a relatively simple solution can be obtained by writing a multidimensional Taylor-series expansion of f around a start value x0:

$$
\mathbf {f} (\mathbf {x}) \approx \mathbf {f} (\mathbf {x} _ {0}) + \frac {d \mathbf {f}}{d \mathbf {x}} \bigg | _ {\mathbf {x} _ {0}} (\mathbf {x} - \mathbf {x} _ {0}) \tag {1.45}
$$

Subsequent solving of [1.45] provides a first order estimate for a new trial ${ \bf X } _ { \mathrm { n + l } }$ based on previous guess $\mathbf { X } _ { \mathrm { n } } \dot { . }$

$$
\mathbf {x} _ {n + 1} = \mathbf {x} _ {n} + \mathbf {M} ^ {- 1} (\mathbf {f t} - \mathbf {f} (\mathbf {x} _ {\mathrm{n}})) \text {where} M _ {i j} = \frac {d f _ {i}}{d x _ {j}} \tag {1.46}
$$

Iterating the above procedure is known as multidimensional Newton-Raphson and works very well in the vicinity of a root. As shown in Figure 1-7, the derivative of the function is extrapolated to produce the next trial. Sufficiently near a root convergence is quadratic, i.e. the number of significant digits in x doubles at each step.

![](images/a2cbe39c5e705f8c1b6d64466a4a1c06cdd2f793e23067621eec11c455fe51dd.jpg)

<details>
<summary>natural_image</summary>

Two abstract geometric diagrams: one showing a curve with arrows and a horizontal line, the other showing a grid of curved lines intersecting at a point (no text or symbols)
</details>

Figure 1-7: Typical Newton-Raphson iteration sequence in one and two dimensions.

There are however a number of problems with this approach:

Typical variables x can have very different scaling. When one column in M denotes total bunch charge in [C] while the next is beam energy in [eV], inverting that matrix can result in unacceptable truncation errors.  
When the Jacobian matrix M can not be evaluated directly, it must be estimated numerically by a finite difference approach $M _ { i j } \approx \Delta f _ { i } / \Delta x _ { j }$ . This not only reduces the order of convergence, but also imposes a new question: How large should ∆? be chosen?  
There are a large number of situations where basic Newton-Raphson sends the solution to outer space in the first iterations or where the method does not converge at all.  
Not all matrices M can be inverted. This is obvious when the number of variables and the number of constraints are not equal. But the same problem arises when one variable does not have any effect on f, or when one constraint is not affected by changing any x.  
Almost all variables are bounded by external constraints. For example, variables can be limited by specifications of existing hardware, budget restrictions or the location of other beam line components.  
The number of function evaluations required to obtain M is equal to the number of free parameters. This is very costly in terms of CPU time because every function evaluation neads a complete GPT run.

The following sections present solution(s) used to approach these problems.

## 1.12.1.1 Scaling and initial stepsizes

To avoid truncation error problems when the matrix df/dx is inverted, it is made dimensionless by dividing both f and x by a typical set of scale-factors: df and dx respectively. The user can specify the appropriate scaling as a constant value, a relative fraction or both. The total scaling is given by the vector length:

$$
d f _ {i} = \sqrt {d f \mathrm{abs} _ {i} ^ {2} + (f \cdot d f \mathrm{rel} _ {i}) ^ {2}}
$$

$$
d x _ {i} = \pm \sqrt {d x \mathrm{abs} _ {i} ^ {2} + (x \cdot d x \mathrm{rel} _ {i}) ^ {2}} \tag {1.47}
$$

The sign for the steps in x is determined by the external boundary conditions, as explained in section 1.12.1.4.

Although it is possible to automatically detect appropriate scaling, this will always result in more function evaluations. Especially because f can be a numerically noisy function depending on the number of particles and accuracy settings of the corresponding GPT run, we have decided not to implement dynamic scaling.

To simplify the equations we directly subtract the target value ft from f such that the new function F must be zero at the solution. As a convention, both the scaled dimensionless function components F and the dimensionless variables X are written in uppercase. Now that the variables are properly scaled, the first step to obtain derivative information M can be chosen simply as Δ? = 1. This leads us to the following new set of equations:

$$
\mathbf {F} (\mathbf {x}) = (\mathbf {f} (\mathbf {x}) - \mathbf {f t}) / \mathbf {d f}
$$

$$
\mathbf {X} = \mathbf {x} / \mathbf {d x}
$$

$$
\mathbf {M} = \Delta \mathbf {F} / \Delta \mathbf {X} = \mathbf {F} (\mathbf {x} _ {N} + \mathbf {d x}) - \mathbf {F} (\mathbf {x} _ {N}) \tag {1.48}
$$

$$
\mathbf {x} _ {N + 1} = \mathbf {x} _ {N} - (\mathbf {M}) ^ {- 1} \mathbf {F} (\mathbf {x} _ {0}) \mathbf {d x}
$$

The scaling dx is a crucial parameter because it is directly related to the stepsize in the determination of M. It is our experience that almost all problems with GDFsolve are related to an incorrect scaling of the variables. Figure 1-8 shows a typical too small, good and too large dx. A too small dx is smaller than the simulation noise on the constraints. A too large dx sends the constraints into a non-linear regime. When no correct scaling can be found, the tracing accuracy of GPT must be increased or more particles must be added to the simulation.

![](images/9e900fc57acc0ee9d30abc28ae7b6877ac084daf181692a42529638842f11380.jpg)  
Figure 1-8: Too small, good and too large dx.

## 1.12.1.2 Backtracking

One of the problems with the proposed scheme is that it can send a solution to outer space when the first estimate of x is not sufficiently near a root in F. A related problem can occur when the sequence simply does not converge. As shown in Figure 1-9 a very small difference in start position for x can change a convergent solution into a cyclic or even divergent scheme.

To solve these convergence problems, we first have to detect that the algorithm is not working. Because F is scaled, its vector length can be used as convergence indicator:

$$
\left| F \left(x _ {n + 1}\right) \geq (1 - \alpha) F \left(x _ {n}\right) \right| \tag {1.49}
$$

When [1.49] is not satisfied with sufficiently small ? , convergence problems may occur. A typical convergence factor ? is a few percent. Not meeting [1.49] usually indicates that the used step is too large. In that case the stepsize is reduced by a factor of 2, for three iterations if necessary, in an attempt to find a smaller F. If this fails, GDFsolve is unable to find a solution and terminates.

## 1.12.1.3 Singular Value Decomposition

Matrix inversion of the Jacobian M is numerically a dangerous process. Because the CPU time in all practical applications is dominated by the evaluation of F, it is in our opinion better to use Singular Value Decomposition (SVD). A full treatment of the method is beyond our scope here, but basically the method is as follows:

![](images/0eca17af93bc0a70726cd9f35fce477544852d4ab71f560e9865b30edccf0147.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  A["Top Wave"] --> B["Reflection Path"]
  B --> C["Reflection Path"]
  C --> D["Reflection Path"]
  D --> E["Reflection Path"]
  E --> F["Reflection Path"]
  F --> G["Reflection Path"]
  G --> H["Reflection Path"]
  H --> I["Reflection Path"]
  I --> J["Reflection Path"]
  J --> K["Reflection Path"]
  K --> L["Reflection Path"]
  L --> M["Reflection Path"]
  M --> N["Reflection Path"]
  N --> O["Reflection Path"]
  O --> P["Reflection Path"]
  P --> Q["Reflection Path"]
  Q --> R["Reflection Path"]
  R --> S["Reflection Path"]
  S --> T["Reflection Path"]
  T --> U["Reflection Path"]
  U --> V["Reflection Path"]
  V --> W["Reflection Path"]
  W --> X["Reflection Path"]
  X --> Y["Reflection Path"]
  Y --> Z["Reflection Path"]
```
</details>

Figure 1-9: Convergent, cyclic and divergent iterations.

The matrix M is written as the product of three matrices2 :

$$
\mathbf {M} = \mathbf {U} \cdot \operatorname{diag} (w _ {1}, w _ {2}, \dots) \cdot \mathbf {V} ^ {T} \tag {1.50}
$$

where the columns of both U and V are orthonormal. For our application the columns of V define an orthonormal set of directions of the variables Xi and the columns of U define the corresponding change in the constraints Fi. The diagonal matrix containing wi, the singular values, defines the scaling between these two.

Once the Singular Value Decomposition is calculated, inverting M is simple:

$$
\mathbf {M} ^ {- 1} = \mathbf {V} \cdot \operatorname{diag} (1 / w _ {1}, 1 / w _ {2}, \dots) \cdot \mathbf {U} ^ {T} \tag {1.51}
$$

Numerically you run into trouble when one or more of the wi’s is much smaller than the others. A relatively small wj indicates a change in X that does not affect F. So if you want to change F in that direction, you need a very large change in X. Typically, such giant steps lead you away from the solution rather than put you on top of it. Therefore the pragmatic approach is simple: Because you can not change F in the direction of a small wi, do not try. Numerically, this means that in the inversion process all 1/wi must be set to zero when wi is sufficiently small.

When M is not square, the matrix U is not square either, but all observations still apply. In other words, the number of variables and constraints does not need to be equal. Thus we can use more variables, or even more constraints when desired.

Summarizing the advantages of SVD over matrix inversion:

When M is ill conditioned, one or more wi’s are very small, F is very insensitive to one or more directions in X. Instead of sending the solution to near infinity, these directions can be ignored by setting the corresponding singular values to zero in the inversion process.  
When X has more dimensions than F, the matrix M is under-conditioned. This results in a nullspace of M where a change in X does not affect F. The new trial value for X will not move in the nullspace.  
When F has more dimensions than X the matrix M is over-conditioned. The new trial value for X is fitted in a least-squares sense in an attempt to solve for too many constrains.

One question remains: How small can wi be before that direction must be ignored? This depends on correct scaling between the variables x and X and between the constraints f and F. Furthermore, it depends on the accuracy of the underlying GPT simulation. Finally, it depends on the machine precision but this is never a real concern for doubleprecision calculations. Specific situation-dependent experience is needed, but it appears that the method is not particularly sensitive: A typical range between $1 0 ^ { - 2 }$ and $1 0 ^ { - 6 }$ compared to the maximum wi can be used as criteria for smallness.

## 1.12.1.4 External boundary conditions

In many design scenario’s, the variables $x _ { \mathrm { j } }$ can not be chosen freely. They are restricted to boundary conditions such as the location of other beam-line components. In our implementation all variables are bounded by a minimum and maximum value, forming a hypercube of free space.

When a new trial value ${ \bf X } _ { \mathrm { n + l } }$ lies outside the hypercube, an attempt is made to move it inside by changing ${ \bf X } _ { \mathrm { n + l } }$ in the nullspace of M. This corresponds to a move for any ? of the form:

$$
\mathbf {x} \leftarrow \mathbf {x} + \mathbf {V} ^ {\prime} \cdot \boldsymbol {\lambda} \tag {1.52}
$$

where only the columns of V corresponding to small wi are used in $\nabla ^ { \prime } .$

The additional unknown vector ? can be solved from: ?? $\bf \Pi = x + \bf V ^ { \prime \prime } \cdot \boldsymbol { \lambda }$ where $\boldsymbol { \mathrm { V } } "$ contains only the rows of $\mathbf { \nabla } \cdot \mathbf { V ^ { \prime } }$ corresponding to the component of x that must be moved into the boundary hypercube, given by a corresponding xb. A unique solution for ? exists when there is an equal number of dimensions in the nullspace of M as there are unsatisfied boundary conditions. This process is illustrated in Figure 1-10 where nullspace of M is used to solve a boundary condition.

![](images/a07c271be5d7a5ce7b39fe19199c781f58a44a40e5ab265e2e00d325fbba2414.jpg)

<details>
<summary>natural_image</summary>

Pure geometric lines and arrows without any text, numbers, or symbols
</details>

Figure 1-10: A boundary condition is solved by moving the new estimate in the nullspace of M.

Solving for one boundary condition might sometimes trigger a new boundary condition. Therefore, the complete boundary-solving process must be iterated until all boundary conditions are satisfied, or until no boundary condition can be solved anymore. Because the dimensions of the nullspace and the number of boundary conditions are not always equal, SVD is used again to solve for ?. This does not necessarily satisfy all boundary conditions, and they sometimes need to be enforced with a warning message as a result.

When a parameter is near the maximum of a boundary condition, the step to obtain the derivative information may violate the boundary condition. In that case, a negative step will be used.

## 1.12.1.5 Broydens method

Obtaining the Jacobian M requires as many function evaluations, complete GPT runs, as free parameters. This is expensive in terms of CPU time. However, it is possible to use the function information from the previously successful step to make an estimate of M without any additional function evaluations. This requires only one Jacobian to be calculated in the first step to start the process. The update method according to Broyden [3] is given by:

$$
\mathbf {M} _ {N + 1} \approx \mathbf {M} _ {N} + \frac {\left(\delta \mathbf {F} _ {i} - \mathbf {M} _ {i} \cdot \delta \mathbf {X} _ {i}\right) \otimes \delta \mathbf {X} _ {i}}{\delta \mathbf {X} _ {i} \cdot \delta \mathbf {X} _ {i}} \tag {1.53}
$$

where δ? is the difference in F in a step with size δ?.

The method might fail to produce a good representation of the actual Jacobian. In that case, the backtracking algorithm will not find a solution and GDFsolve must reinitialize M by calculating a full Jacobian. Especially when there is no solution to be found, Broydens Method can increase the number of function evaluations significantly. Furthermore, the method is not advisable when the number of variables is larger than the number of constraints. The algorithm can be switched on and off as required.

## 1.12.2 Using GDFsolve as optimizer

GDFsolve as optimizer tries to find the minimum of any function g(x) by varying all components of x. The used algorithm is Powell and described in [3]. Our implementation is very close to [3] with the following modifications: Function evaluations with identical parameters are not repeated, one-dimensional optimization properly generalizes to a single-line minimization and relative termination detection is changed to an absolute value. Qualitatively, the algorithm is as follows:

The first steps find the minimum in the direction of the first component of x. Starting from there, the second component of x is varied until a minimum is found. This process is repeated as many times as there are dimensions in x. To improve the efficiency of the algorithm, the average direction resulting from these iterations is also used as minimization direction, replacing the direction of the largest function decrease. The complete process is iterated until a stable solution is found.

The line-minimization routine takes larger and larger steps downhill until a minimum is bracketed. That is three points where the middle point has the lowest function value. Then the actual minimum is found by either parabolic interpolation or golden section search.

## 1.12.2.1 Required number of iterations

Any smooth function g can be approximated as a second-order Taylor series around x0 by:

$$
f (\mathbf {x}) \approx \mathbf {f} (\mathbf {x} _ {0}) + \frac {d g}{d \mathbf {x}} \bigg | _ {\mathbf {x} _ {0}} (\mathbf {x} - \mathbf {x} _ {0}) + \frac {1}{2} (\mathbf {x} - \mathbf {x} _ {0}) \mathbf {H} (\mathbf {x} _ {0}) (\mathbf {x} - \mathbf {x} _ {0}) \tag {[1.54]}
$$

where the components of the Hessian matrix H are defined as:

$$
H _ {i j} \left(\mathbf {x} _ {0}\right) = \frac {d ^ {2} g}{d x _ {i} x _ {j}} \Bigg | _ {\mathbf {x} _ {0}} \tag {1.55}
$$

Solving for an extremum in g yields:

$$
\mathbf {x} = \mathbf {x} _ {0} - \mathbf {H} ^ {- 1} (\mathbf {x} _ {0}) \cdot \frac {d g}{d \mathbf {x}} \bigg | _ {\mathbf {x} _ {0}} \tag {1.56}
$$

Because solving x requires knowledge of all components of H, at least N2 functions evaluations are required to find a minimum. Compared to the N evaluations required to find a root, optimization typically takes much more iterations than root-finding.

## 1.12.2.2 Optimizing more functions simultaneously

In real life one typically wants to have it all. For example both the best emittance and the shortest bunch-length. This is not possible with any single-valued g as required by GDFsolve. Some tradeoff must be made between the two separate functions. Using GDFsolve this is accomplished by using individual weight factors mi for a number of independent functions gi to optimize. Making use of the same scaling dfi as defined in [1.47], the total g to minimize is then given by:

$$
g = \sum_ {i} m _ {i} \frac {g _ {i}}{d f _ {i}} \tag {1.57}
$$

As expected, a negative weight factor automatically maximizes the corresponding component. Please note that if this tradeoff is not a priori known GDFsolve cannot be used. In that case, the multi-objective solver GDFMGO must be used.

## 1.12.2.3 Additional constraints

Apart from wanting to optimize a function, ideally a number of additional constraints must be met. For example: Make sure that “all charge must come through”. To accomplish this, the scaled mismatch between the constraints and the function value is added as penalty to g.

$$
g = \sum_ {i} m _ {i} \frac {g _ {i}}{d f _ {i}} + \sqrt {\sum_ {i} \left(\frac {f _ {i} - f t _ {i}}{d f _ {i}}\right) ^ {2}} \tag {1.58}
$$

We realize that this does not result in the most elegant algorithm for a number of reasons: Depending on the scaling the constraints will be met or not. And perhaps even worse, improper scaling of the constraints can move the location of the found optimum off the actual solution. The reason we choose this algorithm is that with proper scaling the method is very fast because it does not require any additional function evaluations. When robust constraint handling is required, the slower GDFMGO program is most likely a better choice.

## 1.12.2.4 Boundary conditions

Just as with the root finder, not all parameters xi can be chosen freely. Space restrictions or budget reasons can impose maximum possible values. All variables are bounded again by a minimum and maximum value, forming a hypercube of free space.

## 1.12.3 GDFMGO

GDFMGO is a multi-objective global optimizer. Its internal algorithm evolves a population of candidate solutions towards the so-called Pareto-front. This front is defined as the set of points where it is impossible to improve one objective without making at least one other objective worse. The final result is a set of points equally spaced at or near the Pareto front, where each point is fully optimized in all its variables.

The Pareto front samples, for the given objectives, the optimal combination of variables. For two objectives and ten variables, the Pareto front is a line through two dimensional objective space and ten dimensional variable space. In other words, the original problem of having to choose the best combination of ten variables has been reduced to the one dimensional problem of selecting where on the line you want to be. This collapse of dimensionality makes multi-objective optimization such a powerful tool for decision making. Its power does not come from providing the ‘the best’ solution, but from reduction of the dimensionality of the problem and simultaneously providing insight in tradeoffs between the different objectives. Tutorial section 2.4.4 shows this in practice.

GDFMGO starts with a fixed size population of candidate solutions with variables either chosen randomly in a user specified interval or read from file. Typically this initial population is very poor in terms of the objectives, and probably in violation of a number of constraints if present. The idea is to create improved candidate solutions based on the solutions already present, while gradually removing the worst ones. This process is repeated over and over again, and slowly the population as a whole evolves in the desired direction. Global convergence properties come from the fact that the population is pushed gently towards the Pareto front instead of steepest descent into a potential local minimum. Although there are plenty of pathological cases where this does not work, in practice the algorithm finds the global optimum in a impressively large number of cases with the default parameters.

The key ingredients of the algorithm are a) creation of new candidate solutions based on the existing ones, b) ranking the solutions such that the worst can be removed and c) a stopping criterion. They are described in detail below.

## 1.12.3.1 New species

New random samples are created from the existing population. The mechanism we use is known as ‘differential evolution’. To create a new combination of variables p, first four random species from the population are selected. We denote them u, v, w and x. Subsequently, an intermediate point t is calculated from u, v and w using:

$$
\mathbf {t} = \mathbf {w} + s (\mathbf {u} - \mathbf {v}) \tag {1.59}
$$

The idea is that the new point is close to the existing w, but offset with the direction from v to u. To speed up convergence, the direction is slightly reduced by a scale factor s that must be below 1. In practice using this intermediate point t as the new point already works very well. However, when the entire candidate solution lies on a hyperplane in all variables there is no escape from this plane thereby stalling the algorithm. This is where the last selected point x comes into play, where there is a mutation probability (1 − ?) that variables are selected from x instead of from t. To avoid duplicating x at least one of the variables must come from t. In equations:

$$
c r = \text { random\_int } [ 1, n ]
$$

$$
p _ {i} = \left\{ \begin{array}{l l} t _ {i} & \text { random } [ 0, 1 ] <   \rho \quad \lor \quad i = c r \\ x _ {i} & \text { otherwise } \end{array} \right. \tag {1.60}
$$

A lower ? increases global convergence properties at the cost of a slower convergence rate. In practice neither the scale factor s nor the mutation rate ? are critical parameters and the defaults of 0.6 and 0.9 respectively work fine in most cases.

New candidate solutions are added until the population size is doubled. Then the population is ranked and trimmed to the original size again. How this is done is the subject of the next section.

## 1.12.3.2 Ranking procedure: NSGA

The initial population is based on a random selection in all variables. Obviously, such random start conditions give poor results in terms of the objectives. The idea is to slowly improve this population, but to do this a ranking procedure is needed that defines which points are ‘better’ and which ones are ‘worse’. In case of a single objective this is trivial, since we can simply sort all candidate solutions: If the objective needs to be minimized, an ascending sorting order gives a natural rank and the ‘worse’ ones can simply be defined as an upper fraction.

In the case of multiple and conflicting objectives things become more complicated. When a candidate solution has, compared to another one, shorter pulse-duration (good) but larger emittance (bad) it is not immediately clear if this one is better or worse. The idea followed in GDFMGO is based on the NSGA algorithm, where the ranking is based on domination: A point dominates another if it is better in at least one objective, and not worse in all other objectives. All points that are not dominated by any other point are given rank 0. This is the set that lies closest to the Pareto front, and these are the ‘best’ points in our set. The ones with rank 1 are the ones that are not dominated by any other point, not taking into account points with rank 0. They are the ‘next best’. And so forth and so on. The final result is a candidate set that is fully ranked based on all objectives. An example is shown in Figure 1-11 where stdx and stdy are conflicting objectives to be minimized. Points with small stdx but large stdy are correctly assigned the same rank as points with large stdx but small stdy.

![](images/fb9b17bb69638efce5c6a13c59489bf1c5874eb902e9660ecfab4f017af5ac53.jpg)

<details>
<summary>scatterplot</summary>

| stdx [mm] | stdy [mm] | Group |
| --------- | --------- | ----- |
| 0.5       | 0.5       | Blue  |
| 1.0       | 1.5       | Blue  |
| 1.5       | 2.0       | Blue  |
| 2.0       | 3.0       | Green |
| 2.5       | 4.0       | Green |
| 3.0       | 5.0       | Green |
| 3.5       | 6.0       | Yellow|
| 4.0       | 7.0       | Yellow|
| 4.5       | 8.0       | Yellow|
| 5.0       | 9.0       | Yellow|
| 5.5       | 10.0      | Red   |
| 6.0       | 9.5       | Red   |
| 6.5       | 9.0       | Red   |
| 7.0       | 8.5       | Red   |
| 7.5       | 8.0       | Red   |
| 8.0       | 7.5       | Red   |
| 8.5       | 7.0       | Red   |
| 9.0       | 6.5       | Red   |
| 9.5       | 6.0       | Red   |
| 10.0      | 5.5       | Red   |
</details>

Figure 1-11: Multi-objective ranking shown in colors ranging from blue, via green and yellow, to red.

The ranking procedure is used to trim the candidate solution. Initially points with the highest rank are removed since they are furthest away from the Pareto front. When more than 50% of the points have rank 0, also particles with rank 0 are removed. This is done in such a way that the front is sampled as uniformly as possible by removing points with near neighbours.

## 1.12.3.3 Additional constraints

An extra complication in the ranking procedure is that in many cases there are additional constraints. An example is a spot size as small as possible, under the condition that the total charge is larger than 1 pC. With just one extra constraint, an intuitive ranking procedure is that all candidates that violate the constraint are dominated by candidates that do not violate the constraint. This allows the rest of the procedure to remain identical, and indeed this works just fine. The optimizer essentially first optimizes the entire population to not violate the constraint, and when this is established it continues the optimization in the constrained subset of variable space.

With more constraints however, we have to be careful: It is impossible to define something like the sum of all violations. If the spotsize must be smaller than 10 micron and we are 1 micron off, and if the charge must be larger than 1 pC and we are 0.1 pC off, then the total violation is 1 micron plus 0.1 pC. These can only be added with additional scaling factors, and these typically cannot easily be defined. The solution is to not do any summation, but only count the number of violations. This works very robustly in practice, but there is still one problem.

Tough optimization problems have almost all initial candidates in violation of several constraints. This results in too much evolutionary pressure on the initial set because the elitist nature of the algorithm will not temporarily give up on one constraint to fulfill another one. That fully undermines the global optimization properties of the algorithm. To solve this problem GDFMGO uses dynamic constraints: The actual constraints are relaxed until at most half the population violates the constraint. This causes a much more gentle evolutionary push towards zero constrained violations, restoring the global convergence properties.

## 1.12.3.4 Stop criterion

GDFMGO stops the optimization when the worst solution has rank 1, i.e. when there are only two fronts. Furthermore GDFMGO stops the optimization after N generations, where one generation is defined as doubling the initial population size and trimming back to the original size. In practice, this combination works reasonably well, but we have to admit that these criteria need some experimenting on a case by case basis.

## 2 Tutorial

This chapter gives a tutorial introduction to the GPT package. All files listed in the tutorial can be found in the GPT distribution in the tutorial directory. Within that folder, a subdirectory exists for each section in the tutorial. It is not recommended to run the tutorial files directly from the installation folder3 . Instead, we recommend to keep them intact and make a copy to a convenient and writable location, and run the files from there.

2.1 Quadrupole focusing . ... 44  
2.2 The GPTwin user interface.. .. 48  
2.3 Scanning the beam energy.. ... 54  
2.4 Automatic solving . ... 56  
2.5 Electrostatic accelerator.. . 64  
2.6 Accuracy...... .... 66  
2.7 Magnetic mirror..... ... 68  
2.8 Element Coordinate System .. ... 70  
2.9 Initial particle distribution ...... .. 72  
2.10 Photo-cathode, starting particles as function of time . ... 75  
2.11 Collector design.. ... 78  
2.12 Spin tracking.. ... 84

## 2.1 Quadrupole focusing

In this section we will simulate a rectangular beam with Lorentz factor ?=100 through two quadrupole lenses. The first quadrupole lens focuses the beam in the y-direction and defocuses the beam in the x-direction. The second quadrupole lens does just the opposite. The net result is a focusing force in both directions and the length and strength of both quadrupoles is chosen so that the beam is sent through a focus in both directions at z=1 meter.

![](images/9dba0d88e638938444c05a7eaf2df4040e1799d747148b0aa72d3ef8aa47a7f0.jpg)

<details>
<summary>natural_image</summary>

Pure optical ray diagrams showing lens system with focal points and principal planes (no text or labels)
</details>

Figure 2-1: Two quadrupole lenses can focus a beam in two directions: xz-plane (left) and yz-plane (right).

## 2.1.1 The GPT inputfile

The GPT inputfile needed to describe this simulation is listed in Listing 2-1. Like all inputfiles listed in the tutorial, it can be found at the location indicated in the corresponding caption.

Listing 2-1: GPT inputfile for beam focusing using a quadrupole doublet. Filename: tutorial/quads/quads.in  
1. # GPT Tutorial: Quadrupole focusing
2.
3. # Define beam parameters
4. gamma = 100;
5. radius= 6e-3;
6.
7. # Start initial beam
8. setparticles("beam",100,me,qe,0.0);
9. setrxydist("beam","u",radius/2, radius);
10. setphidist("beam","u",0,2*pi);
11. setGdist("beam","u",gamma,0);
12.
13. # Position the quadrupole lenses
14. quadrupole("wcs","z",0.2, 0.1, 3.90);
15. quadrupole("wcs","z",0.5, 0.2,-3.25);
16.
17. # Specify output times
18. snapshot(0,4e-9,0.05e-9);

This sample GPT inputfile is described below line-by-line. The very first line in the sample GPT inputfile is ignored by the parser because it starts with a hash mark # indicating that the rest of the line is a comment. Comment-lines can appear anywhere in the GPT inputfile.

1. # GPT Tutorial: Quadrupole focusing

The first actual section in the GPT inputfile defines various parameters for later use.

3. # Define beam parameters
4. gamma = 100;
5. radius=6e-3;

Line 4 defines the variable gamma to be equal to 100 and line 5 sets the radius to 6 mm. At this point, these variables don’t have any special meaning; they are just for user convenience. In lines 11 and 9, they are used to define the Lorentz factor of the beam and set the beam radius. User-defined variables can have any name, but can not start with a digit.

The second section starts the initial beam.

7. # Start initial beam  
8. setparticles("beam",100,me,qe,0.0) ;  
9. setrxydist("beam","u",radius/2, radius) ;  
10. setphidist("beam","u",0,2\*pi) ;  
11. setGdist("beam","u",gamma,0) ;

The setparticles keyword, see section 4.2.1.1, is used to start 100 electrons in a particle set named beam. The predefined constants me and qe are set to the charge and mass of an electron. For other built-in constants we refer to Table 4-B on page 125. Because we will not include space charge in this simulation, the last parameter of setparticles, defining total charge, can be zero.

After the particles are created, they are all positioned at the origin with zero velocity. The setrxydist keyword, see section 4.2.2.5, modifies the x-coordinates of the particles according to a specific distribution: Uniform ("u") with center radius/2 and width radius. The setphidist keyword, see section 4.2.2.3, sets a uniform angular distribution in the xy-plane over all angles. The combined effect of these two keywords is a disk-like beam, uniformly filled with particles in the xy-plane. Please note that the distribution of the x-coordinates as generated by setrxydist is far from uniform: It is linearly increasing with x such that after redistribution over all angles in the xy-plane the resulting beam is uniform. To produce an actual uniform distribution in x, the setxdist keyword can be used.

The setGdist keyword, see section 4.2.3.1, gives all particles a Lorentz factor of gamma, previously defined as 100.

The third section positions the two quadrupole lenses.

13. # Position the quadrupole lenses  
14. quadrupole( "wcs","z",0.2, 0.1, 3.90 ) ;  
15. quadrupole( "wcs","z",0.5, 0.2,-3.25 ) ;

The first parameter of the quadrupole element, see section 4.6.11, is the ECS, the Element Coordinate System. The default coordinate system of a quadrupole positions the lens around the origin, oriented in the z-direction. The ECS lists the new 3D position and 3D orientation of the quadrupole, relative to its default. The ECS specification "wcs","z",0.2, instructs GPT to position the quadrupole relative to the Word Coordinate System (WCS), the default coordinate system, but moved 0.2 m downstream. The second quadrupole is moved 0.5 m downstream. Only the positions are affected, the orientation remains unchanged. For the simulation of complex experiments, it can be useful to define custom coordinate systems and position elements relative to those. We refer to section 1.4 for details about custom coordinate systems and element coordinate transformations.

The following two parameters of the quadrupole lens are length and strength. The first quadrupole has a length of 0.1 m and a positive strength. The second lens needs to work opposite to the first lens to focus the beam in two planes. This could have been achieved by rotating the element 90° around its axis using the ECS, but specifying a negative strength has the same result and is much easier.

The fourth section defines when to write output.

17. # Specify output times  
18. snapshot(0,4e-9,0.05e-9)

The snapshot keyword, see section 4.3.11, is used to specify the times when output needs to be generated. The parameters are from, to and step, all measured in seconds. Output is written every 50 ps, between 0 and 4 ns.

## 2.1.2 The GPT batch file

Every GPT simulation contains not only a GPT run, but also includes subsequent data analysis. To automate this process, GPT simulations are typically run as a batch file containing various commands.

Listing 2-2: GPT batch file for beam focusing using a quadrupole doublet. Filename: tutorial/quads/quads.bat

1. gpt -o result.gdf quads.in  
2. gdftrans -o traj.gdf result.gdf time x y z  
3. gdfa -o std.gdf result.gdf time stdx stdy avgz  
4. gdf2a -o std.txt std.gdf

Listing 2-2 shows a sample batch file that could be used to run the quadrupole focusing example. It is briefly explained below as a short introduction to some of the capabilities of GPT. We refer to section 2.2 for a description how to actually run this example using GPTwin. Chapter 3 lists all possible data analysis and pre- and postprocessing tools available in the GPT package. Linux users can run GPT and subsequent data-analysis tools using any command processor of their choice. Note that the GPT line needs a GPTLICENSE=xxx specification for GPT to run properly.

## 1. gpt -o result.gdf quads.in [GPTlicense=xxx]

This line commands the actual GPT simulation. The set-up, simulation parameters and output method as described in the inputfile quads.in are now executed. The result is written to the file result.gdf as specified with the -o option. The outputfile contains all particle coordinates at the requested times or positions and can directly be plotted using GPTwin, see Figure 2-2. Using GPTwin, one can cycle through the plots to and inspect the results. As explained in the complete GPT syntax in section 1.2, an additional -v option is useful to track the progress of lengthy simulations.

![](images/5e8af3a2960cfb1a73206143896629032af45cb9864f485b4df87612b28a9590.jpg)  
Figure 2-2: Sample raw GPT output: Particle coordinates as function of simulation time.

## 5. gdftrans -o traj.gdf result.gdf time x y z

The GDTRANS program converts the raw GPT output from result.gdf to trajectory output written in the file traj.gdf. Again, the –o option is used to specify the name of the outputfile. This file contains a list of particle trajectories, as shown in Figure 2-3. The trajectories are plotted as function of time, and to reduce the size of the file, only the x, y and z coordinates of the trajectories are stored. When a parameter is scanned using the MR program, the trajectories can also be plotted as function of the scanned parameter. See section 3.17.for more information about the use of GDFTRANS.

![](images/32509d944a6a35d05a4075da14056fdbde526c1fc1344ccd1d2d851c9a02fafa.jpg)

<details>
<summary>line chart</summary>

| z    | x [mm] |
| ---- | ------ |
| 0.0  | -5.0   |
| 0.1  | -4.5   |
| 0.2  | -4.0   |
| 0.3  | -3.5   |
| 0.4  | -3.0   |
| 0.5  | -2.5   |
| 0.6  | -2.0   |
| 0.7  | -1.5   |
| 0.8  | -1.0   |
| 0.9  | -0.5   |
| 1.0  | 0.0    |
| 1.1  | 0.5    |
</details>

![](images/5b5b2a118255937a998d626368eb7d13fa58df1bc98c99d275da12bcbf281d15.jpg)

<details>
<summary>line chart</summary>

| z    | y [mm] |
| ---- | ------ |
| 0.0  | -5.0   |
| 0.1  | -4.5   |
| 0.2  | -4.0   |
| 0.3  | -3.5   |
| 0.4  | -3.0   |
| 0.5  | -2.5   |
| 0.6  | -2.0   |
| 0.7  | -1.5   |
| 0.8  | -1.0   |
| 0.9  | -0.5   |
| 1.0  | 0.0    |
| 1.1  | 0.5    |
</details>

Figure 2-3: GDFTRANS trajectory output.

## 6. gdfa -o std.gdf result.gdf time stdx stdy avgz

The raw GPT output and the trajectory output are typically studied to verify that the inputfile describing the simulation is correct. After this step, one may be interested in overall quantities like bunch-length, beam size and emittance. The GDFA program reads the GPT output from the file result.gdf and writes a new file named std.gdf containing various macroscopic quantities. In this case, the file std.gdf contains only the standard xand y-deviations and the average longitudinal position all as a function of time, see Figure 2-4. As described in reference section 3.12, a very large number of data-analysis routines can be specified. It is even possible to create custom GDFA programs, as explained in the GPT Custom Elements documentation.

![](images/9fcf1564abfd01e5abf7d69a05b435619945b59dd534d5c92fd8235d95ec8bb5.jpg)

<details>
<summary>line chart</summary>

| avgz | stdx [mm] |
|------|-----------|
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 3.0       |
| 0.3  | 3.5       |
| 0.4  | 4.0       |
| 0.5  | 4.7       |
| 0.6  | 4.5       |
| 0.7  | 3.5       |
| 0.8  | 2.5       |
| 0.9  | 1.5       |
| 1.0  | 0.0       |
| 1.1  | 2.0       |
</details>

![](images/a3cc0f6c7762b9505efd28a402f7eb76bc319e37ad8fe09c57e366b309980a75.jpg)

<details>
<summary>line chart</summary>

| avgz | stdy [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.2  | 3.0       |
| 0.4  | 2.0       |
| 0.6  | 1.0       |
| 0.8  | 0.5       |
| 1.0  | 0.0       |
| 1.1  | 0.5       |
</details>

Figure 2-4: GDFA output: Standard deviation of x- and y-size as function of average longitudinal position.

## 4. gdf2a -o std.txt std.gdf

The last line in our batch file converts the file std.gdf to the ASCII file std.txt using the GDF2A program, see section 3.6. Because GDF files are written in a special binary format, only GPTwin and the GDF utility programs can open them. To be able to export GPT results to other programs, GDF files can be converted to ASCII using the GDF2A program. Part of the result is shown in Figure 2-5.

<table><tr><td>1.</td><td>stdx</td><td>stdy</td><td>avgz</td><td>time</td></tr><tr><td>2.</td><td>3.030e-003</td><td>2.966e-003</td><td>0.000e+000</td><td>0.000e+000</td></tr><tr><td>3.</td><td>3.030e-003</td><td>2.966e-003</td><td>1.499e-002</td><td>5.000e-011</td></tr><tr><td>4.</td><td>3.030e-003</td><td>2.966e-003</td><td>2.998e-002</td><td>1.000e-010</td></tr><tr><td>5.</td><td>3.030e-003</td><td>2.966e-003</td><td>4.497e-002</td><td>1.500e-010</td></tr><tr><td>6.</td><td>3.030e-003</td><td>2.966e-003</td><td>5.996e-002</td><td>2.000e-010</td></tr><tr><td>7.</td><td>3.030e-003</td><td>2.966e-003</td><td>7.494e-002</td><td>2.500e-010</td></tr><tr><td>8.</td><td>3.030e-003</td><td>2.966e-003</td><td>8.993e-002</td><td>3.000e-010</td></tr><tr><td>9.</td><td>3.030e-003</td><td>2.966e-003</td><td>1.049e-001</td><td>3.500e-010</td></tr><tr><td>10.</td><td>3.030e-003</td><td>2.966e-003</td><td>1.199e-001</td><td>4.000e-010</td></tr><tr><td>11.</td><td>3.030e-003</td><td>2.966e-003</td><td>1.349e-001</td><td>4.500e-010</td></tr><tr><td>12.</td><td>3.030e-003</td><td>2.966e-003</td><td>1.499e-001</td><td>5.000e-010</td></tr></table>

Figure 2-5: Selected GDF2A output.

## 2.2 The GPTwin user interface

GPTwin is the MS-Windows user interface for the GPT package: An easy-to-use environment that covers all aspects of a GPT simulation:

• It provides an editor for the development of inputfiles and custom elements with on-line help.  
• It executes GPT and data-analysis tools, while logging diagnostic messages.  
• It plots and prints the simulation results in a variety of formats ranging from scatter to color-density-plots.  
It fully automates the development of custom elements.

After installation, the GPTwin executable can be started using:

Start/Programs/General Particle Tracer/General Particle Tracer

GPT inpufiles can be opened by dragging and dropping the file into GPTwin or by selecting the Open command from the File menu. Please use any of these methods to open the files quads.in and quads.bat in the tutorial folder. The tutorial folder is typically located in a subfolder of c:\program files\general particle tracer, but this may have been modified during installation.

After performing the above steps, the GPTwin user interface should look similar to Figure 2-6. The toolbar (with the buttons below the menu), element bar (shown on the left) and the status bar (below) can all be switched on or off using the View menu. You can use a pointing device or the Window menu to arrange the documents within GPTwin.

![](images/96abf6ca4d9e653129176238b04d68636c627d4869e5ef8d130b528ef4b8b991.jpg)

<details>
<summary>text_image</summary>

General Particle Tracer - quads.bat
File Edit View Plot Elements Window Help
GPT-Elements
Custom
Built-in
Accel
BStatic
EStatic
Maps
Misc
Obsolete
Output
Remove
SC
Scatter
Start
quads.in
# GPT Tutorial: Quadrupole focusing
# Define beam parameters
gamma = 100 ;
radius= 6e-3 ;
# Start initial beam
setparticles("beam",100,me,qe,0.0) ;
setrxydist("beam","u",radius/2, radius) ;
setphidist("beam","u",0,2*pi) ;
setGdist("beam","u",gamma,0) ;
# Position the quadrupole lenses
quadrupole("wcs","z",0.2, 0.1, 3.90 ) ;
quadrupole(
# Specify out gpt -o result.gdf quads.in
tout(0.4e-9)
gdftrans -o traj.gdf result.gdf time x y z
gdfa -o std.gdf result.gdf time stdx stdy avgz
gdf2a -o std.txt std.gdf
Message Date/Time
For Help, press F1
</details>

Figure 2-6: The GPTwin user interface with the files quads.in and quads.bat.

## 2.2.1 On-line help

On-line help can always be obtained by pressing the F1 key or selecting the Help menu. For example, when the cursor is located on a line containing the keyword quadrupole while F1 is pressed, a help screen as shown in Figure 2-7 is displayed. The buttons on the Help toolbar allow you to switch quickly between various help topics.

![](images/f436ca14d5a2065158e683cb447cc0083b4ddb4cc99aaff20cc6aab4ccd82353.jpg)

<details>
<summary>text_image</summary>

General Particle Tracer Help
File Edit Bookmark Options Help
Contents Index Back Print << >> GPT GDF
Elements Code GPTwin
Quadrupole
quadrupole(ECS,L,G) ;
Quadrupole lens.
ECS Element Coordinate System.
L Length of the quadrupole.
G Magnetic field gradient. Usually Bpool/radius.
The B field generated by this element is given by [Carey, pp. 39]:
B = { (G y, G x, 0) if |z| < 1/2 L
0 otherwise
Φ = -Gxy
</details>

Figure 2-7: On-line help for a quadrupole lens.

## 2.2.2 Running the quadrupole example using GPTwin

The quads.bat batch file containing all commands to run the GPT simulation can be executed by selecting the file and clicking the button on the toolbar. Alternatively, File/Run can be specified on the menu or the CTRL+R key-combination can be pressed. After the run command is specified, simulation messages are shown in the bottom part of the quads.bat window, as shown in Figure 2-8. The simulation is completed when the Finished message appears.

More or less space can be reserved for the simulation messages by moving the splitter. When no messages are shown at all, you can still move the splitter, which is in this case located at the bottom of the window. Every diagnostic message is followed by its date and time for your convenience.

![](images/dbf02cd4129bc6d1ea2e068091b4e3a2f699da0b25d2b33248feaaa49a69e3f1.jpg)

<details>
<summary>text_image</summary>

gpt -o result.gdf quads.in
gdftrans -o traj.gdf result.gdf time x y z
gdfa -o std.gdf result.gdf time stdx stdy avgz
gdf2a -o std.txt std.gdf

Message Date/Time
GPTwin: Starting 16-Nov-99 11:58:44
E:\GPT\Tutorial\Quads>gpt -o result.gdf quads.in 16-Nov-99 11:58:44
E:\GPT\Tutorial\Quads>gdftrans -o traj.gdf result.gdf time x y z 16-Nov-99 11:58:45
E:\GPT\Tutorial\Quads>gdfa -o std.gdf result.gdf time stdx stdy avgz 16-Nov-99 11:58:46
E:\GPT\Tutorial\Quads>gdf2a -o std.txt std.gdf 16-Nov-99 11:58:46
GPTwin: Finished 16-Nov-99 11:58:46
</details>

Figure 2-8: Run window with messages.

In this case, because there are no errors, only the commands themselves are shown. Otherwise, an error message will appear with the following format:

## filename.in(linenumber): Errormessage

Double-clicking such an error opens the correct file and positions the cursor at the beginning of the line containing the error. Correct any errors and try again. Right-clicking in the messages section shows a pop-up menu with additional commands. It is for example possible to save all messages to an ASCII file for further analysis.

The button can be clicked to stop any running simulation. Using this feature may result in a corrupted and unusable outputfile.

## 2.2.3 Scatterplots

The raw output of GPT consists of all particle coordinates at the requested output times or positions. To inspect the simulation results using GPTwin, you can do the following:

• Open the outputfile quads.gdf either by double-clicking on it, by dragging it into GPTwin or by using the Open command from the File menu and selecting .gdf files types.  
• You will now get a dialog-box asking you what you would like to see. To display xy-scatterplots at the various output times, select to plot variable x along the X-axis and y along the Y-axis. Press OK.  
• You can now cycle through the plots using the cursor keys (← and →) or using the previous and next plot buttons ( and ) on the toolbar. The output times are listed in the subtitle of all plots.

![](images/4aeba8842529020587b13b0c4c0ce0b843d66de0380368a331d433f7563aa8a2.jpg)

<details>
<summary>text_image</summary>

Modify plot settings
General
X-Axis
Y-Axis
Margins and Sizes
Statistics
Density
Titles
Title:
Font...
Subtitle:
time=0
Font...
✓ Groupname
Plot style
Scatter
Line
Density
Options
Combine plots
Aspect ratio
Horizontal plots:
1
Vertical plots:
1
Print
✓ Filename
✓ Page number
✓ Current date
Load Template...
OK
Cancel
Help
</details>

![](images/5d1153ed8c4e289d8522a3039366d1a343c876f89c16a7c7f1c9068ce767c665.jpg)

<details>
<summary>text_image</summary>

Modify plot settings
GDF General X-Axis Y-Axis Margins and Sizes Statistics Density
Label: x [mm]
Select series
fBz
fEx
fEy
fEz
G
ID
m
nmacro
q
rmacro
rxy
x
Scaling
Automatic scaling
Manual scaling
Minor tics
Plot box
Gridlines
Min: -10
Max: 10
Font...
Linear transform
Scale: 1000
Offset: 0
Load Template... OK Cancel Help
</details>

Figure 2-9: Plot settings for quads.gdf

Because all plots are autoscaled individually, you can not see the beam going through a waist, except by studying the range of the axes. Furthermore, the units would be more convenient when given in [mm]. To solve these shortcomings, set the scaling to manual and chance the units, as shown in Figure 2-9.

• To produce this settings dialog-box, double-click anywhere in the plot window or select the Settings command from the Plot menu.

Go to the sheet specifying the X-axis. The values plotted along the axis are scale\*x+offset. Set the scale to 1000 to convert from [m] to [mm]. When the axis scaling is changed, it is recommended to also change the axis label. Repeat for the Y-axis.  
• Select Manual scaling. Now you can enter the values for the minimum and the maximum. We suggest using - 10 and 10. Repeat for the Y-axis.

![](images/ab6f872fbaa9f97ab82d596962850d5cd60a763ab6e387c442e2aea753bdf908.jpg)

<details>
<summary>scatterplot</summary>

| x [mm] | y [mm] |
| --- | --- |
| -5.2 | 3.1 |
| -4.8 | 2.9 |
| -4.5 | 2.7 |
| -4.2 | 2.5 |
| -3.9 | 2.3 |
| -3.6 | 2.1 |
| -3.3 | 1.9 |
| -3.0 | 1.7 |
| -2.7 | 1.5 |
| -2.4 | 1.3 |
| -2.1 | 1.1 |
| -1.8 | 0.9 |
| -1.5 | 0.7 |
| -1.2 | 0.5 |
| -0.9 | 0.3 |
| -0.6 | 0.1 |
| -0.3 | -0.1 |
| 0.0 | -0.3 |
| 0.3 | -0.5 |
| 0.6 | -0.7 |
| 0.9 | -0.9 |
| 1.2 | -1.1 |
| 1.5 | -1.3 |
| 1.8 | -1.5 |
| 2.1 | -1.7 |
| 2.4 | -1.9 |
| 2.7 | -2.1 |
| 3.0 | -2.3 |
| 3.3 | -2.5 |
| 3.6 | -2.7 |
| 3.9 | -2.9 |
| 4.2 | -3.1 |
| 4.5 | -3.3 |
| 4.8 | -3.5 |
| 5.1 | -3.7 |
| 5.4 | -3.9 |
| 5.7 | -4.1 |
| 6.0 | -4.3 |
| 6.3 | -4.5 |
| 6.6 | -4.7 |
| 6.9 | -4.9 |
| 7.2 | -5.1 |
| 7.5 | -5.3 |
| 7.8 | -5.5 |
| 8.1 | -5.7 |
| 8.4 | -5.9 |
| 8.7 | -6.1 |
| 9.0 | -6.3 |
| 9.3 | -6.5 |
| 9.6 | -6.7 |
| 9.9 | -6.9 |
| 10.2 | -7.1 |
| 10.5 | -7.3 |
| 10.8 | -7.5 |
| 11.1 | -7.7 |
| 11.4 | -7.9 |
| 11.7 | -8.1 |
| 12.0 | -8.3 |
| 12.3 | -8.5 |
| 12.6 | -8.7 |
| 12.9 | -8.9 |
| 13.2 | -9.1 |
| 13.5 | -9.3 |
| 13.8 | -9.5 |
| 14.1 | -9.7 |
| 14.4 | -9.9 |
| 14.7 | -10.1 |
| 15.0 | -10.3 |
| 15.3 | -10.5 |
| 15.6 | -10.7 |
| 15.9 | -10.9 |
| 16.2 | -11.1 |
| 16.5 | -11.3 |
| 16.8 | -11.5 |
| 17.1 | -11.7 |
| 17.4 | -11.9 |
| 17.7 | -12.1 |
| 18.0 | -12.3 |
| 18.3 | -12.5 |
| 18.6 | -12.7 |
| 18.9 | -12.9 |
| 19.2 | -13.1 |
| 19.5 | -13.3 |
| 19.8 | -13.5 |
| 20.1 | -13.7 |
| 20.4 | -13.9 |
| 20.7 | -14.1 |
| 21.0 | -14.3 |
| 21.3 | -14.5 |
| 21.6 | -14.7 |
| 21.9 | -14.9 |
| 22.2 | -15.1 |
| 22.5 | -15.3 |
| 22.8 | -15.5 |
| 23.1 | -15.7 |
| 23.4 | -15.9 |
| 23.7 | -16.1 |
| 24.0 | -16.3 |
| 24.3 | -16.5 |
| 24.6 | -16.7 |
| 24.9 | -16.9 |
| 25.2 | -17.1 |
| 25.5 | -17.3 |
| 25.8 | -17.5 |
| 26.1 | -17.7 |
| 26.4 | -17.9 |
| 26.7 | -18.1 |
| 27.0 | -18.3 |
| 27.3 | -18.5 |
| 27.6 | -18.7 |
| 27.9 | -18.9 |
| 28.2 | -19.1 |
| 28.5 | -19.3 |
| 28.8 | -19.5 |
| 29.1 | -19.7 |
| 29.4 | -19.9 |
| 29.7 | -20.1 |
| 30.0 | -20.3 |
| 30.3 | -20.5 |
| 30.6 | -20.7 |
| 30.9 | -20.9 |
| 31.2 | -21.1 |
| 31.5 | -21.3 |
| 31.8 | -21.5 |
| 32.1 | -21.7 |
| 32.4 | -21.9 |
| 32.7 | -22.1 |
| 33.0 | -22.3 |
| 33.3 | -22.5 |
| 33.6 | -22.7 |
| 33.9 | -22.9 |
| 34.2 | -23.1 |
| 34.5 | -23.3 |
| 34.8 | -23.5 |
| 35.1 | -23.7 |
| 35.4 | -23.9 |
| 35.7 | -24.1 |
| 36.0 | -24.3 |
| 36.3 | -24.5 |
| 36.6 | -24.7 |
| 36.9 | -24.9 |
| 37.2 | -25.1 |
| 37.5 | -25.3 |
| 37.8 | -25.5 |
| 38.1 | -25.7 |
| 38.4 | -25.9 |
| 38.7 | -26.1 |
| 39.0 | -26.3 |
| 39.3 | -26.5 |
| 39.6 | -26.7 |
| 39.9 | -26.9 |
</details>

Figure 2-10: Result.gdf plotted in GPTwin. “Aspect ratio” is selected to plot a cylindrical-symmetric beam as a circle instead of an ellipse.

Now all plots have the same scale, as shown in Figure 2-10. When you cycle through the plots, you will clearly see the beamsize changing and going through a waist.

If you decide to rerun GPT with different inputfile parameters, you can update the selected plots either by pressing the Update button on the Toolbar, by pressing F5 or by selecting the Update command from the Plot menu. The plots shown are then based on the new data.

## 2.2.4 Statistics

For detailed data analysis, the GDFA program can be used as explained in section 3.12. However, sometimes it is more convenient to calculate simple statistics directly from the raw GPT data. Figure 2-11 shows the statistics dialog, obtained by double-clicking on the plot, calculating the average z-position of all particles. The result can be plotted in the window and is automatically updated.

![](images/e48ce1d9a8b97c218044c6b5aa83a6a8e51eb686e6fa0f830f97d732b4ed1a38.jpg)

<details>
<summary>text_image</summary>

Modify plot settings
GF General X-Axis Y-Axis Margins and Sizes Statistics Density
Plot Function Array Scale Offset Unit
Avg z 1000 0 mm
1 0
1 0
1 0
Results Avg(z) 89.9332 Settings Update immediately
Font...
Load Template... OK Cancel Help
</details>

Figure 2-11: Statistics dialog calculating and plotting the average z-position of all particles.

The Plot check box must be checked to plot the selected statistic in the window after the dialog is closed. The scale and offset parameters are identical to those on the x- and y-axis dialogs. Selectable statistical functions are listed in Table 2-A. Statistics are always calculated over the complete data set. Therefore, cropping a plotted axis by selecting manual scaling does not affect the results.

Table 2-A: GPTwin statistics functions

<table><tr><td>Function</td><td>Description</td></tr><tr><td>Min</td><td>Minimum</td></tr><tr><td>Max</td><td>Maximum</td></tr><tr><td>Max-Min</td><td>Maximum-Minimum</td></tr><tr><td>Avg</td><td>Average</td></tr><tr><td>Std</td><td>Standard deviation</td></tr><tr><td>Sum</td><td>Sum</td></tr><tr><td>N</td><td>Number of particles</td></tr></table>

## 2.2.5 Trajectory output

Trajectory output is calculated in the batch file quads.bat from the raw GPT output by the GDFTRANS program: gdftrans -o traj.gdf result.gdf time x y z

To display the results open the file traj.gdf, select z horizontally, x vertically and check the lineplot option on the General property page. Now the individual particle trajectories are shown one by one when cycling through the plots. Alternativelly, you can check the combine plot option, also on the General page, to plot all trajectories in the same window.

Instead of plotting the x-coordinate along the y-axis, it is also possible to select the y-coordinate along the y-axis. Use the New Window command in the Window menu to open a new window and plot a different projection. The result is shown in Figure 2-12. When the combine plot option is selected in neither of the plots, cycling through the individual trajectories in one plot will automatically show the corresponding trajectory in the other projection. When the GPT inputfile is modified and rerun, updating the plots with the Update button on the Toolbar will automatically update both windows.

![](images/f47a5920a1600b609047e0162f8bf51f65c7b6902cb304a45ec69c6a78721f1d.jpg)

<details>
<summary>line chart</summary>

| z    | y [mm] |
|------|--------|
| 0.0  | -10.0  |
| 0.1  | -5.0   |
| 0.2  | 0.0    |
| 0.3  | 5.0    |
| 0.4  | 10.0   |
| 0.5  | 5.0    |
| 0.6  | 0.0    |
| 0.7  | -5.0   |
| 0.8  | -10.0  |
| 0.9  | -5.0   |
| 1.0  | 0.0    |
| 1.1  | 5.0    |
</details>

Figure 2-12: Two different projections of all particle trajectories.

## 2.2.6 Extracting beam parameters

Most data analysis is done by the GDFA program, capable of calculating a large number of different beam parameters from the raw GPT output. In this section, we will create plots of the transverse standard deviations as function of longitudinal position

gdfa -o std.gdf quads.gdf time stdx stdy avgz

The parameters stdx, stdy and avgz are standard programs of GDFA calculating the following beam properties:

stdx Standard x-deviation of the particles: A measure for the beam size in the x direction.

stdy Standard y-deviation of the particles: A measure for the beam size in the y direction.

avgz Average z-coordinate of the particles: Beam position.

The variable time instructs GDFA to produce output so that the output contains the requested beam parameters at different times. The output is written to the file std.gdf, specified with the –o option. For a complete description of GDFA and the built-in programs, we refer to section 3.12.

To view std.gdf using GPTwin, you can do the following:

• Open std.gdf.  
• Select Line plot, avgz on the horizontal axis and stdx on the vertical axis. Press OK.  
• To also see a plot of stdy, select the New window command from the Window menu.  
• Now select Line plot, avgz on the horizontal axis and stdy on the vertical axis. Press OK.

You will now see two windows showing different results from the same file, as shown in Figure 2-13.

![](images/1139eccd42e2d2b2a6222f90a0e76d2cf92f6eeace54f7c07ae28cb56241a143.jpg)

<details>
<summary>line chart</summary>

| avgz | stdx [mm] |
|------|-----------|
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 3.0       |
| 0.3  | 2.5       |
| 0.4  | 2.0       |
| 0.5  | 1.5       |
| 0.6  | 1.0       |
| 0.7  | 0.8       |
| 0.8  | 0.6       |
| 0.9  | 0.4       |
| 1.0  | 0.0       |
| 1.1  | 0.2       |
</details>

Figure 2-13: Beam size as function of z. The waist in the x-direction is much more position dependent than the waist in the ydirection.

## 2.2.7 Templates

Having to set all plot options can be time consuming. As a convenience it is possible to save and load all plot settings using a template file. Template files always have extension .gdt. For example, when the file traj.gdf is first opened, loading the template traj\_y\_z.gdt immediately sets all options for a trajectory plot of y as function of z. In all tutorial sections, template files are present having a name in this format filename\_yaxis\_xaxis.gdt. When filename.gdf is opened with such a template, a yaxis as function of xaxis plot is immediately shown. The most convenient way to open a template is clicking the Load Template button in the lower-left corner of the plot-settings dialog box. Alternatively, the Load Template command in the Plot Menu can be used.

The plot settings of an existing plot can be saved with the Save template command in the Plot menu. A dialog box appears asking what settings to store. To (re)load plot settings from a template file, the (Re)Load template command in the Plot menu can be used. A dialog box appears asking what plot settings to overwrite. Using this mechanism, it is possible to create templates for the x-axis only, or restore only the x-axis from a complete template.

## 2.2.8 Printing and exporting graphics

Everything shown in a GPTwin window can be printed with the Print command in the File menu. The appropriate printer and paper size can be selected using Print setup in the File menu.

When many plots are present, we recommend increasing the number of horizontal and vertical plots in the General dialog of the plot settings. To see if the results are as expected you can use the print preview command in the File menu. This allows you to cycle through the various pages and zoom in and out.

Various important plot settings for printing graphics can be found in the Margins and Sizes property page of the plot settings, shown in Figure 2-14.

![](images/23e604316ccecace023c06693e983c86281742e20eb43a4fa616d3086b4dce0c.jpg)

<details>
<summary>text_image</summary>

Modify plot settings
GDF General X-Axis Y-Axis Margins and Sizes Statistics Density
Spacing between plots [mm]
Horizontal: 0
Vertical: 0
Print margins
Left: 0
Right: 0
Top: 0
Bottom: 0
Window size
Automatic
Paper size
Specified size [mm]
Width: 150
Height: 100
Print size
Paper size
Screen size
Load Template... OK Cancel Help
</details>

Figure 2-14: Various plot settings

Both text and graphics can be copied to the clipboard using the Copy command in the Edit menu.

It is also possible to save a plot in a Windows Metafile or Enhanced Metafile format using Save As in the File menu. Such metafiles can be included by a variety of other programs like AutoCAD and TeX.

## 2.3 Scanning the beam energy

This section continues with the example of the first section. Here the effect of the initial beam energy on the spot size at z=1 m is examined. The inputfile needed to examine this effect is shown in Listing 2-3 and can be found in the tutorial/quadscan folder. The corresponding batch file containing all the necessary commands, quadscan.bat, is explained below.

Listing 2-3: GPT inputfile to examine the effect of beam energy on spotsize: tutorial/quadscan/quadscan.in  
1. # GPT Tutorial: Scanning beam energy
2.
3. # Start initial beam
4. setparticles("beam",100,me,qe,0.0);
5. setrxydist("beam","u",radius/2, radius);
6. setphidist("beam","u",0,2*pi);
7. setGdist("beam","u",gamma,0);
8.
9. # Position the quadrupole lenses
10. quadrupole("wcs","z",0.2, 0.1, 3.90);
11. quadrupole("wcs","z",0.5, 0.2,-3.25);
12.
13. # Specify output screen
14. screen("wcs","I", 1.0);

The two differences with the previous inputfile are:

A The beam parameters gamma=100 and radius=6e-3 statements are removed. This is needed because they are defined in a separate file, as we will see later in this section.
B The snapshot statement is replaced with a screen statement. A screen interpolates the particle coordinates at a fixed plane in 3D space. Here the screen is positioned at z=1 m. For the reference of screen, see section 4.3.10.

Now that we have the inputfile, the next step is to scan the beam energy. To accomplish this, various values for gamma and radius could be specified on the GPT commandline as follows:

gpt -o res100.gdf quadbeam.in gamma=100 radius=6e-3
gpt -o res110.gdf quadbeam.in gamma=110 radius=6e-3 etc.

Although this works, having to analyze all the outputfiles is tedious. Therefore, it is recommended to use Multiple Run (MR) to perform the same job. It runs GPT with one or more varying or fixed parameters, just like the commandline approach, but it collects all output in one structured GDF file. For a complete description of MR we refer to section 3.18.

MR reads which parameter to set or scan from an additional file. For example to scan gamma over the range from 50 to 150 in steps of 5, and set the beam radius fixed at 6 mm we typically create a file named scan.mr containing the following lines:

1. gamma 50 150 5
2. radius 6e-3

The command to run GPT with gamma varying from 50 to 150 then is:

mr -v -o result.gdf scan.mr gpt quadbeam.in

After running the MR command, all the output is contained in the file result.gdf. We can use GDFA again to calculate the beam’s standard x- and standard y-deviation:

gdfa -o std.gdf result.gdf gamma stdx stdy

This time the group\_by variable is gamma. This is because we want to make a plot where every point is calculated for a different gamma. As a rule of thumb, the group\_by variable is usually the scanned parameter, time or position. The complete batch file is listed in Listing 2-4, where ASCII output of the result is generated using the GDF2A program.

Listing 2-4: Batch file for scanning the beam energy. Filename: tutorial/quadscan/quadscan.bat

1. mr -v -o result.gdf scan.mr gpt quadscan.in  
2. gdfa -o std.gdf result.gdf gamma stdx stdy  
3. gdf2a -o std.txt std.gdf

The result is shown in Figure 2-15. To reproduce these plots, open std.gdf in GPTwin with template std\_xgamma.gdt, select New Window and open again with template std\_ygamma.gdt.

![](images/7c5ea9e23bf33073c50c22e4a198eb7409bf6db0a842fb9375e883e91483b2fc.jpg)

<details>
<summary>line chart</summary>

| gamma | stdx [mm] |
| ----- | --------- |
| 50    | 8.0       |
| 100   | 0.0       |
| 150   | 1.5       |
</details>

![](images/604e9e7cbd81aafe49a0e3d3d4b533252e726d6d1e5f1b20bdb10da831864339.jpg)

<details>
<summary>line chart</summary>

| gamma | stdy [mm] |
| ----- | --------- |
| 50    | 10        |
| 60    | 6         |
| 70    | 4         |
| 80    | 2         |
| 90    | 1         |
| 100   | 0         |
| 110   | 1         |
| 120   | 1.5       |
| 130   | 1.7       |
| 140   | 1.8       |
| 150   | 2         |
</details>

Figure 2-15: Spot size as function of beam energy.

The result shows that the effect of different beam energy on spot size is approximately equal in both planes.

In order to use the same GPT inputfile with and without MR, default values for variables can be defined in the GPT inputfile as shown below:

if( !defined(gamma) ) gamma=100 ; If not defined gamma, then set gamma to 100.

## 2.4 Automatic solving

There are two programs that can be used to instruct GPT to automatically find a set of variables for given objectives and constraints: GDFSOLVE and GDFMGO.

GDFMGO optimizes several conflicting objectives, without a-priori making a decision about the relative relevance. For example, in a beamline where total charge and pulse-duration are conflicting objectives, GDFMGO can make a scatterplot where the result is the trade-off between those objectives, and where each point is fully optimized in all variables. This is ideal for decision making and a great aid in understanding complex systems. The underlying genetic algorithm is extremely robust, but CPU intensive.

GDFSOLVE solves for multi-dimensional roots or one-dimensional objectives using more mathematical tools. It is the more analytic program that uses an estimated Hessian matrix for optimization problems, and the Jacobian for root-finding. It is therefore much faster than GDFMGO, but because it works with derivatives of the objective functions it also is more sensitive to numerical noise.

In this section an electron beam is sent through two quadrupole lenses and needs to be focused at z=1 m. Unlike the previous sections, the beam starts with a finite emittance to be able to make use of the Courant-Snyder GDFA routines. Furthermore, both time and position output is requested to simplify reproduction of the results shown below. Finally the tracking accuracy is increased to ensure stable results if small changes are made to the quadrupole strengths. The complete inputfile is shown in Listing 2-5 where the beam energy gamma and the strengths of the two quadrupoles Q1 and Q2 still need to be specified. All files can be found in the tutorial/gdfsolve folder.

Listing 2-5: GPT inputfile describing a beam through two quadrupole lenses with strengths Q1 and Q2. Both time and position output are requested. Filename: tutorial/gdfsolve/quads.in

```matlab
1. # GPT Tutorial: GDFsolve
2.
3. # A slightly higher accuracy is needed
4. accuracy(5)
5.
6. # Real space of initial beam
7. radius = 6e-3;
8. setparticles("beam",100,me,qe,0.0);
9. setrxydist("beam","u",radius/2, radius);
10. setphidist("beam","u",0,2*pi);
11.
12. # Phase space of initial beam
13. GBr = 10e-3;
14. setGBrxydist("beam","u",GBr/2,GBr);
15. setGBphidist("beam","u",0,2*pi);
16. setGdist("beam","u",gamma,0);
17.
18. # Position the quadrupole lenses
19. quadrupole("wcs","z",0.2, 0.1, Q1);
20. quadrupole("wcs","z",0.5, 0.2, Q2);
21.
22. # Specify output screen
23. snapshot(0,4e-9,0.05e-9);
24. screen("wcs","I", 1.0);
```

![](images/8b530d625b1449ad3117f0edfbf368cef58054600d4096ab3b3b3091bcd8202c.jpg)

<details>
<summary>line chart</summary>

| avgz | stdx [mm] |
|------|-----------|
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 3.0       |
| 0.3  | 3.5       |
| 0.4  | 4.0       |
| 0.5  | 4.3       |
| 0.6  | 4.0       |
| 0.7  | 3.5       |
| 0.8  | 2.5       |
| 0.9  | 1.5       |
| 1.0  | 0.0       |
| 1.1  | 1.8       |
</details>

![](images/3329b8ee1145c67325740250c6971368d43e2f91cc3a0c6d67e5f81e54af1b46.jpg)

<details>
<summary>line chart</summary>

| avgz | stdy [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 2.8       |
| 0.3  | 2.4       |
| 0.4  | 2.0       |
| 0.5  | 1.6       |
| 0.6  | 1.5       |
| 0.7  | 1.6       |
| 0.8  | 1.7       |
| 0.9  | 1.8       |
| 1.0  | 1.9       |
| 1.1  | 2.0       |
</details>

Figure 2-16: Standard deviation of x- and y-size as function of longitudinal position for gamma=100. The initial guess for the quadrupole settings, Q1=3 and Q2=–3 [T/m], does not produce a minimum in both planes at z=1 m.

Figure 2-16 shows the results for gamma=100 with an estimated Q1=3 and Q2=–3 [T/m]. The plots can be reproduced with the following commands and subsequently plotting the file result.gdf.

```batch
gpt -o quads.gdf quads.in gamma=100 Q1=3 Q2=-3
gdfa -o result.gdf quads.gdf time avgz stdx stdy
```

Clearly the beam is not sent through a minimum in the y-plane at z=1 m. The following sections describe how GDFSOLVE can be used to automatically adapt Q1 and Q2 such that a minimum is obtained in both planes.

## 2.4.1 Finding a minimum using GDFsolve

The GDFSOLVE program tries to satisfy multi-dimensional constraints and optimizes beam parameters by varying any number of GPT inputfile variables. This section demonstrates the use of GDFsolve by automatically finding the quadrupole settings of the previous sections. A description of the internal algorithms of GDFSOLVE can be found in sections 1.12.1 to 1.12.2 and more practical information can be found in reference section 3.14.

With some patience and a structured approach, it is possible to find quadrupole settings that produce a minimum in both planes at z=1 m. GDFsolve can do this automatically. The required inputfile for GDFsolve describing the free variables and beam parameters to minimize is shown in Listing 2-6.

Listing 2-6: Inputfile for GDFsolve requesting a minimum in x and y at z=1 m by varying Q1 and Q2. Filename: opti.sol  
1. [VARIABLES]
2. Q1 = +3 ; # Initial value
3. Q1.absdelta = 0.01 ; # Absolute stepsize
4. Q1.min = 0 ;# Q1 must be positive
5.
6. Q2 = -3 ; # Initial value
7. Q2.absdelta = 0.01 ; # Absolute stepsize
8. Q2.max = 0 ;# Q2 must be negative
9.
10. [OPTIMIZE]
11. stdx = 0 ; # Approximate minimum in stdx
12. stdx.position = 1.0 ; # At position z=1 m
13. stdx.abstol = 0.1e-3 ; # Absolute tolerance
14.
15. stdy = 0 ; # Approximate minimum in stdy
16. stdy.position = 1.0 ; # At position z=1 m
17. stdy.abstol = 0.1e-3 ; # Absolute tolerance

The variables Q1 and Q2 are defined in the [VARIABLES] section and start from 3 and –3 respectively. Both Q1 and Q2 have an absolute initial stepsize of 0.01 specified using absdelta. This stepsize is very important. A too small step immediately leads to a local minimum caused by simulation noise. A too large step prevents the algorithm from getting started at all because all steps seem to deviate further from the minimum. When GDFsolve does not work as expected the initial stepsize is the first thing to check. To guarantee that Q1 and Q2 have the correct sign, min and max statements are used.

The [OPTIMIZE] section describes one or more GDFA analysis routines to optimize. Both standard x and y deviation, stdx and stdy, must be as small as possible at a position of 1 m. A change in beam size below

0.1 mm, specified using abstol, is not significant. This tolerance is as important as the absdelta specification for a variable. A too high tolerance regards every solution as a minimum, while a too small tolerance instructs GDFsolve to find a minimum in the simulation noise.

Instead of running GPT directly, we now instruct GDFsolve to run GPT repeatedly to find the desired minimum. Because the beam energy gamma is not specified in the GPT inputfile, it must also be defined on the commandline. The output of GDFsolve corresponds to the best GPT run found and can, just like any other GPT run, be analyzed by GDFA. The correct instructions to run GDFsolve and analyze the results are shown in Listing 2-7. The plotted output of GDFA immediately shows a minimum in both the horizontal and vertical plane, see Figure 2-17. When compared to manually finding a simultaneous minimum in two variables, GDFsolve saves a lot of tedious work in this example.

Listing 2-7: Batch file to run GDFsolve and analyze the obtained minimum with GDFA. Filename: opti.bat.

1. gdfsolve -v -o quads.gdf opti.sol gpt quads.in gamma=100  
2. gdfa -o result.gdf quads.gdf time avgz stdx stdy

![](images/c664186b5f652d495d6a9e24707ed770fa57cc9d35627f13cc9ef5f724cf5757.jpg)

<details>
<summary>line chart</summary>

| avgz | stdx [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 3.0       |
| 0.3  | 3.5       |
| 0.4  | 4.0       |
| 0.5  | 4.5       |
| 0.6  | 4.0       |
| 0.7  | 3.0       |
| 0.8  | 2.0       |
| 0.9  | 1.0       |
| 1.0  | 0.0       |
| 1.1  | 2.0       |
</details>

![](images/3920b28de2b0bd28df137571b2e86eb8a742356a07864fbaa717f9194f08dc85.jpg)

<details>
<summary>line chart</summary>

| avgz | stdy [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 2.8       |
| 0.3  | 2.4       |
| 0.4  | 1.8       |
| 0.5  | 1.2       |
| 0.6  | 0.8       |
| 0.7  | 0.6       |
| 0.8  | 0.4       |
| 0.9  | 0.2       |
| 1.0  | 0.0       |
| 1.1  | 0.2       |
</details>

Figure 2-17: Output of GDFsolve used as optimizer, analyzed with GDFA: A minimum in both the horizontal and vertical plane.

Clearly GDFsolve is able to find the requested minimum by varying Q1 and Q2. To know what settings of Q1 and Q2 correspond to the final minimum, the outputfile can be inspected using GDF2A. Alternatively, the verbose GDFsolve output can be examined. This output, shown when the –v option is specified, shows the progress of GDFsolve after each GPT run as shown in Figure 2-18. The first three columns specify the iteration number N, and the current settings for Q1 and Q2. The following two columns specify the resulting stdx and stdy, where the number between parentheses is the scaled result obtained by dividing by the specified tolerance. The last column is the rms value, the square root of the sum of the squares of the scaled results. This rms column is the value that GDFsolve tries to minimize. As shown in Figure 2-18, GDFsolve works its way in 49 iterations from 3 and –3 for Q1 and Q2 to the final solution of 3.92 and –3.25 [T/m].

<table><tr><td>N</td><td>Q1</td><td>Q2</td><td>stdx</td><td></td><td>stdy</td><td></td><td>rms</td></tr><tr><td>1</td><td>3</td><td>-3</td><td>5.78e-005(</td><td>0.6)</td><td>0.00185(</td><td>18.5)</td><td>( 19.1)</td></tr><tr><td>2</td><td>3.01</td><td>-3</td><td>6.36e-005(</td><td>0.6)</td><td>0.00183(</td><td>18.3)</td><td>( 18.9)</td></tr><tr><td>3</td><td>3.03</td><td>-3</td><td>7.3e-005(</td><td>0.7)</td><td>0.00179(</td><td>17.9)</td><td>( 18.7)</td></tr><tr><td>4</td><td>4.63</td><td>-3</td><td>0.00107(</td><td>10.7)</td><td>0.00174(</td><td>17.4)</td><td>( 28.1)</td></tr><tr><td>5</td><td>3.64</td><td>-3</td><td>0.000445(</td><td>4.4)</td><td>0.000421(</td><td>4.2)</td><td>( 8.7)</td></tr><tr><td>6</td><td>3.7</td><td>-3</td><td>0.00048(</td><td>4.8)</td><td>0.000298(</td><td>3.0)</td><td>( 7.8)</td></tr><tr><td>7</td><td>4.05</td><td>-3</td><td>0.000706(</td><td>7.1)</td><td>0.000494(</td><td>4.9)</td><td>( 12.0)</td></tr><tr><td>8</td><td>3.78</td><td>-3</td><td>0.000535(</td><td>5.4)</td><td>0.000121(</td><td>1.2)</td><td>( 6.6)</td></tr><tr><td>9</td><td>3.89</td><td>-3</td><td>0.000596(</td><td>6.0)</td><td>0.000136(</td><td>1.4)</td><td>( 7.3)</td></tr><tr><td>10</td><td>3.8</td><td>-3</td><td>0.000545(</td><td>5.4)</td><td>9.12e-005(</td><td>0.9)</td><td>( 6.4)</td></tr><tr><td>11</td><td>3.82</td><td>-3</td><td>0.000554(</td><td>5.5)</td><td>7.25e-005(</td><td>0.7)</td><td>( 6.3)</td></tr><tr><td>12</td><td>3.84</td><td>-3</td><td>0.00057(</td><td>5.7)</td><td>7.32e-005(</td><td>0.7)</td><td>( 6.4)</td></tr><tr><td>13</td><td>3.83</td><td>-3</td><td>0.00056(</td><td>5.6)</td><td>6.74e-005(</td><td>0.7)</td><td>( 6.3)</td></tr><tr><td>14</td><td>3.82</td><td>-2.99</td><td>0.00058(</td><td>5.8)</td><td>6.95e-005(</td><td>0.7)</td><td>( 6.5)</td></tr><tr><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td></tr><tr><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td><td>.</td></tr><tr><td>43</td><td>3.92</td><td>-3.25</td><td>1.74e-005(</td><td>0.2)</td><td>6.97e-005(</td><td>0.7)</td><td>( 0.9)</td></tr><tr><td>44</td><td>3.94</td><td>-3.25</td><td>2.55e-005(</td><td>0.3)</td><td>8.26e-005(</td><td>0.8)</td><td>( 1.1)</td></tr><tr><td>45</td><td>3.92</td><td>-3.24</td><td>3.68e-005(</td><td>0.4)</td><td>7.01e-005(</td><td>0.7)</td><td>( 1.1)</td></tr><tr><td>46</td><td>3.92</td><td>-3.27</td><td>3.33e-005(</td><td>0.3)</td><td>7.12e-005(</td><td>0.7)</td><td>( 1.0)</td></tr></table>

<table><tr><td>47</td><td>3.93</td><td>-3.25</td><td>2.28e-005(</td><td>0.2)</td><td>7.61e-005(</td><td>0.8)</td><td>(</td><td>1.0)</td></tr><tr><td>48</td><td>3.91</td><td>-3.25</td><td>1.47e-005(</td><td>0.1)</td><td>7.86e-005(</td><td>0.8)</td><td>(</td><td>0.9)</td></tr><tr><td>49</td><td>3.92</td><td>-3.25</td><td>1.74e-005(</td><td>0.2)</td><td>6.97e-005(</td><td>0.7)</td><td>(</td><td>0.9)</td></tr></table>

Figure 2-18: GDFsolve verbose output showing the progress from 3 and –3 for Q1 and Q2 respectively to the final solution of 3.92 and –3.25 [T/m].

## 2.4.2 Solving for a waist

GDFsolve used as optimizer is a great tool, but 49 iterations for a relatively simple minimization could be a problem. Especially when we realize that when more variables are included the number of iterations often scales with N2 . Your patience will be severely tested when each GPT run contains a non-trivial design including 3D spacecharge calculations. The solution is straightforward: Don’t use the optimizer unless you absolutely have to. In the above case, there is a very good alternative: The waist is not only defined by a minimum in stdx and stdy, but also as a zero in the Courant-Snyder α parameter. Minimizing stdx and stdy is equivalent to finding a zero in CSalphax and CSalphay. Such a root-finding procedure is typically much faster and often more reliable than minimizing a function. The required inputfile for GDFsolve is shown in Listing 2-8.

Listing 2-8: Inputfile for GDFsolve finding a simultaneous zero in Csalphax and CSalphay by varying Q1 and Q2. Filename: root.sol  
1. [VARIABLES]
2. Q1 = +4 ; # Initial value
3. Q1.absdelta = 0.01 ; # Absolute stepsize
4. Q1.min = 0 ;# Q1 must be positive
5.
6. Q2 = -3 ; # Initial value
7. Q2.absdelta = 0.01 ; # Absolute stepsize
8. Q2.max = 0 ;# Q2 must be negative
9.
10. [CONSTRAINTS]
11. CSalphax = 0 ; # CSalphax must be zero
12. CSalphax.position = 1 ; # At position z=1 m
13. CSalphax.abstol = 1 ; # Absolute tolerance
14.
15. CSalphay = 0 ; # CSalphay must be zero
16. CSalphay.position = 1 ; # At position z=1 m
17. CSalphay.abstol = 1 ; # Absolute tolerance

The [VARIABLES] section is identical to Listing 2-6, specifying to vary Q1 and Q2. The initial step used to calculate the derivative is specified with an absdelta of 0.01 and the correct sign is enforced using the min and max statements. To use GDFsolve as root finder, the [OPTIMIZE] section is replaced by a [CONSTRAINTS] section: CSalphax and CSalphay must both be zero at z=1 m. A solution is found when CSalphax and CSalphay are within abstol, in the rms sense, of the target value of zero. For a tolerance of unity, this reduces to a termination criterion of $\sqrt { \mathsf { c s a l p h a x } ^ { 2 } + \mathsf { c s a l p h a y } ^ { 2 } } < 1$ . As shown in Listing 2-9 and Figure 2-19 running GDFsolve and the produced results are almost identical to the minimization case described in section 2.4.1.

Listing 2-9: Batch file to run GDFsolve and analyze the obtained minimum with GDFA. Filename: root.bat.  
1. gdfsolve -v -o quads.gdf root.sol gpt quads.in gamma=100
2. gdfa -o result.gdf quads.gdf time avgz stdx stdy

![](images/f9435960574520c7cb19c6540b9023fb213929691c5dd3b4c4f3a828eea21d55.jpg)

<details>
<summary>line chart</summary>

| avgz | stdx [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 3.0       |
| 0.3  | 3.5       |
| 0.4  | 4.0       |
| 0.5  | 4.8       |
| 0.6  | 4.5       |
| 0.7  | 3.5       |
| 0.8  | 2.5       |
| 0.9  | 1.5       |
| 1.0  | 0.0       |
| 1.1  | 2.0       |
</details>

![](images/b0c907899c7dd123ea14931adbefc6c561f1ca6656abfc82c96ce9aabb82560f.jpg)

<details>
<summary>line chart</summary>

| avgz | stdy [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 2.8       |
| 0.3  | 2.4       |
| 0.4  | 1.8       |
| 0.5  | 1.2       |
| 0.6  | 0.8       |
| 0.7  | 0.6       |
| 0.8  | 0.4       |
| 0.9  | 0.2       |
| 1.0  | 0.0       |
| 1.1  | 0.2       |
</details>

Figure 2-19: Output of GDFsolve used as root-finder, analyzed with GDFA: A minimum in both the horizontal and vertical plane.

The length of the verbose output shown in Figure 2-20 shows the big advantage of the root-finder approach. It takes only 5, compared to 49, attempts to get Q1 and Q2 to 3.93 and –3.26. This is plus or minus the specified absdelta, with about an order of magnitude improvement in CPU time. The reason for this improvent is a completely different algorithm for the root finder. The first function evaluation is identical, but then the Jacobian matrix is estimated by varying each variable an amount of absdelta. These lines are indicated by a J, and only the difference with the previous run is shown. After the first three runs, a matrix-inversion in GDFsolve yields the first new attempt shown in run number four. A small correction to the Jacobian is then applied and the fifth estimate is already on target.

<table><tr><td>N</td><td>Q1</td><td>Q2</td><td colspan="2">CSalphax</td><td colspan="2">CSalphay</td><td>rms</td></tr><tr><td>1</td><td>4</td><td>-3</td><td>40.5(</td><td>40.5)</td><td>-7.22(</td><td>-7.2)</td><td>( 41.2)</td></tr><tr><td>2J</td><td>0.01</td><td></td><td>0.364(</td><td>0.4)</td><td>-0.502(</td><td>-0.5)</td><td></td></tr><tr><td>3J</td><td></td><td>0.01</td><td>1.41(</td><td>1.4)</td><td>-0.198(</td><td>-0.2)</td><td></td></tr><tr><td>4</td><td>3.97</td><td>-3.28</td><td>-2.22(</td><td>-2.2)</td><td>-1.32(</td><td>-1.3)</td><td>( 2.6)</td></tr><tr><td>5</td><td>3.93</td><td>-3.26</td><td>0.444(</td><td>0.4)</td><td>-0.442(</td><td>-0.4)</td><td>( 0.6)</td></tr></table>

Figure 2-20: GDFsolve verbose output showing the progress from 4 and –3 for Q1 and Q2 respectively to the final solution of 3.93 and –3.26 [T/m].

Is it really that simple to change from minimization to root-finding? Unfortunately, no. Root-finding is fundamentally different from optimization, and typically new (undesired) solutions are introduced. With good initial estimates this provides no problem, but when we start Q1 and Q2 for example from +2 and –2 the results as shown in Figure 2-21 are produced: A collimated beam in the y-plane also produces a zero CSalphay, but this was not what we were looking for.

![](images/4fde0fe1d066b6684f90daffc7a4c6f38d0089965797928726def1452517ed73.jpg)

<details>
<summary>line chart</summary>

| avgz | stdx [mm] |
| ---- | --------- |
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 3.0       |
| 0.3  | 3.5       |
| 0.4  | 4.0       |
| 0.5  | 4.5       |
| 0.6  | 4.0       |
| 0.7  | 3.0       |
| 0.8  | 2.0       |
| 0.9  | 1.0       |
| 1.0  | 0.0       |
| 1.1  | 2.0       |
</details>

![](images/8e81f31902e7d35cf694b2bd1746f2b434a0c2f1f1fa542e38f06c244b859170.jpg)

<details>
<summary>line chart</summary>

| avgz | stdy [mm] |
|------|-----------|
| 0.0  | 3.0       |
| 0.1  | 3.0       |
| 0.2  | 2.8       |
| 0.3  | 2.4       |
| 0.4  | 2.0       |
| 0.5  | 1.6       |
| 0.6  | 1.4       |
| 0.7  | 1.4       |
| 0.8  | 1.4       |
| 0.9  | 1.4       |
| 1.0  | 1.4       |
| 1.1  | 1.4       |
</details>

Figure 2-21: Undesired solution for Q1 and Q2 starting from an initial estimate of +2 and –2 respectively.

## 2.4.3 Scanning GDFSOLVE using MR

Scanning a GDFsolve command using MR allows you to calculate optimal variable values as function of any other variable. It is not the typical thing to do as a novice GPT user. To explain the procedure, the previous example of section 2.4.2 is continued while scanning the beam energy gamma using MR.

Listing 2-10: While MR scans the beam energy gamma, GDFsolve is used to find the optimal settings for Q1 and Q2.

Filename: scan.bat

1. mr -v -o quads.gdf gamma.mr gdfsolve root.sol gpt quads.in  
2. gdfa -o result.gdf quads.gdf time avgz stdx stdy  
3. gdfa -o Q12.gdf quads.gdf gamma Q1 Q2

where the file gamma.mr contains the following line:

1. gamma 90 110 5

As shown in Listing 2-10 the first line of the batch file runs MR with gamma varying from 90 to 110 as described in the file gamma.mr. Instead of directly running GPT with the quads.in file, GDFsolve is used to find the corresponding waist described in the root.sol file with identical constraints as described in section 2.4.2. The output of all this, quads.gdf, contains the best results for every gamma. Here we go one step further: Plotting the optimal Q1 and Q2 as function of gamma. The values for Q1 and Q2 are written in the outputfile which can be inspected using GDF2A:

gdf2a –o result.txt result.gdf

In order to plot the results using GPTwin, two short custom GDFA programs need to be written:

int Q1\_func( double \*result ) { return( gdfmgetval( "Q1", result ) ) ; }

int Q2\_func( double \*result ) { return( gdfmgetval( "Q2", result ) ) ; }

The procedure how to add these functions is explained in the GPT Custom Elements documentation. After these programs have been added, the last GDFA line calculates Q1 and Q2 as function of gamma in the file Q12.gdf. The result is a perfectly linear correspondence, as shown in Figure 2-22.

![](images/e1ecafdcb8e03cfd89441f8f32cb7e86ec841c6d7d26045c71532c3c113a231e.jpg)

<details>
<summary>line chart</summary>

| gamma | Q1   |
| ----- | ---- |
| 90    | 3.5  |
| 110   | 4.3  |
</details>

![](images/6375edf2f720ffd72cd3cde64e88a3b6f91c89946f039f8dbd62d2a1d35141c5.jpg)

<details>
<summary>line chart</summary>

| gamma | Q2   |
| ----- | ---- |
| 90    | -2.9 |
| 110   | -3.6 |
</details>

Figure 2-22: Optimum values for Q1 and Q2 as function of gamma.

## 2.4.4 Multi-objective: GDFMGO

We continue here with the same example of focusing a beam with two quadrupoles, but now as a multi-objective problem. Our two objectives are to minimize stdx and stdy, in order to see how one depends on the other. In other words, we want to know how much bigger stdy becomes if we try to further reduce stdx. Such multi-objective optimization is the realm of GDFMGO, and the inputfile to accomplish this is given in Listing 2-11.

Listing 2-11: Inputfile for GDFMGO to optimize for both stdx and stdy. Filename: opti.mgo  
1. [OPTIONS]
2. populationsize=200 ;    # To make nice plots, not really needed
3.
4. [VARIABLES]
5. Q1.min = 0 ;    # Q1 must be between
6. Q1.max = 10 ;    # 0 and 10
7.
8. Q2.min = -10 ;    # Q2 must be between
9. Q2.max = 0 ;# -10 and 0
10.
11. [OPTIMIZE]
12. stdx.position = 1.0 ;    # We look at z=1 m
13. stdx.max = 0.002 ;    # Beam must be smaller than 2 mm
14.
15. stdy.position = 1.0 ;    # Idem for stdy
16. stdy.max = 0.002 ;    #

When using GDFMGO it is not needed, or even possible, to specify deltas and tolerances for the variables and objectives. Here the population size is overwritten to 200 to make nicer plots. The default values work pretty well in most cases. Furthermore, to make the example more interesting, we changed the initial zero energy spread and created quadsmgo.in:

16. setGdist("beam","u",gamma,gamma/5) ;

Now we are ready to run GPT via GDFMGO to automatically get the trade-off between stdx and stdy:

gdfmgo –v –o quads.gdf opti.mgo gpt –j 1 quadsmgo.in gamma=100

The results can be plotted from quads.gdf with templates stdxy.gdt and q1q2.gdt. To illustrate the genetic algorithm, the 1st, 5th, 10th and final generations are shown in Figure 2-23. The code starts by randomly filling variable space for Q1 and Q2, based on the min and max values for the variables Q1 and Q2. The simulation results for stdx and stdy are subsequently ranked and only the best ones are candidates for further attempts. The ranking is shown as color coding in the plots, ranging from blue (good) to red (worse). The initial attempt seems hopeless, but already after 5 generations significant progress is observable: Quite a few results are below the 2 mm threshold as set in the mgo file, and the area in variable space is significantly reduced. At the 10th iteration, the Pareto front is already reached with very good approximation, see the dark blue datapoints. The sampling however is rather poor because too many points are still too far out, so the optimizer continues. At the final generation, number 31 in this case, the desired result is reached. It can be seen that above approximately 0.3 mm you can reduce both stdx and stdy, but if you want to reduce either below that value, you pay a big price in the other dimension.

Note that the large area in variable space for Q1 and Q2 has fully collapsed to a parametric line. The meaning of this line is that if you want a small stdx and a small stdy, you only have to consider combinations of Q1 and Q2 that lie on this line. The initial 2D problem has hereby collapsed into a 1D problem. The final dimensionality is always the number of objectives minus one, regardless of the number of variables. This spectacular reduction of dimensionality is an intrinsic feature of the multi-objective approach, and this makes it such a useful tool for decision making.

![](images/56d949f4999e7a0d857d3f7c25f6ea9c7d31518280a841b59343a77970b0c0e5.jpg)

<details>
<summary>scatter plot</summary>

| stdx [mm] | stdy [mm] | Group |
| --- | --- | --- |
| 0.2 | 6.0 | Blue |
| 0.3 | 5.5 | Blue |
| 0.4 | 5.0 | Blue |
| 0.5 | 4.5 | Blue |
| 0.6 | 4.0 | Blue |
| 0.7 | 3.5 | Blue |
| 0.8 | 3.0 | Blue |
| 0.9 | 2.5 | Blue |
| 1.0 | 2.0 | Blue |
| 1.1 | 1.5 | Blue |
| 1.2 | 1.0 | Blue |
| 1.3 | 0.5 | Blue |
| 1.4 | 0.2 | Blue |
| 1.5 | 0.5 | Blue |
| 1.6 | 0.8 | Blue |
| 1.7 | 1.1 | Blue |
| 1.8 | 1.4 | Blue |
| 1.9 | 1.7 | Blue |
| 2.0 | 2.0 | Blue |
| 2.1 | 2.3 | Blue |
| 2.2 | 2.6 | Blue |
| 2.3 | 2.9 | Blue |
| 2.4 | 3.2 | Blue |
| 2.5 | 3.5 | Blue |
| 2.6 | 3.8 | Blue |
| 2.7 | 4.1 | Blue |
| 2.8 | 4.4 | Blue |
| 2.9 | 4.7 | Blue |
| 3.0 | 5.0 | Blue |
| 3.1 | 5.3 | Blue |
| 3.2 | 5.6 | Blue |
| 3.3 | 5.9 | Blue |
| 3.4 | 6.2 | Blue |
| 3.5 | 6.5 | Blue |
| 3.6 | 6.8 | Blue |
| 3.7 | 7.1 | Blue |
| 3.8 | 7.4 | Blue |
| 3.9 | 7.7 | Blue |
| 4.0 | 8.0 | Blue |
| 4.1 | 8.3 | Blue |
| 4.2 | 8.6 | Blue |
| 4.3 | 8.9 | Blue |
| 4.4 | 9.2 | Blue |
| 4.5 | 9.5 | Blue |
| 4.6 | 9.8 | Blue |
| 4.7 | 10.1 | Blue |
| 4.8 | 10.4 | Blue |
| 4.9 | 10.7 | Blue |
| 5.0 | 11.0 | Blue |
| 5.1 | 11.3 | Blue |
| 5.2 | 11.6 | Blue |
| 5.3 | 11.9 | Blue |
| 5.4 | 12.2 | Blue |
| 5.5 | 12.5 | Blue |
| 5.6 | 12.8 | Blue |
| 5.7 | 13.1 | Blue |
| 5.8 | 13.4 | Blue |
| 5.9 | 13.7 | Blue |
| 6.0 | 14.0 | Blue |
| 6.1 | 14.3 | Blue |
| 6.2 | 14.6 | Blue |
| 6.3 | 14.9 | Blue |
| 6.4 | 15.2 | Blue |
| 6.5 | 15.5 | Blue |
| 6.6 | 15.8 | Blue |
| 6.7 | 16.1 | Blue |
| 6.8 | 16.4 | Blue |
| 6.9 | 16.7 | Blue |
| 7.0 | 17.0 | Blue |
| 7.1 | 17.3 | Blue |
| 7.2 | 17.6 | Blue |
| 7.3 | 17.9 | Blue |
| 7.4 | 18.2 | Blue |
| 7.5 | 18.5 | Blue |
| 7.6 | 18.8 | Blue |
| 7.7 | 19.1 | Blue |
| 7.8 | 19.4 | Blue |
| 7.9 | 19.7 | Blue |
| 8.0 | 20.0 | Blue |
| - | - | Green |
| - | - | Red |
| - | - | Yellow |
| - | - | Orange |
| - | - | Pink |
| - | - | Grey |
| - | - | Light Pink |
| - | - | Dark Pink |
| - | - | Dark Grey |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey Pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey pink |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey red |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
| - | - | Grey orange |
</details>

![](images/9af30abce2d8cdf28a55b090ccfd8d3d7c149c16354fc75007d4c5bd90097afa.jpg)

<details>
<summary>scatter plot</summary>

| Q1 | Q2 | Group |
| --- | --- | --- |
| 0 | 0 | Green |
| 0 | -2 | Blue |
| 0 | -4 | Green |
| 0 | -6 | Green |
| 0 | -8 | Yellow |
| 0 | -10 | Red |
| 1 | 0 | Green |
| 1 | -2 | Blue |
| 1 | -4 | Green |
| 1 | -6 | Green |
| 1 | -8 | Yellow |
| 1 | -10 | Red |
| 2 | 0 | Green |
| 2 | -2 | Blue |
| 2 | -4 | Green |
| 2 | -6 | Green |
| 2 | -8 | Yellow |
| 2 | -10 | Red |
| 3 | 0 | Green |
| 3 | -2 | Blue |
| 3 | -4 | Green |
| 3 | -6 | Green |
| 3 | -8 | Yellow |
| 3 | -10 | Red |
| 4 | 0 | Green |
| 4 | -2 | Blue |
| 4 | -4 | Green |
| 4 | -6 | Green |
| 4 | -8 | Yellow |
| 4 | -10 | Red |
| 5 | 0 | Green |
| 5 | -2 | Blue |
| 5 | -4 | Green |
| 5 | -6 | Green |
| 5 | -8 | Yellow |
| 5 | -10 | Red |
| 6 | 0 | Green |
| 6 | -2 | Blue |
| 6 | -4 | Green |
| 6 | -6 | Green |
| 6 | -8 | Yellow |
| 6 | -10 | Red |
| 7 | 0 | Green |
| 7 | -2 | Blue |
| 7 | -4 | Green |
| 7 | -6 | Green |
| 7 | -8 | Yellow |
| 7 | -10 | Red |
| 8 | 0 | Green |
| 8 | -2 | Blue |
| 8 | -4 | Green |
| 8 | -6 | Green |
| 8 | -8 | Yellow |
| 8 | -10 | Red |
| 9 | 0 | Green |
| 9 | -2 | Blue |
| 9 | -4 | Green |
| 9 | -6 | Green |
| 9 | -8 | Yellow |
| 9 | -10 | Red |
</details>

![](images/073543dbbd0bfe08730c31bd6f22e0ace0f61e6f56c71a33dad15fd1fc116f4b.jpg)

<details>
<summary>scatter plot</summary>

| stdx [mm] | stdy [mm] | Group |
| --- | --- | --- |
| 0.2 | 5.0 | Blue |
| 0.3 | 4.5 | Yellow |
| 0.4 | 4.0 | Green |
| 0.5 | 3.5 | Red |
| 0.6 | 3.0 | Cyan |
| 0.7 | 2.5 | Blue |
| 0.8 | 2.0 | Yellow |
| 0.9 | 1.5 | Green |
| 1.0 | 1.0 | Red |
| 1.1 | 0.5 | Cyan |
| 1.2 | 0.2 | Blue |
| 1.3 | 0.5 | Yellow |
| 1.4 | 0.8 | Green |
| 1.5 | 1.0 | Red |
| 1.6 | 1.2 | Cyan |
| 1.7 | 1.5 | Blue |
| 1.8 | 1.8 | Yellow |
| 1.9 | 2.0 | Green |
| 2.0 | 2.2 | Red |
| 2.1 | 2.5 | Cyan |
| 2.2 | 2.8 | Blue |
| 2.3 | 3.0 | Yellow |
| 2.4 | 3.2 | Green |
| 2.5 | 3.5 | Red |
| 2.6 | 3.8 | Cyan |
| 2.7 | 4.0 | Blue |
| 2.8 | 4.2 | Yellow |
| 2.9 | 4.5 | Green |
| 3.0 | 4.8 | Red |
| 3.1 | 5.0 | Cyan |
| 3.2 | 5.2 | Blue |
| 3.3 | 5.5 | Yellow |
| 3.4 | 5.8 | Green |
| 3.5 | 6.0 | Red |
| 3.6 | 6.2 | Cyan |
| 3.7 | 6.5 | Blue |
| 3.8 | 6.8 | Yellow |
| 3.9 | 7.0 | Green |
| 4.0 | 7.2 | Red |
| 4.1 | 7.5 | Cyan |
| 4.2 | 7.8 | Blue |
| 4.3 | 8.0 | Yellow |
| 4.4 | 8.2 | Green |
| 4.5 | 8.5 | Red |
| 4.6 | 8.8 | Cyan |
| 4.7 | 9.0 | Blue |
| 4.8 | 9.2 | Yellow |
| 4.9 | 9.5 | Green |
| 5.0 | 9.8 | Red |
| 5.1 | 10.0 | Cyan |
| 5.2 | 10.2 | Blue |
| 5.3 | 10.5 | Yellow |
| 5.4 | 10.8 | Green |
| 5.5 | 11.0 | Red |
| 5.6 | 11.2 | Cyan |
| 5.7 | 11.5 | Blue |
| 5.8 | 11.8 | Yellow |
| 5.9 | 12.0 | Green |
| 6.0 | 12.2 | Red |
| 6.1 | 12.5 | Cyan |
| 6.2 | 12.8 | Blue |
| 6.3 | 13.0 | Yellow |
| 6.4 | 13.2 | Green |
| 6.5 | 13.5 | Red |
| 6.6 | 13.8 | Cyan |
| 6.7 | 14.0 | Blue |
| 6.8 | 14.2 | Yellow |
| 6.9 | 14.5 | Green |
| 7.0 | 14.8 | Red |
| 7.1 | 15.0 | Cyan |
| 7.2 | 15.2 | Blue |
| 7.3 | 15.5 | Yellow |
| 7.4 | 15.8 | Green |
| 7.5 | 16.0 | Red |
| 7.6 | 16.2 | Cyan |
| 7.7 | 16.5 | Blue |
| 7.8 | 16.8 | Yellow |
| 7.9 | 17.0 | Green |
| 8.0 | 17.2 | Red |
| 8.1 | 17.5 | Cyan |
| 8.2 | 17.8 | Blue |
| 8.3 | 18.0 | Yellow |
| 8.4 | 18.2 | Green |
| 8.5 | 18.5 | Red |
| 8.6 | 18.8 | Cyan |
| 8.7 | 19.0 | Blue |
| 8.8 | 19.2 | Yellow |
| 8.9 | 19.5 | Green |
| 9.0 | 19.8 | Red |
| 9.1 | 20.0 | Cyan |
| 9.2 | 20.2 | Blue |
| 9.3 | 20.5 | Yellow |
| 9.4 | 20.8 | Green |
| 9.5 | 21.0 | Red |
| 9.6 | 21.2 | Cyan |
| 9.7 | 21.5 | Blue |
| 9.8 | 21.8 | Yellow |
| 9.9 | 22.0 | Green |
| 10.0 | - | Red |
| - | - | Cyan |
| - | - | Blue |
| - | - | Yellow |
| - | - | Green |
| - | - | Red |
| - | - | Cyan |
| - | - | Blue |
| - | - | Yellow |
| - | - | Green |
| - | - | Red |
| - | - | Cyan |
| - | - | Blue |
| - | - | Yellow |
| - | - | Green |
</details>

![](images/ff4f2bb49c9c5c57ff0970cef02f02f183a8a39a826a3694f03425e1a4cf8ca6.jpg)

<details>
<summary>scatter plot</summary>

| Q1 | Q2 |
|----|----|
| 0.5 | -2.0 |
| 1.0 | -2.5 |
| 1.5 | -3.0 |
| 2.0 | -3.5 |
| 2.5 | -4.0 |
| 3.0 | -4.5 |
| 3.5 | -5.0 |
| 4.0 | -4.5 |
| 4.5 | -4.0 |
| 5.0 | -3.5 |
| 5.5 | -3.0 |
| 6.0 | -2.5 |
</details>

![](images/612b66bc7aaff1d6513b51b543d4d895b51d9370776f82703843ceb2da9c0be4.jpg)

<details>
<summary>scatterplot</summary>

| stdx [mm] | stdy [mm] |
| --------- | --------- |
| 0.0       | 2.0       |
| 0.1       | 1.8       |
| 0.2       | 1.6       |
| 0.3       | 1.4       |
| 0.4       | 1.2       |
| 0.5       | 1.0       |
| 0.6       | 0.8       |
| 0.7       | 0.6       |
| 0.8       | 0.4       |
| 0.9       | 0.2       |
| 1.0       | 0.1       |
| 1.1       | 0.05      |
| 1.2       | 0.02      |
| 1.3       | 0.01      |
| 1.4       | 0.005     |
| 1.5       | 0.002     |
| 1.6       | 0.001     |
| 1.7       | 0.0005    |
| 1.8       | 0.0002    |
| 1.9       | 0.0001    |
| 2.0       | 0.00005   |
</details>

![](images/6fbc8f50fb4d43a7793eb4590047482686271c90e93863a6cd67d58057d1f269.jpg)

<details>
<summary>scatter plot</summary>

| Q1    | Q2    |
|-------|-------|
| 3.0   | -2.9  |
| 3.1   | -2.95 |
| 3.2   | -3.0  |
| 3.3   | -3.05 |
| 3.4   | -3.1  |
| 3.5   | -2.4  |
| 3.6   | -2.7  |
| 3.7   | -2.8  |
| 3.8   | -2.9  |
| 3.9   | -3.0  |
| 4.0   | -3.6  |
| 4.1   | -3.4  |
| 4.2   | -3.3  |
| 4.3   | -3.2  |
| 4.4   | -3.1  |
| 4.5   | -3.0  |
</details>

![](images/6a52d5c5537655a22a51232e80d12e0104bfd30072d41ccdf78010ffcb6e2a54.jpg)

<details>
<summary>scatterplot</summary>

| stdx [mm] | stdy [mm] |
| --------- | --------- |
| 0.0       | 2.0       |
| 0.1       | 1.8       |
| 0.2       | 1.5       |
| 0.3       | 1.2       |
| 0.4       | 0.8       |
| 0.5       | 0.4       |
| 0.6       | 0.3       |
| 0.7       | 0.25      |
| 0.8       | 0.2       |
| 0.9       | 0.15      |
| 1.0       | 0.1       |
| 1.1       | 0.05      |
| 1.2       | 0.02      |
| 1.3       | 0.01      |
</details>

![](images/623cab259b2f5eb5aa905386e5c3d1adff3bc2b191fae46263ced7f01136bb56.jpg)

<details>
<summary>scatter plot</summary>

| Q1    | Q2    |
|-------|-------|
| 3.0   | -3.0  |
| 3.1   | -3.05 |
| 3.2   | -3.1  |
| 3.3   | -3.15 |
| 3.4   | -3.2  |
| 3.5   | -2.4  |
| 3.6   | -2.6  |
| 3.7   | -2.8  |
| 3.8   | -3.2  |
</details>

Figure 2-23: Evolution towards minimum values for both stdx and stdy automatically obtained with GDFMGO.

Especially in the early stages of optimization, GDFMGO might run GPT with parameters very far off realistic settings. This can result in a significant waste of CPU time because unrealistic settings tend to consume relatively large amounts of computational power. It is therefore recommended to always add setrlimit("CPU",N,M) to the GPT inputfile, especially when running on large clusters. This instructs GPT to finish the timestep and abort a run softly after N seconds CPU time, while enforcing a hard-limit of M seconds.

## 2.5 Electrostatic accelerator

This GPT simulation contains only one particle that is accelerated in a homogeneous electric field. This particle starts at the origin and is accelerated over 1 meter by a constant electric field of 1 MV/m. It allows us to test the numerical results with analytical expressions. More realistic accelerator models are typically included using the map2D\_E element, described in section 4.7.5. Parameters of interest are z, β? and γ. First we will explain the inputfile and then verify the results quantitatively.

The GPT inputfile located in the tutorial/accel folder is shown in Listing 2-12. The batch file accel.bat can be used to run the example.

Listing 2-12: GPT inputfile with homogeneous acceleration field: tutorial/accel/accel.in  
```txt
1. # GPT Tutorial: Electrostatic accelerator
2.
3. # Homogeneous E-field: 1MV/m
4. erect("wcs", "z",0.5, 1,1,1, -1e6);
5.
6. # Position particle at origin with zero velocity
7. setstartpar("beam",0,0,0, 0,0,0);
8.
9. # Output from 0 to 6 ns every 0.1 ns
10. snapshot(0, 6e-9, 0.1e-9);
```

Line 4 positions an erect, see section 4.5.4, a uniform homogeneous electric field bounded by a rectangular box. The center of the box is at 0.5 m and all the box dimensions are 1 m. The electric field strength is 1 MV/m. Line 7 starts one particle at the origin with zero velocity using setstartpar, see section 4.2.1.10. Line 10 instructs the GPT kernel to generate output every 0.1 ns upto 6 ns.

The instruction to run GPT is:

gpt -o result.gdf accel.in

The outputfile, result.gdf, contains the particle coordinates as function of time, in a format devised for more than one particle to output. We want to plot the z-, β- and γ-coordinates of the single particle, but this can not be done immediately. As can be verified using gdf2a result.gdf, the outputfile has the following structure:

![](images/f73b6c79d302becc621718644f18c9c2243a33a6ff46523ecf67503b75c63d1d.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  A["time=0.0 ns"] --> B["particle coordinates"]
  C["time=0.1 ns"] --> D["particle coordinates"]
  E["..."] --> F["particle coordinates"]
  G["time=6.0 ns"] --> H["particle coordinates"]
```
</details>

When plotted directly, such a file produces 61 plots containing just one point. What is needed is a GDF file with the following structure:

<table><tr><td>z</td><td>βz</td><td>γ</td><td>time</td></tr><tr><td>...</td><td>...</td><td>...</td><td>0.0 ns</td></tr><tr><td>...</td><td>...</td><td>...</td><td>0.1 ns</td></tr><tr><td>⋮</td><td>⋮</td><td>⋮</td><td>⋮</td></tr><tr><td>...</td><td>...</td><td>...</td><td>6.0 ns</td></tr></table>

Such output can easily be obtained with the GDFTRANS program, but also with GDFA:

gdfa -o avg.gdf result.gdf time avgz avgBz avgG

Taking the average of just one particle is the same as returning the particle coordinates. Since the programs to calculate averages are standard in GDFA, these can conveniently be used. avgBz calculates the average normalized velocity in the z-direction, avgG calculates the average Lorentz factor. The group\_by variable is time, because the points in the plot are all calculated at different times. Whether to use GDFTRANS or GDFA is a matter of taste, though we prefer GDFA because it allows us to switch between single- and multiple-particle simulations. The results are graphically shown in Figure 2-24.

![](images/dbc4d4b561c6699fc41bdd166350b727ffeec38da437975ec82b8a3878af9370.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | avgBz |
| -------- | ----- |
| 0.0      | 0.0   |
| 0.1      | 0.4   |
| 0.2      | 0.6   |
| 0.3      | 0.7   |
| 0.4      | 0.8   |
| 0.5      | 0.85  |
| 0.6      | 0.9   |
| 0.7      | 0.92  |
| 0.8      | 0.94  |
| 0.9      | 0.95  |
| 1.0      | 0.96  |
| 1.1      | 0.97  |
| 1.2      | 0.98  |
| 1.3      | 0.99  |
</details>

![](images/f6e95d01b6f41c63424ce15367cabb57f54feef843be2c9ae2e9759ec9ea29f6.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | avgG |
| -------- | ---- |
| 0.0      | 1.0  |
| 1.0      | 2.9  |
| 1.3      | 3.0  |
</details>

Figure 2-24: Normalized longitudinal velocity (left) and corresponding Lorentz factor (right) for an electron in a uniform acceleration field of 1 MV/m.

As expected the velocity $\beta \mathbf { z } = \mathbf { v } \mathbf { z } / \alpha$ increases sharply in the beginning but then flattens asymptotically to 1 as the Lorentz factor $\gamma = 1 / \sqrt { 1 - \beta ^ { 2 } }$ starts to differ significantly from unity. The Lorentz factor of the particle increases monotonically, because the acceleration force is constant. $\mathbf { A } \mathbf { t } z { = } 1$ the particle is at the end of the accelerator, beyond which βz and γ remain constant.

To plot the kinetic energy of an electron, the following relation can be used:

$$
T [ e V ] = (\gamma - 1) m c ^ {2} / | q |
$$

$$
T [ M e V ] \approx 0. 5 1 1 \gamma - 0. 5 1 1 \tag {2.1}
$$

In other words, setting scale to 0.511 and offset to –0.511 converts the Lorentz factor of an electron to kinetic energy in MeV. The result is shown in Figure 2-25.

![](images/8a7cbbbd532c06dd62622ab8cc90735d92396a337606ee01fdb85ad322f3eb60.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | Energy [MeV] |
| -------- | ------------ |
| 0.0      | 0.0          |
| 0.1      | 0.1          |
| 0.2      | 0.2          |
| 0.3      | 0.3          |
| 0.4      | 0.4          |
| 0.5      | 0.5          |
| 0.6      | 0.6          |
| 0.7      | 0.7          |
| 0.8      | 0.8          |
| 0.9      | 0.9          |
| 1.0      | 1.0          |
| 1.1      | 1.0          |
| 1.2      | 1.0          |
| 1.3      | 1.0          |
</details>

Figure 2-25: Kinetic energy of an electron accelerated in a uniform 1 MV/m electric field.

## 2.6 Accuracy

The quality of the numerical results as produced by GPT depends mainly on the following two factors:

The number of particles in the simulation  
The specified accuracy

Increasing the number of macro-particles in a simulation generally gives a more accurate result, especially for macroscopic quantities. For large numbers of particles the accuracy generally increases with the square root of the number of particles. The needed CPU time however increases at least linear with the number of particles. Therefore using more particles than necessary is not recommended.

Using accuracy the number of significant digits in the individual particle coordinates can be specified to the GPT kernel. We refer to section 1.8 for a detailed description of the Runge-Kutta dynamic stepsize algorithm and section 4.3.2 for the accuracy reference.

Consider for example the set-up of the previous section: A single particle accelerated over 1 meter in a homogeneous electric field with E=1 MV/m. Listing 2-13 contains the corresponding GPT inputfile where output is generated by a screen at z=2 m. The calculation accuracy is a variable named acc.

Listing 2-13: GPT inputfile for electrostatic accelerator producing output z=2 meter with variable accuracy: tutorial/accuracy/accuracy.in  
```julia
1. # GPT Tutorial: Accuracy of the electrostatic accelerator
2.
3. # Accuracy to be used
4. accuracy( acc );
5.
6. # Homogeneous E-field
7. erect( "wcs", "z", 1/2, 1, 1, 1, -1e6 );
8.
9. # Position particle at origin with zero velocity
10. setstartpar("beam", 0, 0, 0, 0, 0, 0);
11.
12. # Output at z=2 m
13. screen( "wcs", "I", 2 );
```

The analytical expression for γ when z>1 m is:

$$
\gamma_ {z > 1} = 1 + E _ {\mathrm{kin}} / E _ {0} \tag {2.2}
$$

where Ekin=qE and E0=mc2 . For 1 MV/m this yields: γ ≈2.956935103.

An example of using this inputfile, see acc5.bat, with an accuracy of 5 is:  
```txt
1. gpt -o acc5.gdf accuracy.in acc=5
2. gdf2a -w 16 acc5.gdf
The -w 16 option specifies a larger column width to print more significant digits. The result is: γ = 2.956703025
```

Using MR a complete scan can be made:  
```txt
1. mr -v -o result.gdf accuracy.mr gpt accuracy.in
2. gdfa -o acc.gdf result.gdf acc avgG tutacc numderivs
```

Where the file accuracy.mr contains the following line:

```txt
1. acc 4 10 0.05
```

This scans the variable acc from 4 to 10 in steps of 0.05. The Lorentz factor γ is then grouped by acc using GDFA. The number of significant digits and required CPU time as function of acc are shown in Figure 2-26. To plot the result with GDFA, we use a custom program to calculate the number of significant digits d:

$$
d = - \log 1 0 ((\gamma - \gamma_ {\mathrm{ref}}) / \gamma_ {\mathrm{ref}}) \tag {2.3}
$$

We refer to the GPT Custom Elements documentation for a description of custom GDFA programs.

![](images/9b8b1455b358849289b1d4b6cf9fd9812ee8f2ebb33761448adabd9264f016b1.jpg)

<details>
<summary>scatterplot</summary>

| acc | Significant digits |
| --- | --- |
| 4.0 | 3.2 |
| 4.1 | 3.5 |
| 4.2 | 3.7 |
| 4.3 | 3.9 |
| 4.4 | 4.1 |
| 4.5 | 4.3 |
| 4.6 | 4.5 |
| 4.7 | 4.7 |
| 4.8 | 4.9 |
| 4.9 | 5.1 |
| 5.0 | 5.3 |
| 5.1 | 5.5 |
| 5.2 | 5.7 |
| 5.3 | 5.9 |
| 5.4 | 6.1 |
| 5.5 | 6.3 |
| 5.6 | 6.5 |
| 5.7 | 6.7 |
| 5.8 | 6.9 |
| 5.9 | 7.1 |
| 6.0 | 7.3 |
| 6.1 | 7.5 |
| 6.2 | 7.7 |
| 6.3 | 7.9 |
| 6.4 | 8.1 |
| 6.5 | 8.3 |
| 6.6 | 8.5 |
| 6.7 | 8.7 |
| 6.8 | 8.9 |
| 6.9 | 9.1 |
| 7.0 | 9.3 |
| 7.1 | 9.5 |
| 7.2 | 9.7 |
| 7.3 | 9.9 |
| 7.4 | 10.1 |
| 7.5 | 10.3 |
| 7.6 | 10.5 |
| 7.7 | 10.7 |
| 7.8 | 10.9 |
| 7.9 | 11.1 |
| 8.0 | 11.3 |
| 8.1 | 11.5 |
| 8.2 | 11.7 |
| 8.3 | 11.9 |
| 8.4 | 12.1 |
| 8.5 | 12.3 |
| 8.6 | 12.5 |
| 8.7 | 12.7 |
| 8.8 | 12.9 |
| 8.9 | 13.1 |
| 9.0 | 13.3 |
| 9.1 | 13.5 |
| 9.2 | 13.7 |
| 9.3 | 13.9 |
| 9.4 | 14.1 |
| 9.5 | 14.3 |
| 9.6 | 14.5 |
| 9.7 | 14.7 |
| 9.8 | 14.9 |
| 9.9 | 15.1 |
| 10.0 | 15.3 |
</details>

![](images/410b985fc8616efa1d7a706f557f64cd2d361d7166b555667842bcda37303879.jpg)

<details>
<summary>scatterplot</summary>

| acc | numderivs |
| --- | -------- |
| 4.0 | 160      |
| 4.2 | 180      |
| 4.4 | 170      |
| 4.6 | 190      |
| 4.8 | 200      |
| 5.0 | 210      |
| 5.2 | 220      |
| 5.4 | 230      |
| 5.6 | 240      |
| 5.8 | 250      |
| 6.0 | 260      |
| 6.2 | 270      |
| 6.4 | 280      |
| 6.6 | 290      |
| 6.8 | 300      |
| 7.0 | 310      |
| 7.2 | 320      |
| 7.4 | 330      |
| 7.6 | 340      |
| 7.8 | 350      |
| 8.0 | 360      |
| 8.2 | 370      |
| 8.4 | 380      |
| 8.6 | 390      |
| 8.8 | 400      |
| 9.0 | 410      |
| 9.2 | 420      |
| 9.4 | 430      |
| 9.6 | 440      |
| 9.8 | 450      |
| 10.0| 460      |
</details>

Figure 2-26: Number of significant digits in γ (left) and the number of timesteps in the Runge-Kutta algorithm (right) as function of the specified accuracy.

For almost all beamline simulations, the default accuracy setting of GPT of 4 is sufficient. However, high-accuracy, single-particle simulations sometimes require a higher accuracy setting, typically in the range between 6 and 8.

## 2.7 Magnetic mirror

As a demonstration of the high accuracy achievable with GPT a magnetic mirror is simulated. A magnetic field gradient reflects a charged particle gyrating around the magnetic field lines. The following set up is used to demonstrate this effect:

A particle starts at ? = −1 m with initial velocity β=0.01 making an angle θ with the z-axis in the xz-plane. The y-coordinate of the particle is chosen to be the Larmor radius, causing the particle to rotate precisely around the zaxis. The field gradient is generated by a solenoid located at z=0 with a radius of 20 cm and 100 loops of 100 A.

The loss cone, the angles θ for which the particle is not reflected by the gradient, is given by [4]:

$$
\sin^ {2} (\theta) <   \frac {\mathbf {B} _ {0}}{\mathbf {B} _ {m}} \tag {2.4}
$$

where Bo and Bm are the initial and maximum magnetic field strengths respectively. The expression yields θ=4.98 in our case. The inputfile used to perform the simulations is given in Listing 2-14.

Listing 2-14: GPT inputfile for a magnetic mirror: tutorial/magmir/magmir.in.  
1. # GPT Tutorial: Magnetic mirror demonstration
2.
3. # Ultra-high accuracy for best results
4. accuracy(8);
5.
6. # Define beam parameters
7. GBeta=0.01;    # Initial norm. momentum
8. GBetax=GBeta*sin(theta/deg);    # Norm. Momentum in x-direction
9. GBetaz=GBeta*cos(theta/deg);    # Norm. Momentum in z-direction
10.
11. Bini=2.36968e-4;    # Initial B field (at z=-1)
12. Rl=m*c*GBetax/(q*Bini);    # Larmor radius
13.
14. # Start the particle
15. setstartpar("beam", 0, Rl,-1, GBetax, 0, GBetaz);
16.
17. # Position the solenoid
18. solenoid("wcs", "I", 0.2, 10000);
19.
20. # Time output for trajectories and theta-scan
21. snapshot(0, 0.7e-6, 0.5e-9);
22. # snapshot(1e-6);

Mathematical functions like sin, cos, tan and sqrt can be used in a GPT inputfile like in normal computer code. The operator precedence is similar to C, with the exception of the exponential operator ^, not present in C, having the highest precedence. For a complete list of operators and built-in functions, we refer to Table 4-A and Table 4-C on page 124.

We will first examine the following two cases: θ=4.75° and θ=5.25°. In the first case the particle is expected to be lost, in the second case it is expected to be reflected. The results shown in Figure 2-27 were generated by performing the following commands and plotting the trajectory results:

gpt -o t475.gdf magmir.in theta=4.75
gdftrans -o traj475.gdf t475.gdf time x y z Bz
gpt -o t525.gdf magmir.in theta=5.25
gdftrans -o traj525.gdf t525.gdf time x y z Bz

![](images/8a4558f3fce0615f4290fbc93bfaea1503c2ceae2e09870a6aedc54fccf659b5.jpg)

<details>
<summary>line chart</summary>

| z     | x [mm] |
|-------|--------|
| -1.0  | 0.0    |
| -0.8  | 5.0    |
| -0.6  | 3.0    |
| -0.4  | 2.0    |
| -0.2  | 1.0    |
| 0.0   | 0.5    |
| 0.2   | 1.0    |
| 0.4   | 2.0    |
| 0.6   | 1.5    |
| 0.8   | 2.5    |
| 1.0   | -2.0   |
</details>

![](images/ce7e2925ad51ba5506bd7951bf83de29c620b06a3743426c132fac3899a610b0.jpg)

<details>
<summary>line chart</summary>

| z     | x [mm] |
|-------|--------|
| -1.0  | 6.0    |
| -0.8  | -4.0   |
| -0.6  | 4.0    |
| -0.4  | -2.0   |
| -0.2  | 2.0    |
| 0.0   | 0.0    |
| 0.2   | 0.0    |
| 0.4   | 0.0    |
</details>

![](images/6024c8c5d6e451e2b4514f87b39d6b9dffb76bd57e649f1a7c12ea1612d501b8.jpg)

<details>
<summary>line chart</summary>

| z    | Bz     |
| ---- | ------ |
| -1.0 | 0.0095 |
| -0.8 | 0.0094 |
| -0.6 | 0.0092 |
| -0.4 | 0.0085 |
| -0.2 | 0.0065 |
| 0.0  | 0.0030 |
| 0.2  | 0.0065 |
| 0.4  | 0.0095 |
</details>

![](images/4434fc03734a46f61db0c00a9d5aeee8dee761fe9d9bdfe7b20dd33d0c2403a1.jpg)

<details>
<summary>line chart</summary>

| z     | Bz      |
|-------|---------|
| -1.0  | 0.0000  |
| -0.8  | 0.0000  |
| -0.6  | 0.0000  |
| -0.4  | 0.0000  |
| -0.2  | 0.0000  |
| 0.0   | 0.0000  |
| 0.2   | 0.0000  |
| 0.4   | 0.0000  |
</details>

Figure 2-27: Particle trajectory when $\theta { = } 4 . 7 5 ^ { \circ }$ (left) and $\mathsf { \theta } { = } 5 . 2 5 ^ { \circ }$ (right).

It is clear that in both cases the Larmor radius of the particle decreases because of the increasing magnetic field strength. The particle trajectory remains centered around the z-axis. When $\theta { = } 4 . 7 5 ^ { \circ }$ the velocity remains positive and the particle is lost. When $\mathsf { \theta } { = } 5 . 2 5 ^ { \circ }$ the velocity changes sign and the particle is reflected.

Now we will verify [2.4] by scanning θ using MR. The following MR file can be used to scan θ from $0 ^ { \circ }$ to $1 0 ^ { \circ } .$ , using ten times more steps in the interval $4 ^ { \circ } < \theta < 6 ^ { \circ }$ . To reduce the size of the outputfile, only one snapshot at 1 μs is needed.

Listing 2-15: theta.mr

1. theta 0 3 1  
2. theta 4 6 0.1  
3. theta 6 10 1

To plot the z-coordinate as function of theta the following commands have to be specified. Before running, please make sure that only snapshot output at 1 μs is specified.

mr -v -o result.gdf theta.mr gpt magmir.in

gdfa -o magmir.gdf result.gdf theta avgx avgy avgz avgBx avgBy avgBz

![](images/677d68a527860e1f4faae01d123502cffcf404b8bd3a0f036683cfe8fa456812.jpg)

<details>
<summary>line chart</summary>

| theta | avgz     |
|-------|----------|
| 0     | 1.0      |
| 1     | 1.0      |
| 2     | 1.0      |
| 3     | 1.0      |
| 4     | 1.0      |
| 5     | -2.0     |
| 6     | -1.5     |
| 7     | -1.8     |
| 8     | -2.0     |
| 9     | -2.0     |
| 10    | -2.0     |
</details>

Figure 2-28: Final particle position as function of angle of incidence.

The result, Figure 2-28, indicating for which value of θ the particle is lost, is close to the analytical value: $\scriptstyle { \mathsf { \theta } } = 4 . 9 8 ^ { \circ }$ . A larger final time or screen output and more points around $\mathsf { \boldsymbol { \theta } } \mathrm { \boldsymbol { = } } 5 ^ { \circ }$ can be used to calculate the simulation’s loss cone with more accuracy. It yields approximately $4 . 9 6 ^ { \circ }$ and is left as an exercise.

## 2.8 Element Coordinate System

All GPT elements, both standard and custom, can be positioned anywhere in 3D space with any orientation. This can be very useful when simulating misaligned or rotated beamline components. As an example, we will use two current loops placed vertically above and below the beampath, as shown in Figure 2-29. Together these loops produce a vertical field which bends an electron beam in the zx-plane. To model the current loops, we have chosen to use the solenoid element because it has its magnetic field defined over all space, not only close the z-axis. For a reference of the element solenoid see section 4.6.16.

![](images/65bc19f1bb09b909637d4d5e3e65e94cc7611e53e0078a54aa0ed18de99ea480.jpg)

<details>
<summary>natural_image</summary>

Diagram of parallel elliptical curves with directional arrows, no text or symbols present
</details>

Figure 2-29: Schematic picture of the current loops and the generated field lines.

When using the standard orientation of a solenoid, it is positioned perpendicular to the beam path with the beam going through its center, as shown in Figure 2-30. This is the orientation of a standard focusing coil. As we have seen in previous sections, such a solenoid can be placed using the following syntax:

solenoid("wcs","z",1, R, I) ;

This places a solenoid at a distance of 1 m from the origin in the z-direction.

![](images/d9bf4d2d4ce5a661a145cf7830b62d24cd858d534bc5daf716164723aed7e076.jpg)

<details>
<summary>text_image</summary>

WCS
X
Z
Y
X
Z
</details>

Figure 2-30: Standard orientation of a solenoid.

Because of the 3D capabilities of the GPT kernel, the standard focusing solenoid can also be used to simulate our steering coils. The coils can be positioned off axis and facing a different direction by specifying an element coordinate transform (ECS) in the inputfile. More information about GPT coordinate systems can be found in section 1.4 and we strongly recommend reading this section before running this tutorial.

![](images/672d77c82c4a2d5ea95a72272224f38377c7db8473003167760c18c973de3a65.jpg)

<details>
<summary>text_image</summary>

WCS
Z
X
Y
Z
</details>

Figure 2-31: Solenoid with a new orientation positioned above the beampath.

A schematic of the desired location and orientation of the upper solenoid is shown in Figure 2-31. In order to position this solenoid in GPT we have to apply a coordinate transforms to the solenoid. To be more precise, we have to find a sequence of basic coordinate transforms that transform a solenoid positioned in the origin and aligned with the z-axis into the posisiton shown in Figure 2-31. In this case the basic operations are:

$\ " \mathbf { z } ^ { \prime \prime } , 1 $ A shift in the z-direction by 1 m

“y”,0.05 A shift in the y-direction by 0.05 meter

$^ { \mathrm { ~ w ~ } } \mathbf { x } ^ { \prime \prime } , - 9 0 / \mathsf { d e q } \quad \mathrm { ~ A ~ r o t a t i o n ~ a b o u t ~ t h e ~ x - a x i s ~ b y ~ m i n u s ~ } 9 0 ~ \mathsf { d e g r e e s }$ where we refer to Table 1-A on page 11 for a full description of the basic coordinate transoforms. Using the convention that coordinate transforms are read from right to left and that normal GPT elements have to be oriented before being positioned, this results in the following combined transform:

"yz X", 0.05,1, -90/deg

where we typically add a space between the offsts and the rotations for clarity.

The complete syntax line for both solenoids becomes

solenoid( "wcs", "yzX", 0.05,1, -90/deg, 0.1, 100 ) ;

solenoid( "wcs", "yzX",-0.05,1, -90/deg, 0.1, 100 ) ;

where we assume 100 Ampere turns through both solenoids having a radius of 0.1 meter. The corresponding inputfile is shown in Listing 2-16.

Listing 2-16: GPT inputfile demonstrating a non-trivial ECS: tutorial/ecs/ecs.in  
1. # GPT Tutorial: Bending particles using two current loops
2.
3. # Define particle parameters
4. gamma = 10;
5. betaz = sqrt(1-gamma^-2);
6. vz = c*betaz;
7.
8. # Start particles
9. setstartpar("beam", -.2e-3,0,0, 0,0,gamma*betaz);
10. setstartpar("beam", .0e-3,0,0, 0,0,gamma*betaz);
11. setstartpar("beam", +.2e-3,0,0, 0,0,gamma*betaz);
12.
13. # Position the solenoids
14. solenoid("wcs", "yzX", 0.05,1, -90/deg, 0.1, 100);
15. solenoid("wcs", "yzX", -0.05,1, -90/deg, 0.1, 100);
16.
17. # Specify output times
18. snapshot(0,1.5/vz,0.05/vz);

Now the two solenoids are placed above and below the beampath in their new orientation. To view the trajectory of the particle run the batch file: tutorial/ecs/ecs.bat. It contains the command to run GPT with inputfile ecs.in and outputfile result.gdf: Then the trajectories are calculated with the GDFTRANS program and written to traj.gdf.

gpt -o result.gdf ecs.in

gdftrans -o traj.gdf result.gdf time x y z

The particle trajectories can be shown by plotting the z-position horizontally and the x-position vertically, as shown in Figure 2-32.

![](images/68543d72c087f9f8952c2ec270f9bfa33683de2ac2cf7234f55b7a5b8b6f6dc6.jpg)

<details>
<summary>line chart</summary>

| z [m] | x [mm] (Line 1) | x [mm] (Line 2) | x [mm] (Line 3) | x [mm] (Line 4) |
|-------|-----------------|-----------------|-----------------|-----------------|
| 0.0   | 0.0             | 0.0             | 0.0             | 0.0             |
| 0.2   | 0.0             | 0.0             | 0.0             | 0.0             |
| 0.4   | 0.0             | 0.0             | 0.0             | 0.0             |
| 0.6   | 0.0             | 0.0             | 0.0             | 0.0             |
| 0.8   | 0.0             | 0.0             | 0.0             | 0.0             |
| 1.0   | 0.5             | 0.6             | 0.7             | 0.8             |
| 1.2   | 2.5             | 2.7             | 2.9             | 3.1             |
| 1.4   | 4.2             | 4.3             | 4.4             | 4.5             |
</details>

Figure 2-32: Particle trajectories through the steering coils, plotted using GPTwin.

We see in Figure 2-32 that the beam is bent in the positive x-direction due to the solenoid field. Please note that outside the coils there is a small magnetic field with opposite direction, causing a small deflection in the negative x-direction.

For macroscopic beam investigation, we can also use the GDFA program:

gdfa -o avg.gdf result.gdf time avgx avgy avgz

## 2.9 Initial particle distribution

In this example, we will start a 1 MeV electron beam with a total charge of 100 pC. The position, momentum and energy distributions are all Gaussian, but this can easily be modified to uniform, linear or quadratic distributions when required. Such a beam can be specified in a number of well-defined steps:

<table><tr><td>Step</td><td>Plane(s)</td><td>Elements used</td></tr><tr><td>Specifying the particle set</td><td></td><td>setparticles</td></tr><tr><td>Specifying the real-space distribution functions</td><td>xyz</td><td>setzdist, setxdist, setydist, setrxydist, setphidist</td></tr><tr><td>Specifying the phase-space distribution functions</td><td>xβx, yβy</td><td>setGBxdist, setGBydist</td></tr><tr><td>Scale emittances</td><td>xβx, yβy</td><td>setGBxemittance, setGByemittance</td></tr><tr><td>Specifying the energy-distribution function</td><td>γ (Energy)</td><td>setGdist</td></tr><tr><td>Specifying divergence angles</td><td>xβx, yβy</td><td>addxdiv, addydiv</td></tr></table>

The files for this tutorial section are located in the folder gpt/tutorial/cylbeam. A snapshot(0) statement is used to inspect the initial particle distribution at t=0. In other words, a snapshot(0) statement writes the particle distribution to the outputfile exactly as it starts.

To start the particles in our sample 1 MeV electron beam, we first define a particle set named "beam", containing 1000 particles having a total charge of 100 pC. The setparticles element is described in section 4.2.1.1. The built-in constants me and qe represent the mass and charge of an electron respectively.

1. nps = 1000 ; # Start 1000 particles  
2. Qtot = -100e-12 ; # Total charge 100 pC  
3. setparticles( "beam", nps, me, qe, Qtot ) ;

To give these particles a Gaussian longitudinal distribution centered around z=0 we use the setzdist element, see section 4.2.2.8. The typical length is specified as 4 mm and the distribution is extended to 3 sigma in both directions. In this case the distribution specification is: "g",0,4e-3,3,3. The resulting longitudinal distribution is shown in Figure 2-33.

4. zlen = 0.004 ; # Buch length: 4 [mm]  
5. radius = 0.002 ; # Bunch radius: 2 [mm]  
6. setzdist( "beam", "g", 0,zlen, 3,3 ) ;

![](images/8e8a8a72fbbab04a47dc7ac5a46a6576a9672def01d5c3867fa36345a732beb8.jpg)

<details>
<summary>histogram</summary>

| z [mm] | Particle count |
| ------ | -------------- |
| -12    | 2              |
| -10    | 6              |
| -8     | 18             |
| -6     | 40             |
| -4     | 70             |
| -2     | 95             |
| 0      | 100            |
| 2      | 95             |
| 4      | 70             |
| 6      | 40             |
| 8      | 20             |
| 10     | 6              |
| 12     | 2              |
</details>

Figure 2-33: Longitudinal particle distribution obtained using GDF2HIS, see section 3.9.

It is quite simple to specify other distributions. For example a uniform distribution centered around z=1 mm could be specified by: "u",1e-3,4e-3. Please see section 1.6.1 or Table 1-C on page 20 for a description of all possible distribution specifications.

The elements setxdist and setydist are used in a similar way as setzdist. In this example, the radial distribution of the particles is Gaussian in r and specified using setrxydist, see section 4.2.2.5. For radial distributions it is important to never generate negative radii. Therefore, the left tail of the Gaussian distribution is set to 0 sigma. For a uniform distribution, the distribution parameters of setrxydist must always be: "u",rmax/2,rmax.

The setrxydist element only modifies the x-coordinates of the particles, assuming a rotational symmetric distribution in the xy-plane. Therefore, setphidist, see section 4.2.2.3, must be used to specify a uniform φ distribution over 2π in the xy-plane. The resulting distribution is shown in Figure 2-34.

7. setrxydist( "beam", "g", 0, radius, 0,3 ) ;  
8. setphidist( "beam", "u", 0, 2\*pi ) ;

![](images/166e26668bac3868c94ced1f987b2a7713af589753b737e6b51562b400e86fcb.jpg)

<details>
<summary>scatterplot</summary>

| x [mm] | y [mm] |
| ------ | ------ |
| -6     | 0      |
| -5     | 1      |
| -4     | 2      |
| -3     | 3      |
| -2     | 4      |
| -1     | 5      |
| 0      | 6      |
| 1      | 5      |
| 2      | 4      |
| 3      | 3      |
| 4      | 2      |
| 5      | 1      |
| 6      | 0      |
</details>

![](images/1bf0dbf0cdca731b07d643f66f985d0942653e21486f4924501c948695334ee5.jpg)

<details>
<summary>heatmap</summary>

| x [mm] | y [mm] |
| ------ | ------ |
| -6     | -6     |
| -5     | -4     |
| -4     | -2     |
| -3     | 0      |
| -2     | 2      |
| -1     | 4      |
| 0      | 6      |
| 1      | 4      |
| 2      | 2      |
| 3      | 0      |
| 4      | -2     |
| 5      | -4     |
| 6      | -6     |
</details>

Figure 2-34: Beam distribution in xy-plane scatterplot (left) and density plot (right). The density plot is created with 10 times more particles.

As an alternative to setrxydist and setphidist the elements setxdist and setydist can be used to specify the distribution in the xy-plane. Therefore, it is very important to understand the difference between setrxydist and setxdist. Both elements set the x-coordinates of the particles to a specified distribution. However, a uniform distribution for setxdist sets the x-coordinates of all particles uniform in the x-plane only. A uniform distribution for setrxydist results in a uniform distribution in the xy-plane when a uniform setphidist is also used. To accomplish this, setrxydist adds relatively more particles at larger radii because the amount of ‘space’ on a circle grows linear with r.

The phase-space distribution is set using setGBxdist and setGBydist, see section 4.2.3.1 and 4.2.3.7 respectively. We use a Gaussian distribution centered around zero with a standard deviation of 1e-3, cut-off at three sigma. Please note that by specifying these distributions, we implicitly specify the transverse emittances. However, we don’t need to worry about this too much, because the emittances can be fine-tuned later. Also the divergence angles are specified separately. Important in this step is only the type of distribution, e.g. Gaussian or uniform.

9. setGBxdist( "beam", "g", 0, 1e-3, 3,3 ) ;  
10. setGBydist( "beam", "g", 0, 1e-3, 3,3 ) ;

The transverse emittances are set using setGBxemittance and setGByemittance, see sections 4.2.3.7 and 4.2.3.9 respectively. These elements scale the transverse momentum coordinates linearly till the specified emittance is reached. In this example, the emittance is set to 5 π mm-mrad. Running the GDFA programs nemixrms and nemiyrms will result in emittance values of 5π mm-mrad, independent on the average beam energy and divergence angles specified later.

11. setGBxemittance( "beam", 5e-6 ) ;  
12. setGByemittance( "beam", 5e-6 ) ;

Now we can specify the beam energy distribution using setGdist. In this example, an average energy of 1 MeV and a uniform energy spread of 1% are used. The Lorentz factor is calculated from the average beam energy. The result is shown in Figure 2-35.

13. Eo = 1e6 ; # Average beam energy: 1 [MeV]  
14. G = 1-q\*Eo/(m\*c\*c) ; # Corresponding gamma  
15. dG = (G-1)/100 ; # 1% Energy spread  
16. setGdist( "beam", "u", G, dG ) ;

![](images/bdceb6994372f1a160bb97c74824190f6b9953c50fb67055e8e378db1e756a63.jpg)

<details>
<summary>scatterplot</summary>

| z [mm] | Energy [MeV] |
| ------ | ------------ |
| -10    | 0.996        |
| -5     | 0.998        |
| 0      | 1.000        |
| 5      | 1.002        |
| 10     | 1.004        |
</details>

Figure 2-35: Correlation between longitudinal position and beam energy. The interference pattern is an artifact of the Hammersley sequence. The addzdiv element rotates this plot.

Optionally, the transverse phase-space divergence angles can be specified using addxdiv and addydiv, see section 4.2.4.1 and 4.2.4.3 respectively. When written as a separate element, it is not possible to include the beam radius in the divergence calculations because the beam radius is differently defined for a uniform and a Gaussian transverse distribution. Therefore, the divergence must always be specified in [rad/m]. To create a beam with a radius of 2 mm and a divergence angle of 0.1 rad, a divergence of 50 rad/m must be specified. In this example, a divergence of 1 rad/m is used, defocusing in the x-plane and focusing in the y-plane. The result is shown in Figure 2-36.

17. addxdiv( "beam", 0, 1 ) ;  
18. addydiv( "beam", 0, -1 ) ;

![](images/cb637135e2bc77569d4fd921e93d3b119510469cecd995aace2c8ee1f1fb0d01.jpg)

<details>
<summary>scatterplot</summary>

| x [mm] | Bx     |
| ------ | ------ |
| -6     | -0.002 |
| -5     | -0.001 |
| -4     | 0.000  |
| -3     | 0.001  |
| -2     | 0.002  |
| -1     | 0.003  |
| 0      | 0.004  |
| 1      | 0.005  |
| 2      | 0.006  |
| 3      | 0.005  |
| 4      | 0.004  |
| 5      | 0.003  |
| 6      | 0.002  |
</details>

![](images/f7f016d24dbd56957a80552aba6e9ac8dcae87698e27a5944ba19548094efd21.jpg)

<details>
<summary>scatterplot</summary>

| y    | By     |
| ---- | ------ |
| -6   | 0.003  |
| -5   | 0.002  |
| -4   | 0.001  |
| -3   | 0.000  |
| -2   | -0.001 |
| -1   | -0.002 |
| 0    | -0.003 |
| 1    | -0.004 |
| 2    | -0.005 |
| 3    | -0.006 |
| 4    | -0.007 |
| 5    | -0.008 |
| 6    | -0.009 |
</details>

Figure 2-36: Transverse phase-space plots. The vertical axis is the transverse velocity, normalized by the speed of light.

## 2.10 Photo-cathode, starting particles as function of time

This section demonstrates how to start particles as function of time. All files are located in the tutorial/cathode folder. The example is a 100 pC electron bunch, emerging from a flat photo-cathode during 100 fs. A typical set-up consists of a copper or semiconductor cathode surface illuminated by a laser pulse. Either an RF cavity or an electrostatic accelerating field must be present to accelerate the electrons away from the cathode. Space-charge effects are not included in this example, but can easily be added with the spacecharge2Dcircle element.

To start the electrons emerging from the cathode, we first define a particle set named "beam", containing 1000 particles having a total charge of $1 0 0 \ \mathsf { p C }$ .

1. # Photocathode  
2. nps = 1000 ; # Start 1000 particles  
3. Qtot = -100e-12 ; # Total charge 100 pC  
4. setparticles( "beam", nps, me, qe, Qtot ) ;

These particles are to be started uniformly in a 100 fs time interval, having an initial radius of 0.25 mm.

7. tlen = 100e-15 ; # Laser pulse length: 100 fs  
8. radius = 0.25e-3 ; # Bunch radius: 0.25 mm

The radial distribution of the particles is uniform "u" in r and is set using setrxydist. The third parameter of setrxydist is the center of the radial distribution, half the beam radius. The beam is cylindrical symmetric, specified as a uniform φ distribution over 2π using setphidist. This will result in a particle distribution as shown in Figure 2-37.

5. setrxydist( "beam", "u", radius/2, radius ) ;  
6. setphidist( "beam", "u", 0, 2\*pi ) ;

![](images/82c861b5618843a6acf9ca738db9a22ec75847b5d74ad1d98aa289c8b3c48ad7.jpg)

<details>
<summary>scatterplot</summary>

| x [mm] | y [mm] |
| ------ | ------ |
| -0.2   | 0.0    |
| 0.0    | 0.0    |
| 0.2    | 0.0    |
| -0.2   | 0.1    |
| 0.0    | 0.1    |
| 0.2    | 0.1    |
| -0.2   | -0.1   |
| 0.0    | -0.1   |
| 0.2    | -0.1   |
| -0.2   | -0.2   |
| 0.0    | -0.2   |
| 0.2    | -0.2   |
| -0.2   | 0.2    |
| 0.0    | 0.2    |
| 0.2    | 0.2    |
| -0.2   | -0.2   |
| 0.0    | -0.2   |
| 0.2    | -0.2   |
</details>

Figure 2-37: Particle distribution in xy-plane.

The following code assumes that all electrons leave the cathode having an energy of precisely 0.4 eV. Initially, setGBzdist is used to set the corresponding $\gamma \beta _ { \mathrm { z } }$ of all particles. Then the velocity component is homogeneously distributed over half a sphere using setGBthetadist. This element sets a spherical particle distribution in the $\gamma \beta _ { \mathrm { z } } - \gamma \beta _ { r }$ -plane, keeping the angle in the $\gamma \beta _ { \mathrm { x } } - \gamma \beta _ { y }$ -plane constant. setGBphidist must be used to enforce cylindrical symmetry. The half-sphere distribution of the particles is shown in Figure 2-38. Please note that these start conditions automatically determine the initial emittance.

9. Eo = 0.4 ; # Start with 0.4 eV  
7. G = 1-q\*Eo/(m\*c\*c) ; # Corresponding Gamma  
8. GB = sqrt(G^2-1) ; # Corresponding Gamma\*Beta  
9. setGBzdist( "beam", "u", GB, 0 ) ;  
10. setGBthetadist( "beam", "u", pi/4, pi/2 ) ;  
11. setGBphidist( "beam", "u", 0, 2\*pi ) ;

![](images/dd89ed7b3b5136a033dd21d9a4631c494c161cd3f2a29b11899462d06b6eb669.jpg)

<details>
<summary>scatterplot</summary>

| x [mm] | Bx       |
| ------ | -------- |
| -0.2   | 0.0015   |
| 0.0    | 0.0000   |
| 0.2    | -0.0015  |
</details>

![](images/f0a6088559d60fa41fefbf48f07179a2ae42724d0718b7b6861309c014ec9fbb.jpg)

<details>
<summary>scatterplot</summary>

| Bz       | Bx       |
| -------- | -------- |
| 0.000    | 0.0015   |
| 0.001    | 0.0010   |
| 0.001    | 0.0005   |
| 0.001    | 0.0000   |
| 0.001    | -0.0005  |
| 0.001    | -0.0010  |
| 0.001    | -0.0015  |
</details>

Figure 2-38: Phase space distribution.

Before setting the time-distribution with settdist, it is important to check the initial particle distribution. All plots shown before are created with the snapshot(0) line and without using settdist.

When the simulation is started using the above lines, all particles are emitted from the cathode at $\scriptstyle { t = 0 } .$ . The settdist element sets the time-distribution of the particles. The release-time is independent on all other coordinates, creating the possibility to start any particle anywhere, anytime. To make this tutorial simulation a little more interesting, we add a constant 100 MV/m electric field with the erect element to accelerate the electrons away from the cathode surface. In a rf photo-gun simulation it would be appropriate to use the map25D\_TM element.

10. # Start in time  
11. erect("wcs","I", 1,1,1, -100e6) ; # Constant electric field 100 MV/m  
12. settdist("beam", "u", 0, tlen) ;  
13. snapshot(-tlen/2, 1.5\*tlen, tlen/10) ;

The settdist keyword in this example sets a uniform distribution centered around zero having a total width of tlen. In other words, it starts all particles uniformly between –50 and 50 fs. As a result, the simulation time automatically starts at –50 fs to be able to take all particle trajectories into account. This is observed in the subsequent snapshot statement, where the first snapshot is requested $\mathtt { a t - t 1 e n } / 2$ . In this case, this triggers a warning when running this inputfile because no particle starts at the outer left and right points of a distribution. The resulting particle distribution as function of time is shown in Figure 2-39.

![](images/5c26d77b4b731014e25927d45d212bb2e441d6b66bc5415bb5d99c9faaa67d99.jpg)

<details>
<summary>scatterplot</summary>

| z [micron] | x [mm] |
| ---------- | ------ |
| 0.0        | -0.2   |
| 0.0        | 0.0    |
| 0.0        | 0.2    |
| 0.2        | -0.2   |
| 0.2        | 0.0    |
| 0.2        | 0.2    |
| 0.4        | -0.2   |
| 0.4        | 0.0    |
| 0.4        | 0.2    |
</details>

N(ID) = 102

![](images/3657b76b65b759fe0edc034d3400aeb616aac376836c4b532a4dcfb2d08fe4f7.jpg)

<details>
<summary>scatterplot</summary>

| 0.0 | 0.2 |
| --- | --- |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | -0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | 0.2 |
| 0.0 | < -0.2> |
</details>

N(ID) = 503

![](images/6df35c9fdce1bec0875ec4fd131b506ebcc47c063ace21c29cb508f01d3cbcd6.jpg)

<details>
<summary>scatterplot</summary>

| z [micron] | x [mm] |
| ---------- | ------ |
| 0.0        | -0.2   |
| 0.0        | 0.0    |
| 0.0        | 0.2    |
| 0.2        | -0.2   |
| 0.2        | 0.0    |
| 0.2        | 0.2    |
| 0.4        | -0.2   |
| 0.4        | 0.0    |
| 0.4        | 0.2    |
</details>

N(ID) = 1000

![](images/0029e8dec567d89d5ab4545c6fc12003185dd5d705c2d4ff18256f7b1c6c0e9a.jpg)

<details>
<summary>scatterplot</summary>

| z [micron] | x [mm] |
| ---------- | ------ |
| 0.0        | 0.2    |
| 0.2        | 0.0    |
| 0.4        | -0.2   |
</details>

N(ID) = 1000  
Figure 2-39: Particle distribution at various simulation times. The number of particles linearly increases in the interval between –50 and 50 fs.

To see the charge and particle emission as function of time, the GDFA program can be used:

gdfa -o avgs.gdf cathode.gdf time Q numpar

The results are shown in Figure 2-40.

![](images/116940a13c9683413857b22119827668e431cbae346e59f50f127153d1c54c3a.jpg)

<details>
<summary>line chart</summary>

| time [fs] | Charge [pC] |
| --------- | ----------- |
| -50       | 10          |
| 50        | 100         |
| 150       | 100         |
</details>

![](images/bfd9897890194b9c6d76f256ae1e9b1bbcc47385f996565ca1cc067b98395e28.jpg)

<details>
<summary>line chart</summary>

| time [fs] | Number of particles |
| --------- | ------------------- |
| -50       | 100                 |
| 50        | 1000                |
| 150       | 1000                |
</details>

Figure 2-40: Charge (left) and number of particles (right) as function of simulation time.

## 2.11 Collector design

In this section we demonstrate how to use GPT to design a collector. The result is current and power density on the collector plate(s), where space-charge effects and multiple scattering are included. In this example, an artificial 20 mA, 500 eV electron beam is collected in a simple collector, stretched in y-direction, as shown in Figure 2-41. Section 2.11.7 explains how to design a cylindrical-symmetric collector. The potential on the electrode is –1 kV.

![](images/f0ad56c2033046a25245630defedf4fd147b108b9fe97c2cadec12047abfa991.jpg)

<details>
<summary>line chart</summary>

| z [mm] | x [mm] |
| ------ | ------ |
| 0      | 0      |
| 10     | 5      |
| 20     | 10     |
| 30     | 15     |
| 40     | 20     |
| 50     | 25     |
| 60     | 30     |
</details>

Figure 2-41: Sample collector with particle trajectories. The particle trajectories are imported in a 3D drawing program using the GDF2DXF program.

The files for this tutorial section are located in the folder gpt/tutorial/collector.

## 2.11.1 Creating a GPT field-map

In this example, the Poisson code is used to calculate the potential. It is possible to use other field-solvers such as TOSCA or MAFIA. We refer to the ASCI2GDF and RAW2GDF programs for the conversion of the field-output to a GPT field map.

The Poisson-file needed to describe the simple collector is shown in Listing 2-17. Together with all other fieldmap related files, it can be found in the fieldmap subfolder of the collector tutorial files. This folder also includes a batch file named collector.bat containing all required commands to run Superfish and convert to the output to GPT format.

The commands to run Poisson are:

automesh collector.sf

poisson

Listing 2-17: collector.sf: Poisson file to describe the collector shown in Figure 2-41.

1. &reg dx=0.1, dy=0.1, conv=1.0, xmin=0, xmax=6, ymin=-1, ymax=4, icylin=0,
2. nbsup=0, nbslo=1, nbsrt=1, nbslf=0, kprob=0, xjfact=0.0 &
3.
4. &po x=0, y=-1 &
5. &po x=6, y=-1 &
6. &po x=6, y=4 &
7. &po x=0, y=4 &
8. &po x=0, y=-1 &
9.
10. &reg mat=0, voltage=0, ibound=-1 &
11. &po x=0, y=1 &
12. &po x=2, y=1 &
13. &po x=3, y=4 &
14. &po x=6, y=4 &
15. &po x=6, y=-1 &
16.
17. &reg mat=0, voltage=0, ibound=-1 &
18. &po x=0, y=0 &
19. &po x=1, y=0 &
20. &po x=1, y=-1 &
21. &po x=0, y=-1 &
22. &po x=0, y=0 &
23.
24. &reg mat=0, voltage=1000.0, ibound=-1 &
25. &po x=4, y=-1 &
26. &po x=4, y=0 &
27. &po x=5, y=3 &
28. &po x=5, y=-1 &
29. &po x=4, y=-1 &

The Poisson output cannot be used directly in GPT simulations. It must first be interpolated on a rectangular grid using sf7, and then converted to the GDF format with FISH2GDF:

sf7

fish2gdf -o collector.gdf outsf7.txt

The sf7 program requires an additional file, collector.in7, which describes the interpolation parameters as shown in Listing 2-18.

Listing 2-18: collector.in7: interpolation parameters

1. rect noscre
2. 0 -1 6 4
3. 121 101
4. end

After the above commands are specified, the collector.gdf field-map is ready for use.

## 2.11.2 The GPT boundary file

Before the field-map created in section 2.11.1 can be used, the boundaries must be defined in a separate GPT inputfile. When the field-map is created using Poisson, this step is quite simple:

fishfile -g boundaries.in -y 1 collector.sf

The file boundaries.in now contains a description of all the boundaries in the collector.sf file. For a cylindrical-symmetric set-up, the boundaries are defined by scattercone, scattertorus, scatterpipe and other elements. Otherwise, the set-up contains just rectangular scatterplate elements.

## 2.11.3 Setting up the simulation

In the file listed in Listing 2-19 a 20 mA, 500 eV rectangular beam is started and send into the collector as described in section 2.11.1. Ofcourse this is not a realistic beam, but serves only as an example.

Listing 2-19: collector.in: Main GPT inputfile for simple collector  
1. # Basic beam parameters
2. Eo = 500 ;    # Energy [eV]
3. G = 1-qe*Eo/(me*c*c) ;    # Corresponding Lorentz factor G []
4. Beta = sqrt(1-G^-2) ;    # Corresponding Normalized velocity []
5. dE = 0.2 ;    # Energy spread [fraction of Eo]
6. I = 0.02 ;    # Beam current [A]
7.
8. # Simulation parameters
9. tlen = 1e-9 ;    # Gun time [s]
10. nps = 100 ;    # Number of particles []
11. Qtot = -I*tlen ;    # Total charge in tlen [C]
12. nmac = (Qtot/qe)/nps ;    # Initial nmacro
13.
14. # Start a collection of particles (unphysical but simple rectangular beam)
15. setparticles("beam",nps,me,qe,Qtot) ;
16. setxdist("beam","u", 5e-3,3e-3) ;
17. setydist("beam","u", 0e-3,3e-3) ;
18. settdist("beam","u", tlen/2, tlen) ;
19. setGdist("beam","u", G, dE*(G-1) );
20.
21. # Import collector field-map
22. Zcol = 0.0 ;
23. map2Dr_E("wcs","z",Zcol, "fieldmap/fieldmap.gdf","Y","X","Ey","Ex", 1,-Efac) ;
24. zminmax("wcs","I", -1e-6, 1) ;
25.
26. # Define scatter model
27. copperscatter_fix("wcs","z",Zcol, "copper",0.01*nmac,2*nmac) ;
28.
29. # Spacecharge calculations
30. spacecharge3D ;
31.
32. # Output specification
33. accuracy(5) ;
34. outputvalue("tlen",tlen) ;    # Used by hierarchical data-analysis
35. snapshot(0,1e-7,1e-10) ;    # Trajectory plots
36. # tcontinue(1e-7) ;    # Data analysis only

The field map of the collector is imported using the map2Dr\_E element. For a cylindrical symmetric collector, map2D\_E must be used. By convention, the collector is placed at longitudinal position Zcol. On the sample disk, the field strength is defined as Efac on the GPT command-line to be able to perform a scan in a later stage.

Normally collector simulations need to be performed for (semi) continuous beams. Because GPT is a time-domain code, such a beam is often represented by a much shorter bunch to save CPU time. In the above case, we start a beam with a uniform distribution during the variable tlen, equal to 1 ns. For reliable results, only 100 particles are typically insufficient. Because convergence is sometimes much slower, we strongly recommend rerunning the simulation with double the number of particles till the parameters of interest stabilize.

The copperscatter element is used to define all the scatter statistics. For a simulation of the primary beam only, the forwardscatter element with a probability of 0 can be used instead.

The snapshot statement is required for trajectory plotting. Only tcontinue is sufficient for power- or currentdensity analysis.

## 2.11.4 Trajectory output

The multiple-snapshot option must be selected to plot particle trajectories. The following commands can be used to produce the results as shown in Figure 2-42. Using GPTwin you can open the file traj.gdf, load template traj.gdt and the result should be identical.

gpt -o collector.gdf collector.in fieldmap/boundaries.in

gdftrans -o traj.gdf collector.gdf time x y z G

![](images/2aace1648a860f2300cad081ae238e748cfe95fea29064cbe10b7cdddc41f83e.jpg)

<details>
<summary>line chart</summary>

| z [mm] | x [mm] |
| ------ | ------ |
| 0      | 0      |
| 5      | 5      |
| 10     | 10     |
| 15     | 15     |
| 20     | 20     |
| 25     | 25     |
| 30     | 30     |
| 35     | 35     |
| 40     | 38     |
| 45     | 40     |
</details>

Figure 2-42: Particle trajectories inside the collector. File traj.gdf plotted with template traj.gdt.

For trajectory results, the combine-plot option must always be selected. As a result, the primary and secondary particles are always potted in the same graph.

## 2.11.5 Unrolled position

For power- and current-density calculations, only the tcontinue output statement is required and the snapshot keyword can be removed. This stores the 3D scatterstatistics in the outputfile. However, when this file is plotted directly, the results are not much illuminating, see Figure 2-43. For example the trajectory plot indicates that the vertical line at x=40 mm is caused by a z-dependence, but there simply is no reliable way to tell if the power density is lower or higher in that area from these plots.

![](images/b6b70f00074f604c18cb776ab27cb95c817000e96421b44dd16bf86492e96434.jpg)

<details>
<summary>scatterplot</summary>

| scat_x [mm] | scat_y [mm] |
| ----------- | ----------- |
| 10          | 0           |
| 15          | 5           |
| 20          | 10          |
| 25          | 15          |
| 30          | 20          |
| 35          | 25          |
| 40          | 30          |
| 45          | 25          |
| 50          | 20          |
</details>

![](images/6c7f2a1f1828c7e92c6759fd71eded2d806653f3eeb122995b607560b590349c.jpg)

<details>
<summary>scatterplot</summary>

| scat_z [mm] | scat_y [mm] |
| ----------- | ----------- |
| 20          | -5          |
| 25          | 5           |
| 30          | 10          |
| 35          | 15          |
| 40          | 20          |
| 45          | 25          |
| 50          | 30          |
</details>

Figure 2-43: Direct output of the scatter elements. File collector.gdf.with tcontinue keyword only.

To overcome these problems, we define a coordinate d specifying the ‘unrolled’ position. This coordinate d runs along a collector plate and keeps measuring the distance along the edge. The unrolled coordinate for our single collector plate is listed in Table 2-B. Because d is monotonically increasing, following the distance of the plate, it is area preserving. As such, it is the most convenient parameter to plot along the horizontal axis for density plots.

Table 2-B: Collector plate coordinates and corresponding unrolled position.

<table><tr><td>z [mm]</td><td>x [mm]</td><td>d [mm]</td></tr><tr><td>0</td><td>10</td><td>0</td></tr><tr><td>20</td><td>10</td><td>20</td></tr><tr><td>30</td><td>40</td><td>51</td></tr><tr><td>60</td><td>40</td><td>81</td></tr></table>

The FISHFILE program can be used again to calculate this ‘unrolled position’ parameter:

fishfile -y 1 -o scatter.gdf fieldmap/collector.sf collector.gdf

The result of the above command is the file scatter.gdf, plotted in Figure 2-44. The vertical lines are completely gone as desired. A new problem is the fact that the scatter elements are able to generate fractions of the incoming particles to keep the statistics correct. In other words, not all dots in the plots represent an equal amount of particles. Therefore, it is essential to use the density-plot feature of GPTwin using weighted data.

![](images/ed589caeb4a349cd593dc91d1d90ed8658391be0ab346b25c5afc8880b1f0db1.jpg)

<details>
<summary>scatterplot</summary>

| Unrolled position [mm] | y [mm] |
| ---------------------- | ------ |
| 5                      | 0      |
| 10                     | 0      |
| 15                     | 0      |
| 20                     | 0      |
| 25                     | 0      |
| 30                     | 0      |
| 35                     | 0      |
| 40                     | 0      |
| 45                     | 0      |
| 50                     | 0      |
| 55                     | 0      |
| 60                     | 0      |
| 65                     | 0      |
</details>

Figure 2-44: Scatter statistics as function of unrolled position. File scatter.gdf plotted with template scatter\_d.gdt.

## 2.11.6 Current- and power-density

Creating a density plot using GPTwin is straightforward: Select the density-plot option. Using this option is scientifically correct however can be a challenge. When not enough data is present, it is tempting to increase the blur, but this in turn makes everything Gaussian, independent on the actual distribution.

The important things to do when creating a density plot of power density are:

• Select scat\_01E in the weight\_by box. This array represents the total Energy for the collector plate 01.  
Weight by bin area  
Set the scaling to manual.  
Set the maximum Energy in the Max box. The ratio between energy and power is the simulation time tlen. Therefore, in our 1 ns simulation, an energy density of 1 W/m2 corresponds to a Max energy of 10–9 .

When properly done, the scaling adapts itself to the number of bins, is independent on the number of particles in the simulation and follows the units along the x- and y-axes in the plot. When these are both mm, the scaling is to W/mm2 , see Figure 2-45.

The total energy on the collector plate can be calculated using the statistics as Sum(scat\_01E). Scaling to power can be done by dividing by tlen in the scale box.

Current density is completely analogous to power density, except that the scat\_01Q array must be used. It represents the total charge Q for collector plate 01.

![](images/c184609d8ffbdf2f8af578b5d1ab87d5648831a7db496224ca20f86d5d1f144f.jpg)

<details>
<summary>heatmap</summary>

| Unrolled position [mm] | y [mm] | Current density |
| ---------------------- | ------ | --------------- |
| 5                      | -20    | Low             |
| 10                     | -10    | Medium          |
| 15                     | 0      | High            |
| 20                     | 10     | Medium          |
| 25                     | 0      | High            |
| 30                     | -10    | Medium          |
| 35                     | -20    | Low             |
| 40                     | -10    | Medium          |
| 45                     | 0      | High            |
| 50                     | 10     | Medium          |
| 55                     | 0      | Low             |
| 60                     | -10    | Medium          |
| 65                     | -20    | Low             |
</details>

Sum(scat\_01Q) = 14.1157 mA

![](images/3c0a07445c6434826584ef864f0633ff18bff04ab14f2b4e01788d52a396d024.jpg)

<details>
<summary>heatmap</summary>

| Unrolled position [mm] | y [mm] | Power density |
| ---------------------- | ------ | ------------- |
| 5                      | -20    | Low           |
| 10                     | -10    | Medium        |
| 15                     | 0      | High          |
| 20                     | 10     | Medium        |
| 25                     | 0      | High          |
| 30                     | -10    | Medium        |
| 35                     | -20    | Low           |
| 40                     | -10    | Medium        |
| 45                     | 0      | High          |
| 50                     | 10     | Medium        |
| 55                     | 0      | Low           |
| 60                     | -10    | Medium        |
| 65                     | -20    | Low           |
</details>

Sum(scat\_01E) = 8.66366 W  
Figure 2-45: Current and power density as function of position on collector plate. File scatter.gdf plotted with templates scatter\_Q.gdt and scatter\_P.gdt respectively.

## 2.11.7 A Cylindrically symmetric collector

The GPT simulation of a cylindrically symmetric cavity is analogous to the previous case. All required modifications are shown in Table 2-C. For a detailed explanation of the FISHFILE output, please see section 3.5.

Table 2-C: Modifications required for a cylindrical-symmetric cavity.

<table><tr><td></td><td>Rectangular</td><td>Cylindrical</td><td>Description</td></tr><tr><td>GPT Fieldmap</td><td>map2D_Er</td><td>map2D_E</td><td>Cylindrical field map.</td></tr><tr><td>FISHFILE options</td><td>-y height</td><td></td><td>Don’t specify the height.</td></tr><tr><td>Plot arrays (x,y)</td><td>scat_nnd,scat_nny</td><td>scat_nnd,scat_nnphi</td><td>The angle in the xy-plane is typically plotted.</td></tr><tr><td>Density scaling</td><td>scat_nnE,scat_nnQ</td><td>scat_nnEor,scat_nnQor</td><td>For correct scaling, E/r and Q/r must be used.</td></tr></table>

## 2.11.8 Scanning a parameter

Practically any parameter can be scanned with the MR program. The typical use is running GDFA on the output of the FISHFILE program to directly obtain total current and power statistics per collector plate as function of the scanned parameter. The scatterInn and scatterPnn programs can be used to calculate plot total current and power for the first ten collector plates. For example, the following commands calculate current and power on the first collector plate as function of potential. The results are shown in Figure 2-46.

mr -v -o collector.gdf Efac.mr gpt collector.in fieldmap/boundaries.in

fishfile -y 1 -o scatter.gdf fieldmap/collector.sf collector.gdf

gdfa -o stats.gdf scatter.gdf Efac scatterI01 scatterP01

![](images/9ac0396768cad1d9ad0ece0f93abf5b512bcd8dfcf4d032972fe77f8698588ce.jpg)

<details>
<summary>line chart</summary>

| Efac [kV] | scatter101 [mA] |
| --------- | --------------- |
| 0.1       | 2.0             |
| 0.2       | 2.0             |
| 0.3       | 4.0             |
| 0.4       | 8.0             |
| 0.5       | 12.0            |
| 0.6       | 15.0            |
| 0.7       | 16.0            |
| 0.8       | 16.5            |
| 0.9       | 15.0            |
| 1.0       | 14.5            |
| 1.1       | 14.5            |
</details>

![](images/503a501d2afa6ac45d1a1a11ee5e3d8ce7a9381d93b72f9e546bb4c45594d1c5.jpg)

<details>
<summary>line chart</summary>

| Efac [kV] | scatterP01 [W] |
| --------- | -------------- |
| 0.1       | 1.0            |
| 0.2       | 1.5            |
| 0.3       | 2.5            |
| 0.4       | 4.0            |
| 0.5       | 7.0            |
| 0.6       | 8.5            |
| 0.7       | 9.0            |
| 0.8       | 9.2            |
| 0.9       | 9.0            |
| 1.0       | 8.5            |
| 1.1       | 8.8            |
</details>

Figure 2-46: Total current and power on first collector plate as function of potential. File avgs.gdf plotted with templates avgs\_Q.gdt and avgs\_P.gdt respectively.

## 2.12 Spin tracking

This tutorial section demonstrates how to track particle spin coordinates. All files are located in the tutorial/spin folder. The example describes an x-polarized divergent relativistic electron beam that is being focused by a solenoid. During the focusing process the spin vectors rotate because the magnetic field of the solenoid is aligned with the direction of propagation.

The electron beam starts in the origin, has a normalized momentum of $\gamma \beta _ { z } = 2$ , and particles are launched with uniform angular spread. The beam is polarized in the x-direction using setspinxdist. Subsequently, the divergent beam is focused by a solenoid located at z=0.5m modeled as a single-turn solenoid with a radius of a radius of 100 mm. A current of 6.6k Ampere-turns results in a focal plane near z=1 m. The corresponding inputfile is shown below. For demonstration purposes we use tout-output to show the solenoid fields on-axis and to show the spin evolution during the focusing process. For actual design work it would make more sense to switch to screen output at the focal plane.

Listing 2-20: spin.in: Spin tracking example.  
14. # Start divergent electron beam polarised in the x-direction
15. gs = 2.00231930436256;
16. GBz = 2.0;
17. pr = 0.1;
18. setparticles("beam",1000,me,qe,0,gs);
19. setGBrxydist("beam","u",pr/2,pr);
20. setGBphidist("beam","u",0,2*pi);
21. setGBzdist("beam","u",GBz,0);
22. setspinxdist("beam","u",1,0);
23.
24. # Set-up
25. nI = 6600;
26. radius = 0.1;
27. solenoid("wcs","z",0.5, radius,nI);
28.
29. # Tracking and output
30. accuracy(5,5,6);
31. tout(0,1.2/c,0.01/c);
32. #screen("wcs","I",1);
33.
34. # Estimated spin-rotation
35. pp("Estimated spin rotation:", -(qe/(me*c*GBz)) * mu0*nI, "radians");

The commands to run GPT and subsequent postprocessing using GDFA are given in the spin.bat file:

1. gpt -s -o spin.gdf spin.in
2. gdfa -o avgs.gdf spin.gdf time avgz stdx stdy avgfBz avgspinx avgspiny avgspinphi stdspin where the -s option of GPT is essential to enable spin tracking.

The solenoid field and the evolution of the transverse beam size are shown below in Figure 2-47.

![](images/61a4f9baa09243b43785044457ba325edfbb6a513f20c19c062bb9a1f12f1148.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | fBz [T] |
| -------- | ------- |
| 0.0      | 0.00    |
| 0.2      | 0.00    |
| 0.4      | 0.01    |
| 0.5      | 0.04    |
| 0.6      | 0.03    |
| 0.8      | 0.01    |
| 1.0      | 0.00    |
</details>

![](images/e5ae8c678257521633348deaf949e2e8018d6a312bf722d3f0ba5b05ec66085d.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | stdx [mm] |
| -------- | --------- |
| 0.0      | 0.0       |
| 0.2      | 4.0       |
| 0.4      | 8.0       |
| 0.5      | 11.0      |
| 0.6      | 10.0      |
| 0.8      | 6.0       |
| 1.0      | 0.0       |
| 1.2      | 1.0       |
</details>

Figure 2-47: Magnetic field (left) and transverse beam size (right) as function of longitudinal position.

During the focusing process, there is a magnetic field in the direction of propagation. This causes the electron spinvectors to rotate, where the amount of spin rotation $\Delta s _ { \phi }$ for an on-axis particle can be quickly estimated using the equations from section 1.7.1:

$$
\Delta s _ {\phi} = \int \Omega (t) d t
$$

$$
= \int \frac {\Omega (z)}{v _ {z}} d z \tag {2.5}
$$

$$
\approx - \frac {q}{\gamma \beta_ {z} m c} \int B _ {z} (z) d z
$$

where we assume that the Landé g-value equals 2. The field integral of a single turn solenoid with a total current of nI is given by:

$$
\int_ {- d} ^ {d} B _ {z} (z) d z = \int_ {- d} ^ {d} \frac {\mu_ {0} n I r ^ {2}}{2 (r ^ {2} + z ^ {2}) ^ {3 / 2}} d z = \frac {\mu_ {0} n I}{\sqrt {1 + (r / d) ^ {2}}} \tag {2.6}
$$

with r the radius of the solenoid and d the distance to the center of the solenoid. Because our example has ? $\gg r$ we can simplify the total spin rotation to:

$$
\Delta s _ {\phi} \approx - \frac {q \mu_ {0} n I}{\gamma \beta_ {z} m c} \approx 2. 4 \mathrm{rad} \tag {2.7}
$$

This is very close to the final simulated rotation angle shown in the left plot in Figure 2-48 using the avgspinphi GDFA program described in section 3.12.1. The right plot visualizes the fact that the spin vector gradually rotates in the xy-plane using the avgspinx and avgspiny programs. Please note that the spin-rotation is, as expected, proportional to the integral of the magnetic field shown in Figure 2-47.

![](images/0b5729d3b945bf13774cecb1f1b9e493ca0f9eaaaffa3189c45a6fb7eae6f3a8.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | avgspinphi [rad] |
| -------- | ---------------- |
| 0.0      | 0.0              |
| 0.2      | 0.1              |
| 0.4      | 0.5              |
| 0.6      | 2.0              |
| 0.8      | 2.3              |
| 1.0      | 2.4              |
</details>

![](images/e4fc36cd44f4a596bdad7efd17fd86dcd8a7f36de0d31bc5d4270fa2995697d9.jpg)

<details>
<summary>scatterplot</summary>

| avgspinx | avgspiny |
| -------- | -------- |
| -0.8     | 0.7      |
| -0.6     | 0.8      |
| -0.4     | 0.9      |
| -0.2     | 0.95     |
| 0.0      | 0.98     |
| 0.2      | 0.97     |
| 0.4      | 0.95     |
| 0.6      | 0.9      |
| 0.8      | 0.8      |
| 1.0      | 0.0      |
</details>

Figure 2-48: Evolution of the spin angle in the xy-plane (left) and average spin xy-coordinates (right).

Off-axis particles travel a slightly different path through the solenoid compared to an on-axis particle. This causing small differences in spin rotation and as a result the spin vectors do not exactly point in the same direction anymore downstream the solenoid. This results in a slight loss of polarization, as can shown below in Figure 2-49 using the stdspin GDFA program.

![](images/0fc30b88ff829d803c01e2c6da0750c4bf953bce9da55b483bb26f9f3183add0.jpg)

<details>
<summary>line chart</summary>

| avgz [m] | stdspin |
| -------- | ------- |
| 0.0      | 0.00    |
| 0.2      | 0.00    |
| 0.4      | 0.01    |
| 0.5      | 0.06    |
| 0.6      | 0.035   |
| 0.8      | 0.04    |
| 1.0      | 0.04    |
</details>

Figure 2-49: Evolution of the amount of depolarization of the electron beam.

## 3 GDF

GPT Datafile Format, GDF, is a file format developed for programs producing large amounts of numerical data. It is the native output format of the General Particle Tracer, GPT, allowing it to automatically scan parameters and perform efficient data processing and visualization. GDF-files are machine independent and can be transferred between PC’s and Linux machines.

This chapter describes the basics of a GDF file and the following utility programs:

ASCI2GDF Converts an ASCII file to a GDF file.

ASTRA2GDF Convert output from the ASTRA program to input for GPT.

FISH2GDF Converts SUPERFISH output to a GDF file.

FISHFILE Calculates “unrolled” scatter statistics or creates a GPT inputfile based on a Superfish file.

GDF2A Writes the contents of a GDF file in ASCII to the terminal or a file. The file can be processed by an ASCII-based editor or imported into a spreadsheet program.

GDFFLATTEN Removes one level from the hierarchical structure of a GDF file by combining the results.

GDF2DXF Converts a GDF file to a point, line or vector drawing for further customization in a 2D or 3D drawing package.

GDF2GDF Combines several GDF files into a single file, optionally sorting the top-level group.

GDF2HIS Calculates histograms from the contents of a GDF file. The output is in GDF format and can be plotted or converted to ASCII.

GDF2SDDS Converts a GDF file to an SDDS file.

GDF2VTP Convert a GDF file to ParaView format.

GDFA Removes one level of hierarchy in a GDF file by performing user-specified calculations. The calculations typically produce averages and standard deviations of arrays, reducing the total amount of data considerably.

GDFMGO Multi-objective genetic optimizer for GPT.

GDFSELECT Select a specific or a range of groups from a GDF file.

GDFSOLVE Multi-dimensional root finder and optimizer for GPT.

GDFTRANS Transpose a GDF file to calculate trajectories as function of any parameter.

MR Scan one or more parameters and concatenate the output in a single hierarchical file

RAW2GDF Converts a raw binary datafile to a GDF file.

## 3.1 Basics

A GDF file is a file containing binary data in a structured form. Basically, a GDF file consists of a general header followed by one or more data blocks. Every block has a name and contains data. Almost all native C/FORTRAN data types are supported. A simple GDF file is shown schematically in Figure 3-1.

<table><tr><td colspan="2">General header</td></tr><tr><td>string</td><td>&quot;This is a string&quot;</td></tr><tr><td>number</td><td>12</td></tr><tr><td>value</td><td>1234e56</td></tr><tr><td>array</td><td>{1.1,2.1,3.1,4.1,5.1}</td></tr></table>

Figure 3-1: Simple GDF file

Such a list of named blocks containing all kinds of data is impractical when the number of blocks becomes excessively large. Therefore the blocks are stored hierarchically.

As an example consider the output of the particle tracer GPT. It needs to store particle coordinates at different simulation times. The particle coordinates are stored as separate arrays containing the coordinates of the individual particles. Because the particle coordinates are calculated at different times, the blocks are grouped together by time. A (simplified) GPT outputfile is shown schematically in Figure 3-2.

<table><tr><td colspan="2">General header</td></tr><tr><td>time 1</td><td></td></tr><tr><td>x</td><td>{x1,x2,x3,...}</td></tr><tr><td>y</td><td>{y1,y2,y3,...}</td></tr><tr><td>z</td><td>{z1,z2,z3,...}</td></tr></table>

<table><tr><td colspan="2">time 2</td></tr><tr><td>x</td><td>{x1,x2,x3,...}</td></tr><tr><td>y</td><td>{y1,y2,y3,...}</td></tr><tr><td>z</td><td>{z1,z2,z3,...}</td></tr></table>

Figure 3-2: GDF-output of the particle tracer GPT.

Groups can be nested. Suppose, for example, that the coordinates of the particles are calculated at two times with a different value for the variable var. The GDF file can then be represented as shown in Figure 3-3.

![](images/c75afd89e97b1ca3b355c6e4e740ac23dc4fc4f832da2500a10f8a389cc42fd2.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  A["General header"] --> B["var 4"]
  B --> C["time 0"]
  C --> D["particle coordinates"]
  D --> E["time 1"]
  E --> F["particle coordinates"]
  F --> G["var 5"]
  G --> H["time 0"]
  H --> I["particle coordinates"]
  I --> J["time 1"]
  J --> K["particle coordinates"]
```
</details>

Figure 3-3: GDF-file containing nested groups.

The MR program, see section 3.18, is used to create groups based on parameter scans, while the GDFA program, see section 3.12, is used to flatten the hierarchy by one level to ease interpretation of the results.

## 3.2 ASCI2GDF

asci2gdf [-hHimv] [-c chars] [-s number] [-t topline] [-o outfile] [-a outfile] infile [arr1 fac1] ...

ASCII file to GDF converter.

```c
-h Give short help and quit.
-H Give long help and quit.
-i Ignore error lines and continue.
-m Low memory mode reading all columns one at a time.
-v Verbose mode. Progress and file statistics are shown.
-c chars Ignore lines starting with any of chars. Default "#;".
-s number Skip the first number of lines.
-t columns Lists the names of all columns in a file that contains the data only.
-o outfile Write output to outfile.
-a outfile Append output to outfile.
infile ASCII file to be converted.
arrN facN Name of the array(s) as listed in infile, directly followed by their
```

ASCI2GDF converts a tabulated ASCII file to a GDF file. The resulting GDF file can be read by the field map elements and by all GPT utility programs capable of handling GDF files. ASCI2GDF writes all columns that are present in infile in the outfile, except for columns with a specified multiplication factor fac of 0. Non-zero multiplication factors can be used to convert from non-SI units to SI units. When the original column is already in SI units, neither the name nor its multiplication factor need to be specified on the commandline. All lines starting with a hash mark # and all blank lines are ignored. To test if the resulting file is correct, the GDF2A program can be used.

The ASCII file to be converted must have the following structure:

```txt
1. # Comment section
2. name1 name2 name3 name4
3. data data data data
4. data data data data
5. ... ... ... ...
```

The following commandline converts the above-listed file sample.txt to GDF:

asci2gdf -o sample.gdf sample.txt

The conversion can be verified with GDF2A. Without the –o option the output appears on the screen: gdf2a sample.gdf

The following commandline instructs ASCI2GDF to multiply array name2 by 100 and to omit name4 in the resulting GDF file. Because name1 and name3 are not specified, they are converted to the outputfile with multiplication factor 1.

asci2gdf -o sample.gdf sample.txt name2 100 name4 0

Files with a non-conforming header, or files without header at all, can in many cases still be imported using the – s and –t options. The –s option skips the specified number of lines, whereas the –t option can be used to list the names of all the columns. They can be used in combination to overwrite the column names without modifying the file itself. The following example imports the above file importing the columns as n1…n4 instead of name1…name4.

asci2gdf -o sample.gdf –s 1 –t "n1 n2 n3 n4" sample.txt

## 3.3 ASTRA2GDF

astra2gdf [-hHv] [-o outfile] [-a outfile] [-s flag] infile

Convert ASTRA output to GDF format.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode. Progress and file statistics are shown.</td></tr><tr><td>-s flag</td><td>Import particles with given status flag.</td></tr><tr><td>-o outfile</td><td>Write output to outfile.</td></tr><tr><td>-a outfile</td><td>Append output to outfile.</td></tr><tr><td>infile</td><td>ASTRA file to be converted.</td></tr></table>

ASTRA2GDF converts the 10 column ascii ASTRA output to the binary GDF format. This GDF file can subsequently be read by setfile in a GPT inputfile to further track the particles. Only particles with ‘flag’is 5 are written to the outputfile. All other particles are silently ignored.

The following conversions take place:

• The z-, pz- and time-coordinate of the first line are added to all other lines.  
Time in [ns] is converted to time in [s].  
• The momenta px,py and pz in [eV/s] are converted to dimensionless GBx,GBy,GBz where GBi=pi/mc.  
• The charge per macroparticle in [nC] is converted to dimensionless number of elementary particles.  
The ASTRA particle ‘index’ is converted to two columns m [kg] and q [C] containing the mass and charge of the underlying elementary particles. This is implemented for index values 1=electrons, 2=positrons, 3=protons, and 4=hydrogen ions.

The following commandline converts the ASTRA outputfile file TestRun.0031.001 to GDF:

astra2gdf -o TestRun.gdf TestRun.0031.001

The file can subsequently be used as initial paticle distribution in a GPT inputfile using:

setfile("beam","TestRun.gdf") ;

settdist("beam","u",0,0) ;

The reason for the last line is that ASTRA confusingly writes both time and position coordinates. Either one can be used, but care should be taken to not use both time and position coordinates simultaneously. If the output is used directly, setfile will assume an initial particle distribution with both time and position coordinates varying, and without warning the initial conditions will not correspond to the intended output of ASTRA. Because both GPT and ASTRA are time-domain tracking codes the most natural thing to do is having a varying position coordinate at a fixed time. We therefore use settdist to overwrite the time distribution to zero.

Only the ascii output variant of ASTRA is currently supported.

## 3.4 FISH2GDF

fish2gdf [-hHv] [-o outfile] [-a outfile] infile

Converts SUPERFISH output to a GDF file.

<table><tr><td>-h</td><td>Give short help and quit</td></tr><tr><td>-H</td><td>Give long help and quit</td></tr><tr><td>-v</td><td>Verbose mode</td></tr><tr><td>-o outfile</td><td>Write output to outfile</td></tr><tr><td>-a outfile</td><td>Append output to outfile</td></tr><tr><td>infile</td><td>Name of the SF7 file to convert to GDF</td></tr></table>

FISH2GDF is the first part of the interface between the SUPERFISH set of codes and GPT. Electrostatic, cylindrical symmetric magnetostatic field profiles and cylindrical symmetric rf cavities can be imported into GPT using FISH2GDF and the GPT elements listed in Table 3-A. The reference for the GPT field-map elements is given in section 4.7 and for a description of the SUPERFISH codes, we refer to [5].

Table 3-A: GPT Field map elements for various SUPERFISH solvers.

<table><tr><td>Problem</td><td>SuperFish Solvers</td><td>GPT elements</td></tr><tr><td>Electrostatic</td><td>POISSON/PANDIRA</td><td>map2D_E, map2Dr_E</td></tr><tr><td>Magnetostatic</td><td>POISSON/PANDIRA</td><td>map2D_B</td></tr><tr><td>RF Cavity</td><td>FISH</td><td>map25D_TM</td></tr></table>

The different SUPERFISH programs output the results in different units. For example electric field strength is calculated in V/cm for electrostatic problems, while MV/m is used for cavity calculations. FISH2GDF converts all units to SI using the conversion factors listed in Table 3-B.

Table 3-B: Conversion factors to SI.

<table><tr><td>SF unit</td><td>New (SI) unit</td><td>Conversion factor</td><td>Type</td></tr><tr><td>Cm</td><td>m</td><td> $10^{-2}$ </td><td>All</td></tr><tr><td>G</td><td>T</td><td> $10^{-4}$ </td><td>Magnetostatic</td></tr><tr><td>G-cm</td><td>Tm</td><td> $10^{-6}$ </td><td>Magnetostatic</td></tr><tr><td>MV/m</td><td>V/m</td><td> $10^{6}$ </td><td>Cavity</td></tr><tr><td>A/m</td><td>T</td><td> $\mu_{0}=1.25664\cdot10^{-6}$ </td><td>Cavity</td></tr><tr><td>V/cm</td><td>V/m</td><td> $10^{2}$ </td><td>Electrostatic</td></tr><tr><td>V</td><td>Volt</td><td>1</td><td>Electrostatic</td></tr></table>

Some columns in the SUPERFISH output contain characters in the upper 128 characters of the MS-Linedraw character set. FISH2GDF converts these names to regular ASCII using Table 3-C.

Table 3-C: Conversion from SUPERFISH to ASCII names

<table><tr><td>SF Name in MS-LineDraw</td><td>GDF Name</td></tr><tr><td>|E|</td><td>|E|</td></tr><tr><td>|B|</td><td>|B|</td></tr><tr><td>Bφ</td><td>Bphi</td></tr><tr><td>Aφ</td><td>Aphi</td></tr></table>

To be able to use FISH2GDF, first a problem-description file for SUPERFISH must be created. After running AUTOMESH and one of the SUPERFISH solvers, the results can be inspected using VGAPLOT. The calculated field profile must then be interpolated to a rectangular grid and converted to the GDF format using SF7 and FISH2GDF. The resulting GDF file can be imported into GPT using one of the corresponding field-map elements. The following batch file automates the whole process:

1. automesh infile  
2. poisson / pandira / fish  
3. vgaplot (Optional to inspect the results)  
4. sfo (Optional to normalize the fields)  
5. sf7  
6. fish2gdf -o fieldmap.gdf outsf7  
7. gdf2a fieldmap.gdf (Optional to inspect the results)

where the file infile.in7 specifies the interpolation range for either cylindricaly symmetric (left option) or xy (right option) mode of operation.

1. rect noscreen rect noscreen  
2. rmin zmin rmax zmax xmin ymin xmax ymax  
3. Nr Nz Nx Ny  
4. end end

The following line in the GPT inputfile positions a magentostatic field map at z=1m.

map2D\_B("wcs","z",1,"fieldmap.gdf", "r","z", "Br","Bz", 1.0 ) ;

## 3.5 FISHFILE

fishfile [-hHvr] [-o outfile] [-t tolerance] [-g GPTfile] [-y height] [-z offset] fishfile [scatfile.gdf]

Calculates ‘unrolled’ scatter statistics or creates a GPT inputfile based on a Superfish file.

<table><tr><td>-o outfile</td><td>Write output to a file named outfile containing the ‘unrolled’ scatter statistics and other useful information</td></tr><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose output.</td></tr><tr><td>-t tolerance</td><td>The maximum tolerance [m] between the Superfish geometry and the scattered data. This option is useful when the GPT inputfile doesn’t precisely match the superfish file. The default tolerance is 1 micron.</td></tr><tr><td>-g GPTfile</td><td>Writes a GPT scatter file based in the Superfish geometry as specified in fishfile.</td></tr><tr><td>-y height</td><td>Specifies the y-height [m] for a rectangular geometry. When a GPT inputfile is generated the boundary elements range from  $y=-height/2$  to  $y=height/2$ . When not specified, the geometry is assumed to be cylindrical symmetric.</td></tr><tr><td>-z offset</td><td>Subtract the specified offset [m] from the data before starting the analysis.</td></tr><tr><td>fishfile</td><td>Superfish file describing the cylindrical symmetric geometry. The first region is assumed to be the boundary and is ignored.</td></tr><tr><td>scatfile.gdf</td><td>GPT outputfile with scatter statistics to be ‘unrolled’.</td></tr></table>

The arrays written in outfile.gdf are written per plate number nn. They are:

<table><tr><td>scat_nnx</td><td>x-coordinate of primary particle [m].</td></tr><tr><td>scat_nny</td><td>y-coordinate of primary particle [m].</td></tr><tr><td>scat_nnz</td><td>z-coordinate of primary particle [m].</td></tr><tr><td>scat_nnE</td><td>Energy of primary particle minus the energy of all scattered particles [J].</td></tr><tr><td>scat_nnQ</td><td>Charge of primary particle minus the charge of all scattered particles [Q].</td></tr><tr><td>scat_nnd</td><td>Unrolled position [m].</td></tr></table>

For cylindrical symmetric geometries, the following arrays are also written:

<table><tr><td>scat_nnphi</td><td>Angle in xy-plane [rad], measured counterclockwise from the x-axis.</td></tr><tr><td>scat_nnr</td><td>Distance to z-axis [m].</td></tr><tr><td>scat_nnEor</td><td>Identical to scat_nnE divided by scat_nnr.</td></tr><tr><td>scat_nnQor</td><td>Identical to scat_nnQ divided by scat_nnr.</td></tr><tr><td>scat_nnrphi</td><td>Identical to scat_nnr times scat_nnphi.</td></tr></table>

Fishfile is the main program to analyze the results of a collector simulation using GPT. The raw output of GPT consists of the 3D collision point and the charge and energy of both the primary and the scatted particles, as described in section 1.11.2. Interpreting these results is time-consuming and difficult. The Fishfile program automates most analysis parts using the concept of ‘unrolled’ data. Furthermore, Fishfile is capable of generating a GPT file containing the boundary elements from a Superfish inputfile.

For cylindrical-symmetric geometries, the x and y coordinates in the Superfish file are converted to r and z respectively. When the –y option is used, the geometry is assumed to be cartesian and the x and y coordinates are converted to z and x respectively. In both cases, the units are converted from [cm] to [m].

## 3.6 GDF2A

gdf2a [-hHv] [-w width] [-o outfile] infile [arrays...]

Writes a GDF-file in ASCII form to the terminal or to a file.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode. Instructs the program to write additional information, such as data type.</td></tr><tr><td>-w width</td><td>Specify the width (in characters) of each field. Default 10.</td></tr><tr><td>-o outfile</td><td>Write output to a file named outfile. If not specified, output is written to stdout.</td></tr><tr><td>infile</td><td>Filename of the GDF file to convert to ASCII. If not specified, the program reads the GDF file from stdin unless arrays are listed. In the latter case, a dash - must be specified to read from from stdin.</td></tr><tr><td>arrays</td><td>The names of the arrays to be written to outfile. If not specified, all arrays are written.</td></tr></table>

Note: To reduce the size of the ouputfile, the default number of digits written is set to single precision. The –w 16 option can be used to instruct GDF2A to write output in double precision.

Because GDF2A can read from stdin and write to stdout, it can be piped after any command that writes a GDF file to stdout.

## 3.7 GDF2DXF

gdf2dxf [-hHvlp] [–f scaling] [-o outfile] inputfile x y [z] [fx fy [fz]]

Converts a GDF file to a point, line or vector drawing for further use in a 2D or 3D drawing package.

<table><tr><td>-h</td><td>Give short help and quit</td></tr><tr><td>-H</td><td>Give long help and quit</td></tr><tr><td>-v</td><td>Verbose mode</td></tr><tr><td>-l</td><td>Output lineplots</td></tr><tr><td>-p</td><td>Output scatterplots (default)</td></tr><tr><td>-o outfile</td><td>Write output to outfile</td></tr><tr><td>infile</td><td>Name of the file to perform the calculations on. When GDF2DXF has to read from stdin, a dash (-) must be specified explicitly for infile.</td></tr><tr><td>x</td><td>The name of the array specifying the x-coordinates.</td></tr><tr><td>y</td><td>The name of the array specifying the y-coordinates.</td></tr><tr><td>z</td><td>Optional name of the array specifying the z-coordinates. If this array is specified, the drawing package must be able to handle 3D data.</td></tr></table>

For vector plots, the following additional options are available:

<table><tr><td>-f scaling</td><td>Vector plot only: Specify the scaling for the vector length.</td></tr><tr><td>fx</td><td>Optional name of the array specifying the x-direction for vector plots.</td></tr><tr><td>fy</td><td>Optional name of the array specifying the y-direction for vector plots.</td></tr><tr><td>fz</td><td>Optional name of the array specifying the z-direction for vector plots.</td></tr></table>

GDF2DXF can be used to export GDF data to the DXF format. The latter format is recognized by almost all drawing packages and DTP programs currently available. It allows you for example to plot simulated particle trajectories through a schematic drawing of your set-up. For example to import the zx-plane of a GDF file as a line drawing into AutoCAD, the following commands can be specified:

GDF2DXF -l -o outfile.dxf infile.gdf z x

Start AutoCAD

dxfin outfile.dxf

## 3.8 GDF2GDF

```txt
gdf2gdf [-hHvis] [-t group] [-o outfile] [-a outfile]
infile1 [value1] [infile2 [value2]] ...
```

Combines several GDF files into a single file, optionally sorting the top-level group.

```txt
-h Give short help and quit.   
-H Give long help and quit.   
-v Verbose mode. Progress and file statistics are s   
-i Ignore recoverable errors and continue.   
-s Sort top-level group.   
-t group Top-level group.   
-o outfile Write output to outfile.   
-a outfile Append output to outfile.   
infile[s] Names of all the GDF files to be concatenated.   
value[s] Optional values for the top-level group.
```

GDF2GDF combines several GDF files into a single large one. If file1.gdf, file2.gdf and file3.gdf have the exact same hierarchy, they can be combined into all.gdf with the following commandline:

gdf2gdf –o all.gdf file1.gdf file2.gdf file3.gdf.

Things get a little more complicated if the files to be combined do not have the same hierarchy. A typical scenario for this is when a file produced by MR needs to be combined with the result of a single additional run. Suppose that the MR file var135.gdf contains the simulation results for the variable var being 1, 3 and 5 and that the single run, single4.gdf, is created for var equal 4. These files can be combined, but only if the top-level group is specified with the –t option:

gdf2gdf –t var –o all.gdf var135.gdf single4.gdf

GDF2GDF will try to extract the value of var from single4.gdf to rearrange the hierarchy, but this only works if the file has been produced by MR. If the file has been produced by GPT, e.g. gpt -o single4.gdf inputfile.in var=4, this will not work. In that case, the value for the top-level group must be given directly after the filename on the commandline as follows:

gdf2gdf –t var –o all.gdf var135.gdf single4.gdf 4

Even this may not produce the desired result, as the ordering for var will become 1, 3, 5, 4. If sorted output is desired, please use the –s option to sort the top-level domain ascending order.

gdf2gdf -s –t var –o all.gdf var135.gdf single4.gdf 4

Technical note: When the inputfiles are huge, GDF2GDF first locks them, and subsequently reads them all storing only the hierarchy. The actual data is not stored but recorded as 64-bit file-offsets into the locked inputfiles. The next step builds the structure of the outputfile in memory by concatenating the hierarchy of the inputfiles. If needed, one level of hierarchy is added for single runs, and optionally the top-level domain is sorted. As a last step, the outputfile is written as one set of consecutive write operations, where each time the data is fetched from the appropriate inputfile at the stored location.

## 3.9 GDF2HIS

gdf2his [-hHvbls] [-n weight] [-o outfile] infile array width [offset]

Calculates histograms of the specified array. For every particle in this array GDF2HIS determines which interval of the histogram it belongs to and raises the count for that bar by one.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode. Displays the number of bars in the histogram for every group in the infile.</td></tr><tr><td>-b</td><td>Write the complete histogram. When this option is selected, the output can be plotted as a lineplot outlining the individual bars of the histogram.</td></tr><tr><td>-l</td><td>Write the outline of the histogram. When plotted as a lineplot only the outline of the histogram is shown, not the individual bars.</td></tr><tr><td>-s</td><td>Divide the height of the histograms by the specified width.</td></tr><tr><td>-n weight</td><td>Count all contributions as specified in the weight array. For GPT simulations, nmacro can be used to count the number of elementary particles.</td></tr><tr><td>-o outfile</td><td>Write output to a file named outfile. If not specified the output is written to stdout.</td></tr><tr><td>infile</td><td>Name of the file containing the array to calculate histograms of. When GDF2HIS has to read from stdin, a dash (-) must be specified explicitly for infile.</td></tr><tr><td>array</td><td>Name of the array used to calculate the histogram. Typical examples are z and G.</td></tr><tr><td>width</td><td>Width of an interval within the histogram.</td></tr><tr><td>offset</td><td>The ‘left-right’ offset of the bars. If not specified, 0 is assumed, indicating one bar to the left side of zero and one to the right.</td></tr></table>

When GDF2HIS is run, a histogram is calculated for every group in the GDF file containing the specified array. In these groups, the following two arrays are appended:

array\_his: Array of the positions of the centers of the intervals.

array\_cnt: Array of the number of datapoints within one interval.

The string array is replaced by the name of the array specified on the commandline. The range of the histograms is obtained automatically from the minimum and maximum values of the data.

When the -b option is selected on the commandline, the arrays array\_hisbar and array\_cntbar are written in the ouputfile as well. When these two arrays are plotted as a xy-lineplot, the bars of the histogram are drawn.

When the -l option is selected, the arrays array\_hisline and array\_cntline are also written in the ouputfile. When these two arrays are plotted as a xy-lineplot, the outline of the histogram is drawn.

## Example:

Suppose infile.gdf is a file containing all particle coordinates at different times. To calculate a histogram of the energy distribution in steps of 0.01, the following command can be specified:

gdf2his -b -o outfile.gdf infile.gdf G 0.01

This produces the file outfile.gdf where the arrays G\_cntbar and G\_hisbar are appended for every GDF group containing the particles. The outputfile should be plotted using a line plot, Figure 3-4.

![](images/cf656c0f864008bf45efe0d9845103dd6b2cec3d38ec94712c4b621c9965f690.jpg)

<details>
<summary>histogram</summary>

| G_inrb | Count |
| :--- | :--- |
| 2.30 | 10 |
| 2.92 | 50 |
| 3.24 | 100 |
| 3.96 | 180 |
| 2.98 | 130 |
| 3.20 | 70 |
| 3.92 | 30 |
| 3.02 | 5 |
</details>

Figure 3-4: Example of GDF2HIS. The gamma’s of the particles of a bunch are converted to a histogram to show the energy distribution.

## 3.10 GDF2SDDS

gdf2sdds [-hHva] [-o outfile] infile [arrays ...]

Converts a GDF file to the SDDS format.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode, instructs the program to write additional information during processing.</td></tr><tr><td>-a</td><td>Writes an ASCII SDDS file. When not specified, a binary file is written. Before use, please see the note below about precision.</td></tr><tr><td>-o outfile</td><td>Write output to a file named outfile. If not specified, output is written to stdout.</td></tr><tr><td>infile</td><td>Filename of the GDF file to convert to ASCII. If not specified, the program reads the GDF file from stdin. To read from stdin when arrays are specified, a dash (‘-’) must be specified.</td></tr><tr><td>arrays</td><td>The names of the arrays/parameters to convert. If not specified, all GDF information is converted to the SDDS format.</td></tr></table>

This program converts a GDF file to a file in the Self Describing Data Set (SDDS) format [6]. The SDDS format is supported by a toolkit consisting of a number of powerful and efficient programs for analyzing, manipulating and plotting SDDS data. The SDDS toolkit can be downloaded free of charge from Argonne National Laboratory.

The GDF2SDDS program writes GDF arrays as column data in SDDS format. Single values in GDF are converted to parameters in SDDS. When one or more arrays are specified, only the selected arrays are written to SDDS. GDF group names such as time, position and the values of one or more scanned parameters are always written to SDDS. As dictated by the SDDS column format, all specified arrays must have equal length.

To convert the x-, y- and z-coordinates in the GDF file test.gdf to the SDDS file test.sdds, the following command can be used:

gdf2sdds –o test.sdds test.gdf x y z

Because GDF2SDDS writes to stdout when no output filename is given, it can be piped before any command that reads an SDDS file from stdin. This allows efficient use of the –pipe=in option of many of the SDDS toolkit programs, as demonstrated in the following example:

gdf2sdds test.gdf | sddsquery –pipe=in

Note: The –a option writes an ASCII SDDS file. To reduce the size of the outputfile, double-precision floatingpoint numbers are written with only 8 digits precision. Because this causes loss of precision, it is recommended not to use this option except for diagnostic purposes.

## 3.11 GDF2VTP

gdf2vtp [-hHv] [-m] [-i index] [-o outfile] infile [arrays...]

Converts a GDF-file to ParaView format

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode. Instructs the program to write additional information during every stage of the conversion process.</td></tr><tr><td>-m</td><td>Force multi-page outfile.pvd file to be written, also for single-group input.</td></tr><tr><td>-x xname</td><td>Use xname as x-coordinate</td></tr><tr><td>-y yname</td><td>Use yname as y-coordinate</td></tr><tr><td>-z zname</td><td>Use zname as z-coordinate</td></tr><tr><td>-X</td><td>Set all x-coordinates to zero</td></tr><tr><td>-Y</td><td>Set all y-coordinates to zero</td></tr><tr><td>-Z</td><td>Set all z-coordinates to zero</td></tr><tr><td>-i index</td><td>Group the files in outfile.pvd by specified index. Default time.</td></tr><tr><td>-o outfile</td><td>Write output to a file named outfile.vtr for rectilinear grids, outfile.vtp for point data, and outfile.pvd for group information.</td></tr><tr><td>infile</td><td>Filename of the GDF-file to convert to ParaView format. A dash (&quot;-&quot;) can be specified to read from stdin.</td></tr><tr><td>arrays</td><td>The names of the arrays to be written to outfile. If not specified, all arrays are written.</td></tr></table>

This program converts a multi-group GDF-file to a sequence of ParaView files. When infile contains a GPT phase-phase distribution, the output will be point-data containing the particle phase-space coordinates. When the input is an axis-aligned grid containing field-information, the output will be a rectilinear grid that can be sliced in ParaView. The program automatically distinguishes between these different modes of operation, and it automatically assigns the correct extension to outfile: .vtp for point-data and .vtr for rectilinear (field) grids. When the input has multiple GDF-groups, the output is a sequence of files numbered from 1 to N and a separate collection file named outfile.pvd is written that contains the pointers to the individual files.

Because ParaView format is meant for 3D visualization, xyz-data must be present. It is currently not possible to convert for example the output of GDFA. Default all arrays present in the GDF file are converted to ParaView format. This can be limited using the arrays option by specifying the list of arrays that need to be stored.

Many GDF-files contain separate groups containing for example multiple time outputs or as a result of a parameter scan. Such multi-group files are converted to a sequence of files named outfile.N.vtp for point-data and outfile.N.vtr for rectilinear grids. In addition, a separate outfile.pvd file is written referencing these individual files and providing collection information to ParaView. Although the numbered files can be opened by ParaView, the typical procedure is to open the .pvd file instead because this allows you to conveniently cycle back and forth through the multi-group results.

In a workflow where sometimes single-group and sometimes multi-group output is generated, we strongly advice the use of the -m option and always work with the .pvd file. This is because when switching from multi-group to single-group output, the old numbered files will not be deleted from disk. Consequently, it is very easy to mistakenly open a file that was produced by a previous or maybe even older simulation. This issue is solved by working with the .pvd since it will always contain the correct collection, where sometimes this happens to be a collection of 1. In terms of performance there is no penalty for working with the collection since .pvd files are tiny because they do not contain any simulation data.

Vector data in the GDF file is automatically converted to a single array. For example, the magnetic field arrays named fBx, fBy and fBz in the GDF inputfile will be stored as a single vector array named fB. If individual arrays are specified using the array specification, and if this list does not list all vector components, the conversion to vector form does not take place.

One remaining issue converting multi-group files is that the .pvd collection file format only supports “timestep” as running variable. This potentially conflicts with the GDF format where it is possible to have scans with some other variable changing from group to group. For a sequence of time-outputs, the timestep in the .pvd file is set to the GPT simulation time. In all other cases, timestep in the .vtp file is simply set to an integer matching the number of the referenced outputfile instead. The latter behavior can be overwritten using the -i index option, where you can for example specify that the output of a scan over phase should be converted such that phase in GPT becomes timestep in ParaView. Running with the -v option gives hints and suggestions in confusing cases.

Group information is also converted to ParaView format in the form of so-called <FieldData>. This information is visible in ParaView alongside the <PointData>, and it can be shown in Render View using the AnnotaAttributeData filter.

A few examples of how to use GDF2VTP are listed in Table 3-D shown below.

Table 3-D: Example use of GDF2VTP.

<table><tr><td>Command:</td><td>Comments:</td></tr><tr><td>gpt -o outfile.gdf infile.in gdf2vtp -o outfile.vtp outfile.gdfwhere infile.in contains:tout(1e-9);</td><td>Writes outfile.vtp containing the phase-space coordinates of all particles at  $t=10^{-9}$ .</td></tr><tr><td>Idem, where infile.in contains:tout(0,10e-9,1e-9);</td><td>Writes outfile.1.vtp...outfile.11.vtp containing phase-space coordinates of all particles at the specified times. Also writes the collection file outfile.pvd where timestep lists the correct simulation time.</td></tr><tr><td>Idem, where infile.in contains:screen(10e-3,20e-3,1e-3);</td><td>Writes outfile.1.vtp...outfile.11.vtp containing phase-space coordinates of all particles at the specified positions. Also writes the collection file outfile.pvd where timestep just runs from 1 to 11.</td></tr><tr><td>gpt -o outfile.gdf infile.in gdf2vtp -i position -o outfile.vtp outfile.gdfwhere infile.in contains:screen(10e-3,20e-3,1e-3);</td><td>Schizophrenic mode where position in GPT is shown as time in Paraview.</td></tr><tr><td>gpt -o outfile.gdf infile.in gdf2vtp -o outfile.vtp outfile.gdfwhere infile.in contains:setstartxyzgrid(...);tout(0);</td><td>Writes outfile.vtr containing a rectilinear grid of field-data. The position and spacing where the fields are sampled is given by the parameters of setstartxyzgrid(&quot;set&quot;,Lx,dx,Ly,dy,Lz,dz) where L and d specify the length and spacing respectively in the xyz-directions. Not all dimension need to have thickness, and for example a slice in the zx-plane can be specified bysetting Ly=dy=0.</td></tr><tr><td>Idem, where infile.in contains:q=0.0;setstartxyzgrid(&quot;set&quot;,...);settransform(&quot;wcs&quot;,&quot;ox,oy,oz&quot;,1,0,0,0,1,0, &quot;set) ;tout(0,10e-9,1e-9);</td><td>Here we position stationary particles with zero charge so that the observer grid itself is not being tracked during the multiple-time output. Furthermore, the field-data is centered around the point ox,oy,oz.</td></tr></table>

## 3.12 GDFA

gdfa [-hHv] [-o outfile] [-a outfile] infile group\_by prog ...

Writes a GDF file containing the results of performed calculations.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode.</td></tr><tr><td>-s</td><td>Silent mode. Don’t display informative messages about unsuccessful progs.</td></tr><tr><td>-o outfile</td><td>Write output to a file named outfile. If not specified, the output is written to stdout.</td></tr><tr><td>-a outfile</td><td>Append output to a file named outfile. This option is for internal use only.</td></tr><tr><td>infile</td><td>Name of the file to perform the calculations on. When GDFA has to read from stdin, a dash (-) must be specified explicitly for infile.</td></tr><tr><td>group_by</td><td>The name of the variable used to group the data. Use time for snapshot/tout output and position for screen output. When MR is used, you can also use the name of the scanned parameter.</td></tr><tr><td>prog ...</td><td>The name(s) of one or more programs to run on the infile. See the following sections for a complete overview. The GPT programmer’s reference describes the procedure how to create custom GDFA programs.</td></tr></table>

The following GDFA programs are currently available:

3.12.1 Averages ..... . 102  
3.12.2 Standard deviations . . 103  
3.12.3 RMS Emittance routines... . 103  
3.12.4 90% and 100% Emittance routines..... . 104  
3.12.5 Courant-Snyder parameters ...... . 105  
3.12.6 Robust estimates: Median and Range. . 105  
3.12.7 Miscellaneous routines . . 106  
3.12.8 Scatter statistics .... . 106  
3.12.9 Obsolete functions . . 107

To explain GDFA we continue with the example of Figure 3-3. For convenience, we now represent this GDF file in the form shown in Figure 3-5.

<table><tr><td></td><td>time=0</td><td>time=1</td></tr><tr><td>var=4</td><td>Particle coordinates</td><td>Particle coordinates</td></tr><tr><td>var=5</td><td>Particle coordinates</td><td>Particle coordinates</td></tr></table>

Figure 3-5: GDFA representation of a GDF-file containing two nested groups.

Firstly, GDFA runs the specified progs on the data of the infile. A prog is a function of the data and returns a scalar. stdz for example returns the standard deviation of the array of the z-coordinates. After the first pass, the data can be represented as shown in Figure 3-6. For a complete list of the progs currently available we refer to the following sections.

<table><tr><td></td><td>time=0</td><td>time=1</td></tr><tr><td>var=4</td><td>stdz</td><td>stdz</td></tr><tr><td>var=5</td><td>stdz</td><td>stdz</td></tr></table>

Figure 3-6: GDFA representation of a GDF-file containing two nested groups.

Secondly, GDFA eliminates the group\_by group by making arrays of the results returned by the progs. Continuing with our example, we have two possible group\_by variables: time and var. The results when grouped by time and var are both shown in Figure 3-7.

When time is chosen, the var hierarchy is maintained and the result is shown schematically in Figure 3-7. When var is chosen, the time hierarchy is maintained and the result is shown schematically in Figure 3-7.

<table><tr><td colspan="3">General header</td></tr><tr><td>var</td><td>4</td><td></td></tr><tr><td rowspan="2"></td><td>stdz</td><td>{.,.}</td></tr><tr><td>time</td><td>{0,1}</td></tr></table>

<table><tr><td colspan="3">General header</td></tr><tr><td>time</td><td>0</td><td></td></tr><tr><td rowspan="2"></td><td>stdz</td><td>{.,.}</td></tr><tr><td>var</td><td>{4,5}</td></tr></table>

![](images/d4bd6407a58d8ea994e2b9fcab1dab8f750e71da2182056f8eca95314fc2eea7.jpg)

<details>
<summary>text_image</summary>

var 5
stdz {.,.}
time {0,1}
</details>

![](images/777b7f25fa6124f9e5bcb66b6d82f217481c7ab534f562677223acdf2c8f55a7.jpg)

<details>
<summary>text_image</summary>

time 1
stdz {.,.}
var {4,5}
</details>

Figure 3-7: Grouped by time (left) and grouped by var (right).

The group\_by variable itself is always included as an array. If more than one prog is specified, GDFA makes separate arrays for the results of all the progs. If one prog fails to calculate its result, the results of all the other progs are ignored too.

Custom GDFA programs can be created similar to custom GPT elements. The procedure is described in the separate GPT programmer’s reference.

We would like to thank Dr A. Büchner for providing us with the initial versions of the emittance and Courant-Snyder routines and allowing us to share them with other GPT users.

## 3.12.1 Averages

The average is a good estimate for the center of a distribution without outliers. For an alternative robust estimate insensitive to outliers, please see Median in section 3.12.6. All averages are weighted by the number of elementary particles each macro-particle represents. Table 3-E list all averages implemented as GDFA programs, where the average of a quantity ? is denoted by an overbar $\textstyle { \bar { X } } = \sum _ { i } n _ { i } X _ { i } / \sum _ { i } n _ { i }$ where $n _ { i }$ represent the number of elementray particles represented by macro particle i.

Table 3-E: GDFA Averages.

<table><tr><td>Name</td><td>Equation</td><td>Description</td></tr><tr><td>avgx</td><td> $\bar{x}$ </td><td>Average x-coordinate [m].</td></tr><tr><td>avgy</td><td> $\bar{y}$ </td><td>Average y-coordinate [m].</td></tr><tr><td>avgz</td><td> $\bar{z}$ </td><td>Average z-coordinate [m].</td></tr><tr><td>avgr</td><td> $\sqrt{(x_{l}-\bar{x})^{2}+(y_{l}-\bar{y})^{2}}$ </td><td>Average r-coordinate [m].</td></tr><tr><td>avgBx</td><td> $\overline{\beta_{x}}$ </td><td>Average  $\beta_{x}$ -coordinate</td></tr><tr><td>avgBy</td><td> $\overline{\beta_{y}}$ </td><td>Average  $\beta_{y}$ -coordinate</td></tr><tr><td>avgBz</td><td> $\overline{\beta_{z}}$ </td><td>Average  $\beta_{z}$ -coordinate</td></tr><tr><td>avgG</td><td> $\bar{\gamma}$ </td><td>Average  $\gamma$ </td></tr><tr><td>avgt</td><td> $\bar{t}$ </td><td>Average time [s] useful for position output.</td></tr><tr><td>avgfEx</td><td> $\overline{E_{x}}$ </td><td>Average  $E_{x}$ -field [V/m].</td></tr><tr><td>avgfEy</td><td> $\overline{E_{y}}$ </td><td>Average  $E_{y}$ -field [V/m].</td></tr><tr><td>avgfEz</td><td> $\overline{E_{z}}$ </td><td>Average  $E_{z}$ -field [V/m].</td></tr><tr><td>avgfBx</td><td> $\overline{B_{x}}$ </td><td>Average  $B_{x}$ -field [T].</td></tr><tr><td>avgfBy</td><td> $\overline{B_{y}}$ </td><td>Average  $B_{y}$ -field [T].</td></tr><tr><td>avgfBz</td><td> $\overline{B_{z}}$ </td><td>Average  $B_{z}$ -field [T].</td></tr><tr><td>avgp</td><td> $\frac{mc}{|e|}\frac{\beta_{0}}{\sqrt{(1-\beta_{0}^{2})}}$  with  $\beta_{0}=\frac{\bar{\gamma}\beta}{\bar{\gamma}}$ </td><td>Mean beam momentum [eV-s/m].</td></tr><tr><td>avgspinphi</td><td> $\overline{s_{\phi}}=\overline{\tan^{-1}(s_{y}/s_{x})}$ </td><td>Average  $s_{\phi}$ -coordinate [rad], see note below.</td></tr><tr><td>avgspinx</td><td> $\overline{s_{x}}$ </td><td>Average  $s_{x}$ -coordinate [m].</td></tr><tr><td>avgspiny</td><td> $\overline{s_{y}}$ </td><td>Average  $s_{y}$ -coordinate [m].</td></tr><tr><td>avgspinz</td><td> $\overline{s_{z}}$ </td><td>Average  $s_{z}$ -coordinate [m].</td></tr></table>

The avgspinphi GDFA program calculates the average spin direction measured counter clockwise in the spin xy-plane. The shown equation however hides the fact that the tan $^ { - 1 } ( y / x )$ function is multivalued and wrong results will be obtained if some of the angles differ by an amount of 2? before taking the average. The chosen approach to mitigate this problem is to calculate all angles relative to a reference angle $\phi _ { \mathrm { r e f } }$ given by the center of the spin xy-distribution, i.e. $\phi _ { \mathrm { r e f } } = \tan ^ { - 1 } \left( \overline { { s _ { y } } } / \overline { { s _ { x } } } \right)$ . Subsequently, for each particle i the signed angle relative to the reference angle is calculated as $\phi _ { \mathrm { r e l } , i } = \mathrm { t a n } ^ { - 1 } \big ( s _ { y , i } / s _ { x , i } \big ) - \phi _ { \mathrm { r e f } }$ and this relative angle is forced in range $[ - \pi , \pi ]$ . The result of avgspinphi is subsequently given by: $s _ { \phi } = \overline { { \phi _ { \mathrm { r e l } } } } + \phi _ { \mathrm { r e f } }$ .

## 3.12.2 Standard deviations

The standard devation, also known as rms value, is a good estimate for the width of a distribution without outliers. For an alternative robust estimate insensitive to outliers, please see the 50% ranges in section 3.12.6. All standard deviations are weighted by the number of elementary particles each macro-particle represents. Table 3-F list all standard devitations implemented as GDFA programs, where the standard deviation of a quantity ? is denoted by std $\mathit { \Omega } ( X ) = \sqrt { \sum { n _ { i } ( X _ { i } - \bar { X } ) ^ { 2 } } } / \sum { n _ { i } }$ where $n _ { i }$ represent the number of elementray particles represented by macro particle i.

Table 3-F: GDFA Standard deviations.

<table><tr><td>Name</td><td>Equation</td><td>Description</td></tr><tr><td>stdx</td><td> $\text{std}(x)$ </td><td>Standard x-deviation [m].</td></tr><tr><td>stdy</td><td> $\text{std}(y)$ </td><td>Standard y-deviation [m].</td></tr><tr><td>stdz</td><td> $\text{std}(z)$ </td><td>Standard z-deviation [m].</td></tr><tr><td>stdxy</td><td> $\sqrt{\overline{x_c^2} \cdot \overline{y_c^2} - \overline{x_c \cdot y_c^2}}$  with  $x_c = x - \bar{x}$  and  $y_c = y - \bar{y}$ .</td><td>RMS spot size [m2].</td></tr><tr><td>stdBx</td><td> $\text{std}(\beta_x)$ </td><td>Standard  $\beta_x$ -deviation</td></tr><tr><td>stdBy</td><td> $\text{std}(\beta_y)$ </td><td>Standard  $\beta_y$ -deviation</td></tr><tr><td>stdBz</td><td> $\text{std}(\beta_z)$ </td><td>Standard  $\beta_z$ -deviation</td></tr><tr><td>stdG</td><td> $\text{std}(\gamma)$ </td><td>Standard  $\gamma$ -deviation</td></tr><tr><td>stdt</td><td> $\text{std}(t)$ </td><td>Standard time deviation [s].</td></tr><tr><td>stdspinx</td><td> $\text{std}(s_x)$ </td><td>Standard  $s_x$ -deviation.</td></tr><tr><td>stdspiny</td><td> $\text{std}(s_y)$ </td><td>Standard  $s_y$ -deviation.</td></tr><tr><td>stdspinz</td><td> $\text{std}(s_y)$ </td><td>Standard  $s_z$ -deviation.</td></tr><tr><td>stdspin</td><td> $\sqrt{\text{std}(s_x)^2 + \text{std}(s_y)^2 + \text{std}(s_z)^2}$ </td><td>Standard spin-deviation.</td></tr></table>

## 3.12.3 RMS Emittance routines

In our opinion, the normalized transverse emittance can best be calculated as the area in position and transverse momentum coordinates: x and $\gamma \beta _ { x }$ . However, to remain compatible with other codes, the emittance in the following GDFA programs is calculated in velocity space, x and $\beta _ { x }$ . This value is multiplied by the average of the Lorentz factor ? for normalization. Without energy spread, these results are identical. However, when there is a relatively large energy spread, or when the phase space is far from elliptical, the results can be significantly different. See the $\mathrm { G P T }$ programmer’s reference to adapt the routines to your own taste.

In all routines, the emittance is defined as the phase-space area divided by π. Therefore, the units of emittance are often presented as [π mm-mrad]. The factor π in the dimension is included to assure the reader that π has been factored out of the phase-space area.

The SI units for transverse and longitudinal emittance are [m-rad] and [J-s] respectively. The transverse emittance routines nemixrms, nemiyrms, nemirrms, nemix90, nemiy90, nemix100 and memiy100 calculate their results in [m-rad]. The longitudinal emittance is calculated in [eV-s] by nemizrms, nemiz90 and nemiz100 for convenience. To convert nemixrms from its SI result to [π mm-mrad] one should multiply by 1,000,000: One time by 1000 to convert from [m] to [mm] and one time by 1000 to convert from [rad] to [mrad].

To calculate the normalized RMS-emittances, first $x _ { c } , y _ { c } , x _ { c } ^ { \prime }$ and ${ \bf { y } } _ { \bf { c } } ^ { \prime }$ are calculated by GDFA using:

$$
\begin{array}{l} x _ {c} = x - \bar {x} \quad y _ {c} = y - \bar {y} \tag {2.1} \\ \mathrm{x} _ {\mathrm{c}} ^ {\prime} = \beta_ {x} - \overline {{\beta_ {x}}} \quad \mathrm{y} _ {\mathrm{c}} ^ {\prime} = \beta_ {y} - \overline {{\beta_ {y}}} \\ \end{array}
$$

The quantities x’ and y’ are directly multiplied by ? to provide correct normalization for beams with high energy spread and high divergence angles. All parameters are centered around zero.

The RMS emittance for the $x { - } x ^ { \prime }$ and $y { - } y ^ { \prime }$ phase spaces are defined by:

$$
\text { nemixrms } = \bar {\gamma} \sqrt {\overline {{x _ {c} ^ {2}}} \cdot \overline {{x _ {c} ^ {\prime 2}}} - \overline {{x _ {c} x _ {c} ^ {\prime}}} ^ {2}} \tag {3.2}
$$

$$
\mathbf {n e m i y r m s} = \bar {\gamma} \sqrt {\overline {{y _ {c} ^ {2}}} \cdot \overline {{y _ {c} ^ {\prime 2}}} - \overline {{y _ {c} y _ {c} ^ {\prime}}} ^ {2}}
$$

When a cylindrical symmetric beam rotates around the z-axis, such as in a solenoidial field, strong $\mathbf { x - y } ^ { \prime }$ and $\mathrm { x ^ { \prime } - y }$ correlations result in very large values for the rms x- and y-emittances. This does not signal phase-space dilution or loss of beam quality in any way. It is just an artifact of the numerical method used to calculate the emittance. The emittance decreases again when the solenoidal field vanishes. This effect can be reduced by calculating the $r -$ emittance, using the hypervolume in x-x’-y-y’ subspace, to calculate the emittance using:

$$
\mathbf {n e m i r r m s} = \bar {\gamma} \sqrt {\varepsilon_ {x , r m s} \cdot \varepsilon_ {y , r m s} - \left| \overline {{x _ {c} y _ {c}}} \cdot \overline {{x ^ {\prime} {} _ {c} y ^ {\prime} {} _ {c}}} - \overline {{x _ {c} y ^ {\prime} {} _ {c}}} \cdot \overline {{x ^ {\prime} {} _ {c} y _ {c}}} \right|} \tag {3.3}
$$

The units of nemixrms, nemiyrms and nemirrms are emittances in [m-rad]. However, the values are typically multiplied by 1,000,000 and quoted as [π mm-mrad]. Also please note that the results will be a factor of 4 less than the results produced by the now-obsolete nemix and nemiy programs.

The longitudinal emittance is calculated by:

$$
t _ {c} = t - \bar {t}
$$

$$
\gamma_ {c} = \gamma - \bar {\gamma} \tag {3.4}
$$

$$
\mathbf {n e m i z r m s} = \frac {m c ^ {2}}{| q _ {e} |} \sqrt {\overline {{t _ {c} ^ {2}}} \cdot \overline {{\gamma_ {c} ^ {2}}} - \overline {{t _ {c} \gamma_ {c}}} ^ {2}}
$$

The factor $\mathrm { m c } ^ { 2 } / \mathrm { q _ { e } }$ is used to convert the units to [eV-s].

When time output is used, all particle coordinates have the same time coordinate. In this case, the time coordinate is obtained by extrapolating the centered position using $t _ { i } = - ( z _ { i } - \bar { z } ) / c \beta _ { z , i }$ .

## 3.12.4 90% and 100% Emittance routines

As an alternative to the RMS emittance, one can define ‘per-particle’ emittance values: Every particle is at the boundary of an ellipse with the same orientation and shape as the ‘average ellipse’, but with a different size. The area/π of this ellipse is the emittance of the particle.

The calculations are estimates, based on the overall ellipse parameters calculated by the Courant-Snyder parameters. As such, they do not necessarily produce the smallest possible ellipse enclosing 90% or 100% of the particles. When distributions are far from elliptical in phase space, these routines can not be used.

First the following parameters are calculated using all particles:

$$
a _ {x} = - \overline {{x _ {c} x _ {c} ^ {\prime}}} \quad b _ {x} = \overline {{x _ {c} ^ {2}}} \quad c _ {x} = \overline {{x _ {c} ^ {\prime 2}}} \quad e _ {x} = \sqrt {b _ {x} c _ {x} - a _ {x} ^ {2}}
$$

$$
a _ {y} = - \overline {{y _ {c} y ^ {\prime}}} _ {c} \quad b _ {y} = \overline {{y _ {c} ^ {2}}} \quad c _ {y} = \overline {{y ^ {\prime}}} _ {c} ^ {2} \quad e _ {y} = \sqrt {b _ {y} c _ {y} - a _ {y} ^ {2}} \tag {3.5}
$$

$$
a _ {z} = - \overline {{t _ {c} \gamma_ {c}}} \qquad b _ {z} = \overline {{t _ {c} ^ {2}}} \qquad c _ {z} = \overline {{\gamma_ {c} ^ {2}}} \qquad e _ {z} = \sqrt {b _ {z} c _ {z} - a _ {z} ^ {2}}
$$

The $a , b ,$ c parameters are very similar to the Courant-Snyder parameters $\beta , \gamma .$ The ‘per-particle’ emittance is then given by:

$$
\varepsilon_ {x, i} = (c _ {x} (x _ {i} - \bar {x}) ^ {2} + 2 a _ {x} (x _ {i} - \bar {x}) (x _ {i} ^ {\prime} - \bar {x} ^ {\prime}) + b _ {x} (x _ {i} ^ {\prime} - \bar {x} ^ {\prime}) ^ {2}) / e _ {x}
$$

$$
\varepsilon_ {y, i} = \left(c _ {y} (y _ {i} - \bar {y}) ^ {2} + 2   a _ {y} (y _ {i} - \bar {y}) \big (y _ {    i} ^ {\prime} - \bar {y} ^ {\prime} \big) + b _ {y} \big (y _ {    i} ^ {\prime} - \bar {y} ^ {\prime} \big) ^ {2}\right) / e _ {x} \tag {3.6}
$$

$$
\varepsilon_ {z, i} = (c _ {z} (t _ {i} - \bar {t}) ^ {2} + 2 a _ {z} (t _ {i} - \bar {t}) (\gamma_ {i} - \bar {\gamma}) + b _ {z} (\gamma_ {i} - \bar {\gamma}) ^ {2}) \frac {m c ^ {2}}{| q _ {e} | e _ {z}}
$$

The nemi\*100 programs calculate the emittance of the worst offender, equal to the area/π of the ellipse enclosing all particles:

$$
\mathbf {n e m i x 1 0 0} = \max (\varepsilon_ {x})
$$

$$
\text { n   e   m   i   y } 1 0 0 = \max \left(\varepsilon_ {y}\right) \tag {3.7}
$$

$$
\mathbf {n e m i z 1 0 0} = \max (\varepsilon_ {z})
$$

The nemi\*90 programs calculate the area/π of the smallest ellipse enclosing 90% of the particles. It provides more stable results than the 100% values, but it should be noted that all particles are used in the determination of the phase-space ellipse orientation.

$$
\mathbf {n e m i x 9 0} = \varepsilon_ {x, i} \mid 90 \% \text { of particles } j \text { have } \varepsilon_ {x, j} \leq \varepsilon_ {x, i}
$$

$$
\mathbf {n e m i y 9 0} = \varepsilon_ {y, i} \mid 90 \% \text { of particles } j \text { have } \varepsilon_ {y, j} \leq \varepsilon_ {y, i} \tag{3.8}
$$

$$
\mathbf {n e m i z 9 0} = \varepsilon_ {z, i} \mid 90 \% \text { of particles } j \text { have } \varepsilon_ {z, j} \leq \varepsilon_ {z, i}
$$

## 3.12.5 Courant-Snyder parameters

The CSalpha\*, CSbeta\* and CSgamma\* routines calculate the Courant-Snyder parameters named  and . All Courant-Snyder parameters satisfy the equation: $\gamma \beta - \alpha ^ { 2 } = 1$ .

To avoid confusion, the symbols ? and ? are always used for the normalized velocity and the Lorentz factor respectively when not specified otherwise. To obtain the Courant-Snyder parameters, first the following quantities are calculated:

$$
x _ {c} = x - \bar {x} \qquad x _ {c} ^ {\prime} = \beta_ {x} - \overline {{\beta_ {x}}} \qquad \varepsilon_ {\mathrm{x}} = \sqrt {\overline {{x _ {c} ^ {2}}} \cdot \overline {{x _ {c} ^ {\prime 2}}} - \overline {{x _ {c} x _ {c} ^ {\prime}}} ^ {2}}
$$

$$
y _ {c} = y - \bar {y} \quad y _ {c} ^ {\prime} = \beta_ {y} - \overline {{{\beta_ {y}}}} \quad \varepsilon_ {y} = \sqrt {\overline {{{y _ {c} ^ {2}}}} \cdot \overline {{{y _ {c} ^ {\prime 2}}}} - \overline {{{y _ {c} y _ {c} ^ {\prime 2}}}}} \tag {3.9}
$$

$$
t _ {c} = t - \bar {t} \qquad \gamma_ {c} = \gamma - \bar {\gamma} \qquad \varepsilon_ {\mathrm{z}} = \sqrt {t _ {c} ^ {2} \cdot \overline {{\gamma_ {c} ^ {2}}} - \overline {{t _ {c} \gamma_ {c}}} ^ {2}}
$$

Please note that the emittance values are not normalized. Furthermore, the quantities $\beta _ { x }$ and $\beta _ { y }$ are not divided by $\beta _ { z }$ , similar to the nemixrms and nemiyrms equations.

The Courant-Snyder parameters are then calculated by:

$$
\mathbf {C S a l p h a x} = - \overline {{{x _ {c} x _ {c} ^ {\prime}}}} / \varepsilon_ {\mathrm{x}} \quad \mathbf {C S b e t a x} = \overline {{{\beta_ {z}}}} \cdot \overline {{{x _ {c} ^ {2}}}} / \varepsilon_ {\mathrm{x}} \quad \mathbf {C S g a m m a x} = \overline {{{x _ {c} ^ {\prime 2}}}} / \left(\varepsilon_ {\mathrm{x}} \cdot \overline {{{\beta_ {z}}}}\right)
$$

$$
\mathbf {C S a l p h a y} = - \overline {{y _ {c} y _ {c} ^ {\prime}}} / \varepsilon_ {\mathrm{y}} \quad \mathbf {C S b e t a y} = \overline {{\beta_ {z}}} \cdot \overline {{y _ {c} ^ {2}}} / \varepsilon_ {\mathrm{y}} \quad \mathbf {C S g a m m a y} = \overline {{y _ {c} ^ {\prime 2}}} / (\varepsilon_ {\mathrm{y}} \cdot \overline {{\beta_ {z}}}) \tag {3.10}
$$

$$
\mathbf {C S a l p h a z} = - \overline {{t _ {c} \gamma_ {c}}} / \varepsilon_ {\mathrm{z}} \qquad \mathbf {C S b e t a z} = \frac {| q _ {e} |}{m c ^ {2}} \cdot \frac {\overline {{t _ {c} ^ {2}}}}{\varepsilon_ {\mathrm{z}}} \qquad \mathbf {C S g a m m a z} = \frac {m c ^ {2}}{| q _ {e} |} \cdot \frac {\overline {{\gamma_ {c} ^ {2}}}}{\varepsilon_ {\mathrm{z}}}
$$

The average of $\dot { \beta } _ { z }$ is a correction factor applied to remain consistent with other codes. The units of CSalpha are dimensionless. The units of CSbetax and CSbetay are [m/rad] and the units of CSgammax and CSgammay are [rad/m]. The units of CSbetaz and CSgammaz are [s/eV] and [eV/s] respectively.

## 3.12.6 Robust estimates: Median and Range

Data analysis based on averages, standard deviations or rms emittances is very sensitive to outliers. This is typically of little concern when analyzing GPT results obtained with a mesh-based space-charge model, but it can be disastrous with point-to-point Coulomb interactions. The reason for this is that these point-to-point interactions cause non-Gaussian heating, leading to a Holtsmark distribution in phase-space. This distribution has incredibly long tails with divergent rms values. Consequently, calculating the average value of a limited number of sample particles gives an extremely inaccurate estimate for the center of the distribution. Using the standard deviation as a measure for the width of the distribution doesn’t work either, and even increasing the amount of particles to be tracked in the hope to improve things doesn’t help. Clearly it is not wise to calculate averages, or any statistic that is sensitive to outliers, when outliers are expected to be present. In such cases, use robust estimates such as the median instead of the average, and for example a 50% range instead of the standard deviation. Just as with most actual experiments, these quantities essentially ignore a few outliers, regardless of where these outliers happen to be.

Table 3-G list all robust estimates devitations implemented as GDFA programs, where the following notation is used: $\mathrm { X } _ { N \% }$ indicates the the value at N% obtained when X is sorted in ascending order, considering the number of elementary particles represented by each particle as weight factor.

Table 3-G: GDFA Robust estimates.

<table><tr><td>Name</td><td>Equation</td><td>Description</td></tr><tr><td>medianx</td><td> $x_{50\%}$ </td><td>Median of the x-coordinates [m]</td></tr><tr><td>mediany</td><td> $y_{50\%}$ </td><td>Median of the y-coordinates [m]</td></tr><tr><td>medianz</td><td> $z_{50\%}$ </td><td>Median of the z-coordinates [m]</td></tr><tr><td>mediant</td><td> $t_{50\%}$ </td><td>Median of the time-coordinates [s]</td></tr><tr><td>medianBx</td><td> $\beta_{x,50\%}$ </td><td>Median of the  $\beta_x$ -coordinates []</td></tr><tr><td>medianBy</td><td> $\beta_{y,50\%}$ </td><td>Median of the  $\beta_y$ -coordinates []</td></tr><tr><td>medianBz</td><td> $\beta_{z,50\%}$ </td><td>Median of the  $\beta_z$ -coordinates []</td></tr><tr><td>dx_50</td><td> $x_{75\%}-x_{25\%}$ </td><td>50% range of the x-coordinates [m]</td></tr><tr><td>dy_50</td><td> $y_{75\%}-y_{25\%}$ </td><td>50% range of the y-coordinates [m]</td></tr><tr><td>dz_50</td><td> $z_{75\%}-z_{25\%}$ </td><td>50% range of the z-coordinates [m]</td></tr><tr><td>dt_50</td><td> $t_{75\%}-t_{25\%}$ </td><td>50% range of the time-coordinates [s]</td></tr><tr><td>dBx_50</td><td> $\beta_{x,75\%}-\beta_{x,25\%}$ </td><td>50% range of the  $\beta_x$ -coordinates []</td></tr><tr><td>dBy_50</td><td> $\beta_{y,75\%}-\beta_{y,25\%}$ </td><td>50% range of the  $\beta_y$ -coordinates []</td></tr><tr><td>dBz_50</td><td> $\beta_{z,75\%}-\beta_{z,25\%}$ </td><td>50% range of the  $\beta_z$ -coordinates []</td></tr></table>

## 3.12.7 Miscellaneous routines

A variety of miscellaneous GDFA routines is listed in Table 3-H.

Table 3-H: Miscellaneous GDFA routines.

<table><tr><td>Name</td><td>Equation</td><td>Description</td></tr><tr><td>cputime</td><td>cputime</td><td>Total CPU time used by the simulation [s]. On a multi-core machine this is the combined time of all the individual cores.</td></tr><tr><td>rmax</td><td> $\max\left(\sqrt{x_i^2 + y_i^2}\right)$ </td><td>Maximum of radius [m].</td></tr><tr><td>eccentricity</td><td>See below</td><td>Measure for ‘roundness’ of a beam in normalized units: A perfect circle has an eccentricity of zero, whereas a straight line has an eccentricity of 1.</td></tr><tr><td>numpar</td><td>length(x)</td><td>Number of particles ‘alive’.</td></tr><tr><td>Q</td><td> $\sum_i n_i q_i$ </td><td>Total charge [Q].</td></tr></table>

The eccentricity of an ellipse is defined by:

$$
e = \sqrt {1 - \frac {b ^ {2}}{a ^ {2}}} \tag {3.11}
$$

where a and b are the semimajor and semiminor axes of the ellipse respectively. The eccentricity can be used as a measure for the ‘roundness’ of a beam, independent on the orientation: A cylindrically symmetric beam has an eccentricity of zero whereas small deviation from cylindrical symmetry immediately give rise to a relatively large values for the eccentricity. For example, a 1% deformation results in an eccentric of 0.14. This makes the eccentrity a particularly useful mesure for the shape of an almost round beam. The eccentricity of a straight line is one. The equations are implemented as follows: The length of the semi-axis of a beam are given by the square root of the eigenvalues of the sigma matrix S given by:

$$
S = \left( \begin{array}{c c} \overline {{x ^ {2}}} & \overline {{x \cdot y}} \\ \overline {{x \cdot y}} & \overline {{y ^ {2}}} \end{array} \right) \tag {3.12}
$$

resulting in

$$
e = \sqrt {\frac {2 t}{t + \overline {{{x ^ {2}}}} + \overline {{{y ^ {2}}}}}} \tag {3.13}
$$

with $t = { \sqrt { 4 { \overline { { x \cdot y } } } ^ { 2 } + \left( { \overline { { x ^ { 2 } } } } - { \overline { { y ^ { 2 } } } } \right) ^ { 2 } } } .$

## 3.12.8 Scatter statistics

The following functions work in combination with the FISHFILE program, described in section 3.5, to obtain total current and power for each collector plate. Each nn must be replaced by 01, 02, …, 10 indicating the plate number.

The programs convert total charge and energy to current and power respectively by dividing by the variable tlen. This variable must be present in the GPT outputfile, written using outputvalue, and must indicate the width of the uniform time distribution of the initial particles. An example is shown in tutorial section 2.11.8.

<table><tr><td>Name</td><td>Equation</td><td>Description</td></tr><tr><td>scatterInn</td><td> $\frac{\sum \text{scat\_nnQ}}{\text{tlen}}$ </td><td>Total current on collector plate number nn.</td></tr><tr><td>ScatterPnn</td><td> $\frac{\sum \text{scat\_nnE}}{\text{tlen}}$ </td><td>Total power on collector plate number nn.</td></tr></table>

## 3.12.9 Obsolete functions

The following functions are maintained for backward compatibility only. Please use the given alternatives instead.

<table><tr><td>Name</td><td>Equation</td><td>Alternative</td><td>Description</td></tr><tr><td>nemix</td><td>See below</td><td>nemirrms</td><td>Normalized rms emittance in  $(x, \beta_x)$  subspace</td></tr><tr><td>nemiy</td><td>See below</td><td>nemirrms</td><td>Normalized rms emittance for  $(y, \beta_y)$  subspace</td></tr></table>

The nemix and nemiy routines start by calculating

$$
\begin{array}{l l} x _ {c} = x - \bar {x} & y _ {c} = y - \bar {y} \\ x _ {c} ^ {\prime} = \beta_ {x} - \overline {{\beta_ {x}}} & y _ {c} ^ {\prime} = \beta_ {y} - \overline {{\beta_ {y}}} \end{array} \tag {3.14}
$$

Then the average rotation around the z-axis is subtracted:

$$
\overline {{\omega}} / c = \frac {\sum_ {i} \beta_ {y , i} x _ {i} - \beta_ {x , i} y _ {i}}{\sum_ {i} x _ {i} ^ {2} + y _ {i} ^ {2}}
$$

$$
\beta_ {x, i} = \beta_ {x, i} + \overline {{\omega}} y _ {i} / c \tag {3.15}
$$

$$
\beta_ {y, i} = \beta_ {y, i} - \overline {{\omega}} x _ {i} / c
$$

The emittance for the $x { - } x ^ { \prime }$ and y-y’ phase spaces are then defined by:

$$
\begin{array}{l} \mathbf {n e m i x} = 4 \bar {\gamma} \sqrt {\overline {{x _ {c} ^ {2}}} \cdot \overline {{x _ {c} ^ {\prime 2}}} - \overline {{x _ {c} x _ {c} ^ {\prime}}} ^ {2}} \tag {3.16} \\ \mathbf {n e m i y} = 4 \bar {\gamma} \sqrt {\overline {{y _ {c} ^ {2}}} \cdot \overline {{y _ {c} ^ {\prime 2}}} - \overline {{y _ {c} y _ {c} ^ {\prime}}} ^ {2}} \\ \end{array}
$$

It is important to note that the nemix and nemiy routines always produce a factor 4 higher emittance values. Furthermore, they do not calculate weighted averages.

## 3.13 GDFFLATTEN

gdfflatten [-hHg] [–o outfile] group\_by infile.gdf

Removes one level from the hierarchical structure of a GDF file by combining the results.

```txt
-o outfile Write output to a file named outfile
-a outfile Append output to a file named outfile
-h Give short help and quit.
-H Give long help and quit.
-m Reduce memory usage at the cost of performance.
-g Write group information as separate column.
-v Verbose mode. Display iteration output containing all variables and constraints.
group_by Group to be removed during flattening.
infile.gdf File to be flattened
```

GDFFLATTEN changes the hierarchical structure of a GDF file by concatenating data from several groups. The data itself is hereby not changed. GDFFLATEN eliminates the group\_by group of the inputfile while maintaining the rest of the hierarchical structure. This is done by rearranging the data such that all data is grouped together without taking into account the group\_by level in the hierarchy.

When the -g option is specified, GDFFLATTEN runs in lossless mode by writing the group\_by variable as a separate column to the outputfile. The -m option slightly reduces memory usage at a potentially significant degrade in performance.

One possible use of GDFFLATTEN is to obtain better statistics by combining the results of several GPT runs where each run is launched with a different seed for the random number generator. In that case, the MR program is used to launch N different runs, with N different seeds. Although this works great with the MPI version of MR on a cluster with N nodes, the resulting outputfile is difficult to analyze because it contains “seed” as outermost group in the hierarchy. Flattening on “seed” solves this issue because it will produce a file as if N times more particles had been tracked. Such a file is much easier to post-process with the standard tools such as GDFA.

## 3.14 GDFMGO

```txt
gdfmgo [-hHvk] -j nCPU [-o outfile] infile.sol program [parameters]
or
mpirun [options] gdfmgo [-hHvk] -o [outfile] infile.sol program [-j 1] [parameters]
```

Multi-objective genetic global optimizer for the specified program.

```txt
-o outfile Write output to a file named outfile
-a outfile Append output to a file named outfile
-h Give short help and quit.
-H Give long help and quit.
-v Verbose mode. Display iteration output containing all variables and constraints.
-j nCPU Run simultaneously over nCPU processors in a multi-processor system. When not specified, all cores in the system are used. The MPI version uses the [options] of mpiexec to allocate computational resources and the -j option is ignored.
-s initial Read the initial population from the file initial instead of generating a random distribution. This file can be the output of a previous GDFMGO run.
-k Keep all datapoints in the initial distribution, even if the population size is smaller.
-r Do not delete raw outputfiles.
-f path Store raw simulation results in path.
-g executable Use the given executable for data analysis. Default GDFA.
infile.sol Name of the file containing information about the parameters that are to be varied and the constraints to be met. See Table 3-M for specific sections in this file.
mpiexec [options] Use mpiexec to launch multiple instances of program in parallel.
program [parameters] Command line of a program that creates a GDF file and recognizes the -o option, for example GPT.
```

GDFMGO is a multi-objective genetic global optimizer that is applicable to a wide range of optimization problems. Its main use is to estimate the optimal trade-off between conflicting objectives, such as large current and low emittance, while adjusting all free variables. It approximates this optimal trade-off, better known as the pareto front, by genetically optimizing a population of samples across all their variables. This is a CPU intensive method, but very stable and relatively insensitive to simulation noise. An MPI version is available to run GDFMGO on clusters and supercomputers. Information about the internal algorithms of GDFMGO can be found in section 1.12.3. One dimensional optimization problems are sometimes better suited for GDFSOLVE, described in section 0.

GDFMGO is a load-balanced optimizer: Different runs can use a different amount of CPU time to complete without degrading performance. However care should be taken that the program to run does not spawn new threads in an attempt to increase calculation speed. This will work counter-productively in almost all cases because the course-grain multithreading by GDFMGO will typically outperform fine-grain multithreading of the program. We have seen cases where the performance dropped by over a factor of 10. Consequently, when GDFMGO is used in combination with MR and/or GPT we strongly recommend including –j 1 in the commandline options for these programs. This yields:

gdfmgo –o output.gdf infile.sol mr –j 1 scan.mr gpt –j 1 input.in or the same with mpirun [options] prepended for the MPI version.

It is possible to continue the optimization of a previous GDFMGO run, or start with a custom dataset, using the – s option. This option is rather forgiving in terms of the amount of data provided: Neither the columns nor the length of the dataset is critical. This makes it possible to continue a previous run, but with one or more variables added. In that case, the initial population is based on the provided data with the newly added variables randomly initialized. If the initial dataset is larger than the population size, the dataset is truncated based on the values in the column mgorank. The –k option can be used to force the first generation to use the entire dataset, even if it is larger than the population size. A smaller dataset than population size is appended with random points. The GDFSELECT program can be used to start from a specific generation of a previous run.

The variables and objectives for GDFMGO are read from infile.sol file, or any other filename you provide on the command line. It is an ASCII file that must contain all section listed in Table 3-I. A sample .mgo file is shown in Listing 3-2.

Table 3-I: Sections in the .mgo file and a GDFMGO output description

<table><tr><td>Section</td><td>Section</td><td>Description</td></tr><tr><td>[OPTIONS]</td><td>3.14.1</td><td>Sets various options and constants directly related to the algorithm.</td></tr><tr><td>[VARIABLES]</td><td>3.14.2</td><td>Defines the variables to be varied.</td></tr><tr><td>[OPTIMIZE]</td><td>3.14.3</td><td>Defines the constraints to be minimized or maximized.</td></tr><tr><td></td><td>3.14.4</td><td>Output description of GDFMGO</td></tr></table>

Listing 3-1: Sample .mgo file for GDFMGO.  
1. # Minimize stdx and maximize stdG by varying Isol1 and Isol2.
2.
3. [OPTIONS]
4. populationsize = 50 ;    # Increase default population size to 50
5. generations = 50 ;    # Decrease default maximum number of generations to 50
6. ignoreerrors = 1 ;    # Interpret errors as bad objectives
7.
8. [VARIABLES]
9. Isol.min = 0 ;    # Variable Isol must be positive
10. Isol.max = 1000 ;    # with max value 1 kA
11.
12. Isol2.min = 0 ;    # Same for Isol2
13. Isol2.max = 1000 ;    #
14. Isol2.startmin = 500 ;    # But we start in the range [500-1000]
15.
16. [OPTIMIZE]
17. stdx.position = 1 ;    # Minimize stdx at z=1 m, requires screen at z=1 m
18. stdx.log = 1 ;    # where log(stdx) is what matters
19.
20. stdG.weight = -1 ;    # Maximize stdG
21. stdG.position = 1 ;    # also at z=1 m

## 3.14.1 Options

In the [OPTIONS] section, the following options can be set. The syntax is shown in Table 3-J.

Table 3-J: Options syntax.

<table><tr><td>Syntax</td><td>Required</td><td>Default</td><td>Description</td></tr><tr><td>[OPTIONS]</td><td>No</td><td></td><td>Start of options section.</td></tr><tr><td>ignoreerrors</td><td>No</td><td>0</td><td>If set to 1, all error codes are equivalent to an infinitely bad simulation result. The optimization continues and in most cases this works surprisingly well.</td></tr><tr><td>populationsize</td><td>No</td><td>Calculated</td><td>Total size of the population</td></tr><tr><td>generations</td><td>No</td><td>100</td><td>Maximum number of generations</td></tr><tr><td>minfronts</td><td>No</td><td>2</td><td>Minimum number of fronts</td></tr><tr><td>minviolatoins</td><td>No</td><td></td><td>Stop when all candidate solutions have less than the given number of constraint violations.</td></tr><tr><td>scalefactor</td><td>No</td><td>0.6</td><td>See description in section 1.12.3.1</td></tr><tr><td>mutationrate</td><td>No</td><td>0.9</td><td>See description in section 1.12.3.1</td></tr><tr><td>dynamicminmax</td><td>No</td><td>1</td><td>See description in section 1.12.3.3 and 3.14.3. Value 1 turns dynamicminmax on.</td></tr><tr><td>defaulttime</td><td>No</td><td></td><td>Default time for all objectives</td></tr><tr><td>defaultposition</td><td>No</td><td></td><td>Default position for all objectives</td></tr><tr><td>printGDFAwarnings</td><td>No</td><td>1</td><td>Print warnings for unsuccessful GDFA progs.</td></tr></table>

The optimization process is terminated when either the maximum number of generations or the minimum number of fronts is reached.

If not specified, the populationsize is calculated as 10∙Nv∙(1+No), with Nv the number of variables and No the number of objectives. In many cases this is a rather safe setting and the same solution can be reached more efficiently by reducing the population size.

This minviolations option can be used to bootstrap the optimisation with quick-and-dirty simulations that focus on getting all variables into the correct range. It is particularly effective when many of the initial runs give very poor results or don’t run to completion at all. The rationale using this option is that in most cases the initial variables are so far off that the first runs are not an optimisation, but elimination of variable space. As long as not all constraints are met almost all evolutionary pressure is applied into the direction of getting all variables into acceptable range. This process does not require very precise simulations: It makes no sense to calculate one run with very high precision when it is internally compared to a run that fails to be within any of the constraints. This option allows elimination of variable space using less-precise simulations (no space charge, few hundred particles, low accuracy), optionally with a rather large population size in order to not miss any of the solutions. The final population can be fed into a subsequent highprecision run using the -s option of the optimiser. As a generalisation it is possible to specify a value different from 1. In that case the optimisation process stops when all candidate solutions have less than N constraint violations.

## 3.14.2 Variables

The [VARIABLES] section defines all variables to be varied. The syntax is shown in Table 3-K. In case an estimate for the optimal values is already known, these can be specified with startmin and startmax separately from the obligatory min and max values.

Table 3-K: Variable syntax.

<table><tr><td>Syntax</td><td>Required</td><td>Description</td></tr><tr><td>[VARIABLES]</td><td>Yes</td><td>Start of variables section.</td></tr><tr><td>var.min = min ;var.max = max ;</td><td>YesYes</td><td>Set the lower bound for variable var to min.Set the upper bound for variable var to max.</td></tr><tr><td>var.startmin = min ;var.startmax = max ;</td><td>NoNo</td><td>Set the lower bound of the initial population to min.Set the upper bound of the initial population to max.</td></tr><tr><td>var.log = 1 ;</td><td>No</td><td>A value of 1 indicates that the initial sampling of this variable is linear on a logarithmic scale. A value of -1 must be used when all values, i.e. min and max, are negative.</td></tr><tr><td>var.cyclic = 1</td><td>No</td><td>Informs the optimizer that the given var is cyclic.</td></tr></table>

The usual Differential Evolution (DE) algorithm does not work well for cyclic variables such as rf-phases because candidate solutions near the outer edges of the variable range cannot be successfully combined with the usual equations. The reason is as follows: If we omit crossover from the discussion, a new candidate x is formed from u, v and w using: x = w + s (u-v) where s is a scale factor to enforce convergence. If u and v are at the outer edges of the min-max range, the actual difference is almost zero when cyclicity is taken into account. However, with the above equation it is the full-range multiplied by s that is added to w, instead of almost zero. This results in two sub-populations being formed near the min and max values of the variable range. Setting cyclic switches the internal algorithm to modulo (max-min) mathematics solving the problem.

Example: Add a variable phi that is cyclic in [0,2π].

[VARIABLES]

phi.min = 0 ;

phi.max = 6.28318530718 ;

phi.cyclic = 1 ;

## 3.14.3 Optimize

The [OPTIMIZE] section defines the objective(s) to be minimized/maximized and their boundaries. The syntax is shown in table Table 3-L. All objectives must hold either at a specific position or time, and this must correspond to a matching screen or tout line in the GPT inputfile. The sign of the weight determines if the objective must be minimized (default) or maximized. Objectives can have min and max values, and this takes precedence in the ranking procedure. Effectively this means that the optimizer will first try to find settings where all objectives are within their min/max values, and only then will it start the actual multi-objective optimization process.

Table 3-L: Optimize syntax.

<table><tr><td>Syntax</td><td>Required</td><td>Description</td></tr><tr><td>[OPTIMIZE]</td><td>Yes</td><td>Start of optimize section.</td></tr><tr><td>opt.time = t ;opt.position = p ;</td><td>One of these</td><td>Specify the time t when function opt must be minimized.Specify the position p where constraint opt must be minimized.</td></tr><tr><td>opt.weight = m ;</td><td>No</td><td>A weight of 1 instructs the optimizer to minimize this objective while a weight of -1 maximizes this objective. Objectives with zero weight are ignored by the optimizer, but the value is written in the outpufile.</td></tr><tr><td>opt.log = l ;</td><td>No</td><td>A value of 1 indicates that the optimal sampling of this objective along the pareto front is equidistant on a logarithmic scale. A value of -1 must be used when all values are negative.</td></tr><tr><td>opt.min = min ;opt.max = max ;</td><td>NoNo</td><td>Objective must be larger than min.Objective must be smaller than max.</td></tr></table>

Setting weight=0 makes the objective irrelevant for the final ranking, but min/max values for the same objective can be used to filter out unwanted solutions. Furthermore, the constraint will be written in the outputfile for further analysis.

It is possible to have a variable also as objective. For example, if we want to know the tradeoff between the current through a small focusing solenoid and the achievable spotsize, than the current through the solenoid is both a variable (in the GPT inputfile) and an objective (lower current is better). To accomplish this, it is sufficient to repeat the name of the variable in the constraints section with the proper weight setting (1 to minimize, −1 to maximize). In that case the min/max values of the objective are automatically transferred to the variable.

The min and max constraints have priority in the ranking procedure to get the most selective pressure in the direction of satisfied constraints. Typically this yields an entire population within all constraints in the first few generations. However, priority ranking of the constraints can backfire if the entire population is outside the min/max boundaries in only one of the objectives. In that case, there is a lot of pressure to get all other objectives inside their min/max boundaries, but the objective that is the furthest off is virtually ignored. To compensate for this undesired side-effect, the min/max boundaries are in that case temporarily adjusted to span at least 25% of the population. This yields balanced selective pressure for all constraints, even if none of the population is within the constraints. This temporary adjustment of the boundaries can be switched off by setting dynamicminmax=0 in the [OPTIONS] part of the inputfile.

If neither time or position is specified, the defaulttime or defaultposition is used instead. These can be set in the [OPTIONS] section of the inputfile.

## 3.14.4 Output

GDFMGO writes all variables and all objectives of the entire population to the outputfile in separate groups for each generation. The one group that is not labeled with a generation number is the final result, and this is the group that is plotted in GPTwin when opening the outputfile.

The rank of each member of the population and the number of constraint violations are written to the outputfile in the columns mgorank and mgoviolations respectively. All points closest to the Pareto front have rank zero, the adjacent points have rank one, and so on. It is instructive to make scatterplots color-coded on mgorank and/or mgoviolations to visually inspect the progress of the optimizer.

## 3.14.5 Technical notes

Not all runs of GDFMGO produce the exact same result, on the contrary. Even when starting from the exact same distribution, spawning different runs on different threads and/or CPUs results in an unpredictable ordering of the results coming in. This slightly randomizes the entire optimization process, potentially producing very different results after many generations. However, each GFDMGO will converge towards a uniformly sampled Pareto front.

It is often expected that with the –s option the results of the first generation are an exact copy of the initial data provided. However, because GDFMGO is a load-balanced optimizer, this is hardly ever the case for the following reason: When a few function evaluations, i.e. GPT runs, take a long time to complete, the first generation is reached before all datapoints in the initial dataset are evaluated. The first generation therefore contains the fastest to calculate variables in the initial dataset combined with a few newly created samples. If the initial dataset is a relatively good initial condition, this shows as a first generation that is very good except for a few strange outliers. The outliers disappear because the remaining datapoints of the initial set will be mixed in with the second, or maybe even later generations.

For performance reasons the constraints could also be read from file when the –s option is used to continue from a previous run. This however, is not done: The initial variables are read, but the objectives are always newly recalculated. The reason for this is that reading the results from file will be disastrous when in the meantime the GPT inputfile, MR setting or fieldmaps have been modified. Since reading the results from file saves the recalculation of just one generation we decided this is not worth the risk.

It is recommended to add setrlimit("CPU",N,M); to the GPT inputfile when running the optimizer on large clusters. The reason is that in practice there are always a few GPT runs in an unfortunate parameter regime that take forever to complete, if at all. These runs can be automatically cut with setrlimit, saving valuable resources. The above line instructs GPT to attempt not start a new timestep after N seconds of CPU time, whereas after M seconds the program is hard-terminated by the underlying operating system no matter what.

On large clusters it is sometimes difficult to set path environment variables. One of the approaches is to copy all executables into the same directory as the inputfiles, and use ./gpt on the command line in combination with – g ./gdfa. For us it solved a problem, although we realize that there are much more elegant solutions available.

## 3.15 GDFSELECT

gdfselect [-hHvkr] [–o outfile] infile.gdf groupname [value | begin end] Select a specific group by fixed value or with a range of values from another GDF file.

```txt
-o outfile Write output to a file named outfile
-a outfile Append output to a file named outfile
-h Give short help and quit.
-H Give long help and quit.
-v Verbose mode.
-k Do not collapse hierarchy on single-value selection.
-r Reverse selection criteria.
groupname Name of the group to be selected.
value Select a single value.
begin end Select a range of values.
```

GDFselect can be used to create a GDF file containing a subset of the groups present in another GDF file. It can for example be used to select a subset of a GDF file for further processing, reduce file size by removing unneeded information, or prepare initial conditions for GDFMGO by selecting which generation of a previous run to start from. Selection is based on groupname that must either have the specified value or a value that falls in the begin end range, endpoints included. For example, to convert time output at 1 ns from a GPT simulation to ASCII, the following commands can be given (assuming GPT produces output at 1 ns by a tout(1e-9) line):

```batch
gdfselect -o output_1ns.gdf gpt_output.gdf time 1e-9
gdf2a -o output_1ns.txt output_1ns.gdf
```

Selecting a range between 1 and 5 ns is also possible:

```batch
gdfselect -o output_1to5ns.gdf gpt_output.gdf 1e-9 5e-9
```

Despite its name, gdfselect actually removes information when anywhere in the hierarchy the specified groupname is present with a value or range outside the given criteria. You essentially specify what to remove, not what to keep. This implies that all information remains where the given groupname is not present all. Consequently, specifying a range for time output, such as time -1e100 +1e100 will not remove the position output from a GPT simulation result that contains both time and position output. However, specifying a bogus value for the position output will remove all position output while keeping all time output:

```batch
gdfselect -o time_output.gdf combined_output.gdf position -1e100
```

It is possible to run gdfselect iteratively on the output of gdfselect. This is useful when dealing with more complicated hierarchies created by the mr program, but also when selecting a subset of the time output from a simulation result that contains both time and position output.

When only a single value is specified, the entire group is removed from the hierarchy unless the -k option is specified. The selection criteria can be reversed using the -r option.

## 3.16 GDFSOLVE

gdfsolve [-hHv] [–o outfile] infile.sol program [parameters]

Multidimensional solver for the specified program

```txt
-o outfile Write output to a file named outfile
-a outfile Append output to a file named outfile
-h Give short help and quit.
-m N Run no more than N iterations.
-H Give long help and quit.
-v Verbose mode. Display iteration output containing all variables and constraints.
infile.sol Name of the file containing information about the parameters that are to be varied and the constraints to be met. See Table 3-M for specific sections in this file.
program [parameters] Command line of a program that creates a GDF file and recognizes the -o option, for example GPT.
```

GDFsolve can be used to polish off a solution, based on a good initial estimate. The primary method used is based on multidimensional Newton-Raphson, providing quadratic convergence in the vicinity of a solution. GDFsolve can also be used as multidimensional optimizer, but this feature is less useful as it is far less efficient and sensitive to local minima and simulation noise.

Table 3-M: Sections in the .sol file and a GDFsolve output description

<table><tr><td>Section</td><td>Section</td><td>Description</td></tr><tr><td>[OPTIONS]</td><td>3.16.1</td><td>Sets various options and constants directly related to the algorithm.</td></tr><tr><td>[VARIABLES]</td><td>3.16.2</td><td>Defines the variables to be varied.</td></tr><tr><td>[CONSTRAINTS]</td><td>3.16.3</td><td>Defines the constraints to be met.</td></tr><tr><td>[OPTIMIZE]</td><td>3.16.4</td><td>Defines the constraints to be minimized or maximized.</td></tr><tr><td></td><td>3.16.5</td><td>Output description of GDFsolve</td></tr></table>

Information about the internal algorithms of GDFsolve can be found in sections 1.12.1 to 1.12.2. A sample .sol file without an optimize section is shown in Listing 3-2.

Listing 3-2: Sample .sol for GDFsolve: Find Isol resulting in an avgr of 1 mm.  
```ini
22. # Solve average beam radius (avgr) = 1 mm by varying Isol.
23.
24. [OPTIONS]
25. backtracking = 0;
26.
27. [VARIABLES]
28. Isol = 1000;    # Define variable to vary, starting value is 1000
29. Isol.reldelta = 0.01;    # Use 1% difference to obtain derivative information
30. Isol.min = 0;    # Isol must be positive
31.
32. [CONSTRAINTS]
33. avgr = 1.0e-3;    # avgr must be 1 mm
34. avgr.pos = 1;    # at z=1 m
35. avgr.abstol = 0.1e-3;    # with a tolerance of +/- 0.1 mm
```

## 3.16.1 Options

In the [OPTIONS] sections, the following options can be set. The syntax is shown in Table 3-N.

Table 3-N: Options syntax.

<table><tr><td>Syntax</td><td>Required</td><td>Default</td><td>Description</td></tr><tr><td>[OPTIONS]</td><td>No</td><td></td><td>Start of options section.</td></tr><tr><td>forcejacobian = 1 ;</td><td>No</td><td>Depends</td><td>Forces a full Jacobian matrix to be calculated after each successful step. When not specified, Broydens&#x27; update method is used when the number of variables is less or equal than the number of constraints, see section 1.12.1.5.</td></tr><tr><td>SVDtolerance = tol ;</td><td>No</td><td>0.001</td><td>Ratio between the largest and smallest Singular Value. When the ratio is smaller than tol, the corresponding direction is dropped.</td></tr><tr><td>minconvergence = a ;</td><td>No</td><td>0.01</td><td>Every step must bring the scaled constraints (1-a) closer to the solution. When this criterion can not be met, GDFsolve terminates with an error.</td></tr><tr><td>backtracking = 0 ;</td><td>No</td><td>1</td><td>Disable the backtracking algorithm and terminate with an error when |F| increases.</td></tr><tr><td>keepgoing = 1 ;</td><td>No</td><td>0</td><td>Disable all termination criteria and keep running until the executable is forced to stop externally. Using this option is not recommended for inexperienced users.</td></tr><tr><td>optimizetolerance = tol ;</td><td>No</td><td>0.05</td><td>The optimizer stops iterating when the target scaled rms value does not change more then tol.</td></tr><tr><td>ignoreerrors = 1 ;</td><td>No</td><td>0</td><td>Assume all error codes from GPT and GDFA to be a very bad simulation result. Please use with care.</td></tr></table>

## 3.16.2 Variables

The [VARIABLES] section defines all variables to be varied. The syntax is shown in Table 3-O.

Table 3-O: Variable syntax.

<table><tr><td>Syntax</td><td>Required</td><td>Description</td></tr><tr><td>[VARIABLES]</td><td>Yes</td><td>Start of variables section.</td></tr><tr><td>var = x ;</td><td>Yes</td><td>Defines a new variable named var, with initial estimate x.</td></tr><tr><td>var.absdelta = abs ;var.reldelta = rel ;</td><td>At least one</td><td>The absolute scaling of variable var is abs.The relative scaling of variable var is rel.The total scaling is defined as:  $dx = \pm \sqrt{abs^{2} + x^{2} \cdot rel^{2}}$ .</td></tr><tr><td>var.min = lb ;var.max = ub ;</td><td>NoNo</td><td>Variable lower bound for variable var is lb.Variable upper bound for variable var is ub.</td></tr></table>

The scaling delta is important for the internal algorithms of GDFsolve because the derivative of all constraints is approximated by taking steps larger or equal to delta. As a result, a too small delta is very sensitive to simulation noise caused by a too low accuracy setting or insufficient particles in the simulation. On the other hand, a too large delta could send the derivative approximation into the non-linear regime. Before GDFsolve is used, we recommended first making a scan over a number of delta’s and plotting every constraint.

## 3.16.3 Constraints

The [CONSTRAINTS] section defines all constraints to be met simultaneously. The syntax is shown in Table 3-P.

Table 3-P: Constraints syntax

<table><tr><td>Syntax</td><td>Required</td><td>Description</td></tr><tr><td>[CONSTRAINTS]</td><td>No</td><td>Start of constraints section.</td></tr><tr><td>con = ft ;</td><td>Yes</td><td>Define a new constraint named con to have target value ft.</td></tr><tr><td>con.time = t ;con.position = p ;</td><td>One of these</td><td>Specify the time t when constraint con must be met.Specify the position p where constraint con must be met.</td></tr><tr><td>con.abstol = abs ;con.reltol = rel ;</td><td>At least one</td><td>The absolute tolerance of constraint con is abs.The relative tolerance of constraint con is rel.The total tolerance is defined as:  $df = \sqrt{abs^{2} + ft^{2} \cdot rel^{2}}$ .</td></tr></table>

The geometric length of all scaled constraints |F| is given by:

$$
| \mathbf {F} | = \sqrt {\sum \left(\frac {\text { con } - \text { ft }}{d f}\right) ^ {2}} \tag {3.17}
$$

A solution is found when |F| ≤ 1. Apart from the termination criterion, the tolerance is also used in the internal algorithms of GDFsolve as the inverse weight of the constraints.

When an identical constraint must be used at different times or locations, the con name can be prepended with group: notation. For example, the following section makes the average beam radius 3 mm at z=1 m and 2 mm at z=2 m. The tolerance is set to 0.1 mm in both cases.

[CONSTRAINTS]

```txt
a:avgr = 3.0e-3 ;
a:avgr.position = 1.0 ;
a:avgr.abstol = 0.1e-3 ;
```

```txt
b:avgr = 2.0e-3 ;
b:avgr.position = 2.0 ;
b:avgr.abstol = 0.1e-3 ;
```

## 3.16.4 Optimize

The [OPTIMIZE] section defines the function(s) to be minimized. The syntax is shown in Table 3-Q.

Table 3-Q: Optimize syntax.

<table><tr><td>Syntax</td><td>Required</td><td>Description</td></tr><tr><td>[OPTIMIZE]</td><td>No</td><td>Start of optimize section.</td></tr><tr><td>opt = ft ;</td><td>Yes</td><td>Define a new function named opt with approximate minimum ft.</td></tr><tr><td>opt.time = t ;</td><td rowspan="2">One of these</td><td rowspan="2">Specify the time t when function opt must be minimized. Specify the position p where constraint opt must be minimized.</td></tr><tr><td>opt.position = p ;</td></tr><tr><td>opt.abstol = abs ;</td><td rowspan="2">At least one</td><td rowspan="2">The absolute tolerance of function opt is abs. The relative tolerance of function opt is rel.</td></tr><tr><td>opt.reltol = rel ;</td></tr><tr><td>opt.weight = m ;</td><td>No</td><td>The total tolerance is defined as: df = ±√abs2 + ft2 · rel2. Defines the weight of the constraint. When not specified 1 is assumed. A negative value must be specified to maximize a function.</td></tr></table>

When more than one function and/or additional constraints are specified, GDFsolve tries to minimize:

$$
f = | \mathbf {F} | + \sum \mathfrak {m} \frac {\mathbf {o p t}}{d f} \tag {3.18}
$$

A negative weight parameter can be used to maximize a function.

## 3.16.5 Output

GDFSolve writes output when all constraints are met and/or when a minimum has been found. Without a solution, there is no output. The outputfile itself contains the settings of all variables and the values of the corresponding constraints, followed by the complete output of the successful GPT run. All variables and constraints can be inspected using GDF2A.

The output of GDFsolve can also be analyzed with GDFA like the output of a normal GPT run. Furthermore, the MR utility can be used in combination with GDFsolve. This solves for identical constraints as function of a scanned parameter. This construction builds an outputfile of all successful GPT runs as function of the scanned parameter. GDFA can be used to analyze these results.

When the –v option is specified, GDFsolve writes iteration output to the messages window. It consists of the following columns:

N The iteration number.

varN Value of the N’th variable.

conN Value of the N’th constraint to be solved. This value is followed by the scaled F value, the number of tolerances off the target, between parentheses. When for example con1 has a value of 10, a target of 4 and a delta of 1, the display will be 10(6) indicating that the constraint is 6 tolerances off its desired value.

optN Value of the N’th function to minimize. This value is followed by the scaled result, the number of tolerances off the estimated minimum times the weight, between parentheses. When for example opt1 has a value of 10, an estimated minimum of 4 and a delta of 1, the display will be 10(6) indicating that the value is expected to drop 6 tolerances.

rms When GDFsolve is used as root finder, the rms value is the vector length of F, the scaled distance from a solution. When GDFsolve is used as optimizer, the scaled results of the functions to minimize are added to this value.

Only the differences in variables and constraints are displayed when the root finder is calculating the Jacobian as indicated by a J following the iteration number.

## 3.17 GDFTRANS

gdftrans [-hHv] [-s array] [-o outfile] [-a outfile] infile group\_by arrays ...

Transpose a GDF file to calculate trajectories as function of any parameter.

```txt
-h Give short help and quit.
-H Give long help and quit.
-v Verbose mode.
-s array Sort by array. Default set to array "ID".
-o outfile Write output to outfile.
-a outfile Append output to outfile.
infile Name of the file to perform the calculations on. When GDFTRANS has to read from stdin, a dash (-) must be specified explicitly for infile.
group_by The name of the variable used to group the data.
arrays ... The name(s) of one or more arrays to convert. Typically these are x y z Bx By Bz and G.
```

GDFTRANS can be used to obtain particle trajectories by transposing a GDF file. For example to obtain the arrays of the x- and z-coordinates for all individual particles as function of time, the following command can be specified:

GDFTRANS -o outfile.gdf infile.gdf time x z

By default the arrays are sorted by an additional array named ID, containing the actual numbering. GPT writes the particle number in array ID to allow trajectory plots to be created. An alternative array can be specified using the -s option and the array index is used when the ID array is not present.

Apart from the group\_by variable, the hierarchy in the GDF File is preserved by GDFTRANS.

## 3.18 MR

```txt
mr [-hHvn] [-j nCPU] [-o outfile] [-a outfile] mrfile gpt [-j 1] [options]
or
mpirun [options] mr [-hHvn] [-o outfile] [-a outfile] mrfile program [options]
Scan one or more parameters and concatenate the output in a single hierarchical file.
```

```txt
-o outfile Write output to a file named outfile.
-a outfile Append output to a file named outfile.
-h Give short help and quit.
-H Give long help and quit.
-j nCPU Run simultaneously over nCPU cores. If not specified, all cores in the system are used.
-v Verbose mode. Echo the commands to the terminal as they are run.
-n Display commands but do not actually run them.
mrfile Name of the file containing information about the parameter(s) that are to be set or varied. It must be an ASCII-file with one or more lines each with the following syntax:
param value
or
param from to step
Lines beginning with # are ignored.
```  
program [options] Command line of a program to be run that creates a GDF file.

When the effect of one parameter in a simulation is to be studied, MR can be used to automate this process. The steps needed to use MR are:

Give the parameter of interest a symbolic name in the inputfile instead of a value. For example the phase of a prebuncher could be named phi.  
Create a MR file containing information about the varying parameter. It consists of lines with the name of the varying parameter followed by either a value or a from to step specification. For example the following columns are equivalent and they can all be used to scan phi in the range from 0.4 to 0.7.

$\left| \begin{array}{lll} \text{phi } 0.4 \\ \text{phi } 0.5 \\ \text{phi } 0.6 \\ \text{phi } 0.7 \end{array} \right|$ $\left| \begin{array}{lll} \text{phi } 0.4 & 0.7 & 0.1 \\ \text{phi } 0.4 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.6 & 0.6 & 0.1 \\ \text{phi } 0.6 & 0.6 & 0.1 \\ \text{phi } 0.6 & 0.6 & 0.1 \\ \text{phi } 0.6 & 0.6 & 0.1 \\ \text{phi } 0.6 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.7 & 0.6 & 0.1 \\ \text{phi } 0.8 & 0.6 & 0.1 \\ \text{phi } 0.8 & 0.6 & 0.1 \\ \text{phi } 0.8 & 0.6 & 0.1 \\ \text{phi } 0.8 & 0.6 & 0.1 \\ \text{phi } 0.8 & 0.6 & 0.1 \\ \text{phi } 0.9 & 0.6 & 0.1 \\ \text{phi } 0.9 & 0.6 & 0.1 \\ \text{phi } 0.9 & 0.6 & 0.1 \\ \text{phi } 0.9 & 0.6 & 0.1 \\ \text{phi } 1 = -\frac{\pi}{2}$

Run MR using the syntax specified above. For example:

mr -o result.gdf phi.mr gpt inputfile.in

runs GPT with varying phi, where phi.mr is one of the files above and inputfile.in is a valid simulation inputfile containing phi.

MR can be used to efficiently group all parameters of interest into a single file. If, for example, not only phi is a parameter of interest, but also len, amp and theta, the following scan.mr file sets these additional parameters for varying phi.

```txt
1. # MR file for varying phi
2. phi 0.4 0.7 0.1
3.
4. # Fixed len, amp and theta
5. len 10
6. amp 1
7. theta 5
```

Multidimensional scans are easily created by specifying a range of values for two (or more) parameters. To run the above scan for three different values of len, the following scan.mr file will start the required 12 runs.

1. # MR file for varying phi and len  
2. phi 0.4 0.7 0.1  
3. len 10  
4. len 12  
5. len 15  
6.  
7. # Fixed amp and theta  
8. amp 1  
9. theta 5

In the case of multidimensional scans, the group\_by parameter of the GDFA program can be used to create plots with any varying parameter along the horizontal (or vertical) axis. For example:

1. mr –o result.gdf scan.mr gpt infile.in  
2. gdfa –o avgs\_as\_function\_of\_phi.gdf result.gdf phi …  
3. gdfa –o avgs\_as\_function\_of\_len.gdf result.gdf len …

## 3.18.1 Multi-core / MPI usage

On a single system, MR runs as many parallel jobs as there are cores on the system. The MPI version of MR launches runs on different physical machines using mpirun. In both cases, the output of all jobs is stored in temporary files and subsequently concatenated into outfile in the correct order. Load balancing is achieved by initially feeding all cores/nodes one job and assigning new jobs when the previous run is finished. This allows different runs to use a different amount of CPU time to complete without degrading performance. However care should be taken that the running program does not spawn new threads in an attempt to increase calculation speed. This will work counter-productively in almost all cases because the course-grain multithreading by MR will typically outperform fine-grain multithreading of the running program. Consequently, when MR is used to run GPT and when the total number of MR runs far exceeds the number of cores/nodes we strongly recommend including –j 1 in the GPT commandline. For example:

[mpirun –n N] mr –o result.gdf huge\_scan.mr gpt –j 1 file.in

The MPI version of MR reserves the first node for communication, spawning new processes and concatenating the temporary outputfiles. As these tasks consume virtually no CPU time, one usually also wants to also run an extra simulation job on the first machine. For example, to run on apple, pear and berry, where each machine runs six copies of GPT in parallel, the following command may be used:

mpirun –hosts 3 apple 7 pear 6 berry 6 mr –o result.gdf scan.mr gpt –j 1 file.in

To be able to use the MPI version of MR all executables must be in the search path of all machines. On large clusters we found that this is often a nightmare with PATH environment variables. As a simple alternative, specifying full pathnames seems to work almost everywhere.

## 3.19 RAW2GDF

raw2gdf [-hHved] [-o outfile] [-a outfile] infile arr1 fac1 [arr2 fac2] ...

Raw binary file to GDF converter.

<table><tr><td>-h</td><td>Give short help and quit.</td></tr><tr><td>-H</td><td>Give long help and quit.</td></tr><tr><td>-v</td><td>Verbose mode. Progress and file statistics are shown.</td></tr><tr><td>-e</td><td>Convert endian format. This is typically needed when RAW2GD machine and infile was generated on a PC, or vice versa.</td></tr><tr><td>-d</td><td>Specify when data is given in double-precision numbers.</td></tr><tr><td>-o outfile</td><td>Write output to outfile.</td></tr><tr><td>-a outfile</td><td>Append output to outfile.</td></tr><tr><td>infile</td><td>Name of the binary file to be converted.</td></tr><tr><td>arr1</td><td>Name of the array as it is to be specified in the outputfile.</td></tr><tr><td>fac1</td><td>Multiplication factor for arr1.</td></tr><tr><td>...</td><td>Specify all arrays present in infile with their conversion factor.</td></tr></table>

RAW2GDF converts a binary file to a GDF file. The resulting GDF file can be read by the field map elements and all GPT utility programs capable of handling GDF files. For example, to test if the resulting file is correct GDF2A can be used.

RAW2GDF writes the columns in the outputfile specified by the arr parameters. These column names should be specified in all subsequent handling of the GDF file. To allow conversion to SI units, the arrays are multiplied by their corresponding multiplication factors: fac. A fac of 1 must be specified if the array is already in SI units. When fac is specified to be 0, the corresponding column is not written in the outputfile.

When a raw data file is generated on a PC, but converted using RAW2GDF on a big-endian (typically a non-intel Linux) machine, the -e option must be specified. This is also the case when a raw data file generated on a bigendian machine must be converted on a PC. Because GDF files are machine independent, a GDF file from any Linux machine can be used without conversion on a PC and vice versa (if transferred in binary format).

Note: All arrays present in the binary file must be specified on the RAW2GDF commandline, whether they are relevant or not.

## 4 GPT Reference

This chapter serves as a reference of the simulation variables, keywords and elements. It is not recommended for first reading. The inputfile syntax, operator precedence and predefined constants are provided in section 4.1.

4.1 Inputfile syntax . . 124  
4.2 Initial particle distribution . . 127  
4.3 Timestep and output control... . 148  
4.4 Accelerating structures ..... .. 157  
4.5 Static electric fields .. .. 165  
4.6 Static magnetic fields . . 170  
4.7 Field maps ...... . 185  
4.8 Spacecharge..... . 199  
4.9 Scattering. . 215  
4.10 Remove particles .... . 222  
4.11 Miscellaneous .. . 225  
4.12 Free Electron Laser (FEL), Wakefields, and CSR . . 229  
4.13 Obsolete elements.... . 236

If necessary, you can also write your own element or modify an existing one. How this is done is explained in the GPT Programmer’s Reference.

## 4.1 Inputfile syntax

A GPT inputfile is an ASCII file describing the set up that is to be simulated. This section is a reference for the inputfile language. For information on how to write your own GPT inputfiles, we refer to the tutorial (chapter 2).

A YACC generated parser is used to handle the expressions, if-statements, functions and variables that can be used in the GPT inputfile. YACC uses a specified grammar and operator precedence and generates code to parse the inputfile accordingly. The grammar is chosen to be very close to the standard C expression language with the addition of string concatenation using the + operator. Tables of built-in constants, operator precedence and builtin functions are given at the end of this section.

A GPT inputfile is defined as follows:  
inputfile An ASCII file containing a statementlist.
All blanks, tabs, new lines and everything following the character # till the end of the line are ignored.

statementlist One or more statements.

statement One of the following:
variable = value;
variable = string;
keyword( parameters );
if(condition) statement [else statement]
{ statementlist }

variable Sequence of letters and digits, not starting with a digit.
Built-in and previously assigned constants can be set to a new value. This is generally not advisable and a warning is printed.

value A floating point number, a built-in constant or a formula in standard notation. The formula may contain floating point numbers, built-in constants, user-defined variables and functions.

keyword Any of the keywords listed in chapter 3.

parameters One or more values or strings separated by commas.

string Anything enclosed by double quotation marks.

Table 4-A: Operators in decreasing order of precedence. Their associativity indicates in what order operators of equal precedence in an expression are applied.

<table><tr><td>Symbol</td><td>Description</td><td>Associativity</td></tr><tr><td>()</td><td>Parenthesis (grouping)</td><td>Left-to-right</td></tr><tr><td>!</td><td>Factorial</td><td>Right-to-left</td></tr><tr><td>+, -</td><td>Unary plus, minus</td><td></td></tr><tr><td>^</td><td>Exponential, right associative</td><td>Right-to-left</td></tr><tr><td>*, /</td><td>Multiplication, division</td><td>Left-to-right</td></tr><tr><td>+, -</td><td>Value: Addition, subtraction</td><td>Left-to-right</td></tr><tr><td>&lt;, &lt;=&gt;, &gt;=</td><td>Relational less than/less than or equal toRelational greater than/greater than or equal to</td><td>Left-to-right</td></tr><tr><td>!=, ==</td><td>Relational is not equal to/is equal to</td><td>Left-to-right</td></tr><tr><td>and, &amp;&amp;</td><td>Logical AND</td><td>Left-to-right</td></tr><tr><td>or, ||</td><td>Logical OR</td><td>Left-to-right</td></tr><tr><td>? :</td><td>Ternary conditional</td><td>Right-to-left</td></tr><tr><td>=</td><td>Assignment</td><td>Right-to-left</td></tr></table>

Table 4-B: Built-in constants.

<table><tr><td>Name</td><td>Value</td><td>Description</td></tr><tr><td>c</td><td>299792458</td><td>Speed of light</td></tr><tr><td>deg</td><td>180/π</td><td>Conversion factor from radians to degrees</td></tr><tr><td>e</td><td>2.71828182845904523536</td><td>e</td></tr><tr><td>eps0</td><td> $1/(μ_0 c^2)$ </td><td>Permittivity of vacuum:  $ε_0$ </td></tr><tr><td>m</td><td>Default: me</td><td>Mass of an elementary particle</td></tr><tr><td>ma</td><td>1.66053906660· $10^{-27}$ </td><td>Unified mass constant</td></tr><tr><td>me</td><td>9.1093837015· $10^{-31}$ </td><td>Mass of an electron</td></tr><tr><td>mp</td><td>1.67262192369· $10^{-27}$ </td><td>Mass of a proton</td></tr><tr><td>mu0</td><td>4π· $10^{-7}$ </td><td>Permeability of vacuum:  $μ_0$ </td></tr><tr><td>pi</td><td>3.14159265358979323846</td><td>π</td></tr><tr><td>q</td><td>Default: qe</td><td>Charge of an elementary particle</td></tr><tr><td>qe</td><td>-1.602176634· $10^{-19}$ </td><td>Charge of an electron</td></tr></table>

Table 4-C: Built-in functions.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>defined (x)</td><td>TRUE if x is defined, FALSE otherwise</td></tr><tr><td>sin (x)</td><td>sine of x</td></tr><tr><td>cos (x)</td><td>cosine of x</td></tr><tr><td>tan (x)</td><td>tangent of x</td></tr><tr><td>asin (x)</td><td> $sin^{-1}(x)$  in range  $[-\pi/2, \pi/2], x \in [-1,1]$ </td></tr><tr><td>acos (x)</td><td> $cos^{-1}(x)$  in range  $[0, \pi], x \in [-1, 1]$ </td></tr><tr><td>atan (x)</td><td> $tan^{-1}(x)$  in range  $[-\pi/2, \pi/2]$ </td></tr><tr><td>sinh (x)</td><td>hyperbolic sine of x</td></tr><tr><td>cosh (x)</td><td>hyperbolic cosine of x</td></tr><tr><td>tanh (x)</td><td>hyperbolic tangent of x</td></tr><tr><td>asinh (x)</td><td>Area (inverse) hyperbolic sine of x</td></tr><tr><td>acosh (x)</td><td>Area (inverse) hyperbolic cosine of x</td></tr><tr><td>atanh (x)</td><td>Area (inverse) hyperbolic tangent of x</td></tr><tr><td>log (x)</td><td>Natural (base-e) logarithm of x.</td></tr><tr><td>log10 (x)</td><td>Common (base 10) logarithm of x.</td></tr><tr><td>log2 (x)</td><td>Binary (base-2) logarithm of x</td></tr><tr><td>log1p (x)</td><td>High precision version of  $\log(1+x)$  for small x</td></tr><tr><td>exp (x)</td><td>Base-e exponential of x</td></tr><tr><td>exp2 (x)</td><td>Base-2 exponential of x</td></tr><tr><td>expml (x)</td><td>High precision version of  $\exp(x) - 1$  for small x</td></tr><tr><td>sqrt (x)</td><td rowspan="2"> $\sqrt{x}, x \geq 0$  $x^{1/3}$ </td></tr><tr><td>cbrt (x)</td></tr><tr><td>abs (x), |x|</td><td>|x|</td></tr><tr><td>ceil (x)</td><td>Smallest integer $^4$  not less than x</td></tr><tr><td>floor (x)</td><td>Largest integer $^4$  not greater than x</td></tr><tr><td>round (x)</td><td>Integer nearest to x</td></tr><tr><td>trunc (x)</td><td>Round x towards zero</td></tr><tr><td>erf (x)</td><td>Error function  $\frac{1}{\sqrt{\pi}} \int_0^x e^{-t^2} dt$ </td></tr><tr><td>erfc (x)</td><td>Complimentary error function 1-erf (x)</td></tr><tr><td>tgamma (x)</td><td>Gamma function of x</td></tr><tr><td>lgamma (x)</td><td>Natural logarithm of the absolute value of the Gamma function of x</td></tr><tr><td>random (...)</td><td>Pseudorandom number number with parameters given in Table 1-C.</td></tr></table>

Pseudorandom number support is provided thorught the random function, where available paramters are given in the 1D column of Table 1-C on page 20. For example random("u",0,1) creates a pseudorandom number from a uniform distribution centerd around 0 having a total width of 1.

The GPT inputfile parser has limited support for string operations. The table below gives the basic functionality.

Table 4-D: String functions

<table><tr><td>Name</td><td>Description</td></tr><tr><td>getenv(s)</td><td>Returns the environment variable s as a string. An error is printed when environment variable s does not exist.</td></tr><tr><td>(a + b)</td><td>Concatenate string a and b</td></tr><tr><td>string(n)</td><td>Returns number n as a string.</td></tr><tr><td>string(n,f)</td><td>Returns number n as a string in specified format f. The format is interpreted as C-style printf notation, for example &quot;%.15e&quot; will return a number in exponential notation with 15 digits precision.</td></tr><tr><td>number(s)</td><td>Convert string s to a number. An error is printed when s is not a number.</td></tr></table>

## 4.2 Initial particle distribution

The following elements can be used to specify the initial particle distribution. More information can be found in section 1.6 and tutorial sections 2.9 and 2.10. The writeset command described in section 4.3.18 can be used to inspect the result.

## 4.2.1 Set creation and manipulation . 129

4.2.1.1 SetCopy .... . 129

4.2.1.2 SetCurvature .. . 129

4.2.1.3 SetExtrapolate.. . 130

4.2.1.4 SetFile ... . 130

4.2.1.5 SetMove.. . 131

4.2.1.6 SetOffset .... . 131

4.2.1.7 SetParticles . . 132

4.2.1.8 SetReduce .... . 132

4.2.1.9 SetRmacrodist.. . 133

4.2.1.10 SetScale . 133

4.2.1.11 SetShuffle . . 134

4.2.1.12 SetStartPar ... . 134

4.2.1.13 SetStartLine . 134

4.2.1.14 SetStartxyzGrid . 135

4.2.1.15 SetTCopy..... . 135

4.2.1.16 SetTransform . 136

## 4.2.2 X, Y and Z manipulators . . 137

4.2.2.1 AddZdist .... . 137

4.2.2.2 AddZoscillation . 137

4.2.2.3 SetEllipse .... . 138

4.2.2.4 SetPhidist . . 139

4.2.2.5 SetRxydist (Cyl) .. . 139

4.2.2.6 SetXdist . . 139

4.2.2.7 SetYdist . . 139

4.2.2.8 SetZdist . . 139

## 4.2.3 GBx, GBy and GBz manipulators .. . 140

4.2.3.1 SetGdist . . 140

4.2.3.2 AddGoscillation. . 140

4.2.3.3 SetGBphidist. . 140

4.2.3.4 SetGBrxydist (Cyl) . . 141

4.2.3.5 SetGBthetadist (2D spherical) . . 141

4.2.3.6 SetGBxdist. . 141

4.2.3.7 SetGBxemittance .... . 141

4.2.3.8 SetGBydist.. . 142

4.2.3.9 SetGByemittance . . 142

4.2.3.10 SetGBzdist . . 142

## 4.2.4 X–GBx, Y–GBy, Z–G manipulators and other 2D manipulators . . 142

4.2.4.1 AddGzoscillation . . 142

4.2.4.2 AddXDiv . . 143

4.2.4.3 AddYDiv . . 143

4.2.4.4 AddZDiv. . 144

4.2.4.5 Set2Ddistbmp . . 144

4.2.4.6 SetPhiGBphidist . . 145

## 4.2.5 Time-dependent particle distributions.. .. 145

4.2.5.1 AddTdist. . 146

4.2.5.2 SetTdist.. . 146

## 4.2.6 Spin distribution .... . 146

4.2.6.1 SetspinPhidist . . 146

4.2.6.2 SetspinSdist (1D) . . 146

4.2.6.3 SetspinThetadist (2D spherical).. . 146

4.2.6.4 SetspinXdist.. . 147

4.2.6.5 SetspinYdist.. . 147

4.2.6.6 setspinZdist.. . 147

## 4.2.1 Set creation and manipulation

The keywords in this section are not related to a specific coordinate or phase plane. Instead, they affect a particle set as a whole. For example, setparticles described in sections 4.2.1.7 initialize a particle set with a given number of particles all at rest in the origin. The setfile keyword described in section 4.2.1.4.does the same, but it reads the initial coordinates from file. Other keywords make copies, apply transformations, or in some other way manipulate the set.

## 4.2.1.1 SetCopy

setcopy(set,N,[dx,dy],dz) ;

Makes multiple copies of a complete particle set where each copy is separated by fixed spacing in xyz.

<table><tr><td>set</td><td>Particle set.</td></tr><tr><td>N</td><td>Number of copies (including original).</td></tr><tr><td>dx</td><td>Optional distance between copies in x-direction [m], may be negative. Default 0.</td></tr><tr><td>dy</td><td>Optional distance between copies in y-direction [m], may be negative. Default 0.</td></tr><tr><td>dz</td><td>Distance between copies in z-direction [m], may be negative.</td></tr></table>

The setcopy element makes N duplicates of all particles in the given set where the spacing between the copies is given by either a single dz parameter, or by dx, dy and dz. The new xyz-coordinates of each copy i are given by:

$$
\left( \begin{array}{c} x \\ y \\ z \end{array} \right) _ {i} = \left( \begin{array}{c} x \\ y \\ z \end{array} \right) + i \left( \begin{array}{c} \mathbf {d x} \\ \mathbf {d y} \\ \mathbf {d z} \end{array} \right) \tag {4.1}
$$

where i=1…N.

To copy a particle set in time domain, please use settcopy.

## 4.2.1.2 SetCurvature

setcurvature(set, Ra, Rc, Lc) ;

Models photo-emission from a curved cathode and/or curved laser front

<table><tr><td>set</td><td>Particle set.</td></tr><tr><td>Ra</td><td>Aperture [m].</td></tr><tr><td>Rc</td><td>Cathode curvature radius [m]. Specify zero for a flat surface.</td></tr><tr><td>Lc</td><td>Laser curvature radius [m]. Specify zero for a flat laser front.</td></tr></table>

This element changes the position and release time coordinates of all particles in the specified set to model photoemission from a curved cathode.

As illustrated in Figure 4-25, a hollow cathode is simulated with a negative value for Rc. This moves all initial particle coordinates in the negative z-direction; the ones nearest to the axis the most. Combined with a flat laser front, a hollow cathode releases particles furthest away from the axis first.

A curved laser front is simulated with a non-zero value for Lc. The sign of Lc is chosen identical to the sign of Rc. Combined with a flat cathode surface, Rc=0, a negative value for Lc releases particles near the axis first. When Lc is equal to Rc (with identical sign), the release time of the particles is not affected.

![](images/15689289e3ab2ae3336dfd4c3bc24d9ea9c23b0f0707282ce8ed8f4fc7695c3d.jpg)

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

Figure 4-1: Spherical cathode for negative, zero and positive Rc.

All particles i with ri>Ra or ri>Lc are removed and a warning is printed.

The initial position coordinates are changed as function of particle radius $r _ { \mathrm { i } } ,$ cathode aperture Ra and cathode curvature Rc:

$$
\Delta z _ {i} = \left\{ \begin{array}{l l} - \left(\sqrt {\mathbf {R c} ^ {2} - r _ {i} ^ {2}} - \sqrt {\mathbf {R c} ^ {2} - \mathbf {R a} ^ {2}}\right) & \text { if } \mathbf {R c} <   0 \\ 0 & \text { if } \mathbf {R c} = 0 \\ + \left(\sqrt {\mathbf {R c} ^ {2} - r _ {i} ^ {2}} - \sqrt {\mathbf {R c} ^ {2} - \mathbf {R a} ^ {2}}\right) & \text { if } \mathbf {R c} > 0 \end{array} \right. \tag {4.2}
$$

The release time coordinates are changed as function of particle radius $r _ { \mathrm { i } } ,$ the initial position offset $\Delta z _ { i }$ and the laser curvature Lc.

$$
\Delta t _ {i} = \left\{ \begin{array}{l l} - \left(\sqrt {\mathbf {L c} ^ {2} - r _ {i} ^ {2}} - \sqrt {\mathbf {L c} ^ {2} - L a ^ {2}}\right) / c - \Delta z _ {i} / c & \text { if } \mathbf {L c} <   0 \\ 0 & \text { if } \mathbf {L c} = 0 \\ + \left(\sqrt {\mathbf {L c} ^ {2} - r _ {i} ^ {2}} - \sqrt {\mathbf {L c} ^ {2} - L a ^ {2}}\right) / c - \Delta z _ {i} / c & \text { if } \mathbf {L c} > 0 \end{array} \right. \tag {[4.3]}
$$

where La is the minimum of Ra and |Lc|.

## 4.2.1.3 SetExtrapolate

setextrapolate(set,time) ;

Linearly extrapolate the initial particle distribution to a given time

set Name of the particle set

time Desired time [s]

This element modifies the position coordinate of all particles in the specified set by linearly extrapolating them to the specified time. The equations applied are:

$$
\mathbf {r} _ {\text { new }} = \mathbf {r} _ {\text { old }} + (\mathbf {t i m e} - t) \mathbf {v}
$$

$$
t = \text { time } \tag {4.4}
$$

where v is the velocity of the particle. This element does not affect the momentum coordinates.

## 4.2.1.4 SetFile

setfile(set,filename) ;

Read a complete particle distribution from a GDF file.

set Name of particle set to generate.

filename Name of the GDF file containing the particle coordinates.

This element reads a macro-particle distribution from filename into the specified particle set. All particles are set relative to ‘wcs’. The file can be created using asci2gdf or an outputfile of a previous GPT run can be specified. The GDF File must contain at least the following arrays:

x Particle x-coordinates [m]

y Particle y-coordinates [m]

z Particle z-coordinates [m]

GBx Particle normalized x-momentum: px/mc.

GBy Particle normalized y-momentum: py/mc.

GBz Particle normalized z-momentum: pz/mc.

Instead of the momentum coordinates, it is also possible to specify the velocity components:

Bx Particle normalized x-velocity: ${ \mathrm { v } } _ { x } / { \mathrm { c } } .$

By Particle normalized y-velocity: $\mathbf { v } _ { y } / \mathbf { c } .$

Bz Particle normalized z-velocity: $\mathbf { v } _ { z } / \mathbf { c } .$

Optionally, the following arrays can be present:

t Release time of the particle [s]. Use this column to set the initial temporal distribution. If this column is not present, all particles start at t=0.

<table><tr><td>G</td><td>Particle Lorentz factor. If not specified, the Lorentz factor is calculated from:  $\mathbf{G} = 1/\sqrt{1 - (\mathbf{B}\mathbf{x}^{2} + \mathbf{B}\mathbf{y}^{2} + \mathbf{B}\mathbf{z}^{2})}$ . Explicitly specifying G improves the numerical accuracy when  $\mathbf{G} \gtrsim 10^{6}$ .</td></tr><tr><td>m</td><td>Mass of the elementary particles this macro-particle represents. Default: See below.</td></tr><tr><td>q</td><td>Charge of the elementary particles this macro-particle represents. Default: See below.</td></tr><tr><td>nmacro</td><td>Number of elementary particles this macro-particle represents. Default: 0.</td></tr><tr><td>rmacro</td><td>Typical radius of this macro-particle. See the space-charge elements for a detailed description of this parameter. Default: 0.</td></tr></table>

When GPT is run in spin-mode it reads the initial spin coordinates s and the Landé g-factors from the following arrays:

<table><tr><td>spinx</td><td>Particle spin-vector x-component [].</td></tr><tr><td>spiny</td><td>Particle spin-vector y-component [].</td></tr><tr><td>spinz</td><td>Particle spin-vector z-component [].</td></tr><tr><td>sping</td><td>Particle Landé g-factor [].</td></tr></table>

As explained in section 1.7.1, spin vectrors are not automatically normalized to unit length. Instead, smaller than unity spin vectors represent partial polarisaion of the macro particle. When this advanced feature is not desired, please specify normalized spin vectors or use setspinsdist to normalize to unit length.

The mass and charge of the elementary particles can be specified as separate arrays. When these are not present, the user-defined variables m and q are read from the inputfile. When also these are not specified, the mass and charge of an electron are used. To start protons, without specifying their mass and charge in m and q columns, the following lines could be used:

1. m = mp ;  
2. q = -qe ;  
3. setfile("protons","file.gdf") ;

If the file is a GPT outputfile created with a tout(t); statement, this group must be specified by a time=t; statement above setfile. Outputfiles created by MR can also be used. Either use MR again with exactly the same parameter sweep or specify var=value above setfile to specify which group has to be used. Listing 4-3 and Listing 4-2 show an example how to start particles from a previous GPT run.

Listing 4-1: file1.in: First inputfile writing output at t=1 ns to file1.gdf

1. setparticles("beam",1000,10\*me,10\*qe,Qtot) ;  
2. setrxydist("beam","u",1,2) ;  
3. setphidist("beam","u",0,2\*pi) ;  
4.  
5. tout(1e-9) ;

Listing 4-2: file2.in: Second inputfile, reading the particle coordinates from file1.gdf

1. time=1e-9 ;  
2. setfile( "beam", "file1.gdf" ) ;  
3.  
4. tout(2e-9) ;

## 4.2.1.5 SetMove

setmove(setfrom,setto);

Move all particles in a set to a different set.

setfrom Original particle set.

setto Set to add particles to.

All particles in setfrom will be moved to the particles in setto.

## 4.2.1.6 SetOffset

setoffset(set,x,y,z,GBx,GBy,GBz,[t,[nmacro,rmacro]]);

Offsets particle coordinates by given amount.

set Name of particle set to modify.

x Offset in x-direction [m].

<table><tr><td>y</td><td>Offset in y-direction [m].</td></tr><tr><td>z</td><td>Offset in z-direction [m].</td></tr><tr><td>GBx</td><td>Offset in the direction of the normalized x-momentum: px/mc.</td></tr><tr><td>GBy</td><td>Offset in the direction of the normalized y-momentum: py/mc.</td></tr><tr><td>GBz</td><td>Offset in the direction of the normalized z-momentum: pz/mc.</td></tr><tr><td>t</td><td>Optional offset in time [s].</td></tr><tr><td>nmacro</td><td>Optional offset in number of elementary particles.</td></tr><tr><td>rmacro</td><td>Optional offset in radius of each particle [m].</td></tr></table>

Adds the specified offset to all particles in the given set.

Please use settransform to apply a coordinate transform.

## 4.2.1.7 SetParticles

setparticles(set,N,m,q,Qtot,[g]);

Create a particle set with a specified number of particles.

<table><tr><td>set</td><td>Name of particle set to create.</td></tr><tr><td>N</td><td>Number of particles in this set.</td></tr><tr><td>m</td><td>Mass of elementary particle in this set [kg].</td></tr><tr><td>q</td><td>Charge of elementary particle in this set [C].</td></tr><tr><td>Qtot</td><td>Total charge of all particles in this set [C].</td></tr><tr><td>g</td><td>Landé g-factor of the particle&#x27;s magnetic moment [].</td></tr></table>

The total charge Qtot is uniformly distributed among the particles: The number of elementary particles every macro-particle represents is given by:

$$
n = \frac {\mathrm{Qtot}}{\mathrm{Nq}} \tag {4.5}
$$

One of the space-charge elements as described in section 4.8 must be used to include space-charge calculations. Otherwise, the Qtot parameter is ignored.

Please note that the g parameter must be specified when GPT is run in spin-mode.

## 4.2.1.8 SetReduce

setreduce(set,N);

Reduce the number of particles in a set.

<table><tr><td>set</td><td>Selected particle set</td></tr><tr><td>N</td><td>Final number of particles in the set.</td></tr></table>

This element randomly removes all but N particles in the specified set. As shown in Figure 4-2, this operation affects the smoothness and accuracy of the original distribution considerably. Therefore it should never be used without a verification that the resulting particle set is as desired.

![](images/c4aed4ec3025c6d14f6da8144c5ec16a9604890d8c212e5ffbab5d3201e49ca3.jpg)  
Figure 4-2: Uniform distribution containing 1000 particles (top left), reduced to 500, 200 and 100 particles.

## 4.2.1.9 SetRmacrodist

setrmacrodist(set,distribution);

Sets the distribution for the particle radii.

The radius of all particles in the set is modified according to the specified distribution.

This element can be used to specify the radius of the particles in a set. This radius is used by spacecharge3D, spacecharge2Dline and related elements to assign a volume to the individual macro-particles. spacecharge2Dcircle ignores setrmacrodist due to the complexity of the equations.

Example: The following line sets the radius of all particles in set "beam" to R: setrmacrodist("beam","u",R,0) ;

## 4.2.1.10 SetScale

setscale(set,x,y,z,GBx,GBy,GBz,[t,[nmacro,rmacro]] ; Multiplies all initial particle coordinates by a specified constant

<table><tr><td>set</td><td>Particle set to scale</td></tr><tr><td>x</td><td>Scale factor for the x-coordinates</td></tr><tr><td>y</td><td>Scale factor for the y-coordinates</td></tr><tr><td>z</td><td>Scale factor for the z-coordinates</td></tr><tr><td>GBx</td><td>Scale factor for the  $\gamma\beta_{x}$ -coordinates</td></tr><tr><td>GBy</td><td>Scale factor for the  $\gamma\beta_{y}$ -coordinates</td></tr><tr><td>GBz</td><td>Scale factor for the  $\gamma\beta_{z}$ -coordinates</td></tr><tr><td>t</td><td>Optional scale factor for the release times</td></tr><tr><td>nmacro</td><td>Optional scale factor for the number of elementary particles</td></tr><tr><td>rmacro</td><td>Optional scale factor for the macro particle radius</td></tr></table>

This element multiplies all initial particle coordinates in a set by a specified constant. It is particularly useful to scale the initial coordinates read from an external file with setfile.

Example: If, for example, the file particles.gdf has x, y and z-coordinates in [mm], they can be converted to [m] as follows:

1. mm=1e-3 ;  
2. setfile("beam","particles.gdf") ;  
3. setscale("beam",mm,mm,mm,1,1,1) ;

## 4.2.1.11 SetShuffle

setshuffle(set);

Randomize the order of all particles in the set.

The location of the particles in the specified set is randomized. Because this will not affect the actual particle coordinates, none of the distributions is affected.

## 4.2.1.12 SetStartPar

setstartpar(set,x,y,z,GBx,GBy,GBz,[m,q,n])

Add one macro-particle to a particle set.

<table><tr><td>set</td><td>Name of particle set.</td></tr><tr><td>x</td><td>Particle x-coordinate [m].</td></tr><tr><td>y</td><td>Particle y-coordinate [m].</td></tr><tr><td>z</td><td>Particle z-coordinate [m].</td></tr><tr><td>GBx</td><td>Particle normalized x-momentum:  $\gamma v_{x}/c$ .</td></tr><tr><td>GBy</td><td>Particle normalized y-momentum:  $\gamma v_{y}/c$ .</td></tr><tr><td>GBz</td><td>Particle normalized z-momentum:  $\gamma v_{z}/c$ .</td></tr><tr><td>m</td><td>Mass [kg] of the elementary particles this macro-particle represents, typically me.</td></tr><tr><td>q</td><td>Charge [C] of the elementary particles this macro-particle represents, typically qe.</td></tr><tr><td>n</td><td>Number of elementary particles this macro-particle represents.</td></tr></table>

Use this function to start one particle with a specified position and momentum. The mass and charge parameters are optional. When not specified, the inputfile variables m and q are used. An empty particle set is created before the particle is added if the specified set does not exist.

## 4.2.1.13 SetStartLine

setstartline(set,N,x1,y1,z1,x2,y2,z2,[GBx,Gby,GBz,[m,q,n]])

Start a number of particles on a line.

<table><tr><td>set</td><td>Name of particle set.</td></tr><tr><td>N</td><td>Number of particles to generate, minimum 2.</td></tr><tr><td>x1</td><td>Start x-position of line [m].</td></tr><tr><td>y1</td><td>Start y-position of line [m].</td></tr><tr><td>z1</td><td>Start z-position of line [m].</td></tr><tr><td>x2</td><td>End x-position of line [m].</td></tr><tr><td>y2</td><td>End y-position of line [m].</td></tr><tr><td>z2</td><td>End z-position of line [m].</td></tr><tr><td>GBx</td><td>Particle normalized x-momentum:  $\gamma v_{x}/c$ .</td></tr><tr><td>GBy</td><td>Particle normalized y-momentum:  $\gamma v_{y}/c$ .</td></tr><tr><td>GBz</td><td>Particle normalized z-momentum:  $\gamma v_{z}/c$ .</td></tr><tr><td>m</td><td>Mass [kg] of the elementary particles this macro-particle represents, typically me.</td></tr><tr><td>q</td><td>Charge [C] of the elementary particles this macro-particle represents, typically qe.</td></tr><tr><td>n</td><td>Number of elementary particles this macro-particle represents.</td></tr></table>

Use this function to start N particles equidistantly spaced on a straight line, optionally with a specified momentum. The endpoints are always included.

The mass and charge parameters are optional, but can only be specified when the momentum is given. When not specified, the inputfile variables m and q are used. An empty particle set is created before the particle is added if the specified set does not exist.

Example: Start 101 particles between 0 and 10 m on the z-axis.

setstartline("beam",101, 0,0,0, 0,0,10 ) ;

## 4.2.1.14 SetStartxyzGrid

setstartxyzgrid(set,Lx,dx,Ly,dy,Lz,dz,[GBx,GBy,GBz]) ;

Starts the macro-particles in a rectangular grid with equal velocity.

<table><tr><td>set</td><td>Name of particle set.</td></tr><tr><td>Lx</td><td>Length of array in x-direction. This length may be zero.</td></tr><tr><td>dx</td><td>Spacing in x-direction.</td></tr><tr><td>Ly</td><td>Length of array in y-direction. This length may be zero.</td></tr><tr><td>dy</td><td>Spacing in y-direction.</td></tr><tr><td>Lz</td><td>Length of array in z-direction. This length may be zero.</td></tr><tr><td>dz</td><td>Spacing in z-direction.</td></tr><tr><td>GBx</td><td>Particle normalized x-momentum:  $\gamma v_{x}/c$ .</td></tr><tr><td>GBy</td><td>Particle normalized y-momentum:  $\gamma v_{y}/c$ .</td></tr><tr><td>GBz</td><td>Particle normalized z-momentum:  $\gamma v_{z}/c$ .</td></tr></table>

The particles start in a rectangular grid centered around the origin. The grid extends from -Lx/2,-Ly/2, -Lz/2 to Lx/2,Ly/2,Lz/2 with spacing dx,dy,dz.

It is simple to instruct GPT to initialize billions of particles using this keyword. Since GPT has no built-in limit for the number of particles, it must rely on the operating system to indicate an ‘out of memory’ condition. On some virtual-memory machines, this error message may come too late, causing either GPT or the complete system to crash.

## 4.2.1.15 SetTCopy

settcopy(set,N,dt) ;

Makes multiple copies of a complete particle set where each copy is separated by fixed spacing in time.

<table><tr><td>set</td><td>Particle set.</td></tr><tr><td>N</td><td>Number of copies (including original).</td></tr><tr><td>dt</td><td>Distance between copies [s], may be negative.</td></tr></table>

The settcopy element makes N duplicates of all particles in a set, equidistantly spaced in time domain. The spacing between the different bunches is dt, as shown below.

![](images/a498d8bde4c20fbbb9734f55f4910ca4a8bca47187b2f38ed2448f59b28b9d2a.jpg)

<details>
<summary>text_image</summary>

N copies
dt
</details>

settcopy is typically used to start a number of identical bunches as function of time. The example below starts five identical 1 ps bunches with 5 ps separation. Divergence was added to better show the effect of the element.

![](images/49ebd5ea9bd74aac5218254c8dc10c332c658dae1e1c5a3cc718d256169aedae.jpg)

<details>
<summary>scatterplot</summary>

| z [mm] | x [mm] |
| ------ | ------ |
| 1.0    | -1.0   |
| 1.0    | -0.5   |
| 1.0    | 0.0    |
| 1.0    | 0.5    |
| 1.0    | 1.0    |
| 2.0    | -1.0   |
| 2.0    | -0.5   |
| 2.0    | 0.0    |
| 2.0    | 0.5    |
| 2.0    | 1.0    |
| 4.0    | -1.0   |
| 4.0    | -0.5   |
| 4.0    | 0.0    |
| 4.0    | 0.5    |
| 4.0    | 1.0    |
| 5.0    | -1.0   |
| 5.0    | -0.5   |
| 5.0    | 0.0    |
| 5.0    | 0.5    |
| 5.0    | 1.0    |
| 7.0    | -1.0   |
| 7.0    | -0.5   |
| 7.0    | 0.0    |
| 7.0    | 0.5    |
| 7.0    | 1.0    |
</details>

Figure: Five identical 1 ps bunches, started one after the other with, 5 ps separation. The plot shows a snapshot at t=23 ps.

```matlab
1. # Bunch Parameters
2. G = 10 ; # Lorentz factor Gamma=10
3. len = 1e-12 ; # Bunch length 1 [ps]
4. R = 1e-3 ; # Initial bunch radius 1 [mm]
5. div = 1e+3 ; # Divergence of 100 [rad/m]
6.
7. # Multi-bunch parameters
8. dt = 5e-12 ; # Bunch spacing 5 [ns] ;
9. Nb = 5 ; # 5 Bunches total
10.
11. # Create initial cylindrical bunch
12. setparticles("beam",250,me,qe,0.0) ;
13. settdist("beam","u",0,len) ;
14. setrxydist("beam","u",R/2,R) ;
15. setphidist("beam","u",0,2*pi) ;
16. setGdist("beam","u",G,0) ;
17. addxdiv("beam",0,div) ;
18. addydiv("beam",0,div) ;
19.
20. # Copy particle set
21. settcopy("beam",Nb,dt) ;
22.
23. # Output from 0 to 30 [ps]
24. tout(0,30e-12,1e-12) ;
```

## 4.2.1.16 SetTransform

settransform(ecs,set);

Apply a coordinate transform on the particles in a set.

ECS Transform specifiction. set Name of particle set.

The particle coordinates are modified according to the specified ECS. When the ECS specification transform does not start with "wcs", all particles are moved to the specified CCS. In that case only local and global elements specified relative to the same CCS will affect the particle trajectories.

Example: settransform("wcs","z",2, "set") ;

![](images/4dfb573635d56d9fe806dc585edc88d1c7b8022e595df03713867b76cc6c6ff9.jpg)

<details>
<summary>text_image</summary>

z [m]
z [m]
</details>

## 4.2.2 X, Y and Z manipulators

The following keywords modify the x-, y- and z-coordinates of the particles. The distribution syntax is listed in section 1.6.1.

## 4.2.2.1 AddZdist

addzdist(set,distribution) ;

Convolves the z-coordinate distribution with the specified distribution.

Modifies z [m] such that zi += distribution.

The z-coordinate of all particles in the set is modified by adding the specified distribution. This operation essentially convolves the original distribution with the specified distribution. The original and the newly specified distributions are interpreted as 1D distributions.

Example: A uniform distribution with smooth edges can be created by convolving uniform distribution with a gaussian distribution. Such a distribution can be constructed in GPT using the following lines in source file setzdist.in.

1. setparticles("beam",100000,me,qe,0) ;  
2. setzdist("beam","u",0,1) ;  
3. addzdist("beam","g",0,0.05,3,3) ;  
4. tout(0) ;

where the histogram was created using:

1. gpt -v -o addzdist.gdf addzdist.in  
2. gdf2his -o his.gdf addzdist.gdf z 0.01

![](images/2da438f1f4d6411a72a08f4c9f5d324d2cb9ffd52399523488f57a7f2daf3373.jpg)

<details>
<summary>scatterplot</summary>

| z [m] | Count |
|-------|-------|
| -0.8  | 0     |
| -0.6  | 200   |
| -0.4  | 600   |
| -0.2  | 900   |
| 0.0   | 1000  |
| 0.2   | 900   |
| 0.4   | 600   |
| 0.6   | 200   |
| 0.8   | 0     |
</details>

## 4.2.2.2 AddZoscillation

addzoscillation(set,alpha,kz) ;

Add a periodic longitudinal density modulation.

set Name of the particle set

alpha Amplitude of the oscillation []

kz Wavenumber [m−1 ]

This element modifies the longitudinal coordinate of all particles in the specified set according the following equation:

$$
z _ {\text { new }} = z _ {\text { old }} + \frac {\alpha}{\mathbf {k} \mathbf {z}} \sin (\mathbf {k} \mathbf {z} z _ {\text { old }}) \tag {4.6}
$$

Example: Add a modulation in z.

1. setparticles("beam",1e6,me,qe,0) ;  
2. setzdist("beam","u",0,1e-3) ;  
3. setGdist("beam","u",100,1) ;  
4. addzoscillation("beam",0.2,20000) ;  
5. tout(0) ;

![](images/40dbc884f8a6a4222fbf42954d1e7b789b6a5d4fb15c6a788f487f1e95f7b7f8.jpg)

<details>
<summary>heatmap</summary>

| z [mm] | Gamma |
| ------ | ----- |
| -0.4   | 100.5 |
| -0.2   | 100.5 |
| 0.0    | 100.5 |
| 0.2    | 100.5 |
| 0.4    | 100.5 |
</details>

The amplitude of an oscillation is often expressed in terms of the bunching factor b(k) defined as:

$$
b (k) = \frac {1}{N} \sum_ {i} \cos (k z _ {i}) \tag {[4.7]}
$$

After running addzoscillatoin, the new distribution has a bunching factor of:

$$
\begin{array}{l} b (k) = \frac {1}{N} \sum_ {i} \cos (k z _ {i}) \\ = \frac {1}{N} \sum_ {i} \cos \left(k \left(z _ {i, \mathrm{old}} + \frac {\alpha}{k} \sin (k z _ {i, \mathrm{old}})\right)\right) \\ = \frac {1}{N} \sum_ {i} \cos (k z _ {i, \text {old}}) \cos (\alpha \sin (k z _ {i, \text {old}})) - \sin (k z _ {i, \text {old}}) \sin (\alpha \sin (k z _ {i, \text {old}})) \\ \approx \frac {1}{N} \sum_ {i} \cos (k z _ {i, \mathrm{old}}) - \frac {\alpha}{N} \sum_ {i} \sin^ {2} (k z _ {i, \mathrm{old}}) \\ \approx b _ {\text {old}} (k) + \frac {\alpha}{2} \tag {4.8} \\ \end{array}
$$

## 4.2.2.3 SetEllipse

setellipse(set,[options] $, ( a , b , c ) ;$ ;

Set the xyz or xyt distribution as a uniformly filled ellipsoid.

<table><tr><td>set</td><td>Name of particle set.</td></tr><tr><td>options</td><td>See below.</td></tr><tr><td>a</td><td>Size in x-dimension [m].</td></tr><tr><td>b</td><td>Size in y-dimension [m].</td></tr><tr><td>c</td><td>Size in either z-dimension [m] or t-dimension [s].</td></tr></table>

Set the particle distribution in the given set as an axis aligned 3D ellipsoid centered around the origin. The a and b parameters specify the maximum x and y coordinates respectively. If no further options are specified, the c parameter specifies the extend of the ellipsoid in the z-direction and the ellipsoid is filled using low-noise Hammersley sequences. This default behavior can be overridden using the options. For example, when “time” is specified as (one of) the options the last parameter is interpreted as the emission time [s] instead of the z-extends of the ellipsoid. Specifying “\~\~” instructs the code to use pseudorandom numbers instead of Hammersley sequences. The complete list of possible options is shown below:

<table><tr><td>“time”</td><td>Interpret the c parameter as emission time [s].</td></tr><tr><td>“hh”</td><td>Default: Set both the xy- and z-distributions based on low-noise Hammersley sequences.</td></tr><tr><td>“~h”</td><td>Set the xy-distribution pseudorandomly and z using a Hammersley sequence.</td></tr><tr><td>“h~”</td><td>Set the xy-distribution using a Hammersley sequence and z pseudorandomly.</td></tr><tr><td>“~~”</td><td>Set both the xy and the z-distribution pseudorandomly.</td></tr></table>

Filling an ellipsoid using Hammerley sequences requires a unit cube $( h _ { 1 } , h _ { 2 } , h _ { 3 } )$ of Hammersley sequences in range $\left. 0 , 1 \right. ^ { 3 }$ to be transformed into an ellipsoid with uniform density. To do this, we first, we obtain the $z _ { i ^ { - } }$ coordinate of a point i in the ellipsoid from the first Hammersley sequence $h _ { 1 } \in \langle 0 , 1 \rangle$ by solving:

$$
h _ {1} = \int_ {- \infty} ^ {z _ {i}} \int_ {- \infty} ^ {\infty} \int_ {- \infty} ^ {\infty} \left\{ \begin{array}{c c} 1 / \left(\frac {4}{3} \pi \mathbf {a b c}\right), & \left(\frac {x}{\mathbf {a}}\right) ^ {2} + \left(\frac {y}{\mathbf {b}}\right) ^ {2} + \left(\frac {z}{\mathbf {c}}\right) ^ {2} \leq 1 \\ 0, & \text { otherwise } \end{array} \right. d x d y d z \tag {4.9}
$$

The triple integral result in a cubic expression that can be solved analytically, resulting in:

$$
\begin{array}{l} f = \frac {1}{3} \tan^ {- 1} \left(\frac {2 \sqrt {(1 - h _ {1}) h _ {1}}}{1 - 2 h _ {1}}\right) \\ z _ {i} = \mathbf {c} (\sqrt {3} \sin (f) - \cos (f)) \tag {4.10} \\ \end{array}
$$

The next step is setting the xy-distribution in a z-slice of the ellipsoid, where the slice is a uniformly filled ellipse with semi-axes $r _ { x } ( z ) = \mathbf { a } \sqrt { 1 - ( z / \mathbf { c } ) ^ { 2 } }$ and $r _ { y } ( z ) = \mathbf { b } \sqrt { 1 - ( z / \mathbf { c } ) ^ { 2 } }$ . We do this in cylindrical coordinates from $( h _ { 2 } , h _ { 3 } ) \in \langle 0 , 1 \rangle ^ { 2 }$ using:

$$
\begin{array}{l} r = \sqrt {h _ {2}} \sqrt {1 - (z / \mathbf {c}) ^ {2}} \\ x _ {i} = \textbf {a} r \cos (2 \pi h _ {3}) \tag {4.11} \\ \end{array}
$$

$$
y _ {i} = \mathbf {b} r \sin (2 \pi h _ {3})
$$

## 4.2.2.4 SetPhidist

setphidist(set,distribution);

Set phi distribution.

Modifies: x and y such that:

$$
r _ {x y, i} = \sqrt {x _ {i} ^ {2} + y _ {i} ^ {2}}
$$

$$
x _ {i} = r _ {x y, i} \cos (\text { distribution }) \tag {4.12}
$$

$$
y _ {i} = r _ {x y, i} \sin (\text { distribution })
$$

The angle in the xy–plane of all particles in the set is modified according to the specified distribution. The zdistribution of the particles will not be affected.

## 4.2.2.5 SetRxydist (Cyl)

setrxydist(set,distribution);

Set radial distribution in x-coordinate.

Modifies x [m] such that xi = distribution | Cyl

The x-coordinate of all particles in the set is modified according to the specified distribution. The distribution is interpreted as a cylindrical distribution, i.e. the density in r will follow the given distribution after setting the φ distribution.

This keyword is typically followed by:

setphidist(set,"u",0,2\*pi) ;

## 4.2.2.6 SetXdist

setxdist(set,distribution);

Set x coordinate distribution.

Modifies x [m] such that xi = distribution

The x-coordinate of all particles in the set is modified according to the specified distribution.

Example: Uniform x-distribution between -1 and 1 centered around zero.

setxdist("beam","u",0,2) ;

## 4.2.2.7 SetYdist

setydist(set,distribution);

Set y-coordinate distribution.

Modifies y [m] such that yi = distribution

The y-coordinate of all particles in the set is modified according to the specified distribution.

## 4.2.2.8 SetZdist

setzdist(set,distribution);

Set longitudinal particle distribution.

Modifies z [m] such that zi = distribution

The z-coordinate of all particles in the set is modified according to the specified distribution.

## 4.2.3 GBx, GBy and GBz manipulators

The following keywords modify the $\gamma \beta _ { x ^ { - } } , \gamma \beta _ { y ^ { - } }$ and $\gamma \beta _ { z }$ -coordinates of the particles. In many cases, the Lorentz factor γ is modified simultaneously. The distribution syntax is listed in section 1.6.1.

## 4.2.3.1 SetGdist

setGdist(set,distribution);

Set the γ distribution.

Modifies $\gamma \beta _ { z }$ such that:

$$
\begin{array}{c} \gamma_ {i} = \text { distribution } \\ \gamma \beta_ {z, i} = \sqrt {\gamma_ {i} ^ {2} - \gamma_ {i} ^ {2} \beta_ {x , i} ^ {2} - \gamma_ {i} ^ {2} \beta_ {y , i} ^ {2} - 1} \end{array} \tag {4.13}
$$

The $\gamma \beta _ { z }$ -coordinates of the particles in the set are modified to create the specified γ-distribution.

Useful equations:

Lorentz factor $\gamma = 1 / \sqrt { 1 - \beta ^ { 2 } }$

Kinetic energy $E \ [ \mathrm { e V } ] = ( \gamma - 1 ) m c ^ { 2 } / | q _ { e } |$

## 4.2.3.2 AddGoscillation

addGoscillation(set,alpha,kz) ;

Add a periodic density modulation in energy

<table><tr><td>set</td><td>Name of the particle set</td></tr><tr><td>alpha</td><td>Amplitude of the oscillation []</td></tr><tr><td>kG</td><td>Wavenumber []</td></tr></table>

This element modifies the longitudinal momentum coordinates of all particles in the specified set according the following equation:

$$
\gamma_ {\mathrm{old}} = \sqrt {1 + (\gamma \beta) ^ {2}}
$$

$$
y _ {\text {new}} = y _ {\text {old}} + \frac {\alpha}{\mathbf {k} \mathbf {G}} \sin (\mathbf {k} \mathbf {G} \gamma_ {\text {old}}) \tag {4.14}
$$

$$
\gamma \beta_ {z} = \sqrt {y _ {\mathrm{new}} ^ {2} - \gamma^ {2} \beta_ {x} ^ {2} - \gamma^ {2} \beta_ {y} ^ {2} - 1}
$$

Example: Add a modulation in energy

1. setparticles("beam",1e6,me,qe,0) ;  
2. setzdist("beam","u",0,1e-3) ;  
3. setGdist("beam","u",100,1) ;  
4. addGoscillation\_fix("beam",0.2,20) ;  
5. tout(0) ;

![](images/9a4260e415451d0c8e36fc0ca47370c53c3de21376d3af11a2840574d52e1b20.jpg)

<details>
<summary>heatmap</summary>

| z [mm] | Gamma |
| ------ | ----- |
| -0.4   | 100.5 |
| -0.2   | 100.0 |
| 0.0    | 100.0 |
| 0.2    | 100.0 |
| 0.4    | 100.5 |
</details>

## 4.2.3.3 SetGBphidist

setGBphidist(set,distribution);

Set $\gamma \beta _ { \varphi }$ distribution.

Modifies $\gamma \beta _ { x }$ and $\gamma \beta _ { y }$ such that:

$$
\gamma \beta r _ {x y, i} = \sqrt {\gamma^ {2} \beta_ {x , i} ^ {2} + \gamma^ {2} \beta_ {y , i} ^ {2}}
$$

$$
\gamma \beta_ {x, i} = \gamma \beta r _ {x y, i} \cos (\text { distribution }) \tag {4.15}
$$

$$
\gamma \beta_ {y, \mathrm{i}} = \gamma \beta r _ {x y, i} \sin (\mathbf {d i s t r i b u t i o n})
$$

The angle in the $\gamma \beta _ { x } \gamma \beta _ { y } – \mathrm { p l a n e }$ of all particles in the set is modified according to the specified distribution. The theta distribution of the particles will not be affected.

## 4.2.3.4 SetGBrxydist (Cyl)

setGBrxydist(set,distribution);

Sets radial distribution in $\gamma \beta _ { x } { \mathrm { - c o o r d i n a t e } }$ .

Modifies $\gamma \beta _ { x }$ such that $\gamma \beta _ { x , i } = { \tt d i s t r i b u t i o n } \mid { \bf C y } \mid$

The γβ? -coordinate of all particles in the set is modified according to the specified distribution. The distribution is interpreted as a cylindrical distribution, i.e. the density in $\gamma \beta _ { r }$ will follow the given distribution after setting the $\gamma \beta _ { \varphi }$ distribution.

This keyword is therefore typically followed by:

setGBphidist $( { \bf s e t } , { \bf \ddot { \theta } u ^ { \prime \prime } } , 0 , 2 ^ { \star } { \bf p i } ) \quad ;$

## 4.2.3.5 SetGBthetadist (2D spherical)

setGBthetadist(set,distribution);

Set the γβ? distribution.

Modifies $\gamma \beta _ { x } , \gamma \beta _ { y }$ and $\gamma \beta _ { z }$ such that:

$$
\gamma \beta r _ {x y, i} = \sqrt {\gamma^ {2} \beta_ {x , i ,} ^ {2} + \gamma^ {2} \beta_ {y , i} ^ {2}}
$$

$$
\gamma \beta r _ {x y z, i} = \sqrt {\gamma^ {2} \beta_ {x , i ,} ^ {2} + \gamma^ {2} \beta_ {y , i} ^ {2} + + \gamma^ {2} \beta_ {z , i} ^ {2}}
$$

$$
\gamma \beta_ {x, i} = \gamma \beta r _ {x y z, i} \sin (\mathbf {d i s t r i b u t i o n}) \gamma \beta_ {x, i} / \gamma \beta r _ {x y, i} [ 4. 1 6 ]
$$

$$
\gamma \beta_ {y, i} = \gamma \beta r _ {x y z, i} \sin (\mathbf {d i s t r i b u t i o n}) \gamma \beta_ {y, i} / \gamma \beta r _ {x y, i}
$$

$$
\gamma \beta_ {z, i} = \gamma \beta r _ {x y z, i} \cos (\mathbf {d i s t r i b u t i o n})
$$

The $\gamma \beta _ { x ^ { - } } , \gamma \beta _ { y ^ { - } } \mathrm { a n d } \gamma \beta _ { z }$ -coordinates of the particles in the set are modified to create the specified $\gamma \beta _ { \theta }$ distribution. The distribution is interpreted as a spherical distribution. The γ and $\gamma \beta _ { \varphi }$ distribution of the particles will not be affected. When $\gamma \beta _ { x }$ and $\gamma \beta _ { y }$ are both zero, a phi angle of zero is assumed.

## 4.2.3.6 SetGBxdist

setGBxdist(set,distribution);

Sets the momentum distribution in x-direction.

Modifies: $\gamma \beta _ { x }$ such that $\gamma \{ \beta _ { x , i } :$ = distribution

The $\gamma \beta _ { x }$ -coordinates of the particles in the set are modified according to the specified distribution.

## 4.2.3.7 SetGBxemittance

setGBxemittance(set,emittance);

Sets the emittance in $x \beta _ { x }$ -space. Modifies: $\gamma \beta _ { x }$ .

set Selected particle set

emittance Requested emittance in $x \beta _ { x }$ -space in [m-rad]

This element sets the emittance in $x \beta _ { x }$ -space by scaling all $\gamma \beta _ { x }$ -coordinates linearly using:

$$
x _ {c} = x - \bar {x}
$$

$$
x _ {c} ^ {\prime} = \gamma \beta_ {x} - \overline {{\gamma \beta_ {x}}} \tag {4.17}
$$

$$
\gamma \beta_ {x, \mathrm{new}} = \gamma \beta_ {x, \mathrm{old}} \frac {\mathbf {e m i t t a n c e}}{\sqrt {\overline {{x _ {c} ^ {2}}} \overline {{x _ {c} ^ {\prime 2}}} - \overline {{x _ {c} x _ {c} ^ {\prime}}} ^ {2}}}
$$

Because this element modifies the $\gamma \beta _ { x } .$ -coordinates, it should not be used after setGdist. A warning is printed when over one order of magnitude or more needs to be scaled.

This element sets the emittance in transverse position and momentum space. Therefore, the results can be slightly different from the results calculated by the nemixrms routines, especially in the presence of a large energy spread.

The element assumes all particles in the set to represent the same number of elementary particles.

## 4.2.3.8 SetGBydist

setGBydist(set,distribution);

Sets the momentum distribution in y-direction.

Modifies: $\gamma \beta _ { y }$ such that $\gamma \beta _ { y , i } =$ distribution

The $\gamma \beta _ { y }$ -coordinates of the particles in the set are modified according to the specified distribution.

## 4.2.3.9 SetGByemittance

setGByemittance(set,emittance);

Sets the emittance in ${ \tt y } \beta _ { y }$ -space. Modifies: $\gamma \beta _ { y }$ .

set Selected particle set

emittance Requested emittance in $y \beta _ { y } { \mathrm { - s p a c e } }$ in [m-rad]

This element sets the emittance in $y \beta _ { y }$ -space by scaling all $\gamma \beta _ { y }$ -coordinates linearly using:

$$
y _ {c} = y - \bar {y}
$$

$$
y _ {c} ^ {\prime} = \gamma \beta_ {y} - \overline {{\gamma \beta_ {y}}} \tag {4.18}
$$

$$
\gamma \beta_ {y, \text {new}} = \gamma \beta_ {y, \text {old}} \frac {\textbf {e m i t t a n c e}}{\sqrt {\overline {{y _ {c} ^ {2}}} \overline {{y _ {c} ^ {\prime 2}}} - \overline {{y _ {c} y _ {c} ^ {\prime}}} ^ {2}}}
$$

Because this element modifies the $\gamma \beta _ { y }$ -coordinates, it should not be used after setGdist. A warning is printed when over one order of magnitude or more needs to be scaled.

This element sets the emittance in transverse position and momentum space. Therefore, the results can be slightly different from the results calculated by the nemiyrms routines, especially in the presence of a large energy spread.

The element assumes all particles in the set to represent the same number of elementary particles.

## 4.2.3.10 SetGBzdist

setGBzdist(set,distribution);

Sets the momentum distribution in z-direction.

Modifies $\gamma \beta _ { z }$ such that $\gamma \beta _ { z , i } = { \tt d i s t r i b u t i o n }$

The $\gamma \beta _ { z }$ -coordinates of the particles in the set are modified according to the specified distribution.

## 4.2.4 X–GBx, Y–GBy, Z–G manipulators and other 2D manipulators

The following keywords operate on several phase-space coordinate simultaneously, for example by adding divergence to a beam. This section contains also contains the generic set2Ddistbmp element that can be used to set the distribution of any combination of 2 phase-space coordinates based upon a grayscale bitmap.

## 4.2.4.1 AddGzoscillation

addGzoscillation(set,alpha,kz) ;

Add a periodic energy modulation correlated with the z-coordinate

set Name of the particle set

alpha Amplitude of the oscillation []

kz Wavenumber [m−1 ]

This element modifies the longitudinal momentum coordinates of all particles in the specified set by adding an oscillatory energy modulation with respect to the z-coordinate. The equations applied are:

$$
\gamma_ {\mathrm{old}} = \sqrt {1 + \gamma^ {2} \beta^ {2}}
$$

$$
\gamma_ {\text { new }} = \gamma_ {\text { old }} + \alpha \sin (\mathbf {k} z z) \tag {4.19}
$$

$$
\gamma \beta_ {z} = \sqrt {\gamma_ {\mathrm{new}} ^ {2} - \gamma^ {2} \beta_ {x} ^ {2} - \gamma^ {2} \beta_ {y} ^ {2} - 1}
$$

Example: Add a modulation in energy correlated with

z.

1. setparticles("beam",1e6,me,qe,0) ;  
2. setzdist("beam","u",0,1e-3) ;  
3. setGdist("beam","u",100,1) ;  
4. addGzoscillation("beam",0.2,20000)  
5. tout(0) ;

![](images/257dea12b08ff124f60e70eec79e98cdab7162a3d6f8c3c62126ca8ccd8709a9.jpg)

<details>
<summary>area chart</summary>

| z [mm] | Gamma |
| ------ | ----- |
| -0.4   | 100.5 |
| -0.2   | 99.5  |
| 0.0    | 100.5 |
| 0.2    | 99.5  |
| 0.4    | 100.5 |
</details>

## 4.2.4.2 AddXDiv

addxdiv(set,xc,div);

Add divergence in the $\mathbf { X } { - } \beta _ { x }$ plane.

set Selected particle set.

xc Center of x-distribution [m], typically 0.

div Divergence, see equations below.

The $\gamma \beta _ { x }$ -coordinate is modified by:

$$
\gamma \beta_ {x, \text { new }} = \gamma \beta_ {x, \text { old }} + \mathbf {d i v} (x - \mathbf {x c})
$$

$$
\gamma \beta_ {z} = \sqrt {\gamma^ {2} - \left(\gamma \beta_ {x , \text {new}}\right) ^ {2} - \gamma^ {2} \beta_ {y} ^ {2} - 1} \tag {4.20}
$$

A linear $\mathbf { X } - \gamma \beta _ { x }$ -dependence is added, keeping the transverse emittance constant. To keep the particle energy and the longitudinal emittance constant, the $\gamma \beta _ { z }$ -coordinate is modified accordingly.

Please note that although a bunch is typically characterized by a radius R and a divergence angle ?, this element does not have ? as its divergence parameter. The reason for that is that it would give unintuitive results for nonstandard phase-space distributions.

## 4.2.4.3 AddYDiv

addydiv(set,yc,div);

Add divergence in the $\mathsf { y } { - } \beta _ { y }$ plane

set Selected particle set.

yc Center of y-distribution [m], typically 0.

div Divergence, see equations below.

The $\gamma \beta _ { y }$ -coordinate is modified by:

$$
\gamma \beta_ {y, \text { new }} = \gamma \beta_ {y, \text { old }} + \mathbf {d i v} (y - \mathbf {y c})
$$

$$
\gamma \beta_ {z} = \sqrt {\gamma^ {2} - \gamma^ {2} \beta_ {x} ^ {2} - \left(\gamma \beta_ {y , \text {new}}\right) ^ {2} - 1} \tag {4.21}
$$

A linear $y - \gamma \beta _ { y }$ dependence is added, keeping the transverse emittance constant. To keep the particle energy and the longitudinal emittance constant, the $\gamma \beta _ { z }$ -coordinate is modified accordingly.

## 4.2.4.4 AddZDiv

addzdiv(set,zc, div1,[div2,[div3,[...]]]);

Add divergence in the z-γ-plane.

<table><tr><td>set</td><td>Selected particle set.</td></tr><tr><td>zc</td><td>Center of z-distribution [m].</td></tr><tr><td>div1</td><td>Divergence in [eV/m].</td></tr><tr><td>div2</td><td>Second order term in [eV/m2].</td></tr><tr><td>div3</td><td>Third order term in [eV/m3].</td></tr></table>

The $\gamma \beta _ { z }$ -coordinate is modified by:

$$
\gamma_ {\mathrm{new}} = \gamma_ {\mathrm{old}} + \frac {| q _ {e} |}{m c} (\mathbf {d i v 1} (z - \mathbf {z c}) + \mathbf {d i v 2} (z - \mathbf {z c}) ^ {2} + \mathbf {d i v 2} (z - \mathbf {z c}) ^ {3} + \dots)
$$

$$
\gamma \beta_ {z} = \sqrt {\gamma_ {\mathrm{new}} ^ {2} - \gamma^ {2} \beta_ {x} ^ {2} - \gamma^ {2} \beta_ {y} ^ {2} - 1} \tag {4.22}
$$

A z-γ-dependance is added to the initial particle distribution. When only a linear term is added, the longitudinal emittance remains constant. This element has no effect on the transverse emittance or transverse particle distribution.

## 4.2.4.5 Set2Ddistbmp

set2ddistbmp(set,filename,x,y,xres,yres)

Sets the distribution of two given phase-space projections based upon the specified grayscale bitmap

<table><tr><td>set</td><td>Selected particle set.</td></tr><tr><td>filename</td><td>Filename of the grayscale bitmap defining the 2D distribution.</td></tr><tr><td>x</td><td>Name of the phase-space coordinate along the x-axis of the bitmap.</td></tr><tr><td>y</td><td>Name of the phase-space coordinate along the y-axis of the bitmap.</td></tr><tr><td>xres</td><td>Pixel size in x-direction in corresponding units.</td></tr><tr><td>yres</td><td>Pixel size in y-direction in corresponding units.</td></tr></table>

This element sets the xy-projection of the initial particle distribution according to the specified grayscale bitmap image. Each pixel of the image is treated as a rectangular surface area with a uniformly distributed chance of emitting particles, given by the pixel color. Black pixels have zero chance of emitting particles, white pixels have maximum chance and grayscale values are linearly interpolated in between. This element is very convenient for the simulation of photoemission in for example an rf-photogun, where an actual image of the laser focus on the cathode plane can be used to set the initial particle distribution.

This element sets two independent phase-space coordinates simultaneously with a distribution specified by a grayscale bitmap. Each pixel of the image is treated as a rectangular area with a uniformly distributed chance of emitting particles, given by the pixel color: Black pixels have zero chance of emitting particles, white pixels have maximum chance and grayscale values are linearly interpolated in between. This element is very convenient for the simulation of photoemission in for example an rf-photogun, where an actual image of the laser focus on the cathode plane can be used to set the initial particle distribution in the xy-plane. However, almost any pair of phase space coordinates can be set, making this element very versatile. It is for example possible to define complicated correlation between the x- and y-momentum coordinates, release times and/or energy.

The x and y parameters specify how to interpret the bitmap by specifying the names of the coordinates to be set. To set the xy-distribution, the x and y paramers must simply be $\mathbf { u } _ { \mathbf { x } } \prime \prime$ and $\ " \mathbf { y } \prime \prime$ respectively. All recognised coordinate names are listed in Table 4-E.

Table 4-E: Coordinate names recognized by Set2Ddistbmp for any of the two axis.

<table><tr><td>Coordinate name</td><td>Type</td><td>Description</td><td>See also</td><td>Unit</td></tr><tr><td>“x”</td><td>1D</td><td>Sets the x-coordinate</td><td>setxdist</td><td>m</td></tr><tr><td>“y”</td><td>1D</td><td>Sets the y-coordinate</td><td>setydist</td><td>m</td></tr><tr><td>“z”</td><td>1D</td><td>Sets the z-coordinate</td><td>setzdist</td><td>m</td></tr><tr><td>“GBx”</td><td>1D</td><td>Sets the  $\gamma\beta_x$ -coordinate</td><td>setGBxdist</td><td></td></tr><tr><td>“GBy”</td><td>1D</td><td>Sets the  $\gamma\beta_y$ -coordinate</td><td>setGBydist</td><td></td></tr><tr><td>“GBz”</td><td>1D</td><td>Sets the  $\gamma\beta_z$ -coordinate</td><td>setGBzdist</td><td></td></tr><tr><td>“t”</td><td>1D</td><td>Sets the release times</td><td>settdist</td><td>s</td></tr><tr><td>“G”</td><td>1D</td><td>Sets the Lorentz factor</td><td>setGdist</td><td></td></tr><tr><td>“rxy”</td><td>Cyl</td><td>Sets radial position distribution in x-coordinate</td><td>setrxydist</td><td>m</td></tr><tr><td>“phi”</td><td>1D</td><td>Sets the angle in the xy-plane</td><td>setphidist</td><td>rad</td></tr><tr><td>“GBrxy”</td><td>Cyl</td><td>Sets radial momentum distribution in  $\gamma\beta_x$ -coordinate</td><td>setGBrxydist</td><td></td></tr><tr><td>“GBphi”</td><td>1D</td><td>Sets the angle in the  $\gamma\beta_x$ - $\gamma\beta_y$  plane</td><td>setGBphidist</td><td>rad</td></tr></table>

The xres and yres parameters provide the size of a pixel in the units corresponding to the coordinate they describe and as listed in Table 4-E. For an xy-distribution they describe the pixel size in units of meters, i.e. they do not provide the size of the entire bitmap and neither the number of pixels per meter. For a bitmap containg Nx pixels a simple 1D coordinate is assumed to have a range between −Nx xres/2 and Nx xres/2. Cylindrical distributions do not have negative coordinates and are assumed to have a range between 0 and Nx xres.

Default low noise Hammersley sequences are used to set the particle distribution. However, analogously to the 1D elements it is possible to change this to a pseudorandom distribution by adding a tile (\~) to the name of the coordinate. This is demonstrated in Figure 4-3 where the difference is shown for a checkerboard distribution created using the following two lines:

set2Ddistbmp("beam",checkerboard.bmp, $" " \mathbf { x } " , \quad " \mathbf { y } " , \quad . 0 1 , \quad . 0 1 \rangle$ ; set2Ddistbmp("beam",checkerboard.bmp, $\mathbf { \ " } \sim \mathbf { x } \mathbf { " } , \mathbf { \ " } \sim \mathbf { y } \mathbf { " } , . 0 1 , . 0 1 )$ ;

Clearly, the top line creating the Hammersley distributions captures the pattern much better.

![](images/0c12f5aa5d33de2dbb098a4609b890ab74287588a8f6f40f635f58a8331d4583.jpg)

<details>
<summary>scatterplot</summary>

| x    | y    |
| ---- | ---- |
| -4.0 | 3.0  |
| -3.0 | 2.0  |
| -2.0 | 1.0  |
| -1.0 | 0.0  |
| 0.0  | -1.0 |
| 1.0  | -2.0 |
| 2.0  | -3.0 |
| 3.0  | -2.0 |
| 4.0  | -1.0 |
</details>

![](images/7ce9d0236a6576e61b4209f312652eb0e4b0501993aa5dda1202417f9e360905.jpg)

<details>
<summary>scatterplot</summary>

| x    | y    |
| ---- | ---- |
| -4.0 | 3.0  |
| -3.0 | 2.0  |
| -2.0 | 1.0  |
| -1.0 | 0.0  |
| 0.0  | -1.0 |
| 1.0  | -2.0 |
| 2.0  | -3.0 |
| 3.0  | -2.0 |
| 4.0  | -1.0 |
</details>

Figure 4-3: Checkerboard distribution with 5000 particles based on Hammersley (left) and pseudorandom (right) distributions.

The filename must be a grayscale, 8-bit per pixel, uncompressed MS-Windows bitmap file, typically having extension bmp or dib. Reverse row order is supported, but RLE compression is not. A variety of other image formats such as TIFF can easily be converted to grayscale MS-Windows bitmaps with image processing software such as Adobe® Photoshop® or ImageMagic.

## 4.2.4.6 SetPhiGBphidist

setphiGBphidist(set,distribution);

Sets both the φ and $\gamma \beta _ { \varphi }$ distributions simultaneously.

Modifies φ and $\gamma \beta _ { \varphi }$ by adding the specified angular distribution as follows:

$$
\begin{array}{l} \binom{x _ {i}}{y _ {i}} _ {\text { new }} = M \binom{x _ {i}}{y _ {i}} _ {\text { old }} \\ \binom {\gamma \beta_ {x, i}} {\gamma \beta_ {y, i}} _ {\text { new }} = M \binom {\gamma \beta_ {x, i}} {\gamma \beta_ {y, i}} _ {\text { old }} \text { with } M = \left( \begin{array}{c c} \cos (\mathbf {d i s t r i b u t i o n} _ {\mathrm{i}}) & - \sin (\mathbf {d i s t r i b u t i o n} _ {\mathrm{i}}) \\ - \sin (\mathbf {d i s t r i b u t i o n} _ {\mathrm{i}}) & \cos (\mathbf {d i s t r i b u t i o n} _ {\mathrm{i}}) \end{array} \right) \tag {4.23} \\ \end{array}
$$

## 4.2.5 Time-dependent particle distributions

Default, all particles are emitted at once at t=0 in the simulation. This can be changed using the elements presented in this section to start particles at any time in the simulation.

## 4.2.5.1 AddTdist

addtdist(set,distribution) ;

Convolves the t-coordinate distribution with the specified distribution

Modifies t [s] such that ti += distribution

The release time of the particles in the set is modified by adding the specified distribution. This operation essentially convolves the original distribution with the specified distribution. The original and the newly specified distributions are interpreted as 1D distributions.

Please see the analogous addzdist element in section 4.2.2.1 for an example how to create a uniform distribution with smooth edges.

## 4.2.5.2 SetTdist

settdist(set,distribution); Set particle-release time distribution.

Modifies t [s] such that ti = distribution

The release time of the particles in the set is modified according to the specified distribution.

Example: To specify a uniform distribution between -1 ns and 1 ns centered around zero, the following line can be used:

settdist("beam","u",0,2e-9) ;

## 4.2.6 Spin distribution

When spin tracking is enabled, see section 1.2 and 1.7.1, the initial spin distribution must be set in addition to the initial phase-space coordinates. The following keywords describe method to do this. A spin length of unity represents a fully polarized particle, whereas a spin length below unity repreaent a macro particle with partial polarization. It is the responsibility of the users to either normalize the spin vectors, for example using setspinsdist, or not.

## 4.2.6.1 SetspinPhidist

setspinphidist(set,distribution);

Set azimuthal angle (?) of the particle spin coordinates.

Modifies the xy-spin coordinates of the particle spin as:

$$
s _ {x} = \left| s _ {x y} \right| \cos (\text { distribution })
$$

$$
\mathrm{s} _ {y} = \left| \mathrm{s} _ {x y} \right| \sin (\text { distribution }) \tag {4.24}
$$

where $\left. s _ { x y } \right. = \sqrt { 1 - s _ { z } ^ { 2 } } .$

The spin-angle in the xy-plane of all particles in the set is modified according to the specified distribution. The polar angle of the spin coordinates will not be affected.

## 4.2.6.2 SetspinSdist (1D)

setspinsdist(set,distribution);

Set the amplitude of the particle spin coordinates.

Modifies the xyz-spin coordinates of the particles such that:

$$
s = s \frac {\text { distribution }}{| s |} \tag {4.25}
$$

Typically, spin vectors need to have unit length and this can be set using: setspinsdist(set,”u”,1,0);

## 4.2.6.3 SetspinThetadist (2D spherical)

setspinthetadist(set,distribution);

Set polar angle (?) of the particle spin coordinates.

Modifies the xyz-spin coordinates of the particles such that:

$$
s _ {x} = \sin (\text { distribution }) s _ {x} / \left| s _ {x y} \right|
$$

$$
s _ {y} = \sin (\text { distribution }) s _ {y} / \left| s _ {x y} \right| \tag {4.26}
$$

$$
s _ {z} = \cos (\text { distribution })
$$

where $\left| s _ { x y } \right| = \sqrt { s _ { x } ^ { 2 } + s _ { y } ^ { 2 } } .$

The particle spin coordinates of the particles in the set are modified to create the specified distribution. The distribution is interpreted as a 2D spherical distribution. The azimuthal angle of the spin coordinates will not be affected. When both $\mathrm { \bf S } _ { x }$ and $\mathrm { s } _ { y }$ are initially zero, an angle of zero in the xy-plane is assumed.

## 4.2.6.4 SetspinXdist

setspinxdist(set,distribution);

Sets the distribution for the x-component of the spin vector.

Modifies ${ \bf S } _ { X }$ such that $\mathbf { \Delta } s _ { x _ { i } } = \mathbf { d i s t r i b u t i o n } _ { i }$

## 4.2.6.5 SetspinYdist

setspinydist(set,distribution);

Sets the distribution for the y-component of the spin vector.

Modifies $\mathrm { { S } } _ { y }$ such that $s _ { y _ { i } } = { \bf d i s t r i b u t i o n } _ { i }$

## 4.2.6.6 setspinZdist

setspinzdist(set,distribution);

Sets the distribution for the z-component of the spin vector.

Modifies $\mathrm { \bf S } _ { z }$ such that $\mathbf { \sigma } _ { S _ { z _ { i } } } = \mathbf { d i s t r i b u t i o n } _ { i }$ ，

## 4.3 Timestep and output control

This section contains the elements controlling the Runge-Kutta solver and output generation. Using accuracy, the calculation accuracy can be specified. The tout and screen keywords specify the time and position when output is written. The other elements can be used to have more control over the timestep mechanism or provide additional or diagnostic output.

4.3.1 Acceptance . .. 148  
4.3.2 Accuracy...... . 149  
4.3.3 dtmax ...... .. 150  
4.3.4 dtmaxt .. . 150  
4.3.5 dtmin .. .. 150  
4.3.6 dtstart . . 150  
4.3.7 Outputvalue .... . 150  
4.3.8 Pp .... .. 151  
4.3.9 safety... . 151  
4.3.10 Screen ..... . 151  
4.3.11 Snapshot ..... . 152  
4.3.12 Tcontinue. . 153  
4.3.13 time ..... . 153  
4.3.14 tmax .... .. 153  
4.3.15 Tout... . 153  
4.3.16 Writeelegant ..... . 154  
4.3.17 Writefloorplan . .. 154  
4.3.18 Writeset.. . 155  
4.3.19 Writesteps .. . 155

## 4.3.1 Acceptance

acceptance(ECS) ;

Write acceptance information to the GPT outputfile.

ECS All output is written relative to the Element Coordinate System specified here.

When beam-pipes and other obstacles are introduced in a GPT simulation not all particles necessarily make it through. To investigate which part of the initial phase space is (not) removed downstream the acceptance keyword can be used. Furthermore, this element can be very helpful in debugging GPT inputfiles when particles are lost by an unknown element. The following arrays are written to the GPT outputfile.

Particles that make it through:

```txt
OK_x_start x-position [m] where the particle is started
OK_y_start y-position [m] where the particle is started
OK_z_start z-position [m] where the particle is started
OK_Bx_start x-velocity/c when the particle is started
OK_By_start y-velocity/c when the particle is started
OK_Bz_start z-velocity/c when the particle is started
OK_G_start Lorentz factor when the particle is started
OK_t_start Simulation time [s] when the particle is started
```

Particles that are removed from the simulation:

```txt
NOK_x_start x-position [m] where the particle is started
NOK_y_start y-position [m] where the particle is started
NOK_z_start z-position [m] where the particle is started
NOK_Bx_start x-velocity/c when the particle is started
NOK_By_start y-velocity/c when the particle is started
NOK_Bz_start z-velocity/c when the particle is started
NOK_G_start Lorentz factor when the particle is started
NOK_t_start Simulation time [s] when the particle is started
```

```txt
NOK_x_end x-position [m] where the particle is removed
NOK_y_end y-position [m] where the particle is removed
NOK_z_end z-position [m] where the particle is removed
NOK_Bx_end x-velocity/c when the particle is removed
NOK_By_end y-velocity/c when the particle is removed
NOK_Bz_end z-velocity/c when the particle is removed
NOK_G_end Lorentz factor when the particle is removed
NOK_t_end Simulation time [s] when the particle is removed
```

A simple example is shown below: A rectangular beam is sent into a pipe.

1. # Start 1000 particles, square distribution in xy-space  
2. setparticles("beam",1000,me,qe,0.0) ;  
3. setxdist("beam","u",0,2) ;  
4. setydist("beam","u",0,2) ;  
5. setGdist("beam","u",200,0) ;  
6.  
7. # Beam pipe with R=0.75 m, between z=1 and z=2 m  
8. rmax("wcs","z",1.5, 0.75,1 ) ;  
9.  
10. # Acceptance output  
11. acceptance("wcs","I") ;  
12. tcontinue(4/c) ;

![](images/f757a357c0057603b8b0bd0ef473b6ca074ec812e8e16cdbc704bbce51587a80.jpg)

<details>
<summary>scatterplot</summary>

| OK_x_start | OK_y_start |
| ---------- | ---------- |
| -0.5       | 0.2        |
| -0.4       | 0.3        |
| -0.3       | 0.4        |
| -0.2       | 0.5        |
| -0.1       | 0.6        |
| 0.0        | 0.7        |
| 0.1        | 0.6        |
| 0.2        | 0.5        |
| 0.3        | 0.4        |
| 0.4        | 0.3        |
| 0.5        | 0.2        |
| 0.6        | 0.1        |
| 0.7        | 0.0        |
| 0.8        | -0.1       |
| 0.9        | -0.2       |
| 1.0        | -0.3       |
| 1.1        | -0.4       |
| 1.2        | -0.5       |
| 1.3        | -0.6       |
| 1.4        | -0.7       |
| 1.5        | -0.8       |
| 1.6        | -0.9       |
| 1.7        | -1.0       |
| 1.8        | -1.1       |
| 1.9        | -1.2       |
| 2.0        | -1.3       |
| 2.1        | -1.4       |
| 2.2        | -1.5       |
| 2.3        | -1.6       |
| 2.4        | -1.7       |
| 2.5        | -1.8       |
| 2.6        | -1.9       |
| 2.7        | -2.0       |
| 2.8        | -2.1       |
| 2.9        | -2.2       |
| 3.0        | -2.3       |
| 3.1        | -2.4       |
| 3.2        | -2.5       |
| 3.3        | -2.6       |
| 3.4        | -2.7       |
| 3.5        | -2.8       |
| 3.6        | -2.9       |
| 3.7        | -3.0       |
| 3.8        | -3.1       |
| 3.9        | -3.2       |
| 4.0        | -3.3       |
| 4.1        | -3.4       |
| 4.2        | -3.5       |
| 4.3        | -3.6       |
| 4.4        | -3.7       |
| 4.5        | -3.8       |
| 4.6        | -3.9       |
| 4.7        | -4.0       |
| 4.8        | -4.1       |
| 4.9        | -4.2       |
| 5.0        | -4.3       |
| 5.1        | -4.4       |
| 5.2        | -4.5       |
| 5.3        | -4.6       |
| 5.4        | -4.7       |
| 5.5        | -4.8       |
| 5.6        | -4.9       |
| 5.7        | -5.0       |
| 5.8        | -5.1       |
| 5.9        | -5.2       |
| 6.0        | -5.3       |
| 6.1        | -5.4       |
| 6.2        | -5.5       |
| 6.3        | -5.6       |
| 6.4        | -5.7       |
| 6.5        | -5.8       |
| 6.6        | -5.9       |
| 6.7        | -6.0       |
| 6.8        | -6.1       |
| 6.9        | -6.2       |
| 7.0        | -6.3       |
| 7.1        | -6.4       |
| 7.2        | -6.5       |
| 7.3        | -6.6       |
| 7.4        | -6.7       |
| 7.5        | -6.8       |
| 7.6        | -6.9       |
| 7.7        | -7.0       |
| 7.8        | -7.1       |
| 7.9        | -7.2       |
| 8.0        | -7.3       |
| 8.1        | -7.4       |
| 8.2        | -7.5       |
| 8.3        | -7.6       |
| 8.4        | -7.7       |
| 8.5        | -7.8       |
| 8.6        | -7.9       |
| 8.7        | -8.0       |
| 8.8        | -8.1       |
| 8.9        | -8.2       |
| 9.0        | -8.3       |
| 9.1        | -8.4       |
| 9.2        | -8.5       |
| 9.3        | -8.6       |
| 9.4        | -8.7       |
| 9.5        | -8.8       |
| 9.6        | -8.9       |
| 9.7        | -9.0       |
| 9.8        | -9.1       |
| 9.9        | -9.2       |
| 10.0       | -9.3       |
</details>

![](images/3e47a332c750b64928ec117086573b5617cf0eb356431ff7030ca9d580b9e904.jpg)

<details>
<summary>scatterplot</summary>

| NOK_x_start | NOK_y_start |
| ----------- | ----------- |
| -0.5        | 0.5         |
| 0.0         | 0.0         |
| 0.5         | -0.5        |
| 0.0         | 0.5         |
| -0.5        | -0.5        |
| 0.5         | 0.5         |
</details>

The accepted (left) and not accepted (right) part of the initial beam.

## 4.3.2 Accuracy

accuracy(GBacc,[xacc,[spinacc]]) ;

Specifies the calculation accuracy.

GBacc Negative base 10 logarithm of the simulation accuracy for γβ. Default 4.

xacc Negative base 10 logarithm for the simulation accuracy for position. Default 6.

spinacc Negative base 10 logarithm for the simulation accuracy for spin tracking. Default 3.

The simulation accuracy is calculated as follows:

$$
\Delta \gamma \beta_ {\mathrm{max}} = 1 0 ^ {- \mathrm{GBacc}}
$$

$$
\Delta x _ {\max} = 1 0 ^ {- \mathrm{xacc}} \tag {4.27}
$$

$$
\Delta \text { spin } _ {\max} = 1 0 ^ {- \text { spinacc }}
$$

The requested accuracy is the minimal accuracy per step. The final accuracy should be checked by increasing the accuracy and verifying that the result does not change significantly.

There is a separate spinacc parameter because scenerios exist with low spin accuracy whereas the precision for position and momentum is excellent. In that case it is essential to use the third option of accuracy to enfore smaller timesteps in regions where the spin-vectors change rapidly. This option can only be used when spin tracking is anabled on the command line.

For more information about accuracy and timesteps see section 1.8.

## 4.3.3 dtmax

dtmax=expression ;

Specifies the maximum timestep size.

expression Maximum timestep. If the automatic timestep mechanism suggests a timestep larger than dtmax, dtmax is used. dtmax can be used to avoid particles ‘jumping over’ small global elements. Default ∞.

## 4.3.4 dtmaxt

dtmaxt(tstart,tend,dtmax) ;

Enforce a maximum timestep within a specified interval.

tstart Start time.

tend End time.

dtmax Maximum timestep when tstart<t<tend

Forces the timesteps to remain less than dtmax when the simulation time is within tstart and tend. This element should only be used when the adaptive stepsize control mechanism doesn’t perform satisfactory.

Example: 100 timesteps are enforced between 85 and 95 ns.

1. startpar( "wcs","I", 0,0,0, 0,0,0.5 ) ;  
2. tout( 0, 100e-9, 20e-9 ) ;  
3. dtmaxt( 85e-9, 95e-9, 0.1e-9 ) ;

## 4.3.5 dtmin

dtmin=expression ;

Specifies the minimum timestep size.

expression Minimum timestep. If the automatic timestep mechanism suggests a timestep smaller than dtmin, dtmin is used. Please note that in this case the required accuracy cannot be guaranteed. Before using dtmin consider lowering your accuracy. Default 0.

## 4.3.6 dtstart

dtstart=expression ;

Specifies the initial timestep.

expression This is the initial value for h as described in section 1.8. Subsequent values for h are calculated automatically. Default: Twice the separation between the initial two particles, or ? ⋅ 10−3 if all particles are started simultaneously.

## 4.3.7 Outputvalue

outputvalue(name,expr) ;

Writes a value in the outputfile.

name Name of the value as it will be written in the outputfile.

expr Value to be written in the outputfile. Any expression can be entered.

Example:

1. w = 240e6 ;  
2. outputvalue("freq", 2\*pi\*w) ;

## 4.3.8 Pp

pp(param1,param2,...) ;

Print parameters for diagnostic purposes.

This line instructs GPT to print the values of the parameters to stderr. Checking the results of intermediate calculations in an inputfile is a useful debug aid.

## 4.3.9 safety

safety=expression ;

Specifies the safety parameter.

expression The safety parameter S as described in section 1.8. Default 0.85.

Reducing the safety parameter can save a small amount of CPU time when tracking particle trajectories through fast changing fields.

## 4.3.10 Screen

screen(ECS,[pos],[Options]) ;

screen(ECS,from,to,step,[Options]) ;

Writes particle coordinates when the particles pass through a nondestructive screen to the outputfile.

ECS Element Coordinate System of the screen. Using the ECS, the screen(s) can be located anywhere in space with any orientation.

pos The screen is positioned at z=pos with respect to the specified ECS. If pos is not given, the screen is located at the z=0 plane of the given ECS.

from,to,step The screens are positioned at z=from+Nstep if fromtto, where N[0,1,2,...].

The screen command can be used to record particle positions, crossing time, and momenta when particles cross a given plane in 3D-space. Screens are non-destructive, and there is no built-in limit to the number of possible screens. Optional parameters are given in Table 4-F.

Table 4-F: Optional screen parameters

<table><tr><td>Parameter</td><td>Value</td><td>Description</td></tr><tr><td>&quot;GroupName&quot;</td><td>&quot;Name&quot;</td><td>Label output as given Name instead of pos.</td></tr><tr><td>&quot;NoTcontinue&quot;</td><td></td><td>Do not enforce the simulation to continue when there are particles upstream this screen.</td></tr><tr><td>&quot;OutputCCS&quot;</td><td>CCSname</td><td>Write output coordinates in given CCS instead of the default ECS.</td></tr></table>

The typical use to position a screen at for example the z=5 meter plane is:

screen("wcs","I", 5) ;

whereas as series of screens between 4 and 5 meter at 0.1 meter intervals can be specified as:

screen("wcs","I", 4,5,0.1) ;

The particle coordinates written in the outputfile are listed in Table 4-G where the default output coordinate system of the screen command is its ECS. This implies that in the first example above, the z-coordinate of all particles will be 5 meters. However, the exact same screen location could have been specified as screen("wcs","z",3, 2) because a pos (offset) of 2 meters on top of a coordinate system that is shifted in the z-direction by 3 meters is the exact same plane in 3D space. However, in that case the output z-coordinates will all be 2 meters instead of the arguably more intuitive 5 meters. To avoid confusion, we recommend using an "I" (identity) transform for all simple cases where the screens are only shifted in z. For more complicated cases, the "OutputCCS" option can be used to write particle coordinates with respect to any named coordinate system. For example:

screen("wcs","z",3, 2, "OutputCCS","wcs") ;

is an ingenious way to write screen("wcs","I",5)

Screens can be shifted, rotated, or both using the ECS specification described in section 1.4.2. Analogously to beamline components, screens follow the rules of Custom Coordinate Systems (CCS) described in section 1.4.3.

This implies that screens positioned relative to a CCS will only record particles that travel on that same CCS. Particles in rings can 'hit' the same screen several times and in that case multiple recordings of the same particle, albeit with different t, will be present in the outputfile.

Screens force the GPT simulation to continue when there are particles upstream a screen with the underlying idea that these particles will eventually cross the screen. That however is problematic when one or more particles continue to go in the negative z-direction. In most cases the best solution is to remove such particles using for example the Rmax and Zminmax elements. If that is undesired, the "NoTcontinue" option, typically used in combination with a separate tcontinue statement, can be used to completely switch off continuation detection. That is for example a valid strategy when a number of off-phase particles continue to go back-and-forth between a series of rf-cavities.

For every screen a separate group in the GPT outputfile, named position with value pos is created. Dedicated screens can be labeled using the "GroupName" option, for example

screen("wcs","zY",zsample,10/deg, GroupName","Sample") ;

will add a screen for a sample that is rotated 10 degrees along the y-axis, in a group named position=Sample (instead of position=0). Please note that the particle coordinates are written in the rotated ECS, ‘measuring’ how the sample will be illuminated. If the latter is undesired, adding "OutputCCS","wcs" would be useful.

When positioning multiple screens, the GDFA program can group by position to create plots of beam parameters as function of z-position.

Table 4-G: Coordinates in the position group written by the screen element.

<table><tr><td>ID</td><td>Particle identification numbers.</td></tr><tr><td>x,y,z</td><td>Positions of the particles.</td></tr><tr><td>rxy</td><td>Particle distances from the z-axis.</td></tr><tr><td>Bx,By,Bz</td><td>Velocities of the particles normalized to the speed of light.</td></tr><tr><td>G</td><td>Lorentz factors of the particles.</td></tr><tr><td>t</td><td>Time when the particles pass the screen.</td></tr></table>

The equation for the screen is:

$$
\mathbf {M} _ {\mathrm{EW}} ^ {- 1} \left(\mathbf {r} _ {\mathrm{wcs}} - \mathbf {o}\right) \cdot \hat {\mathbf {z}} = 0 \tag {4.28}
$$

where

$$
\mathbf {o} = \mathbf {o} _ {\mathrm{EW}} + \mathbf {p o s} \mathbf {M} _ {\mathrm{CW}} \cdot \hat {\mathbf {z}} \tag {4.29}
$$

Output coordinates are calculated via 5th order polynomial interpolation between two consecutive timesteps, where the interpolation error is always below or equal to the tracking error. Screens are slower and consume more resources compared to snapshots because screens need to buffer particle coordinates and involve complex interpolations.

## 4.3.11 Snapshot

snapshot(time,[CCSname]) ;

snapshot(from,to,step,[CCSname]) ;

Writes the coordinates of the particles at the given simulation time to the outputfile.

time Simulation time when the coordinates of the particles are to be written in the outputfile.

from,to,step The coordinates of the particles are to be written in the outputfile at t=from+Nstep if from  t  to, where N[0,1,2,...].

CCSname The name of the CCS relative to which the coordinates of the particles are to be written. If not specified, WCS is assumed.

The coordinates of the particles are written in the outputfile when the simulation time is the specified time. When from to step is specified, output is written periodically.

For every time output a separate group in the outputfile, named time with value time, is created containing the following coordinates:

Table 4-H: Coordinates in the time group written by the tout element.

<table><tr><td>ID</td><td>Particle identification numbers.</td></tr><tr><td>x,y,z</td><td>Positions of the particles.</td></tr><tr><td>rxy</td><td>Particle distances from the z-axis.</td></tr><tr><td>Bx,By,Bz</td><td>Velocities of the particles normalized to the speed of light.</td></tr><tr><td>G</td><td>Lorentz factors of the particles.</td></tr></table>

The automatic timestep algorithm is not affected by the snapshots. This allows the ODE solver to take the largest possible step, given the current accuracy setting, making snapshots the fastest output mechanism. Please see the tout keyword when the electromagnetic fiels output is required.

## 4.3.12 Tcontinue

tcontinue(t) ;

Continue the simulation till the specified time

t Minimum simulation time [s].

Normally, GPT stops execution after the last tout or screen. To overrule this behavior, the tcontinue element forces GPT to continue until the specified time t. This element is useful when solving additional differential equations with custom output routines. When scattering statistics are to be obtained it is typically used with all tout statements removed.

Stopping GPT takes precedence over tcontinue. In other words, when an element actively signals to stop GPT, the simulation will always be stopped.

## 4.3.13 time

time=expression ;

Specifies the simulation starting time.

expression Starting time of the simulation. Default: Release time of first particles to be started.

Usually used to continue a simulation using a different inputfile. See setfile for more documentation.

## 4.3.14 tmax

tmax=expression ;

Forces the simulation to stop at the specified simulation time.

expression Maximum simulation time [s]. Default: ∞.

A GPT simulation typically continues to run until all particles pass all screens. However, when particles go back due to for example a decelerating rf-phase, they never hit the last screen. This potentially results in a simulation that continues to run forever. Ideally this situation is prevented by removing all backstreaming particles with for example zminmax and rmax. A very effective alternative is setting a maximum simulation time with tmax.

Please note that tmax does not set the maximum CPU time.

## 4.3.15 Tout

tout(time,[CCSname]) ;

tout(from,to,step,[CCSname]) ;

Writes the electromagnetic fields at the position of all particle coordinates at the given simulation time to the GPT outputfile.

time Simulation time when the coordinates of the particles are to be written in the outputfile.

from,to,step The coordinates of the particles are to be written in the outputfile at t=from+Nstep if from  t  to, where N[0,1,2,...].

CCSname The name of the CCS relative to which the coordinates of the particles are to be written. If not specified, WCS is assumed.

The coordinates of the particles are written in the outputfile when the simulation time is the specified time. When from to step is specified, output is written periodically.

For every time output a separate group in the outputfile, named time with value time, is created containing the following coordinates:

Table 4-I: Coordinates in the time group written by the tout element.

<table><tr><td>ID</td><td>Particle identification numbers.</td></tr><tr><td>x,y,z</td><td>Positions of the particles.</td></tr><tr><td>rxy</td><td>Particle distances from the z-axis.</td></tr><tr><td>Bx,By,Bz</td><td>Velocities of the particles normalized to the speed of light.</td></tr><tr><td>G</td><td>Lorentz factors of the particles.</td></tr><tr><td>fEx,fEy,fEz</td><td>Electric fields at particle positions.</td></tr><tr><td>fBx,fBy,fBz</td><td>Magnetic fields at particle positions.</td></tr></table>

To obtain field information, the automatic timestep algorithm generates its timesteps in such a way that the particle coordinates are calculated at exactly the requested time. This slows down the ODE solver. If electromagnetic field information is not required, please use the snapshot keyword.

## 4.3.16 Writeelegant

writeelegant() ;

Adds additional information to GPT screen output such that it can be used 1:1 as an Elegant inputfile

Adding this line to the GPT inputfile instructs GPT to write additional information to the GPT outputfile for all screens. More specifically, the following data is written:

```txt
xp Vector given by GBx/GBz
yp Vector given by GBy/GBz
p Vector given by sqrt(G²-1)
Particles Number of particles
pCentral Average of p
Charge Total charge
```

where GBx, GBy, GBz and G and the normalized momenta and the Lorentz factor respectively.

To use the written GDF output as Elegant inputfile, it still has to be converted to SDDS format using the GDF2SDDS program using:

```batch
gdf2sdds -o output.sdds output.gdf
```

## 4.3.17 Writefloorplan

writefloorplan(filename) ;

Writes all center coordinates and orientations of all beamline components to a file.

filename Name of the file to write information to [gdf].

This elements writes positional information of all coordinate systems and all beamline components defined in the GPT inputfile to the speficified filename. Both the center coordinates and the orientation are transformed back to World Coordinate System (WCS) to ease comparison with CAD programs and other simulations codes. Despite the name writefloorplan, the element does not project 3D information onto a 2D plane.

The specified filename is written in gdf format and has the following structure:

For the built-in WCS and for each CCS a separate group is created with the name of the Coordinate System. Each group contains the positional information of the Coordinate System itself, the positional information of all local elements and the positional information of all global elements. The encoding is as follows:

type Flag to indicate the type of information:

0: CCS definition  
1: Local element  
2: Global element

xcenter, ycenter, zcenter Center position, measured in WCS [m,m,m]

xx, xy, xz Normalized direction of the x-axis, measured in WCS []

```txt
yx, yy, yz Normalized Direction of the y-axis, measured in WCS []
zx, zy, zz Normalized Direction of the z-axis, measured in WCS []
```

Modeling large accelerator facilities with many bend magnets is possible in GPT using Custom Coordinate Systems. These additional coordinate systems ease the positioning of downstream beamline components, while simultaneously providing a performance increase. However, especially when many coordinate systems are all defined relative to each other, it can be challenging to figure out where beamline components are positioned relative to World Coordinate System (WCS). This writefloorplan element can be used to debug such situations by cross-checking the WCS coordinates with CAD drawings or other simulations codes.

If desired, the output of writefloorplan can be converted to ASCII using the GDF2A program GDF2A –w 16 –o filename.txt filename.gdf

## 4.3.18 Writeset

writeset(set,filename,[arrays,...]) ;

Writes initial particle distribution to file for debugging purposes.

```txt
set Name of the particle set.
filename Name of the file to write initial particle distribution to [gdf].
arrays Selected coordinates to write, see below.
```

This element writes the initial particle coordinates of the given set to the specified filename. Its main use is to inspect the result of a sequence of set..dist elements. Without the arrays parameter, the columns marked as default in Table 4-J are written. If one or more arrays are specified, only the specified arrays will be outputted. Consequently, writeset("beam","beam.gdf","x","y","z","x’","y’") only writes the positions and the launch angles of the set named beam to the file beam.gdf. This file can be opened in for example GPTwin for further inspection.

Table 4-J: Output columns of writeset

<table><tr><td>Default</td><td>Name</td><td>Description</td></tr><tr><td>√</td><td>&quot;x&quot;</td><td>Particle x-coordinates [m]</td></tr><tr><td>√</td><td>&quot;y&quot;</td><td>Particle y-coordinates [m]</td></tr><tr><td>√</td><td>&quot;z&quot;</td><td>Particle z-coordinates [m]</td></tr><tr><td>√</td><td>&quot;rxy&quot;</td><td>Particle distance to z-axis:  $r_{xy} = \sqrt{x^2 + y^2}$ .</td></tr><tr><td>√</td><td>&quot;Bx&quot;</td><td>Particle normalized x-velocity:  $v_x/c$ .</td></tr><tr><td>√</td><td>&quot;By&quot;</td><td>Particle normalized y-velocity:  $v_y/c$ .</td></tr><tr><td>√</td><td>&quot;Bz&quot;</td><td>Particle normalized z-velocity:  $v_z/c$ .</td></tr><tr><td>√</td><td>&quot;m&quot;</td><td>Mass of the elementary particles this macro-particle represents.</td></tr><tr><td>√</td><td>&quot;q&quot;</td><td>Charge of the elementary particles this macro-particle represents.</td></tr><tr><td>√</td><td>&quot;nmacro&quot;</td><td>Number of elementary particles this macro-particle represents.</td></tr><tr><td>√</td><td>&quot;rmacro&quot;</td><td>Typical radius of this macro-particle.</td></tr><tr><td>√</td><td>&quot;t&quot;</td><td>Release time of the particle [s].</td></tr><tr><td>√</td><td>&quot;G&quot;</td><td>Particle Lorentz factor:  $\gamma = 1/\sqrt{\beta_x^2 + \beta_y^2 + \beta_z^2}$ .</td></tr><tr><td></td><td>&quot;GBx&quot;</td><td>Particle normalized x-momentum:  $p_x/mc$ .</td></tr><tr><td></td><td>&quot;GBy&quot;</td><td>Particle normalized y-momentum:  $p_y/mc$ .</td></tr><tr><td></td><td>&quot;GBz&quot;</td><td>Particle normalized z-momentum:  $p_z/mc$ .</td></tr><tr><td></td><td>&quot;x&#x27; &quot;</td><td>Particle launch angle in zx-plane [rad]:  $x' = atan(\beta_x/\beta_z)$ .</td></tr><tr><td></td><td>&quot;y&#x27; &quot;</td><td>Particle launch angle in zy-plane [rad]:  $y' = atan(\beta_y/\beta_z)$ .</td></tr></table>

## 4.3.19 Writesteps

writesteps([filename.gdf])

Write timestep information to the outputfile for performance debugging

filename.gdf Optional external filename for output

The writesteps command stores all timestep information of the entire simulation to either the usual GPT outputfile or in the specified outputfile.gdf. The following information is recorded:

<table><tr><td>t</td><td>Simulation time [s].</td></tr><tr><td>dt</td><td>Timestep taken [s].</td></tr><tr><td>fail</td><td>Number of failed steps at t.</td></tr><tr><td>avgx</td><td>Average x-coordinate [m] of all particles at t.</td></tr><tr><td>avgy</td><td>Average y-coordinate [m] of all particles at t.</td></tr><tr><td>avgz</td><td>Average z-coordinate [m] of all particles at t.</td></tr></table>

The automatic stepsize algorithm in GPT does not aim for the highest possible accuracy. It aims for the largest allowed stepsize. The algorithm that dynamically adjusts the stepsizes for each beamline component is written such that once in a while a timestep fails. This is by design because recovering from a few failures once in a while gives far better overall performance than ‘playing it safe’. After a timestep fails the dynamic timestep algorithm estimates the best size of a smaller timestep based on the assumption that the fields are differentiable to 5th order. And this is where performance can suffer dramatically. Even small discontinuities in the fields, such as a beamline component with a fringe-field that is cut too soon can cause many failed steps.

To show where CPU time is spent during the simulation, one can make various plots of the output of writesteps. A good starting point is observing if the fail rate is at or below about 4 everywhere. This value is a arguably arbitrary, but in our experience discontinuous fields give very high fail rates and are easily detectable. Plotting avgx,avgy,avgz at high fail counts gives an immediate indication where performance can be improved. Often it is simple changes, such as extending the fringes a bit further, that make dramatic differences in performance.

## 4.4 Accelerating structures

This section contains the build-in accelerating structures with time-varying electromagnetic fields. Please note that only the TE110gauss and TMx10gauss elements have proper transverse fringe fields for the entrance and exit fields. If these models can not be applied, and if transverse fringes are required, please see the fieldmaps section 4.7.

4.4.1 TE011cylcavity.. . 157

4.4.2 TE011gauss . . 157

4.4.3 TE110gauss ..... .. 158

4.4.4 TErectcavity ...... .. 158

4.4.5 TM010cylcavity . . 159

4.4.6 TM110gauss ... . 159

4.4.7 TM110cylcavity ..... . 159

4.4.8 TM010gauss . . 160

4.4.9 TMrectcavity .. . 160

4.4.10 Trwcell.. . 161

4.4.11 Trwlinac.. . 161

4.4.12 Trwlinbm .... . 163

## 4.4.1 TE011cylcavity

TE011cylcavity(ECS,L,R,A,phi) ;

Cylindrically symmetric pillbox cavity in TE011 mode.

ECS Element coordinate system.

L Total cavity length in z direction [m].

R Radius of the cavity [m].

A Multiplication factor for all fields [T].

phi Phase factor: φ in radians.

The fields are calculated by [7]:

$$
B _ {z} = \mathbf {A} J _ {0} \left(x _ {1 1} \frac {r}{\mathbf {R}}\right) \cos \left(\frac {\pi z}{\mathbf {L}}\right) \sin (\omega_ {0 1 1} t + \boldsymbol {\varphi})
$$

$$
B _ {r} = \mathbf {A} \frac {\pi \mathbf {R}}{x _ {1 1} \mathbf {L}} J _ {1} \left(x _ {1 1} \frac {r}{\mathbf {R}}\right) \sin \left(\frac {\pi z}{\mathbf {L}}\right) \sin (\omega_ {0 1 1} t + \boldsymbol {\varphi}) \tag {4.30}
$$

$$
\mathrm{E} _ {\varphi} = \mathbf {A} \frac {\textbf {R} \omega_ {0 1 1}}{x _ {1 1}} \mathrm{J} _ {1} \left(x _ {1 1} \frac {r}{\textbf {R}}\right) \cos \left(\frac {\pi z}{\textbf {L}}\right) \sin (\omega_ {0 1 1} t + \boldsymbol {\varphi})
$$

where -L<2 z<L and where x11≈3.8317 is the first zero of J1. The resonance frequency is given by:

$$
\omega_ {0 1 1} = c \sqrt {\frac {\pi^ {2}}{\mathbf {L} ^ {2}} + \frac {x _ {1 1} ^ {2}}{\mathbf {R} ^ {2}}} \tag {4.31}
$$

where c is the speed of light. Please note that this element does not model fringe fields. To model a cavity with fringe fields, please use the TE011gauss element.

## 4.4.2 TE011gauss

TE110gauss(ECS,A,sigma,phi,omega) ;

Cylindrically symmetric rf cavity in $\mathrm { T E } _ { 0 1 1 }$ mode with Gaussion on-axis $B _ { z }$ field profile.

ECS Element coordinate system.

A Maximum amplitude [T]

sigma Width of the Gaussian profile [m]

phi Phase offset [rad]

omega Angular frequency [rad/s]

This element models a standing wave rf cavity in TE011 mode. The on-axis longitudinal magnetic profile is assumed to be Gaussian with maximum amplitude A and width sigma:

$$
B _ {z} (z) = \mathbf {A} \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \cos (\omega t + \varphi) \tag {4.32}
$$

The off-axis fields are derived from a $5 ^ { \mathrm { t h } }$ order expansion. Consequently, this element can only be used for particles relatively close to the z-axis.

## 4.4.3 TE110gauss

TE110gauss(ECS,A,sigma,phi,omega) ;

Cylindrically symmetric rf cavity in $\mathrm { T E } _ { 1 1 0 }$ mode with Gaussion on-axis $E _ { \mathrm { x } }$ field profile.

ECS Element coordinate system.

A Maximum amplitude [V/m]

sigma Width of the Gaussian profile [m]

phi Phase offset [rad]

omega Angular frequency [rad/s]

This element models a standing wave rf cavity in TE110 mode. The on-axis deflection profile is assumed to be Gaussian with maximum amplitude A and width sigma:

$$
E _ {x} (z) = \mathbf {A} \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \cos (\omega t + \varphi) \tag {4.33}
$$

The off-axis fields are derived from a $5 ^ { \mathrm { t h } }$ order expansion. Consequently, this element can only be used for particles relatively close to the z-axis.

## 4.4.4 TErectcavity

TErectcavity(ECS,a,b,L,m,n,p,const,phi);

Rectangular $\mathrm { T E } _ { \mathrm { m n p } }$ mode resonant cavity.

ECS Element coordinate system.

a Total cavity length in x-direction [m].

b Total cavity length in y-direction [m].

L Total cavity length in z-direction [m].

m Mode index in x-direction.

n Mode index in y-direction.

p Mode index in z-direction.

Bo Multiplication factor for all fields.

phi Phase factor: φ in radians.

The fields generated by this element are given by [7]:

$$
\mathbf {B} = \mathbf {B} _ {0} \left( \begin{array}{c} - \frac {1}{k _ {c} ^ {2}} \frac {\textbf {m} \pi}{\textbf {a}} \frac {\textbf {p} \pi}{\textbf {L}} \sin \left(\frac {\textbf {m} \pi x}{\textbf {a}}\right) \cos \left(\frac {\textbf {n} \pi y}{\textbf {b}}\right) \cos \left(\frac {\textbf {p} \pi z}{\textbf {L}}\right) \\ - \frac {1}{k _ {c} ^ {2}} \frac {\textbf {n} \pi}{\textbf {b}} \frac {\textbf {p} \pi}{\textbf {L}} \cos \left(\frac {\textbf {m} \pi x}{\textbf {a}}\right) \sin \left(\frac {\textbf {n} \pi y}{\textbf {b}}\right) \cos \left(\frac {\textbf {p} \pi z}{\textbf {L}}\right) \\ \cos \left(\frac {\textbf {m} \pi x}{\textbf {a}}\right) \cos \left(\frac {\textbf {n} \pi y}{\textbf {b}}\right) \sin \left(\frac {\textbf {p} \pi z}{\textbf {L}}\right) \end{array} \right) \sin (\omega t + \varphi)
$$

$$
\mathbf {E} = \mathbf {B} _ {0} \frac {\omega}{k _ {c} ^ {2}} \left( \begin{array}{c} \frac {\mathbf {n} \pi}{\mathbf {b}} \cos \left(\frac {\mathbf {m} \pi x}{\mathbf {a}}\right) \sin \left(\frac {\mathbf {n} \pi y}{\mathbf {b}}\right) \sin \left(\frac {\mathbf {p} \pi z}{\mathbf {L}}\right) \\ - \frac {\mathbf {m} \pi}{\mathbf {a}} \sin \left(\frac {\mathbf {m} \pi x}{\mathbf {a}}\right) \cos \left(\frac {\mathbf {n} \pi y}{\mathbf {b}}\right) \sin \left(\frac {\mathbf {p} \pi z}{\mathbf {L}}\right) \\ 0 \end{array} \right) \cos (\omega t + \varphi) \tag {4.34}
$$

where

$$
k _ {c} ^ {2} = \left(\frac {\mathbf {m} \pi}{\mathbf {a}}\right) ^ {2} + \left(\frac {\mathbf {n} \pi}{\mathbf {b}}\right) ^ {2}
$$

$$
\beta = \sqrt {\left(\frac {2 \pi}{\lambda}\right) ^ {2} - k _ {c} ^ {2}} = \frac {\mathbf {p} \pi}{\mathbf {L}} \tag {4.35}
$$

$$
k = \frac {2 \pi}{\lambda} = \sqrt {\left(\frac {\mathbf {m} \pi}{\mathbf {a}}\right) ^ {2} + \left(\frac {\mathbf {n} \pi}{\mathbf {b}}\right) ^ {2} + \left(\frac {\mathbf {p} \pi}{\mathbf {L}}\right) ^ {2}} = \frac {\omega}{c}
$$

## 4.4.5 TM010cylcavity

TM010cylcavity(ECS,L,R,A,phi) ;

Cylindrically symmetric pillbox cavity in $\mathrm { T M } _ { 0 1 0 }$ mode.

<table><tr><td>ECS</td><td>Element coordinate system.</td></tr><tr><td>L</td><td>Total cavity length in z direction [m].</td></tr><tr><td>R</td><td>Radius of the cavity.</td></tr><tr><td>A</td><td>Multiplication factor for all fields [V/m].</td></tr><tr><td>phi</td><td>Phase factor:  $\varphi$  in radians.</td></tr></table>

The fields are calculated by [7]:

$$
E _ {z} = \mathbf {A} J _ {0} \left(x _ {0 1} \frac {r}{\mathbf {R}}\right) \sin (\omega_ {0 1 0} t + \varphi)
$$

$$
B _ {\varphi} = \mathbf {A} J _ {1} \left(x _ {0 1} \frac {r}{\mathbf {R}}\right) \cos (\omega_ {0 1 0} t + \varphi) / c \tag {4.36}
$$

where c is the speed of light, x01≈2.4048 is the first zero of $\mathrm { \dot { ~ } J _ { 0 } }$ and the resonance frequency is

$$
\omega_ {0 1 0} = k c = \frac {x _ {0 1}}{\mathbf {R}} c \tag {4.37}
$$

Please note that this element does not model fringe fields and consequently can only be used to study longitudinal dynamics. To model a cavity with fringe fields, please use TM010gauss or for example map1D\_TM or map25D\_TM.

## 4.4.6 TM110gauss

TM110gauss(ECS,A,sigma,phi,omega) ;

Cylindrically symmetric rf cavity in $\mathrm { T M } _ { 0 1 0 }$ mode with Gaussion on-axis field profile.

<table><tr><td>ECS</td><td>Element coordinate system.</td></tr><tr><td>A</td><td>Maximum amplitude [T]</td></tr><tr><td>sigma</td><td>With of the Gaussian profile [m]</td></tr><tr><td>phi</td><td>Phase offset [rad]</td></tr><tr><td>omega</td><td>Angular frequency [rad/s]</td></tr></table>

This element models a standing wave rf cavity in TM110 mode. The on-axis acceleration profile is assumed to be Gaussian with maximum amplitude A and width sigma:

$$
B _ {y} (z) = \mathbf {A} \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \cos (\omega t + \varphi) \tag {4.38}
$$

The off-axis fields are derived from a $5 ^ { \mathrm { t h } }$ order expansion. Consequently, this element can only be used for particles relatively close to the z-axis.

## 4.4.7 TM110cylcavity

TM110cylcavity(ECS,L,R,A,phi) ;

Cylindrically symmetric pillbox cavity in $\mathrm { T M } _ { 1 1 0 }$ mode.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>L</td><td>Total cavity length in z direction [m].</td></tr><tr><td>R</td><td>Outer radius of the cavity.</td></tr><tr><td>A</td><td>Multiplication factor for all fields.</td></tr><tr><td>phi</td><td>Phase factor in radians.</td></tr></table>

The electromagnetic fields of this element are in cylindrical coordinates $( r , \varphi )$ given by:

$$
E _ {z} = \mathbf {A} J _ {1} \left(\frac {x _ {1 1 0} r}{\mathbf {R}}\right) \cos (\varphi) \sin (\omega_ {1 1 0} t + \mathbf {p h i})
$$

$$
B _ {r} = - \mathbf {A} \frac {\mathrm{J} _ {1} \left(\frac {x _ {1 1 0} r}{\mathbf {R}}\right)}{\omega_ {1 1 0} r} \sin (\varphi) \cos \left(\omega_ {1 1 0} t + \mathbf {p h i}\right) \tag {4.39}
$$

$$
B _ {\varphi} = - \mathbf {A} \frac {x _ {1 1 0} \mathrm{J} _ {0} \left(\frac {x _ {1 1 0} r}{\mathbf {R}}\right) / \mathbf {R} - \mathrm{J} _ {1} \left(\frac {x _ {1 1 0} r}{\mathbf {R}}\right) / r}{\omega_ {1 1 0}} \cos (\varphi) \sin (\omega_ {1 1 0} t + \mathbf {p h i})
$$

where $x _ { 1 1 0 } \approx 3 . 8 3 1 7$ is the first zero of $\mathrm { \dot { J } _ { l } }$ and $\omega _ { 1 1 0 } = c { \boldsymbol { \cdot } } x _ { 1 1 0 } / \mathbf { R }$ with c the speed of light. To avoid the singularities at $r = 0 _ { ; }$ , the following Taylor expansion of the fields is used for all $r < 1 0 ^ { - 6 }$ :

$$
E _ {z} = \frac {x ^ {\prime}}{2} \sin (\omega_ {1 1 0} t + \mathbf {p h i})
$$

$$
B _ {x} = - \frac {x ^ {\prime} y ^ {\prime}}{8 c} \cos (\omega_ {1 1 0} t + \mathbf {p h i}) \tag {4.40}
$$

$$
B _ {y} = - \frac {x ^ {\prime 2} (y ^ {\prime 2} - 1 2) - 4 (y ^ {\prime 2} - 8)}{6 4 c} \cos (\omega_ {1 1 0} t + \mathbf {p h i})
$$

where $x ^ { \prime } = x _ { 1 1 0 } x / \mathbf { R }$ and $y ^ { \prime } = x _ { 1 1 0 } y / \mathbf { R }$ are the dimensionless position variables.

Example: Idealized cylindrically symmetric 1 mT, 5 cm, 3 Ghz TM110 cavity at z=10 cm.

1. freq=2998e6 ; # European 3 GHz  
2. x110=3.8317 ; # First zero of J1  
3. R =c\*x110 / (2\*pi\*freq) ; # Calculate Radius based on frequency  
4. Bmax=1e-3 ; # Maximum field: 1 mT  
5. TM110cylcavity("wcs", "z",0.1, 0.05,R,2\*c\*Bmax,phi) ;

## 4.4.8 TM010gauss

TM010gauss(ECS,A,sigma,phi,omega) ;

Standing wave cylindrically symmetric TM010 cavity with Gaussian acceleration profile

ECS Element coordinate system

A Maximum amplitude [V/m]

sigma With of the Gaussian profile [m]

phi Phase offset [rad]

omega Angular frequency [rad/s]

This element models a standing wave rf cavity in TM010 mode. The on-axis acceleration profile is assumed to be Gaussian with maximum amplitude A and width sigma:

$$
E _ {z} (z) = \mathbf {A} \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \cos (\omega t + \varphi) \tag {4.41}
$$

The off-axis fields are derived from a $5 ^ { \mathrm { t h } }$ order expansion. Consequently, this element can only be used for particles relatively close to the z-axis.

A particle traversing this cavity with constant velocity v=z/t encounters an integrated field Δ? given by:

$$
\Delta V = \int_ {- \infty} ^ {\infty} E _ {z} (z) d z = \int_ {- \infty} ^ {\infty} \mathbf {A} \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \cos \left(\omega \frac {z}{v} + \varphi\right) d z = \mathbf {A} \sigma \sqrt {2 \pi} \exp \left(- \frac {\omega^ {2} \sigma^ {2}}{2 v ^ {2}}\right) \cos (\varphi) \tag {4.42}
$$

where ? specifies the phase relative to maximum acceleration.

## 4.4.9 TMrectcavity

TMrectcavity(ECS,a,b,L,m,n,p,const,phi);

Rectangular $\mathrm { T M } _ { \mathrm { m n p } }$ mode resonant cavity.

<table><tr><td>ECS</td><td>Element coordinate system.</td></tr><tr><td>a</td><td>Total cavity length in x-direction [m].</td></tr><tr><td>b</td><td>Total cavity length in y-direction [m].</td></tr><tr><td>L</td><td>Total cavity length in z-direction [m].</td></tr><tr><td>m</td><td>Mode index in x-direction.</td></tr><tr><td>n</td><td>Mode index in y-direction.</td></tr><tr><td>p</td><td>Mode index in z-direction.</td></tr><tr><td>Eo</td><td>Multiplication factor for all fields.</td></tr><tr><td>phi</td><td>Phase factor: φ in radians.</td></tr></table>

The fields generated by this element are given by [7]:

$$
\mathbf {E} = \mathbf {E} _ {0} \left( \begin{array}{c} - \frac {1}{k _ {c} ^ {2}} \frac {\textbf {m} \pi}{\textbf {a}} \frac {\textbf {p} \pi}{\textbf {L}} \cos \left(\frac {\textbf {m} \pi x}{\textbf {a}}\right) \sin \left(\frac {\textbf {n} \pi y}{\textbf {b}}\right) \sin \left(\frac {\textbf {p} \pi z}{\textbf {L}}\right) \\ - \frac {1}{k _ {c} ^ {2}} \frac {\textbf {n} \pi}{\textbf {b}} \frac {\textbf {p} \pi}{\textbf {L}} \sin \left(\frac {\textbf {m} \pi x}{\textbf {a}}\right) \cos \left(\frac {\textbf {n} \pi y}{\textbf {b}}\right) \sin \left(\frac {\textbf {p} \pi z}{\textbf {L}}\right) \\ \sin \left(\frac {\textbf {m} \pi x}{\textbf {a}}\right) \sin \left(\frac {\textbf {n} \pi y}{\textbf {b}}\right) \cos \left(\frac {\textbf {p} \pi z}{\textbf {L}}\right) \end{array} \right) \sin (\omega t + \varphi)
$$

$$
\mathbf {B} = \mathbf {E} _ {0} \frac {\omega}{c ^ {2}} \left( \begin{array}{c} \frac {1}{k _ {c} ^ {2}} \frac {\mathbf {n} \pi}{\mathbf {b}} \sin \left(\frac {\mathbf {m} \pi x}{\mathbf {a}}\right) \cos \left(\frac {\mathbf {n} \pi y}{\mathbf {b}}\right) \cos \left(\frac {\mathbf {p} \pi z}{\mathbf {L}}\right) \\ - \frac {1}{k _ {c} ^ {2}} \frac {\mathbf {m} \pi}{\mathbf {a}} \cos \left(\frac {\mathbf {m} \pi x}{\mathbf {a}}\right) \sin \left(\frac {\mathbf {n} \pi y}{\mathbf {b}}\right) \cos \left(\frac {\mathbf {p} \pi z}{\mathbf {L}}\right) \\ 0 \end{array} \right) \cos (\omega t + \varphi) \tag {4.43}
$$

where

$$
\begin{array}{l} k _ {c} ^ {2} = \left(\frac {\mathbf {m} \pi}{\mathbf {a}}\right) ^ {2} + \left(\frac {\mathbf {n} \pi}{\mathbf {b}}\right) ^ {2} \\ \beta = \sqrt {\left(\frac {2 \pi}{\lambda}\right) ^ {2} - k _ {c} ^ {2}} = \frac {\mathbf {p} \pi}{\mathbf {L}} \tag {4.44} \\ \end{array}
$$

$$
k = \frac {2 \pi}{\lambda} = \sqrt {\left(\frac {\mathbf {m} \pi}{\mathbf {a}}\right) ^ {2} + \left(\frac {\mathbf {n} \pi}{\mathbf {b}}\right) ^ {2} + \left(\frac {\mathbf {p} \pi}{\mathbf {L}}\right) ^ {2}} = \frac {\omega}{c}
$$

## 4.4.10 Trwcell

trwcell(ECS,Ezef,phi,w,L) ;

Resonant cavity of a $\frac { 2 } { 3 }$ ? traveling wave buncher or linac.

ECS Element Coordinate System.

Ezef Effective E field [V/m].

phi Phase factor: φ in radians.

w Angular frequency: ? in $[ \mathbf { s } ^ { - 1 } ] .$

L Cell length [m].

The fields generated by this element are given in cylindrical coordinates by:

$$
E _ {z} = M \sin (\omega t + \varphi - k _ {z} z) I _ {0} (k _ {t} r)
$$

$$
E _ {r} = M \cos (\omega t + \varphi - k _ {z} z) I _ {1} (k _ {t} r) \frac {k _ {z}}{k _ {t}} \tag {4.45}
$$

$$
B _ {\varphi} = E _ {r} / c
$$

where the following definitions are used:

$$
\begin{array}{l} k _ {z} = \frac {2}{3} \pi / \mathbf {L} \\ k _ {t} = \sqrt {k _ {z} ^ {2} - \omega^ {2} / c ^ {2}} \tag {4.46} \\ \end{array}
$$

$$
M = \frac {3 \sqrt {3}}{2 \pi} \mathbf {E z e f}
$$

$\textstyle { \frac { 1 } { 6 } } \pi - { \frac { 5 } { 6 } }$ introduced for compatibility.

The formulas are proposed by G. Saxon [8].

## 4.4.11 Trwlinac

trwlinac(ECS,ao,Rs,Po,P,Go,thetao,phi,w,L) ;

Constant gradient $\frac { 2 } { 3 }$ ? traveling wave buncher or linac without beamloading.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>ao</td><td>Initial attenuation constant:  $\alpha_{0}$ .</td></tr><tr><td>Rs</td><td>Shunt impedance:  $R_{s}$ .</td></tr><tr><td>Po</td><td>Input power, design value:  $P_{0}$  [W].</td></tr><tr><td>P</td><td>Input power, actual power used: P [W].</td></tr><tr><td>Go</td><td>Design gamma at entrance:  $\gamma_{0}$ .</td></tr><tr><td>thetao</td><td>Bunch phase with respect to wave, design value:  $\theta_{0}$ .</td></tr><tr><td>phi</td><td>RF phase offset:  $\varphi$ .</td></tr><tr><td>w</td><td>Angular frequency:  $\omega$  in [ $s^{-1}$ ].</td></tr><tr><td>L</td><td>Length of the structure: L [m].</td></tr></table>

An rf–wave with constant amplitude travels through the structure. The phase velocity of the wave increases along the structure in such a way that an electron entering the linac with initial energy $\gamma _ { 0 } m c ^ { 2 }$ is accelerated but remains in the same position relative to the wave. For this to take place, the linac needs to be operated at its design power Po and the particle must be input at the design phase $\theta _ { 0 }$ with respect to the ‘crest’ of the wave. It is possible however to operate the linac at a different power than the design power and the particles can enter at any phase.

According to the design values the amplitude and phase of the field that accelerates the particles is:

$$
\begin{array}{l} E _ {0} = \sqrt {2 \alpha_ {0} R _ {s} P _ {0}} \cos (\theta_ {0}) \\ \varphi = \omega t - \int_ {0} ^ {z} k _ {z} (z ^ {\prime}) d z ^ {\prime} + \theta_ {0} \end{array} \tag {4.47}
$$

where z is the longitudinal position of the particle relative to the beginning of the structure.

To calculate the integral, we first calculate the particle velocity using the linear increase in energy from $\gamma _ { 0 } m c ^ { 2 }$ to $\gamma _ { 0 } m c ^ { 2 } + E _ { 0 } q _ { e } z ;$ :

$$
\beta (z) ^ {2} = 1 - \frac {1}{(\gamma_ {0} + F z) ^ {2}} \tag {4.48}
$$

where F is the normalized design acceleration:

$$
F = - \frac {E _ {0} q _ {e}}{m _ {e} c ^ {2}} \tag {4.49}
$$

The longitudinal and transverse wavenumbers are given by:

$$
k _ {z} = \frac {k _ {o}}{\beta (z)}, k _ {t} = \sqrt {k _ {z} ^ {2} - k _ {0} ^ {2}} \tag {4.50}
$$

where $k _ { 0 } = \frac { \omega } { c }$

Yielding:

$$
\int_ {0} ^ {z} k _ {z} (z ^ {\prime}) d z ^ {\prime} = \frac {k _ {0}}{F} \left[ \sqrt {(F   z + \gamma_ {0}) ^ {2} - 1} - \sqrt {\gamma_ {0} ^ {2} - 1} \right] \tag {4.51}
$$

The amplitude and phase of the actual accelerating field are due to the rf input power P and the rf phase ?. They are given by:

$$
\begin{array}{l} E _ {1} = \sqrt {2 \alpha_ {0} R _ {s} P} \\ \theta = \omega t - \int_ {0} ^ {z} k _ {z} (z ^ {\prime}) d z ^ {\prime} + \varphi \tag {[4.52]} \\ \end{array}
$$

P may differ from Po and ? does not need to be chosen such that the particles enter the linac at phase $\theta _ { 0 }$

The fields produced in cylindrical coordinates are:

$$
E _ {z} = E _ {1} \sin (\theta) \mathrm{I} _ {0} (k _ {t} r)
$$

$$
E _ {r} = E _ {1} \cos (\theta) I _ {1} (k _ {t} r) \frac {k _ {z}}{k _ {t}} \tag {4.53}
$$

$$
B _ {\varphi} = \frac {E _ {r}}{c}
$$

This element is shaped using an erf function at the entrance and exit of the structure. The characteristic length is 1 mm. The shaping does not affect the numerical results but improves the simulation speed considerably because it reduces the sudden turn on and off of the fields.

## 4.4.12 Trwlinbm

trwlinbm(ECS,ao,Rs,Po,P,Ib,Go,thetao,phi,w,L) ;

Constant gradient $\frac { 2 } { 3 }$ ? traveling wave buncher or linac with selfconsistent beamloading.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>ao</td><td>Initial attenuation constant:  $\alpha_{0}$ .</td></tr><tr><td>Rs</td><td>Shunt impedance:  $R_{s}$ .</td></tr><tr><td>Po</td><td>Input power, design value:  $P_{0}$  [W].</td></tr><tr><td>P</td><td>Input power, actual power used: P [W].</td></tr><tr><td>Ib</td><td>Beam current:  $I_{b}$ .</td></tr><tr><td>Go</td><td>Design gamma at entrance:  $\gamma_{0}$ .</td></tr><tr><td>thetao</td><td>Bunch phase with respect to wave, design value:  $\theta_{0}$ .</td></tr><tr><td>phi</td><td>RF phase offset:  $\varphi$ .</td></tr><tr><td>w</td><td>Angular frequency:  $\omega$  in [ $s^{-1}$ ].</td></tr><tr><td>L</td><td>Length of the structure: L [m].</td></tr></table>

The electromagnetic fields generated by this element are separated into two independent waves:

The accelerating rf-wave.

The beam induced beamloading wave.

The accelerating wave is calculated in precisely the same way as in trwlinac, described in section 4.4.11. The beamloading wave has the same structure, i.e. the same wavenumbers, but different amplitude and phase. When the linac is run at its design values, the beamloading field opposes the accelerating field and the field’s amplitude increases along the structure. When the linac is used far off its nominal settings, analytical expressions or correct approximations for the beamloading wave can not be derived. To allow this model to be used for all input settings, differential equations for the beamloading amplitude and phase are solved while tracing the particles.

The accelerating rf-wave has amplitude $E _ { 1 }$ and $\boldsymbol { \varphi }$ as defined in section 4.4.11. The beamloading wave has amplitude $E _ { \mathrm { b } }$ and phase $\varphi + \varphi _ { b }$ . Because the structure of both waves is similar, the total fields are:

$$
E _ {z} = \left(E _ {1} \sin (\theta) + E _ {b} \sin (\theta + \theta_ {b})\right) I _ {0} (k _ {t} r)
$$

$$
E _ {r} = \left(E _ {1} \cos (\theta) + E _ {b} \cos \left(\theta + \theta_ {b}\right)\right) I _ {1} \left(k _ {t} r\right) \frac {k _ {z}}{k _ {t}} \tag {4.54}
$$

$$
B _ {\varphi} = \frac {E _ {r}}{c}
$$

Both the amplitude and phase of the beamloading wave are calculated from the particle trajectories. However, an amplitude and phase representation is not very efficient computationally. Therefore the beamloading wave is internally characterized by the amplitudes u and v of two independent waves, 90 out of phase.

$$
\left\{\begin{array}{l}u = A \cos (\varphi_ {b})\\v = A \sin (\varphi_ {b})\end{array}\Rightarrow \left\{\begin{array}{l}A \sin (\theta + \varphi_ {b}) \rightarrow u \sin (\theta) + v \cos (\theta)\\A \cos (\theta + \varphi_ {b}) \rightarrow u \cos (\theta) - v \sin (\theta)\end{array}\right. \right. \tag {4.55}
$$

The differential equations for u and v to be solved are then given by:

$$
{\frac {d u}{d t}} = {\frac {d u}{d z}} {\frac {d z}{d t}} = {\frac {\alpha_ {0} I _ {b} R _ {s}}{1 - 2 \alpha_ {0} z}} {\frac {v _ {z}}{N}} \sin (\theta)
$$

$$
\frac {d v}{d t} = \frac {d v}{d z} \frac {d z}{d t} = \frac {\alpha_ {0} I _ {b} R _ {s}}{1 - 2 \alpha_ {0} z} \frac {v _ {z}}{N} \cos (\theta) \tag {4.56}
$$

with boundary condition

$$
u _ {t = 0} = v _ {t = 0} = 0 \tag {4.57}
$$

The u and v representation is transformed back using:

$$
E _ {b} = \sqrt {u ^ {2} + v ^ {2}}
$$

$$
\varphi_ {b} = \arctan \left(\frac {v}{u}\right) \tag {4.58}
$$

The amplitude and the phase of the beamloading wave are written in the outputfile as Eb and phib.

## 4.5 Static electric fields

This section contains the elements generating static electric fields.

4.5.1 Circlecharge.. . 165  
4.5.2 Ecyl ..... .. 165  
4.5.3 Ehole.. . 166  
4.5.4 Erect.... . 167  
4.5.5 Ezgauss ...... .. 167  
4.5.6 Linecharge .. . 168  
4.5.7 Platecharge ...... . 168  
4.5.8 Pointcharge ..... .. 168  
4.5.9 pointchargeset.. . 169

## 4.5.1 Circlecharge

circlecharge(ECS,R,lambda) ;

Circle with homogeneous charge density.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>R</td><td>Radius of the ring [m].</td></tr><tr><td>lambda</td><td>Charge density [C/m].</td></tr></table>

![](images/953f8669f713a1c545e07ea6eccdece6765c2ab5707c80e79c745b47fd315635.jpg)

<details>
<summary>natural_image</summary>

Grid of black arrow symbols on white background, no text or labels present
</details>

![](images/0a1eb8367ecfbb6119924bd4bbd0a17a7be45746cd3dadedea676434979b6273.jpg)

<details>
<summary>natural_image</summary>

Abstract concentric oval pattern with two central circular spots, no text or symbols present
</details>

Figure 4-4: Electric field in the xz-plane and corresponding potential.

The circle with radius R having a homogeneous charge density lambda in [C/m] is located in the xy-plane centered around the origin. The potential of the electric field is given in spherical coordinates by:

$$
V (r, \theta) = \frac {\lambda R}{4 \pi \varepsilon_ {0}} \int_ {0} ^ {2 \pi} \frac {1}{\sqrt {R ^ {2} + r ^ {2} - 2 R r \sin (\theta) \cos (\varphi)}} d \varphi \tag {4.59}
$$

The electric field is calculated from ? = −∇?. The integral and gradient are calculated analytically.

## 4.5.2 Ecyl

ecyl(ECS,R,L,E) ;

Constant E field bounded by cylinder.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>R</td><td>Radius of the cylinder [m].</td></tr><tr><td>L</td><td>Cylinder length [m].</td></tr><tr><td>E</td><td>Electric field strength [V/m].</td></tr></table>

The E field generated by this element is given by:

$$
\mathbf {E} = \left\{ \begin{array}{l l} \mathbf {E} \hat {z} & \text { if } x ^ {2} + y ^ {2} <   \mathbf {R} ^ {2} \text { and } | z | <   \frac {1}{2} \mathbf {L} \\ 0 & \text { otherwise } \end{array} \right. \tag {4.60}
$$

## 4.5.3 Ehole

ehole(ECS,R,E1,E0) ;

Two regions with uniform electric field, separated by a conducting plate with circular hole.

ECS Element Coordinate System.

R Radius of the hole.

E1 Uniform field strength at negative z.

E0 Uniform field strength at positive z.

![](images/907446be5d92dd3aa4201e1fa73340ae817b78fc2d5437d18193a3fe7e04b615.jpg)

<details>
<summary>contour plot</summary>

| Region | Value |
|--------|-------|
| E1     | 2.5   |
| E0     | 2.0   |
| R      | 1.5   |
</details>

This element models two regions of uniform electric field in the z-direction, separated by an infinitely thin conducting plate with a circular hole. The electromagnetic field is fully analytic, where the effect of the hole is given by [9]:

$$
V (z, r) = \frac {(\mathbf {E 0} - \mathbf {E 1}) \mathbf {R}}{\pi} \left(\sqrt {\frac {\rho - \lambda}{2}} - \frac {| z |}{\mathbf {R}} \arctan \left(\sqrt {\frac {2}{\rho + \lambda}}\right)\right) \tag {4.61}
$$

with $\lambda = ( z ^ { 2 } + r ^ { 2 } ) / \mathbf { R } ^ { 2 } - 1$ and $\rho = \sqrt { \lambda ^ { 2 } + 4 \ z ^ { 2 } / \mathbf { R } ^ { 2 } }$ . In case R is specified as zero, this element reduces to two regions of uniform electric field in the z-direction.

To remove particles crossing the plate, ehole can be combined with scatteriris as shown below:

\# Plate at z=1 m, with 1 mm hole.

zplate = 1 ;

radius = 1e-3 ;

ehole("wcs","z",zplate, radius, E1, E0) ;

\# Remove particles crossing the plate

forwardscatter("wcs","I","remove", 0) ;

scatteriris("wcs","z",zplate, radius,1 ) scatter="remove" ;

## Example: Einzel lens

The ehole element is not particularly useful itself, as it stretches from −∞ to +∞. However, it can be used as building block to construct all kinds of simple electrostatic focusing systems. For example, an Einzel lens can easily be constructed by combining three ehole elements:

zcenter = 1 ;

separation = 0.1 ;

radius = 10e-3

ehole("wcs","z",zcenter-separation, radius, -Efield/2, Efield/2 ) ;

ehole("wcs","z",zcenter , radius, Efield ,-Efield ) ;

ehole("wcs","z",zcenter+separation, radius, -Efield/2, Efield/2 ) ;

rmax("wcs","z",zcenter, radius,2\*separation) ;

Note: The above summation of three ehole elements is only correct if radius is much smaller than separation. If this assumption is violated, please consider using GPT-BEM to model the full 3D geometry.

## 4.5.4 Erect

erect(ECS,a,b,L,E) ;

Constant E field bounded by a rectangular box.

ECS Element Coordinate System.

a Total box length in x-direction [m].

b Total box length in y-direction [m].

L Total box length in z-direction [m].

E Electric field strength [V/m].

The E field generated by this element is given by:

$$
\mathbf {E} = \left\{ \begin{array}{l l} \mathbf {E} \hat {z} & \text { if   } | x | <   \frac {1}{2} \mathbf {a}, | y | <   \frac {1}{2} \mathbf {b}, | z | <   \frac {1}{2} \mathbf {L} \\ 0 & \text { otherwise } \end{array} \right. \tag {4.62}
$$

## 4.5.5 Ezgauss

ezgauss(ECS,amplitude,width,order) ;

Cylindrically symmetric electrostatic field with Gaussian on-axis profile and analytical off-axis expansion.

ECS Element coordinate system.

amplitude Maximum on-axis field-strength [V/m]

width Rms-width [m]

order Order for the off-axis field-expansion [0…9]

This element models a cylindrically symmetric electrostatic field with a gaussian $E _ { z } ( z )$ profile on-axis. Off-axis fields are obtained by analytical expansion up to user-selectable order. This element is particularly useful in early design stages because it is extremely fast, produces smooth differentiable fields, and it is very easy to adjust the lens parameters. Even in a final design stage it is sometimes useful to use this element instead of a field-map of a complicated lens. In such cases the on-axis profile of the complicated lens must be fitted as a combination of a limited number of gaussians. The sum of these Gaussians with analytical derivatives often models the off-axis fields with significantly better accuracy compared to the original field-map for particles that travel close to the axis.

The on-axis magnetostatic $E _ { z } ( z )$ profile is given by:

$$
E _ {z} (z) = A \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \tag {[4.63]}
$$

where A is the peak amplitude and σ the rms-width. The off-axis fields are derived via the electrostatic potential V(z) given by:

$$
V (z) = - \int_ {- \infty} ^ {z} E _ {z} (z) d z = - \sigma A \sqrt {\frac {\pi}{2}} \mathrm{erf} \left(\frac {z}{\sqrt {2} \sigma}\right) \tag {4.64}
$$

having off-axis expansion to given order given by:

$$
V (z, r) = \sum_ {k = 0} ^ {\text { order } / 2} (- 1) ^ {k} \frac {1}{(k !) ^ {2}} \left(\frac {r}{2}\right) ^ {2 k} V ^ {(2 k)} (z) \tag {4.65}
$$

The electrostatic fields of this element are the gradient of the off-axis expanded electrostatic potential, i.e. $\boldsymbol { E } ( z , r ) = - \nabla V ( z , r )$ , where only terms up to given order are kept. The 1st order fields are the specified gaussian $E _ { z } ( z )$ fields including linear focusing fields given by the approximation $\begin{array} { r } { E _ { r } ( z , r ) = - \frac { r } { 2 } d E _ { z } ( z ) / d z } \end{array}$ . These fields do not contain any spherical or higher order spatial aberration coefficients:

$$
E _ {z} (z, r) _ {\mathrm{order=1}} = A \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right)
$$

$$
E _ {r} (z, r) _ {\text { order } = 1} = r \frac {A \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) z}{2 \sigma^ {2}} \tag {4.66}
$$

Please note however that the above 1st order fields do not model a ‘perfect’ lens because the resulting trajectories do suffer from chromatic aberrations. The 3rd order fields are the lowest order fields that include spherical aberrations. Shown below are the field expansions up to 5th order, where we note that at even higher orders the equations become lengthier but not particularly more illuminating.

$$
E _ {z} (z, r) = E _ {z} (z, r) _ {\text {order} = 1} \left[ 1 - \frac {1}{4} \frac {r ^ {2}}{\sigma^ {2}} \left(\frac {z ^ {2}}{\sigma^ {2}} - 1\right) + \frac {1}{6 4} \frac {r ^ {4}}{\sigma^ {4}} \left(3 - 6 \frac {z ^ {2}}{\sigma^ {2}} + \frac {z ^ {4}}{\sigma^ {4}}\right) - \dots \right]
$$

$$
E _ {r} (z, r) = E _ {r} (z, r) _ {\mathbf {o d e r} = 1} \left[ 1 - \frac {1}{8} \frac {r ^ {2}}{\sigma^ {2}} \left(\frac {z ^ {2}}{\sigma^ {2}} - 3\right) + \frac {1}{1 9 2} \frac {r ^ {4}}{\sigma^ {4}} \left(1 5 - 1 0 \frac {z ^ {2}}{\sigma^ {2}} + \frac {z ^ {4}}{\sigma^ {4}}\right) - \dots \right] \tag {4.67}
$$

## 4.5.6 Linecharge

linecharge(ECS,L,lambda) ;

Line with homogeneous charge density.

ECS Element Coordinate System.

L Total line length [m].

lambda Line charge density [C/m].

The equation for the line is: ? = ? = 0 and |?| < 1 L.

The electric field generated by this element is given by:

$$
\mathbf {E} = - \nabla \left(\frac {\lambda}{4 \pi \varepsilon_ {0}} \int_ {- \mathrm{L} / 2} ^ {\mathrm{L} / 2} \frac {1}{\sqrt {x ^ {2} + y ^ {2} + (z - z ^ {\prime}) ^ {2}}} d z ^ {\prime}\right) \tag {4.68}
$$

where the integral and gradient are calculated analytically.

## 4.5.7 Platecharge

platecharge(ECS,a,b,sigma) ;

Rectangular plate with homogeneous charge density.

ECS Element Coordinate System.

a Total plate length in x-direction [m].

b Total plate length in y-direction [m].

sigma Surface charge density [C/m2 ].

The equation for the plate is: ? = 0, |?| < 12 a, |?| < 12 b.

The electric field generated by this element is given by:

$$
\mathbf {E} = - \nabla \left(\frac {\sigma}{4 \pi \varepsilon_ {0}} \int_ {- \mathbf {a} / 2} ^ {\mathbf {a} / 2} \int_ {- \mathbf {b} / 2} ^ {\mathbf {b} / 2} \frac {1}{\sqrt {(x - x ^ {\prime}) ^ {2} + (y - y ^ {\prime}) ^ {2} + z ^ {2}}} d y ^ {\prime} d x ^ {\prime}\right) \tag {4.69}
$$

where the integrals and gradient are calculated analytically.

## 4.5.8 Pointcharge

pointcharge(ECS,Q) ;

Pointcharge at the origin.

ECS Element Coordinate System.

Q Charge in Coulomb.

The electric field generated by this element in spherical coordinates is given by:

$$
\mathbf {E} = \frac {\mathbf {Q}}{4 \pi \varepsilon_ {0}} \frac {\mathbf {r}}{| \mathbf {r} | ^ {3}} \tag {4.70}
$$

## 4.5.9 pointchargeset

pointchargeset(set,theta) ;

Electrostatic field of a point charge distribution, calculated with the Barnes-Hut tree algorithm [10,11].

set Particle set

theta Overall accuracy parameter. The typical range is from 0.3 (publication quality) to 1.0 (quick and dirty).

The pointchargeset prevents the particles in the given set from being tracked, and models them as an electrostatic field of stationary particles instead. It can for example be used to define a fixed ion background while tracking electrons, in cases where the timescales of the movement of the ions are so long that we might as well regard them as stationary point charges. Alternatively, the pointchargeset element can be used to describe an arbitrary electrostatic field using fixed point charges, for example obtained with a Boundary Element Method (BEM) solver.

The produced electric field is:

$$
\mathbf {E} = \frac {1}{4 \pi \varepsilon_ {0}} \sum_ {i} \frac {n _ {i} q _ {i} \mathbf {r} _ {i}}{(\mathbf {r} _ {i} ^ {2} + R ^ {2}) ^ {3 / 2}} \tag {4.71}
$$

where ?? represents the number of elementary particles represented by macro particle i. For efficiency reasons, the Barnes&Hut hierarchical tree method is used to calculate the combined field. This method allows a tradeoff between speed and accuracy, governed by the theta parameter. Please see the analogous element spacecharge3Dtree in section 4.8.2 for a more detailed description.

To avoid singularities, it is important to set the smoothing length R of the particles using for example rmacrodist. The current implementation only allows identical radii:

setrmacrodist(set,"u",R,0)

## 4.6 Static magnetic fields

This section contains elements that model static magnetic fields.

4.6.1 Barmagnet... .. 170  
4.6.2 Bmultipole .. . 171  
4.6.3 Bzgauss.. . 172  
4.6.4 Bzsolenoid . . 173  
4.6.5 Isectormagnet . . 173  
4.6.6 Linecurrent . . 175  
4.6.7 Magline.... . 175  
4.6.8 Magplate ..... . 176  
4.6.9 Magdipole... . 176  
4.6.10 Magpoint.. . 177  
4.6.11 Quadrupole . . 177  
4.6.12 Rectcoil.. .. 178  
4.6.13 Rectmagnet... . 179  
4.6.14 Sectormagnet .. . 179  
4.6.15 Sextupole .... . 183  
4.6.16 Solenoid... .. 183

The elements magpoint, magline and magplate calculate a B field as if magnetic charge were present. They can be convenient in a simulation, but should be used with caution because magnetic charge does not exist. The B field generated by a monopole is assumed to be [12]:

$$
\mathbf {B} = \frac {\mu_ {0} P}{4 \pi} \frac {\mathbf {r}}{| \mathbf {r} ^ {3} |} \tag {4.72}
$$

with P the magnetic pole strength. The fields of the magnetic line charge $\lambda _ { m }$ and surface charge $\sigma _ { m }$ are derived analogue to the electrical case.

The magnetic scalar potential Φ is defined such that ? = −grad(Φ) analogous to the electrical case.

## 4.6.1 Barmagnet

barmagnet(ECS,a,b,L,B) ;

Rectangular magnet modeled as two plates with opposite magnetic charge density.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>a</td><td>Magnet length in x-direction [m].</td></tr><tr><td>b</td><td>Magnet length in y-direction [m].</td></tr><tr><td>L</td><td>Magnet length in z-direction [m].</td></tr><tr><td>B</td><td>Nominal magnetic field [T].</td></tr></table>

![](images/aa72e772a84e76c7dafb2ad480acd4c0cecefdb40ed919cc0a8602248b261803.jpg)

<details>
<summary>natural_image</summary>

Vector field diagram with arrows indicating direction (no text or symbols)
</details>

Figure 4-5: Typical B field in the xz- and yz-plane.

The B field generated by this element can be written as the field of two identical plates with opposite magnetic surface charge density. The plates are located at $| x | < { \frac { 1 } { 2 } } \bar { \mathbf { a } } , | y | < { \frac { 1 } { 2 } } \mathbf { b } , z = \pm { \frac { 1 } { 2 } }$ L with corresponding surface charge density $\sigma _ { m } = \pm \mathtt { B } / \mu _ { 0 }$ .

Within the magnet $\mathtt { B } \hat { z }$ is added to the magnetic field to convert the H field to a B field.

For the magnetic field generated by a rectangular plate with homogeneous magnetic surface charge density see magplate, section 4.6.8.

## 4.6.2 Bmultipole

Bmultipole(ECS,zlen, Bdipole,Bdl,Bb1, Gquadrupole,Gdl,Gb1,

Hsextupole,Hdl,Hb1, Ooctupole,Odl,Ob1) ;

Generic magnetic multipole with fringe fields

<table><tr><td>ECS</td><td>Element Coordinate System</td></tr><tr><td>zlen</td><td>Length of element</td></tr><tr><td>Bdipole</td><td>Nominal dipole field [T]. Normally this is  $\pm mc\gamma\beta/qR$ .</td></tr><tr><td>Bdl</td><td>Dipole fringe field offset for the entry and exit planes [m] to change the effective length.</td></tr><tr><td>Bb1</td><td>First coefficient of the dipole fringe Enge function [ $m^{-1}$ ]. Must be nonzero.</td></tr><tr><td>Gquadrupole</td><td>Nominal quadrupole gradient [T/m].</td></tr><tr><td>Gdl</td><td>Quadrupole fringe field offset for the entry and exit planes [m].</td></tr><tr><td>Gb1</td><td>First coefficient of the quadrupole fringe Enge function [ $m^{-1}$ ].</td></tr><tr><td>Hsextupole</td><td>Nominal sextupole gradient [ $T/m^{2}$ ].</td></tr><tr><td>Hdl</td><td>Sextupole fringe field offset for the entry and exit planes [m].</td></tr><tr><td>Hb1</td><td>First coefficient of the sextupole fringe Enge function [ $m^{-1}$ ].</td></tr><tr><td>Ooctupole</td><td>Nominal octupole gradient [ $T/m^{3}$ ].</td></tr><tr><td>Od1</td><td>Sextupole fringe field offset for the entry and exit planes [m].</td></tr><tr><td>Ob1</td><td>First coefficient of the sextupole fringe Enge function [ $m^{-1}$ ].</td></tr></table>

This element models a generic magnetic multipole based on $7 ^ { \mathrm { t h } }$ order expansion around the z-axis, including fringe fields. The field-profile on-axis for each of the multipole-components is assumed to be a first-order Enge function as function of z of the form:

$$
f (z; L, A, d l, b 1) = A \left(\frac {1}{1 + e ^ {b 1 \left(- z - \left(\frac {1}{2} L + d l\right)\right)}} + \frac {1}{1 + e ^ {b 1 \left(+ z - \left(\frac {1}{2} L + d l\right)\right)}} - 1\right) \tag {4.73}
$$

where A is the overall amplitude, L the length of the element, dl a correction term for the length and b1 a measure for the inverse steepness of the fringes. The amplitude, length correction and steepness can be individually specified for each multipole-component, as documented in the parameter list. For example, the quadrupole component has an on-axis gradient in [T/m] given by $f ( z , \tt L$ ,Gquadrupole,Gdl,gb1).

Implemented is a $7 ^ { \mathrm { t h } }$ order expansion for the magnetic potential V given by:

$$
V (z) = \sum_ {n = 1} ^ {7} \sum_ {m = 1} ^ {7} c _ {n m} (z) \frac {r ^ {m}}{m} \sin (n \theta) \tag {4.74}
$$

where

$$
r = \sqrt {x ^ {2} + y ^ {2}}
$$

$$
\theta = \arctan (x, y) \tag {4.75}
$$

and where $B = \nabla V$ .

Maxwell equation requiring $\nabla ^ { 2 } B = \mathcal { O } ( r ^ { 6 } )$ and the given parameters are used to uniquely construct the $c _ { \mathrm { n m } } ( z )$ coefficients. This yields:

$$
\begin{array}{l} c _ {1 1} (z) = f (z, \mathbf {L}; \mathbf {B d i p o l e}, \mathbf {B d 1}, \mathbf {B b 1}) \\ c _ {2 2} (z) = f (z, \mathbf {L}; \text { G   q   u   a   d   r   u   p   o   l   e }, \text { G   d   l }, \text { G   b   1 }) \\ c _ {3 3} (z) = f (z, \mathbf {L}; \text { Hsextupole }, \text { Hdl }, \text { Hb1 }) \\ c _ {4 4} (z) = f \left(z, \mathrm{L}; \text {Ooctupole}, \text {Od1}, \text {Ob1}\right) \tag {4.76} \\ \end{array}
$$

$$
c _ {1 3} (z) = - \frac {3}{8} c _ {1 1} ^ {\prime \prime} (z) \qquad c _ {3 5} (z) = - \frac {5}{4 8} c _ {3 3} ^ {\prime \prime} (z) \qquad c _ {1 7} (z) = - \frac {7}{9 2 1 6} c _ {1 1} ^ {(6)} (z)
$$

$$
c _ {2 4} (z) = - \frac {1}{6} c _ {2 2} ^ {\prime \prime} (z) \qquad c _ {2 6} (z) = + \frac {1}{1 2 8} c _ {2 2} ^ {(4)} (z) \quad c _ {3 7} (z) = + \frac {7}{1 9 2 0} c _ {3 3} ^ {(4)} (z)
$$

$$
c _ {1 5} (z) = + \frac {5}{1 9 2} c _ {1 1} ^ {(4)} (z) \quad c _ {4 6} (z) = - \frac {3}{4 0} c _ {4 4} ^ {\prime \prime} (z) \quad c _ {5 7} (z) = - \frac {7}{1 2 0} c _ {5 5} ^ {\prime \prime} (z) = 0
$$

A graphical representation of the fields, in the fringe region at ${ z } \mathrm { { = } } \mathbf { \bar { z } } / 2 ,$ , is shown in the figures below. The colorscale ranges from blue, via green and yellow, to red. This scale is set individually for each plot, so the plots cannot be compared in absolute value.

![](images/6ba109c2c44e6946ccbb6c269f6b44587dcdab7addad8f293cf3cc55f7df2c4b.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

![](images/e12eab8833cc00e59771048089fc37477e617bc12ee4a699fe12b52dccc88fde.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

![](images/f38730bb4dea8b630f674b242f3af5baad1f0b5942ed19c98398d53352fe0542.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

Figure 4-6: Dipole fields for the Bx, By and Bz components respectively in the fringe region.  
![](images/a1b92751d8c74f98603428bee40b15006d2059cd35026ad7f6efa24fbbb8dae7.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

![](images/1623e6c54e7e0e872bbc4ff5b0dddb2287b00edb63af97f914b462e31bfebf4b.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.00    |
| 0.00    | 0.02    |
| 0.02    | 0.00    |
</details>

![](images/b6e729088af3d8d232894de7a54335c646a7f5f62895e0e6e4254fa803ab57f7.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

Figure 4-7: Quadrupole fields for the Bx, By and Bz components respectively in the fringe region.

![](images/28413ce78013b59c3be61671baa3644a5957c7e6ee14bf198702e80d0e357bc3.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

![](images/fb0b32103b40a17dab2130ddf115270d19abac52496b04c4a721e1b98fea50b4.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

![](images/a5a68ea28a8c66e18988dbad68a69570a2124a1f5e6afc26f023bca3e199d1c9.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

Figure 4-8: Sextupole fields for the Bx, By and Bz components respectively in the fringe region.  
![](images/b6f1df37872fc9c0d1dadd73a290b9b9ca209149aab2deefda70861c9a5a2f14.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

![](images/9f63c770642ed93b66a3ef382156170def1a14e4719f802f37252624cecf9222.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.00    |
| 0.00    | 0.00    |
| 0.02    | 0.00    |
</details>

![](images/245771bee3454d0b95a5c65c46ac6aed782625a939f219b47bf24fc725eb1309.jpg)

<details>
<summary>heatmap</summary>

| x       | y       |
|---------|---------|
| -0.02   | 0.02    |
| 0.00    | 0.00    |
| 0.02    | -0.02   |
</details>

Figure 4-9: Octupole fields for the Bx, By and Bz components respectively in the fringe region.

## 4.6.3 Bzgauss

bzgauss(ECS,amplitude,width,order) ;

Cylindrically symmetric magnetostatic field with Gaussian on-axis profile and analytical off-axis expansion.

ECS Element coordinate system.

amplitude Maximum on-axis field-strength [T]

width Rms-width [m]

order Order for the off-axis field-expansion [0…9]

This element models a cylindrically symmetric magnetostatic field with a gaussian Bz(z) profile on-axis. Off-axis fields are obtained by analytical expansion up to user-selectable order. This element is particularly useful in early design stages because it is extremely fast, produces smooth differentiable fields, and it is very easy to adjust the lens parameters. Even in a final design stage it is sometimes useful to use this element instead of a field-map of a complicated lens. In such cases the on-axis profile of the complicated lens must be fitted as a combination of a limited number of gaussians. The sum of these Gaussians with analytical derivatives often models the off-axis fields with significantly better accuracy compared to the original field-map for particles that travel close to the axis.

The on-axis magnetostatic Bz(z) profile is given by:

$$
B _ {z} (z) = A \exp \left(- \frac {z ^ {2}}{2 \sigma^ {2}}\right) \tag {4.77}
$$

where A is the peak amplitude and ? the rms-width. Field equations are exactly analogously to the Ezgauss element described in section 4.5.5. Please see that section for further details.

## 4.6.4 Bzsolenoid

bzsolenoid(ECS,R,L,nI) ;

A homogeneous solenoid without thickness approximated as circular current sheet.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>R</td><td>Radius of the solenoid [m].</td></tr><tr><td>L</td><td>Solenoid length [m].</td></tr><tr><td>nI</td><td>Ampere turns per meter [A].</td></tr></table>

The fields generated by this element in cylindrical coordinates are:

$$
\begin{array}{l} B _ {z} = \frac {1}{2} \mu_ {0} \left[ \frac {z + \frac {1}{2} \mathbf {L}}{\left\{\left(z + \frac {1}{2} \mathbf {L}\right) ^ {2} + \mathbf {R} ^ {2} \right\} ^ {\frac {1}{2}}} - \frac {z - \frac {1}{2} \mathbf {L}}{\left\{\left(z - \frac {1}{2} \mathbf {L}\right) ^ {2} + \mathbf {R} ^ {2} \right\} ^ {\frac {1}{2}}} \right] \mathbf {n I} \\ B _ {r} = - \frac {r}{4} \mu_ {0} \left[ \frac {1}{\left\{\left(z + \frac {1}{2} \mathbf {L}\right) ^ {2} + \mathbf {R} ^ {2} \right\} ^ {\frac {3}{2}}} - \frac {1}{\left\{\left(z - \frac {1}{2} \mathbf {L}\right) ^ {2} + \mathbf {R} ^ {2} \right\} ^ {\frac {3}{2}}} \right] \mathbf {n I R} ^ {2} \tag {4.78} \\ B _ {\varphi} = 0 \\ \end{array}
$$

The generated fields are only correct near the z-axis of the element.

## 4.6.5 Isectormagnet

isectormagnet(fromCCS,toCCS,[finalCCS],R,Bfield,Bdl,Bb1,Gquadrupole,Gdl,Gb1, Hsextupole,Hdl,Hb1) ;

A sectormagnet with optional quadrupole and sextupole components, including fringe fields.

<table><tr><td>fromCCS</td><td>Name of the CCS the particles start on.</td></tr><tr><td>toCCS</td><td>Name of the CCS the particles are bended to.</td></tr><tr><td>finalCCS</td><td>Optional name of the CCS where to position the magnet.</td></tr><tr><td>R</td><td>Radius of the bend [m].</td></tr><tr><td>Bfield</td><td>Nominal dipole field [T]. Normally this is:  $\pm mc\gamma\beta/qR$ .</td></tr><tr><td>Bdl</td><td>Dipole fringe field offset for the entry and exit planes [m] to change the effective length.</td></tr><tr><td>Bb1</td><td>First coefficient of the dipole fringe Enge function [ $m^{-1}$ ]. Must be nonzero.</td></tr><tr><td>Gquadrupole</td><td>Nominal quadrupole gradient [T/m].</td></tr><tr><td>Gdl</td><td>Quadrupole fringe field offset for the entry and exit planes [m].</td></tr><tr><td>Gb1</td><td>First coefficient of the quadrupole fringe Enge function [ $m^{-1}$ ].</td></tr><tr><td>Hsextupole</td><td>Nominal sextupole gradient [ $T/m^{2}$ ].</td></tr><tr><td>Hdl</td><td>Sextupole fringe field offset for the entry and exit planes [m].</td></tr><tr><td>Hb1</td><td>First coefficient of the sextupole fringe Enge function [ $m^{-1}$ ].</td></tr></table>

This element models a sectormagnet based on $7 ^ { \mathrm { t h } }$ order multipole expansion along a curved trajectory. The position of the magnet is given by the intersection of fromCCS and toCCS, fully analogous to a normal sectormagnet element. The radius of curvature for the nominal Bfield is assumed to be R. The inverse steepness of the fringe fields can be adjusted with the Bb1 parameter, and an offset of the entry and exit planes can be specified using Bdl. Independent on the dipole component, a quadrupole and sextupole component can be specified using using Gquadrupole, Gb1 and Gdl for the quadrupole and Hsextupole, Hb1 and Hdl for the sextupole component.

To describe the fields of this element, a toroidal coordinate system is used where a circle in the xz-plane, represented as $( r , \theta )$ is centered at offset R and rotated around the z-axis over toroidal angle $\varphi .$ Consequently:

$$
r = \sqrt {\left(\sqrt {x ^ {2} + y ^ {2}} - R\right) ^ {2} + z ^ {2}}
$$

$$
\theta = \arctan \left(\sqrt {x ^ {2} + y ^ {2}} - R, z\right) \tag {4.79}
$$

$$
\varphi = \arctan (x, y)
$$

This specific coordinate system is chosen because it can be positioned in 3D space such that particles travelling through a curved trajectory with radius R will always have very small r coordinates. This allows a multipole expansion in r to approximate off-axis fields.

The field-profile on-axis for the dipole, quadrupole and sextupole components of this element is assumed to be a first-order Enge function as function of ? of the form:

$$
f (\varphi ; L, A, d l, b 1) = A \left(\frac {1}{1 + e ^ {R b 1 \left(- \varphi - \left(\frac {1}{2} L + d l / R\right)\right)}} + \frac {1}{1 + e ^ {R b 1 \left(+ \varphi - \left(\frac {1}{2} L + d l / R\right)\right)} - 1}\right) \tag {4.80}
$$

where A is the overall amplitude, L the length of the element in radians, dl a correction term for the length and b1 a measure for the inverse steepness of the fringes. The amplitude, length correction and steepness can be individually specified for each multipole-component, as documented in the parameter list. For example for the quadrupole component has an on-axis gradient in [T/m] given by ?(?,L,Gquadrupole,Gdl,Gb1).

The fields are implemented is a $7 ^ { \mathrm { t h } }$ order expansion for the magnetic potential V given by:

$$
V (\varphi) = \sum_ {n = 1} ^ {7} \sum_ {m = 1} ^ {7} c _ {n m} (\varphi) \frac {r ^ {m}}{m} \sin (n \theta) \tag {4.81}
$$

Where ? = ∇? gives

$$
B = \sum_ {n = 1} ^ {7} \sum_ {m = 1} ^ {7} \frac {r ^ {m - 1}}{m \rho} \left( \begin{array}{c} c _ {n m} (\varphi) \rho (m \cos (\theta) \sin (n \theta) - n \sin (\theta) \cos (n \theta)) \cos (\varphi) - c _ {n m} ^ {\prime} (\varphi) r \sin (\varphi) \sin (n \theta) \\ c _ {n m} (\varphi) \rho (m \cos (\theta) \sin (n \theta) - n \sin (\theta) \cos (n \theta)) \sin (\varphi) + c _ {n m} ^ {\prime} (\varphi) r \cos (\varphi) \sin (n \theta) \\ c _ {n m} (\varphi) \rho^ {2} (m \sin (\theta) \sin (n \theta) + n \cos (\theta) \cos (n \theta)) \sin (\varphi) \end{array} \right) \tag {4.82}
$$

with $\rho = R + r \cos ( \theta )$ .

The dipole, quadrupole and sextupole components, $^ { c _ { 1 1 , } }$ , c22 and $c _ { 3 3 }$ respectively, are defined by the following expressions as function of toroidal angle $\varphi \mathrm { : }$

$$
c _ {1 1} (\varphi) = f (z, \mathbf {L}; \mathbf {B d i p o l e}, \mathbf {B d 1}, \mathbf {B b 1})
$$

$$
c _ {2 2} (\varphi) = f (z, \mathbf {L}; \text { Gquadrupole }, \text { Gdl }, \text { Gb1 }) \tag {4.83}
$$

$$
c _ {3 3} (\varphi) = f (z, \mathbf {L}; \mathbf {H s e x t u p o l e}, \mathbf {H d l}, \mathbf {H b 1})
$$

These expressions are identical the on-axis fringe fields of a normal sectormagnet, and also identical to the on-axis gradient of a quadrupole with analytical fringes. The other multipole components along the curved trajectory are uniquely defined up to $n ^ { \mathrm { t h } }$ order by requiring that the Laplacian of the magnetic potential is zero up-to $n ^ { \mathrm { t h } }$ order in $r _ { \ast }$ Consequently:

$$
\nabla^ {2} B = \sum_ {n = 1} ^ {7} \sum_ {m = 1} ^ {7} - \frac {r ^ {m - 2}}{2 m \rho^ {2}} \begin{array}{c} [ 2 c _ {n m} (\varphi) \rho (n r \cos (n \theta) \sin (\theta) - (\rho (m ^ {2} - n ^ {2} + m) - m R) \sin (n \theta)) \\ - 2 c _ {n m} ^ {\prime \prime} (\varphi) r ^ {2} \sin (n \theta) ] \end{array} \tag {4.84}
$$

must vanish up-to $n ^ { \mathrm { t h } }$ order for all ?. This yields:

$$
c _ {1 3} (\varphi) = \frac {- 3}{8 R ^ {2}} \big (R c _ {2 2} (\varphi) + c _ {1 1} ^ {\prime \prime} (\varphi) \big)
$$

$$
c _ {2 4} (\varphi) = \frac {1}{2 4 R ^ {3}} \left(5 R c _ {2 2} (\varphi) - 8 R ^ {2} c _ {3 3} (\varphi) + 9 c _ {1 1} ^ {\prime \prime} (\varphi) - 4 R c _ {2 2} ^ {\prime \prime} (\varphi)\right)
$$

$$
c _ {1 5} (\varphi) = \frac {5}{7 6 8 R ^ {4}} \Bigl (- 1 5 R c _ {2 2} (\varphi) + 2 4 R ^ {2} c _ {3 3} (\varphi) - 3 5 c _ {1 1} ^ {\prime \prime} (\varphi) + 2 4 R c _ {2 2} ^ {\prime \prime} (\varphi) + 4 c _ {1 1} ^ {(4)} (\varphi) \Bigr)
$$

$$
c _ {3 5} (\varphi) = \frac {5}{1 5 3 6 R ^ {4}} \left(- 3 5 R c _ {2 2} (\varphi) + 5 6 R ^ {2} c _ {3 3} (\varphi) - 8 7 c _ {1 1} ^ {\prime \prime} (\varphi) + 5 2 R c _ {2 2} ^ {\prime \prime} (\varphi) - 3 2 R ^ {2} c _ {3 3} ^ {\prime \prime} (\varphi)\right) \tag {4.85}
$$

The remaining c26, c46, c17, c37 and c77 coefficients are not particularly illuminating apart from the fact that derivatives of increasing order are used, that n<m and that n+m is always even.

Particles are removed from the simulations when they are far outside the convergence range of the power series. This happens when ? ?1 > ?.

## 4.6.5.1 Example

The following example visualizes a 90° indexed sectormagnet with and without field-index:

1. Rbend = 1 ;
2. beta = 0.99 ;
3. gamma = 1/sqrt(1-beta^2) ;
4. Bfield = -me*c*gamma*beta/(qe*Rbend) ;
5.
6. angle = pi/2 ;
7. ccs("wcs",0,0,2, cos(angle),0,-sin(angle),0,1,0, "ccs") ;
8. isectormagnet("wcs","ccs","wcs",Rbend, Bfield,0.0,30, .05,0,30, 0,0,0) ;
9.
10. setparticles("beam",100000,me,qe,0) ;
11. setxdist("beam","u",0.5,1.5) ;
12. setzdist("beam","u",1.5,1.5) ;
13. tout(0) ;

![](images/f1308b41bb654688b3c905c07b906b541d07abf062f7234f87a9c586923998bc.jpg)

<details>
<summary>heatmap</summary>

| z    | x     | Value |
|------|-------|-------|
| 1.0  | 0.0   | -0.2  |
| 1.0  | 0.2   | 0.0   |
| 1.0  | 0.4   | 0.2   |
| 1.0  | 0.6   | 0.4   |
| 1.0  | 0.8   | 0.6   |
| 1.0  | 1.0   | 0.8   |
| 1.0  | 1.2   | 1.0   |
| 1.2  | 0.0   | -0.2  |
| 1.2  | 0.2   | 0.0   |
| 1.2  | 0.4   | 0.2   |
| 1.2  | 0.6   | 0.4   |
| 1.2  | 0.8   | 0.6   |
| 1.2  | 1.0   | 0.8   |
| 1.2  | 1.2   | 1.0   |
| 1.4  | 0.0   | -0.2  |
| 1.4  | 0.2   | 0.0   |
| 1.4  | 0.4   | 0.2   |
| 1.4  | 0.6   | 0.4   |
| 1.4  | 0.8   | 0.6   |
| 1.4  | 1.0   | 0.8   |
| 1.4  | 1.2   | 1.0   |
| 1.6  | 0.0   | -0.2  |
| 1.6  | 0.2   | 0.0   |
| 1.6  | 0.4   | 0.2   |
| 1.6  | 0.6   | 0.4   |
| 1.6  | 0.8   | 0.6   |
| 1.6  | 1.0   | 0.8   |
| 1.6  | 1.2   | 1.0   |
| 1.8  | 0.0   | -0.2  |
| 1.8  | 0.2   | 0.0   |
| 1.8  | 0.4   | 0.2   |
| 1.8  | 0.6   | 0.4   |
| 1.8  | 0.8   | 0.6   |
| 1.8  | 1.0   | 0.8   |
| 1.8  | 1.2   | 1.0   |
| 2.0  | 0.0   | -0.2  |
| 2.0  | 0.2   | 0.0   |
| 2.0  | 0.4   | 0.2   |
| 2.0  | 0.6   | 0.4   |
| 2.0  | 0.8   | 0.6   |
| 2.0  | 1.0   | 0.8   |
| 2.0  | 1.2   | 1.0   |
| 2.2  | 0.0   | -0.2  |
| 2.2  | 0.2   | 0.0   |
| 2.2  | 0.4   | 0.2   |
| 2.2  | 0.6   | 0.4   |
| 2.2  | 0.8   | 0.6   |
| 2.2  | 1.0   | 0.8   |
| 2.2  | 1.2   | 1.0   |
</details>

By component of the field, without (left) and with (right) field-index.

## 4.6.6 Linecurrent

linecurrent(ECS,[x1,y1,z1,x2,y2,z2 | filename.gdf,”x”,”y”,”z”],I);

Magnetostatic field of one or more straight line segments carrying constant current.

ECS Element Coordinate System.

x1,y1,z1 Start position of the line [m].

x2,y2,z2 End position of the line [m].

filename.gdf Name of the file containing a list of line segments forming one or more closed loops.

“x” Name of the x-coordinates in filename.gdf

“y” Name of the y-coordinates in filename.gdf

“z” Name of the z-coordinates in filename.gdf

I Current through the line [A].

The simple version of this element uses the x1 $\mathbf { , y 1 , z 1 , x 2 , y 2 , z 2 }$ parameters to specify a single line segment that runs from $\mathbf { r } _ { 1 } { = } ( x _ { 1 } , y _ { 1 } , z _ { 1 } ) \mathrm { t o } \ \mathbf { r } _ { 2 } { = } ( x _ { 2 } , y _ { 2 } , z _ { 2 } )$ carrying a current I.

The more advanced version models a sequence of line segments, listed in the external filename.gdf. This file must contain (x,y,z) coordinates denoted by the “x”, ”y” and “z” parameters, and these coordinates must form one or more closed loops. A loop is defined as a sequence of coordinates ending with the start coordinate. The idea behind these loops is that a coil with relatively large cross section can easily and accurately be modelled as a number of loops.

The analytical field of a single line segment is given by:

$$
\boldsymbol {B} = \frac {\mu_ {0} I}{4 \pi} \frac {\boldsymbol {r} \times \boldsymbol {d}}{| \boldsymbol {r} \times \boldsymbol {d} | ^ {2}} \left(\frac {\boldsymbol {d} \cdot (\boldsymbol {r} - \boldsymbol {d})}{| \boldsymbol {r} - \boldsymbol {d} |} - \frac {\boldsymbol {d} \cdot (\boldsymbol {r} + \boldsymbol {d})}{| \boldsymbol {r} + \boldsymbol {d} |}\right) \tag {4.86}
$$

where $r = ( r _ { 1 } + r _ { 2 } ) / 2$ is the center of each line segment, where ${ \pmb d } = ( { \pmb r } _ { 2 } - { \pmb r } _ { 1 } ) / 2$ is half the length of the line segment, and where I is the current. The tabulated version containing many line segments is a superposition of the fields per segment.

## 4.6.7 Magline

magline(ECS,L,lambda) ;

Line with homogeneous magnetic charge density.

ECS Element Coordinate System.

L Total line length [m].

lambda Magnetic line charge density [A].

The equation for the line is: $\begin{array} { r } { x = y = 0 , | z | < \frac { 1 } { 2 } \mathbf { L } } \end{array}$

The magnetic field generated by this element is given by:

$$
\mathbf {B} = - \boldsymbol {\nabla} \left(\frac {\mu_ {0} \lambda}{4 \pi} \int_ {- \mathrm{L} / 2} ^ {\mathrm{L} / 2} \frac {1}{\sqrt {x ^ {2} + y ^ {2} + (z - z ^ {\prime}) ^ {2}}} d z ^ {\prime}\right) \tag {4.87}
$$

where the integral and gradient are calculated analytically.

## 4.6.8 Magplate

magplate(ECS,a,b,sigma) ;

Rectangular plate with homogeneous magnetic charge density.

ECS Element Coordinate System.

a Total plate length in x-direction [m].

b Total plate length in y-direction [m].

sigma Magnetic surface charge density [A/m].

The equation for the plate is: $z = 0 , | x | < { \frac { 1 } { 2 } } \bar { \mathbf { a } } , | y | < { \frac { 1 } { 2 } } \mathbf { b }$ .

The magnetic field generated by this element is given by:

$$
\mathbf {B} = - \boldsymbol {\nabla} \left(\frac {\mu_ {0} \sigma}{4 \pi} \int_ {- \mathbf {a} / 2} ^ {\mathbf {a} / 2} \int_ {- \mathbf {b} / 2} ^ {\mathbf {b} / 2} \frac {1}{\sqrt {(x - x ^ {\prime}) ^ {2} + (y - y ^ {\prime}) ^ {2} + z ^ {2}}} d y ^ {\prime} d x ^ {\prime}\right) \tag {4.88}
$$

where the integrals and gradient are calculated analytically.

## 4.6.9 Magdipole

magdipole(ECS, m) ;

Magnetic mathematical dipole.

ECS Element Coordinate System.

m Magnetic dipole moment [A m2 ].

This element models a mathematical magnetic dipole, located at the origin and aligned with the z-axis. The magnetostatic field is given by:

$$
\mathbf {B} = \frac {\mu_ {0} \mathfrak {m}}{4 \pi r ^ {3}} (3 (\hat {z} \cdot \hat {r}) \hat {r} - \hat {z}) \tag {4.89}
$$

## 4.6.10 Magpoint

magpoint(ECS,P) ;

Magnetic pointcharge at the origin.

ECS Element Coordinate System

P Magnetic charge [Am].

The magnetic field generated by this element in spherical coordinates is given by:

$$
\mathbf {B} = \frac {\mu_ {0} \mathbf {P}}{4 \pi} \frac {\mathbf {r}}{| \mathbf {r} | ^ {3}} \tag {4.90}
$$

## 4.6.11 Quadrupole

quadrupole(ECS,L,Go,[b1]) ;

Magnetostatic quadrupole with optional 3D fringe fields

ECS Element coordinate system.

L Effective length of the quadrupole [m].

Go Nominal magnetic field gradient [T/m].

b1 First coefficient of the fringe fields Enge function [1/m], roughly $\pi / r _ { \mathrm { b o r e } }$

![](images/4d311021d03522ddbd764bde012cfb3fd8353be2b66979d897e97cb1423ac96b.jpg)

<details>
<summary>natural_image</summary>

Vector field diagram with arrows indicating direction, no text or symbols present
</details>

![](images/52611c74cd58cfbf427724aa2d1213af916071ffaebd97512dbd50e3033ec045.jpg)

<details>
<summary>natural_image</summary>

Abstract geometric pattern with curved lines forming a star-like shape (no text or symbols)
</details>

Figure 4-10: Magnetic field in the xy-plane and corresponding scalar potential.

This element models a magnetostatic quadrupole with effective length L, gradient Go, and a transverse size of approximately ?⁄b1. The field equations are fully 3D and Maxwell compatible, as described by Bruno Muratori and coworkers [13]. Because the fields are continuously differentiable they allow for much faster tracking compared to a hard-edged approximation.

The fields close to the axis are a normal quadrupole field:

$$
\mathbf {B} = \left( \begin{array}{c c} G (z) & y \\ G (z) & x \\ 0 \end{array} \right) \tag {4.91}
$$

where the gradient G(z) is given by the superposition of two Enge functions:

$$
\begin{array}{l} G (z) = \mathbf {G o} \left(\frac {1}{1 + e ^ {\mathbf {b 1} (- z - \frac {1}{2} \mathbf {L})}} + \frac {1}{1 + e ^ {\mathbf {b 1} (+ z - \frac {1}{2} \mathbf {L})}} - 1\right) \\ = \frac {\mathbf {G o}}{2} \left(\tanh \left(\frac {1}{2} \mathbf {b 1} \left(\frac {1}{2} \mathbf {L} - z\right)\right) + \tanh \left(\frac {1}{2} \mathbf {b 1} \left(\frac {1}{2} \mathbf {L} + z\right)\right)\right) \tag {4.92} \\ \end{array}
$$

The shape of G(z) is a flat-top distribution in the range $- { \frac { 1 } { 2 } } \ \mathbf { L } < z < { \frac { 1 } { 2 } }$ L with amplitude Go, smoothed by convolution such that a) the effective length remains the same, b) the fields drops exponentially to zero outside the magnet and c) the final 3D expressions for the fields can be implemented efficiently. The steepness of the edges is defined by the b1 parameter, in units of [1/m]. The larger b1, the smaller the transverse size of the magnet and the steeper the edges.

The best way to obtain b1 is by fitting the above equation to measured or simulated field data. However, from the 3D-case described below it will be seen that there is a field-singularity at the entrance and at the exit of the magnet at $r = \pi / { \tt b } \tt 1$ . This corresponds to the physical size of the magnet and a good approximation for b1 is therefore ${ \bf b 1 } \approx \pi / r _ { \mathrm { b o r e } }$ with $r _ { \mathrm { b o r e } }$ the inner size of the magnet. If a level of precision is required that makes it impossible to select an appropriate b1 we recommend switching to the map3D\_B element.

Particles further off-axis than ?⁄b1 are removed from the simulation to prevent numerical problems near the field singularities. This should not pose any problems because this is within the physical magnet and particles should not be there. Furthermore, we choose to implement the equations such that the field-singularity is as far off-axis as theoretically possible given the chosen shape of G(z).

A quadrupole with a transverse size larger than its longitudinal length can also be simulated: All equations remain the same, but the gradient just never reaches Go. Nevertheless, the focusing strength remains the same because

$$
\int_ {- \infty} ^ {\infty} G (z) d z = \mathbf {L} \cdot \mathbf {G o} \tag {4.93}
$$

regardless of the choice of L and b1. This is not surprising once we realize that G(z) can be written as the convolution of a flat-top distribution and hyperbolic-secant-like distribution with unit area:

$$
G (z) = \mathbf {G o} \left(\mathrm{H} \left(\frac {1}{2} \mathbf {L} - z\right) \mathrm{H} \left(\frac {1}{2} \mathbf {L} + z\right)\right) \otimes \frac {\mathbf {b 1}}{2 + 2 \cosh (\mathbf {b 1} z)} \tag {4.94}
$$

where H(z) is the Heaviside step function and the area of the smoothening function

$$
\int_ {- \infty} ^ {\infty} \frac {\mathbf {b 1}}{2 + 2 \cosh (\mathbf {b 1} z)} d z = 1 \tag {4.95}
$$

The full 3D Maxwell compatible field of quad\_fringe are given by:

$$
\left( \begin{array}{c} B _ {x} \\ B _ {y} \\ B _ {z} \end{array} \right) = - \frac {G}{\mathbf {b 1}} \cdot \left( \begin{array}{c} B _ {\text {fringe}, x} (\mathbf {b 1} x, \mathbf {b 1} y, \mathbf {b 1} (z - \frac {1}{2} \mathbf {L})) + B _ {\text {fringe}, x} (\mathbf {b 1} x, \mathbf {b 1} y, \mathbf {b 1} (- z - \frac {1}{2} \mathbf {L})) \\ B _ {\text {fringe}, y} (\mathbf {b 1} x, \mathbf {b 1} y, \mathbf {b 1} (z - \frac {1}{2} \mathbf {L})) + B _ {\text {fringe}, y} (\mathbf {b 1} x, \mathbf {b 1} y, \mathbf {b 1} (- z - \frac {1}{2} \mathbf {L})) \\ B _ {\text {fringe}, z} (\mathbf {b 1} x, \mathbf {b 1} y, \mathbf {b 1} (z - \frac {1}{2} \mathbf {L})) - B _ {\text {fringe}, z} (\mathbf {b 1} x, \mathbf {b 1} y, \mathbf {b 1} (- z - \frac {1}{2} \mathbf {L})) \end{array} \right) \tag {4.96}
$$

where:

$$
\mathbf {B} _ {\mathrm{fringe}} (x, y, z) = \frac {1}{4} \left( \begin{array}{c} - y - 2 \arctan \left(- \frac {\sin (y)}{e ^ {- z} + \cos (y)}\right) + \frac {y \sinh (z)}{\cos (x) + \cosh (z)} \\ - x - 2 \arctan \left(- \frac {\sin (x)}{e ^ {- z} + \cos (x)}\right) + \frac {x \sinh (z)}{\cos (y) + \cosh (z)} \\ \frac {y \sin (x)}{\cos (x) + \cosh (z)} + \frac {x \sin (y)}{\cos (y) + \cosh (z)} \end{array} \right) \tag {4.97}
$$

To maintain backward compatibility with GPT version 3.2 it is possible to omit the b1 parameter. In that case an unrealistic hard-edged quadrupole is created with fields given by:

$$
\mathbf {B} = \left\{ \begin{array}{l l} (\mathbf {G} y, \mathbf {G} x, 0) & \text { if } | z | <   \frac {1}{2} \mathbf {L} \\ 0 & \text { otherwise } \end{array} \right. \tag {4.98}
$$

Despite the fact that these fields might look much easier to calculate, they are not: The discontinuous fields stall the $\bar { 5 } ^ { \mathrm { t h } }$ order Runge Kutta solver of GPT resulting in much longer tracking times. For simulations where a high accuracy is required the difference can easily exceed an order of magnitude.

## 4.6.12 Rectcoil

rectcoil(ECS,r1,r2,L,I) ;

Homogeneous solenoid with length and thickness.

ECS Element Coordinate System.

r1 Inner radius of the coil [m].

r2 Outer radius of the coil [m].

L Length of the coil [m].

I Total current through the coil [A].

To calculate the field on-axis the field of a single current loop is integrated in both the z- and r-direction:

$$
B (z, r) = \int_ {\mathbf {r} 1} ^ {\mathbf {r} 2} \int_ {z - \mathbf {L} / 2} ^ {z + \mathbf {L} / 2} \frac {\mu_ {0} \mathbf {I} r ^ {2}}{2 (r ^ {2} + z ^ {2}) ^ {\frac {3}{2}}} d z d r \tag {4.99}
$$

The field off-axis is approximated using a 4th-order power series expansion [14].

$$
B _ {z} (z, r) = B (z) - \frac {1}{4} B ^ {\prime \prime} (z) r ^ {2} + \frac {1}{6 4} B ^ {(4)} (z) r ^ {4}
$$

$$
B _ {r} (z, r) = - \frac {1}{2} B ^ {\prime} (z) r + \frac {1}{1 6} B ^ {(3)} (z) r ^ {3} \tag {4.100}
$$

The fields are only correct near the z-axis of the element.

## 4.6.13 Rectmagnet

rectmagnet(ECS,a,b,Bfield,dl,b1,b2);

Rectangular magnet with fringe fields.

ECS Element Coordinate System

a Length of the magnet in x-direction [m].

b Length of the magnet in z-direction [m].

Bfield Maximum magnetic field [T].

dl Fringe field offset for the magnet entry and exit planes [m] to change the effective length.

b1 First coefficient of the fringe fields Enge function [m–1 ]. A value of 0 disables fringe fields.

b2 Second order coefficient of the fringe fields Enge function [m–2]. Typically 0.

This element models a rectangular magnet with a magnetic field-component Bfield in the y-direction in the region –½ a < x < ½ a and –½ b < z < ½ b, see Figure 4-11.

![](images/cdab97fd2fb6242416cf9e3c01de6ca3a48ed944579fdb14364d07df2b75f07b.jpg)

<details>
<summary>text_image</summary>

X
a
b
z
</details>

Figure 4-11: Geometry of rectmagnet.

The entrance and exit sides, assuming the z-direction as propagation direction of the particles, have fringe fields analogous to the fringe fields of the sectormagnet element. A reasonable estimate for b1 is 2/gap, and we recommend a zero value for both dl and b2. Please see the documentation of the sectormagnet element for a detailed description of the fringe fields.

## 4.6.14 Sectormagnet

sectormagnet(fromCCS,toCCS,[finalCCS],R,Bfield,[phiin,phiout,dl,b1,b2]);

Sector magnet with options for rotated pole faces and fringe fields.

fromCCS Name of the CCS the particles start on.

<table><tr><td>toCCS</td><td>Name of the CCS the particles are bended to.</td></tr><tr><td>finalCCS</td><td>Name of the CCS where to position the magnet.</td></tr><tr><td>R</td><td>Radius of the bend [m].</td></tr><tr><td>Bfield</td><td>Maximum magnetic field [T] in the negative y-direction. Normally this is  $\pm mc\gamma\beta/qR$ .</td></tr><tr><td>phiin</td><td>Angle of incident pole face [rad]. Specify 0 for normal incidence.</td></tr><tr><td>phiout</td><td>Angle of exit pole face [rad]. Specify 0 for normal incidence.</td></tr><tr><td>d1</td><td>Fringe field offset for the magnet’s entry and exit planes [m] to change the effective length.</td></tr><tr><td>b1</td><td>First coefficient of the fringe fields Enge function [ $m^{-1}$ ]. A value of 0 disables fringe fields.</td></tr><tr><td>b2</td><td>Second order coefficient of the fringe fields Enge function [ $m^{-2}$ ]. Typically 0.</td></tr></table>

This element models a bending magnet with a B field perpendicular to the z-directions of both the fromCCS and toCCS coordinate systems. The geometry is that of a wedge with the two straight sides perpendicular to the zdirections of the specified coordinate systems. When the z-axes do not intersect, or when they are parallel, this element can not be used. Please use the isectorbend element to model an indexed sectorbend, i.e. a sectorbend with a quadrupole component.

The optional phiin and phiout parameters can be used to specify the angle (with respect to normal incidence) of the input and output pole faces in the bending plane. A positive angle means that the total angle of the ‘wedge’ will decrease. This is shown schematically in Figure 4-12.

![](images/581fd3862fc7f34c068c39037c24d8861bbbcf9fde5460be1dae0a4a3a4bb436.jpg)

<details>
<summary>text_image</summary>

phiin
fromCCS
R
phiout
toCCS
</details>

Figure 4-12: Geometry of the sectormagnet, with positive values for phiin and phiout.

The fringe fields are modeled as a second order Enge function, given on-axis by [15]

$$
B _ {y} (z, y = 0) = \frac {1}{1 + \exp (\mathbf {b 1} (z - \mathbf {d 1}) + \mathbf {b 2} (z - \mathbf {d 1}) ^ {2})} \tag {4.101}
$$

in the coordinate system shown in Figure 4-13. The parameter dl changes the effective length of the magnet, while b1 affects the steepness of the drop-off of the magnetic field. The second order correction, given by parameter b2, is implemented but should be used with care as it can reverse the field drop-off at a distance far away from the magnet.

![](images/ca885b2514989b6ccddc9f98be49462777dcaea3891abb09a0c201022b1d158d.jpg)

<details>
<summary>text_image</summary>

Particles are removed here
gap
y
z
d1
Particles are removed here
Typical By field on-axis
z=0
</details>

Figure 4-13: Fringe fields of the sectormagnet.

GPT removes all particles outside the gap region from the simulation. This is at a distance $| y | \geq \pi / { \bf { b } } \mathbf { 1 }$ .

There are a number of ways to obtain the parameters dl, b1 and b2. Arguably the best method is to fit equation (1) to a measured field-profile of the magnet to be simulated. Second best is to use the ‘field integral’ FINT, such as used in MAD, and given by:

$$
\frac {1}{\mathbf {b 1}} = g \cdot \text { FINT } = \int \frac {B _ {y} (s) \left(B _ {0} - B _ {y} (s)\right)}{B _ {0} ^ {2}} d s \tag {[4.102]}
$$

where B0 is the nominal field inside the magnet in [T] and g the gap of the dipole in [m]. If everything else fails, a reasonable average value for b1 is 2/gap. As mentioned before, we recommend a zero value for b2.

The normal use of the sectormagnet element is that the specified radius of the bend is the ‘effective radius’, based on the magnetic properties of the magnet. In that case, the dl parameter is (almost) zero and in any case far smaller than the size of the gap. To ease interpretation of the simulation results, dl can be used to fine-tune the magnet such that the particles exist the magnet exactly on-axis.

If on the other hand the radius parameter is based on the physical dimensions of the magnet, than the dl parameter should be used to specify how far the fringe fields extend out of the magnet. This is typically in the order of the size of the gap. In that case, the correct value for dl is approximated by:

$$
\mathbf {d l} = \int \frac {B _ {y} (s)}{B _ {0}} - \mathrm{H} (s) d s \tag {4.103}
$$

where H(s) is the Heaviside unit step function.

To disable fringe-field calculations, both b1 and b2 must be set to 0. This is not recommended, as it slows down simulation speed considerably due to the resulting discontinuous field, especially in combination with spacecharge calculations.

The full expression for the magnetic field used in this element are given by [16].

$$
B _ {y} = \frac {- B (1 + e ^ {f} \cos (h))}{1 + 2 e ^ {f} \cos (h) + e ^ {2 f}}
$$

$$
B _ {z} = \frac {B (e ^ {f} \sin (h))}{1 + 2 e ^ {f} \cos (h) + e ^ {2 f}} \tag {[4.104]}
$$

${ \mathrm { w i t h ~ } } f = \mathbf { b 1 } z + \mathbf { b 2 } ( z ^ { 2 } - y ^ { 2 } ) { \mathrm { ~ a n d ~ } } h = y ( \mathbf { b 1 } + 2 \mathbf { b 2 } z ) .$

We realize that fringe fields exist in all kinds of shapes and forms, and that these expressions model only a limited number of actual fields. On the other hand, it is our experience that the exact shape of the fringe fields does in many cases not affect the overall simulation results significantly. If needed, accurate modeling of all different shapes is possible with the map3D\_B element in combination with an external field solver. In that case, the CCSflip element might be needed to ‘manually’ move the particles from one coordinate system to the other.

## 4.6.14.1 Coordinate systems

Apart from position and momentum coordinates, particles in a GPT simulations also hold a reference to a coordinate system. By default this starts at "wcs", the so-called World Coordinate System. Only beamline components specified relative to the particle’s coordinate system are visible to the particles and all other beamline components are ignored. Only two elements can transfer particles from one coordinate system to another coordinate system: sectormagnet and ccsflip. Usually the built-in coordinate system transfer of a sectormagnet is exactly what is desired, but there are use-cases where it is conceptually easier to run the whole simulations in wcs. In that case finalCCS is an elegant way to accomplish this.

If finalCCS is not specified, half a bending magnet is constructed on the fromCCS and the other half on the toCCS. When a particle leaves one half of the bending magnet it is placed on the other coordinate system to go through the remaining part of the bend. Both half magnets are local elements and are not allowed to overlap other local elements.

In case finalCCS is specified, the fields remain the same but the entire magnet is positioned in the given coosrinate system, typically "wcs".

## 4.6.14.2 Example

An example inputfile sector.in with two sectormagnets in a half-chicane configuration is given below. Particles start in the origin of the "wcs"coordinate system. They are subsequently bent in the zx-plane onto the "bend" coordinate system using the first sectormagnet. The downstream second sectormagnet bends the particles in the opposite direction onto coordinate system "straight", causing a total offset d=0.1 m. It is crucial to get the sign of the B-field correct, as otherwise particles are -without warning- deflected in the wrong direction.

This example does not contain any additional elements, but these can easily be placed with respect to the "wcs", "bend" or "straight" coordinate systems. Spacecharge effects can be added using the spacecharge3Dmesh element. Output is provided as snapshots, 20 ns apart in this case, and such output works well for plotting trajectories. In a later stage it is more useful to work with screen output, and the last line shows this as an example. Output is written when particles pass the z=1 m plane, as measured in the "straight" coordinate system. Without the last parameter, output is written relative to the default "wcs" coordinate system. This implies that the center of the bunch would be at x=0.1 m. Although technically correct, in most cases this is not desired. The extra "straight" as last parameter forces GPT to write output relative to the coordinate system after the last bend, having an average x of zero.

```txt
1. # GPT example inputfile for a half chicane
2.
3. # --beam parameters--
4.    N=100 ;    # Number of particles
5.    zlen=0.5e-3 ;    # bunch length [m]
6.    R=1.0e-3 ;    # Bunch radius [m]
7.    gamma=30 ;    # Bunch energy []
8.
9. # --position particles using particle sets--
10.    setparticles( "beam", N, me, qe, 0) ;
11.    setzdist("beam","g", 0, zlen,3,3) ;    # Gaussian longitudinal distribution
12.    setrxydist( "beam", "u", R/2,R) ;    # Uniform radial distribution
13.    setphidist( "beam", "u", 0,2*pi) ;    # Fill xy phase space
14.    setGdist( "beam", "g", gamma, 0,3,3) ;    # Fixed energy, no energy spread
15.
16. # --sectormagnet parameters--
17.    Bfield=0.085 ;    # Magnetic field [T]
18.    angle=17 ;    # Bend angle [degrees]
19.    d=0.1 ;    # Parallel translation [m]
20.    phiin=4.3 ;    # Entrance pole face [degrees]
21.    phiout=4.34 ;    # Exit pole face [degrees]
22.    dl=-0.7e-3 ;    # Field extends
23.    b1=44 ;    # b1=2/gap, gap=45 mm
24.    b2=0 ;    # No second order effects
25.
26. # --half chicane consisting of 2 sectormagnets--
27.    beta = sqrt(gamma*gamma-1)/gamma ;
28.    Rbend = -me*c*gamma*beta/(qe*Bfield) ;  # Mind the SIGN!
29.    Lbend = d/sin(angle/deg) ;
30.
31.    ccs("wcs" , 0,0,1,    cos(angle/deg),0,-sin(angle/deg), 0,1,0, "bend") ;
32.    ccs("bend", 0,0,Lbend, cos(angle/deg),0, sin(angle/deg), 0,1,0, "straight") ;
33.    sectormagnet("wcs" ,"bend"   , Rbend, Bfield, phiin/deg,phiout/deg, dl, b1, b2);
34.    sectormagnet("bend","straight", Rbend, Bfield, phiin/deg,phiout/deg, dl, b1, b2);
35.
36. # --output--
37.    accuracy(6) ;
38.    ns = 1e-9 ;
39.    tout( 0*ns,20*ns,0.05*ns );
40. # screen("straight","I", 1, "straight") ;
```

Typical lines to run the above example are:

1. gpt -o sector.gdf sector.in  
2. gdfa -o avgs.gdf sector.gdf time avgx avgy avgz avgG stdx stdy stdz stdG avgfBy  
3. gdftrans -o traj.gdf sector.gdf time x y z

## 4.6.15 Sextupole

sextupole(ECS,L,G) ;

Hard edged sextupole lens.

ECS Element Coordinate System.

L Length of the sextupole [m].

G Magnetic field gradient in [T/m2 ]. Please see the field-equations carefully, as our definition gives magnetic fields a factor of 2 stronger compared to other codes and analytical theory5 .

![](images/7e3d6c2e16abc69ec1fc2c65a36fca965b63067e18bce2cb87e9dba0038e7eb4.jpg)

<details>
<summary>natural_image</summary>

Vector field pattern with arrows indicating direction (no text or symbols)
</details>

![](images/3b087906eeff9ac0de4355cff1c977c93a3822f3de23455638c4980d8996216c.jpg)

<details>
<summary>natural_image</summary>

Abstract geometric pattern with concentric curved lines forming a star-like shape (no text or symbols)
</details>

Figure 4-14: Magnetic field in the xy-plane and corresponding scalar potential.

The B field and scalar potential generated by this element are given:

$$
\mathbf {B} = \left\{ \begin{array}{l l} \mathbf {G} \left( \begin{array}{c} 2 x y \\ x ^ {2} - y ^ {2} \\ 0 \end{array} \right) & \text { if } | z | <   \frac {1}{2} \mathbf {L} \\ 0 & \text { otherwise } \end{array} \right.
$$

$$
\Phi = \frac {\mathbf {G}}{3} (y ^ {3} - 3 x ^ {2} y) \tag {4.105}
$$

## 4.6.16 Solenoid

solenoid(ECS,R,I) ;

Single turn solenoid.

ECS Element Coordinate System.

R Radius of the solenoid [m]

I Current through the solenoid [A].

![](images/9dd642c2dc3152d1d9012d3de85dd4663d8bcf57641aeb000fcaf037bd3b7f3b.jpg)

<details>
<summary>natural_image</summary>

Grid of black arrows pointing in various directions (no text or symbols)
</details>

Figure 4-15: Magnetic field in the xz-plane.

The solenoid is modeled as a circle centered around the origin in the xy-plane with radius R carrying a current I. The resulting magnetic field is directed in the positive z-direction, within the current loop. The vector potential of the magnetic field is given in spherical coordinates by [17, pp. 117]:

$$
A _ {\varphi} (r, \theta) = \frac {\mu_ {0} \mathbf {I R}}{4 \pi} \int_ {0} ^ {2 \pi} \frac {\cos (\varphi)}{\sqrt {R ^ {2} + r ^ {2} - 2 R r \sin (\theta) \cos (\varphi)}} d \varphi \tag {4.106}
$$

The magnetic field is calculated from $\mathbf { B } = \nabla \times \mathbf { A }$ . The integral and rotation are calculated analytically.

As the field is defined everywhere and no approximations are made, this element is very useful to study aberrations in solenoid lens systems.

## 4.7 Field maps

This section describes the built-in elements capable of handling external field maps created by external software. The 1D models use 2nd order splines, all other elements use 1st order interpolation and require a rectangular grid aligned with the axes. Before use, the output of the external software much be converted to GDF format using the utility programs ASCI2GDF and RAW2GDF, see sections 3.2 and 3.19 respectively. Output created by one of the SUPERFISH [5] set of codes can be converted using FISH2GDF, see see section 3.4.

4.7.1 map1D\_B.. . 186  
4.7.2 map1D\_E.. . 187  
4.7.3 map1D\_TM . . 188  
4.7.4 Map2D\_B . .. 188  
4.7.5 Map2D\_E . . 189  
4.7.6 Map2D\_Et .... . 190  
4.7.7 Map2Dr\_E .. . 190  
4.7.8 Map2D\_V... . 191  
4.7.9 Map25D\_E . . 191  
4.7.10 Map25D\_B . . 192  
4.7.11 map25D\_TM . . 192  
4.7.12 Map3D\_E . . 193  
4.7.13 Map3D\_TM. . 194  
4.7.14 Map3D\_Ecomplex... . 195  
4.7.15 Map3D\_Hcomplex .... . 196  
4.7.16 Map3D\_V.... . 196  
4.7.17 Map3D\_B . . 197  
4.7.18 Map3D\_remove..... . 198

The zero position for z in the GDF file containing the field map is always placed at the origin of the ECS specified in the field map element syntax. Therefore, map3D\_E("wcs","z",position, ... ) sets the z=0 position in the field map at z=position in GPT.

If a binary file named outbin consists of four arrays, the r- and z- coordinates and the radial and longitudinal electric field, and is located in the current directory then

raw2gdf -o outbin.gdf outbin r 1 z 1 Er 1 Ez 1

converts the file to the GDF format. Because GPT uses SI units, any non-SI parameter must be converted using the multiplication factors. For example, if the coordinates are specified in cm and the electric field is in V/cm, the following line can be used to convert all units to SI:

raw2gdf -o outbin.gdf outbin r 0.01 z 0.01 Er 100 Ez 100

Analogously, an ASCII file named outfile.txt can be converted using:

asci2gdf -o outbin.gdf outfile.txt r 0.01 z 0.01 Er 100 Ez 100

A file created by SF7 of the SUPERFISH codes can be directly converted using:

fish2gdf –o outbin.gdf outsf7

Once the file has been converted, the field map can be used in a GPT inputfile as demonstrated in the following example:

```txt
1. # GPT Inputfile demonstrating the use of map2D_E
2.
3. # Start a particle at 0,0,0 with v=0.5 c
4. startpar("wcs", "I", 0,0,0, 0,0,0.5);
5.
6. position = 1;
7.
8. map2D_E("wcs", "z", position, # Position field map around z=1
9. "outbin.gdf", # Read data from file outbin.gdf
10. "r", "z", # r and z coordinates
11. "Er", "Ez", 1 # Er and Ez are multiplied by 1
12. );
13.
14. tout(0,4/c,0.1/c); # Output every 0.1/c till t=4/c
```

## 4.7.1 map1D\_B

map1D\_B(ECS,mapfile.gdf,Z,Bz,Bfac,[dB,[d2B,[d3B,[d4B,[d5B,[d6B,[d7B]]]]]]])

Cylindrically symmetric magnetostatic field specified as on-axis table of Bz samples

ECS Element Coordinate System.
filename Filename of GDF file containing the Ez samples along the z-axis.
z Name of array in the file specifying the z-coordinates.
Bz Name of array specifying the longitudinal magnetic field on-axis at all z-coordinates.
Bfac Multiplication factor for the magnetic field.
dB Optional name of array specifying first order derivative d Bz/dz at all z-coordinates.
d2B Optional name of array specifying second order derivative $d^{2}$ Bz/dz $^{2}$ at all z-coordinates.
...

This element provides cylindrically symmetric magnetostatic ‘solenoid’ fields from a user-specified table of onaxis Bz versus z samples. The off-axis fields are estimated from either computed or user-specified derivative information. Consequently, the resulting fields are only correct near the z-axis of the element. Please consider the map25D\_B and map3D\_B elements for fields that are not cylindrically symmetric or if higher off-axis accuracy is needed.

Cylindrically symmetric magnetostatic fields can be expanded from an on-axis field Bz(z) using [14]:

$$
A _ {\phi} (z, r) = \sum_ {k = 0} ^ {\infty} \frac {(- 1) ^ {k}}{k ! (k + 1) !} \left(\frac {r}{2}\right) ^ {2 k + 1} \frac {d ^ {2 k} B _ {z} (z)}{d z ^ {2 k}} \tag {4.107}
$$

where $\mathbf { B } ( z , r ) = \nabla \times A _ { \phi } ( z , r )$ . If only the on-axis field is specified, a so-called ‘natural cubic spline’ is calculated from the given (z,Bz) points to obtain 2nd order derivative data. This results in the following fields6 :

$$
\begin{array}{l} B _ {r} (z, r) = - \frac {1}{2} r \mathbf {B} \mathbf {z} ^ {\prime} (z) \\ B _ {z} (z, r) = \mathbf {B} \mathbf {z} (z) - \frac {1}{4} r ^ {2} \mathbf {B} \mathbf {z} ^ {\prime \prime} (z) \end{array} \tag {4.108}
$$

The accuracy of the off-axis fields can be substantially improved by providing additional derivative data using the dB, d2B, d3B, etc parameters. In that case the user-specified derivatives up to 7nd order are used resulting in the following fields:

$$
\begin{array}{l} B _ {r} (z, r) = - \frac {r \mathbf {d B} (z)}{2} + \frac {r ^ {3} \mathbf {d 3 B} (z)}{1 6} - \frac {r ^ {5} \mathbf {d 5 B} (z)}{3 8 4} + \frac {r ^ {7} \mathbf {d 7 B} (z)}{1 8 4 3 2} \\ B _ {z} (z, r) = \operatorname{Ez} (z) - \frac {r ^ {2} \mathbf {d 2 B} (z)}{4} + \frac {r ^ {4} \mathbf {d 4 B} (z)}{6 4} - \frac {r ^ {6} \mathbf {d 6 B} (z)}{2 3 0 4} \tag {4.109} \\ \end{array}
$$

The data points specified in the GDF file filename need to be sorted in ascending z-order, but do not need to be equidistant. It is recommended to specify more points at those positions where the field fluctuates.

To keep map1D\_E as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have thus to be specified on the commandline.

Example:

```javascript
map1D_B("wcs", "z", 1, "Bfield.gdf", "z", "Bz", 5);
```

Where the file Bfield.gdf is created from the ASCII file bfield.txt:  
```txt
1. # Example Bfield. z in [mm] and Bz in [Gauss]
2. z Bz
3. 0 0
4. 1 10
5. 2 21
6. 3 33
7. 4 46
8. 5 60
9. 6 75
10. 7 91
11. 8 108
12. ... ...
```

Conversion from ASCII to GDF format and conversion of the units to the MKS system used by GPT can be done simultaneously by ASCI2GDF with the following command:

```batch
asci2gdf -o bfield.gdf bfield.txt z 1e-3 Bz 1e-4
```

## 4.7.2 map1D\_E

map1D\_E(ECS,mapfile.gdf,Z,Ez,Efac,[dE,[d2E,[d3E,[d4E,[d5E,[d6E,[d7E]]]]]]])  
Cylindrically symmetric electrostatic field specified as an on-axis table of Ez samples  
ECS Element Coordinate System.
filename Filename of GDF file containing the Ez samples along the z-axis.
z Name of array in the file specifying the z-coordinates.
Ez Name of array specifying the longitudinal electric field on-axis at all z-coordinates.
Efac Multiplication factor for the electric field.
dE Optional name of array specifying first order derivative d Ez/dz at all z-coordinates.
d2E Optional name of array specifying second order derivative $d^{2}$ Ez/dz $^{2}$ at all z-coordinates.
...

This element provides cylindrically symmetric electrostatic fields from a user-specified table of on-axis Ez versus z samples. The off-axis fields are estimated from either computed or user-specified derivative information. Consequently, the resulting fields are only correct near the z-axis of the element. Please consider the map25D\_E and map3D\_E elements for fields that are not cylindrically symmetric or if higher off-axis accuracy is needed.

Cylindrically symmetric electrostatic fields can be expanded from an on-axis potential V(z) using [14]:

$$
V (z, r) = \sum_ {k = 0} ^ {\infty} \frac {(- 1) ^ {k}}{(k !) ^ {2}} \left(\frac {r}{2}\right) ^ {2 k} \frac {d ^ {2 k} V (z)}{d z ^ {2 k}} \tag {[4.110]}
$$

where $\mathbf { E } ( z , r ) = - \pmb { \nabla } V ( z , r )$ . If only the on-axis field is specified, a so-called ‘natural cubic spline’ is calculated from the given (z,Ez) points to obtain 2nd order derivative data. This results in the following fields7 :

$$
E _ {r} (z, r) = - \frac {1}{2} r \mathbf {E z} ^ {\prime} (z)
$$

$$
E _ {z} (z, r) = \mathbf {E z} (z) - \frac {1}{4} r ^ {2} \mathbf {E z} ^ {\prime \prime} (z) \tag {4.111}
$$

The accuracy of the off-axis fields can be substantially improved by providing additional derivative data using the dE, d2E, d3E, etc parameters. In that case the user-specified derivatives up to 7nd order are used resulting in the following fields:

$$
E _ {r} (z, r) = - \frac {r \mathbf {d E} (z)}{2} + \frac {r ^ {3} \mathbf {d 3 E} (z)}{1 6} - \frac {r ^ {5} \mathbf {d 5 E} (z)}{3 8 4} + \frac {r ^ {7} \mathbf {d 7 E} (z)}{1 8 4 3 2}
$$

$$
E _ {z} (z, r) = \operatorname{Ez} (z) - \frac {r ^ {2} \mathbf {d 2 E} (\mathrm{z})}{4} + \frac {r ^ {4} \mathbf {d 4 E} (\mathrm{z})}{6 4} - \frac {r ^ {6} \mathbf {d 6 E} (\mathrm{z})}{2 3 0 4} \tag {4.112}
$$

The data points specified in the GDF file filename need to be sorted in ascending z-order, but do not need to be equidistant. It is recommended to specify more points at those positions where the field fluctuates.

To keep map1D\_E as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have thus to be specified on the commandline.

## 4.7.3 map1D\_TM

map1D\_TM(ECS,filename,z,Ez,fac,phi,w);

Reads a 1D table of Ez samples on-axis from the specified GDF file and extrapolates these to a cylindrical symmetric field map for a TM mode cavity.

ECS Element Coordinate System.

filename Filename of GDF file containing the Ez-samples along the z-axis.

z Name of array in the file specifying the z-coordinates.

Ez Name of array in the file specifying the longitudinal electric field on-axis.

fac Multiplication factor for all fields.

phi Phase factor: ? in radians.

w Angular frequency: ?.

The fields generated by this element are derived from:

$$
E _ {z} (r, z) = E _ {z} (z) \cos (\omega t + \varphi)
$$

$$
E _ {r} (r, z) = - \frac {1}{2} r E _ {z} ^ {\prime} (z) \cos (\omega t + \varphi) \tag {4.113}
$$

$$
B _ {\varphi} (r, z) = \frac {r \omega}{2 c ^ {2}} E _ {z} (z) \sin (\omega t + \varphi)
$$

These fields are only correct near the z-axis of the element. The map25D\_TM element can be used to specify offaxis field information.

A so-called ‘natural cubic spline’ is calculated from the given (z,Ez) points. It is recommended to specify more points at those positions where the first derivative fluctuates significantly.

To keep map1D\_TM as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have thus to be specified on the commandline.

The datapoints specified in the GDF file filename need to be sorted in ascending z-order, but do not need to be equidistant.

## 4.7.4 Map2D\_B

map2D\_B(ECS,mapfile.gdf,r,z,Br,Bz,Bfac) ;

Reads a 2D cylindrical symmetric field map for the magnetic field from the specified GDF file.

ECS Element Coordinate System.

mapfile Filename of GDF file containing the fields.

r Name of array in the file with the r-coordinates [m].

z Name of array in the file with the z-coordinates [m].

Br Name of array in the file with the radial magnetic field [T].

Bz Name of array in the file with the longitudinal magnetic field [T].

Bfac Multiplication factor for the magnetic field.

To keep map2D\_B as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have thus to be specified on the commandline.

The rows specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the r- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. rmin, rmax, and rdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

To calculate the fields, first the four datapoints around the particle position are determined. They are numbered 1 to 4 as shown in Figure 4-16.

![](images/405eac24bf94f9251dec36a1db192bb10cec4466e71fd651e6ea81a9c67ecdec.jpg)

<details>
<summary>text_image</summary>

R
2 | 3
ΔR u (R,z)
t
1 Δ 4 z
</details>

Figure 4-16: Datapoints around the particle position (R,z).

The relative distances t and u are calculated using:

$$
t = \frac {(R - R _ {1})}{\Delta R}
$$

$$
u = \frac {(z - z _ {1})}{\Delta z} \tag {4.114}
$$

Bilinear interpolation of the magnetic field yields:

$$
B _ {r} = (1 - t) (1 - u) B r _ {1} + t (1 - u) B r _ {2} + t u B r _ {3} + (1 - t) u B r _ {4}
$$

$$
B _ {\varphi} = 0 \tag {4.115}
$$

$$
B _ {z} = (1 - t) (1 - u) B z _ {1} + t (1 - u) B z _ {2} + t u B z _ {3} + (1 - t) u B z _ {4}
$$

Within the element, the magnetic field is continuous in all directions.

## 4.7.5 Map2D\_E

map2D\_E(ECS,mapfile.gdf,r,z,Er,Ez,Efac) ;

Reads a 2D cylindrical symmetric field map for the electric field from the specified GDF file.

ECS Element Coordinate System.

mapfile Filename of GDF file containing the fields.

r Name of array in the file with the r-coordinates [m]

z Name of array in the file with the z-coordinates [m].

Er Name of array in the file with the radial electric field [V/m].

Ez Name of array in the file with the longitudinal electric field [V/m].

Efac Multiplication factor for the electric field.

To keep map2D\_E as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDFfile thus have to be specified on the commandline.

The rows specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the r-and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. rmin, rmax, and rdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

Bilinear interpolation of the electric field yields:

$$
E _ {r} = (1 - t) (1 - u) E r _ {1} + t (1 - u) E r _ {2} + t u E r _ {3} + (1 - t) u E r _ {4}
$$

$$
E _ {\varphi} = 0 \tag {4.116}
$$

$$
E _ {z} = (1 - t) (1 - u) E z _ {1} + t (1 - u) E z _ {2} + t u E z _ {3} + (1 - t) u E z _ {4}
$$

Within the element, the electric field is continuous in all directions.

## 4.7.6 Map2D\_Et

Map2D\_Et(ECS,mapfile.gdf,r,z,Er,Ez,fac,tau) ;

Reads a 2D electrostatic field-profile assuming linearly increasing amplitude as function of time.

ECS Element Coordinate System.
mapfile Filename of GDF file containing the fields.
r Name of array in the file specifying the r-coordinates.
z Name of array in the file specifying the z-coordinates.
Er Name of array in the file specifying the electric field in the r-direction.
Ez Name of array in the file specifying the electric field in the z-direction.
fac Multiplication factor for the fields.
tau Inverse slope [s].

The electromagnetic fields of this element are given by:

$$
\mathbf {E} _ {z, r} (z, r, t) = \mathbf {E} _ {z, r} (z, r) \frac {t}{\mathbf {t a u}}
$$

$$
\mathbf {B} _ {\varphi} (z, r, t) = \frac {1}{r c ^ {2} \mathbf {t a u}} \int_ {0} ^ {r} r ^ {\prime} E _ {z} (z, r ^ {\prime}) d r ^ {\prime} \tag {4.117}
$$

where $\mathbf { E } _ { \mathrm { z , r } } ( z , r )$ is read from mapfile and interpolated analogous to the map2D\_E element. To prevent efficiency degradation, the magnetostatic field is pre-computed only once and stored in memory at the very beginning of the simulation.

Please note that a linear slope as function of time is the only time-dependent function that can be used as multiplication factor for an electrostatic field map.

The datapoints specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the r- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e zmin, zmax, and zdelta, are extracted. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

## 4.7.7 Map2Dr\_E

map2Dr\_E(ECS,mapfile.gdf,x,z,Ex,Ez,L,Efac) ;

Reads a 2D field map in the zx-plane for the electric field from the specified GDF file.

ECS Element Coordinate System.
mapfile Filename of GDF file containing the fields.
x Name of array in the file with the x-coordinates [m].
z Name of array in the file with the z-coordinates [m]
Ex Name of array in the file with the electric field in x-direction [V/m].
Ez Name of array in the file with the electric field in z-direction [V/m].
L ‘Thickness’ of field map [m] in y-direction.
Efac Multiplication factor for the electric field.

To keep map2Dr\_E as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the z- and x-directions for convenient internal use. From this sorted data the grid characteristics, i.e. zmin, zmax, and zdelta. are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

The field map is only active when $\scriptstyle | y | < \pm , \pmb { \mathrm { z } } / 2$ . In that case, bilinear interpolation of the electric field yields:

$$
\begin{array}{l} E _ {x} = (1 - t) (1 - u) E x _ {1} + t (1 - u) E x _ {2} + t u E x _ {3} + (1 - t) u E x _ {4} \\ E _ {y} = 0 \tag {4.118} \\ \end{array}
$$

$$
E _ {z} = (1 - t) (1 - u) E z _ {1} + t (1 - u) E z _ {2} + t u E z _ {3} + (1 - t) u E z _ {4}
$$

Within the element, the electric field is continuous in all directions.

## 4.7.8 Map2D\_V

map2D\_V(ECS,mapfile.gdf,r,z,V,Vfac,[Vtype]) ;

Reads a 2D cylindrical symmetric field map for the electric potential from the specified GDF file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>r</td><td>Name of array in the file with the r-coordinates [m]</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates [m]</td></tr><tr><td>v</td><td>Name of array in the file with the electric potential [V].</td></tr><tr><td>Vfac</td><td>Multiplication factor for the electric potential.</td></tr><tr><td>Vtype</td><td>Interpolation method for v. Must be lin.</td></tr></table>

To keep map2D\_V as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the r- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. rmin, rmax, and rdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

When the interpolation type for the electric potential is ‘Lin’, a bilinear interpolation is performed. The source code allows other interpolation types to be implemented, but currently the only available interpolation type is ‘Lin’.

When the electric potential is specified, the electric field is calculated using ? = −∇? = −grad ? which yields the following using the bilinear interpolation method for potential V:

$$
\begin{array}{l} E _ {r} = \frac {(1 - u) V _ {1} - (1 - u) V _ {2} - u V _ {3} + u V _ {4}}{\Delta R} \\ E _ {\varphi} = 0 \end{array} \tag {4.119}
$$

$$
E _ {z} = \frac {(1 - t) V _ {1} + t V _ {2} - t V _ {3} - (1 - t) V _ {4}}{\Delta z}
$$

Please note that because the potential is interpolated linearly, its derivative E is constant between the gridpoints. This results in discontinuities in the electric field. A higher-order interpolation is needed to produce a continuous electric field. Therefore it is currently more accurate to use the electric field in a simulation than the potential.

## 4.7.9 Map25D\_E

map25D\_E(ECS,mapfile.gdf,r,z,Er,Ephi,Ez,Efac) ;

Reads a 2.5D cylindrical symmetric field map for the electric field from the specified GDF file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>r</td><td>Name of array in the file with the r -coordinates [m].</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates [m].</td></tr><tr><td>Er</td><td>Name of array in the file with the radial electric field [V/m].</td></tr><tr><td>Ephi</td><td>Name of array in the file with the azimuthal electric field [V/m].</td></tr><tr><td>Ez</td><td>Name of array in the file with the longitudinal electric field [V/m].</td></tr><tr><td>Efac</td><td>Multiplication factor for the electric field.</td></tr></table>

To keep map25D\_E as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the r- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. rmin, rmax, and rdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

Bilinear interpolation of the electric field yields:

$$
E _ {r} = (1 - t) (1 - u) E r _ {1} + t (1 - u) E r _ {2} + t u E r _ {3} + (1 - t) u E r _ {4}
$$

$$
E _ {\varphi} = (1 - t) (1 - u) E \varphi_ {1} + t (1 - u) E \varphi_ {2} + t u E \varphi_ {3} + (1 - t) u E \varphi_ {4} \tag {4.120}
$$

$$
E _ {z} = (1 - t) (1 - u) E z _ {1} + t (1 - u) E z _ {2} + t u E z _ {3} + (1 - t) u E z _ {4}
$$

The electric field is continuous in all directions. The angular electric field is not chosen to be zero, as is the case when using map2D\_E.

## 4.7.10 Map25D\_B

map25D\_B(ECS,mapfile.gdf,r,z,Br,Bphi,Bz,Bfac) ;

Reads a 2.5D cylindrical symmetric field map for the magnetic field from the specified GDF file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>r</td><td>Name of array in the file with the r-coordinates [m]</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates [m]</td></tr><tr><td>Br</td><td>Name of array in the file with the radial magnetic field [T].</td></tr><tr><td>Bphi</td><td>Name of array in the file with the angular magnetic field [T].</td></tr><tr><td>Bz</td><td>Name of array in the file with the longitudinal magnetic field [T].</td></tr><tr><td>Bfac</td><td>Multiplication factor for the magnetic field.</td></tr></table>

To keep map25D\_B as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file filename don’t need to be in any particular order, because the complete set is first sorted in the r- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. rmin, rmax, and rdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

Very similar, bilinear interpolation of the magnetic field yields:

$$
B _ {r} = (1 - t) (1 - u) B r _ {1} + t (1 - u) B r _ {2} + t u B r _ {3} + (1 - t) u B r _ {4}
$$

$$
B _ {\varphi} = (1 - t) (1 - u) B \varphi_ {1} + t (1 - u) B \varphi_ {2} + t u B \varphi_ {3} + (1 - t) u B \varphi_ {4} \tag {4.121}
$$

$$
B _ {z} = (1 - t) (1 - u) B z _ {1} + t (1 - u) B z _ {2} + t u B z _ {3} + (1 - t) u B z _ {4}
$$

The magnetic field is continuous in all directions, but please note that if ∇ ⋅ ? ≠ 0 in the original datafile, the effect of magnetic monopoles is simulated.

## 4.7.11 map25D\_TM

map25D\_TM(ECS,mapfile.gdf,r,z,Er,Ez,Bphi,ffac,k,phi,w)

Reads a 2.5D cylindrical symmetric field map of a cavity in TM-mode from the specified GDF file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>r</td><td>Name of array in the file with the r-coordinates [m].</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates [m].</td></tr><tr><td>Er</td><td>Name of array in the file with the radial electric field [V/m].</td></tr><tr><td>Ez</td><td>Name of array in the file with the longitudinal electric field [V/m].</td></tr><tr><td>Bphi</td><td>Name of array in the file with the angular magnetic field [T].</td></tr><tr><td>ffac</td><td>Multiplication factor for the electromagnetic field.</td></tr><tr><td>k</td><td>Longitudinal wavenumber k in [m-1]. Must be zero for the simulation of a standing wave cavity.</td></tr><tr><td>phi</td><td>RF phase offset: φ.</td></tr><tr><td>w</td><td>Angular frequency: ω in [s-1].</td></tr></table>

To keep map25D\_TM as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The rows specified in the GDF file mapfile don’t need to be in any particular order, because the complete set is first sorted in the r- and z-directions for convenient internal use. From this sorted data the grid characteristics, i.e. rmin, rmax, and rdelta, are calculated. It is verified that all the grid points are present and lie within a range of $\pm \Delta 1 0 ^ { - 3 }$ off their optimal position, where ∆ is the grid spacing in the corresponding direction.

Very similar to map25D\_B, bilinear interpolation of the electromagnetic field yields:

$$
E _ {r} = \cos (\omega t - k z + \varphi) \left((1 - t) (1 - u) E r _ {1} + t (1 - u) E r _ {2} + t u E r _ {3} + (1 - t) u E r _ {4}\right)
$$

$$
E _ {z} = \cos (\omega t - k z + \varphi) ((1 - t) (1 - u) E z _ {1} + t (1 - u) E z _ {2} + t u E z _ {3} + (1 - t) u E z _ {4}) \tag {4.122}
$$

$$
B _ {\varphi} = - \sin (\omega t - k z + \varphi) \left((1 - t) (1 - u) B \varphi_ {1} + t (1 - u) B \varphi_ {2} + t u B \varphi_ {3} + (1 - t) u B \varphi_ {4}\right)
$$

FISH2GDF can be used to import fieldmaps created by the SUPERFISH set of codes. The converted file can subsequently be read using:

map25D\_TM("wcs","I","fieldmap.gdf","R","Z","Er","Ez","H", 1,0, phi,2\*pi\*freq) ;

## 4.7.12 Map3D\_E

map3D\_E(ECS,mapfile.gdf,x,y,z,Ex,Ey,Ez,Efac) ;

Reads a 3D rectangular field map for the electric field from the specified GDF file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF file containing the fields.</td></tr><tr><td>x</td><td>Name of array in the file with the x-coordinates [m].</td></tr><tr><td>y</td><td>Name of array in the file with the y-coordinates [m].</td></tr><tr><td>z</td><td>Name of array in the file with the z-coordinates [m].</td></tr><tr><td>Ex</td><td>Name of array in the file with the electric field in the x-direction [V/m].</td></tr><tr><td>Ey</td><td>Name of array in the file with the electric field in the y-direction [V/m].</td></tr><tr><td>Ez</td><td>Name of array in the file with the electric field in the z-direction [V/m].</td></tr><tr><td>Efac</td><td>Multiplication factor for the electric field.</td></tr></table>

To keep map3D\_E as versatile as possible, no assumptions are made as to the names of the columns in the GDF file specifying the data. The names of the columns in the GDF file have to be specified on the commandline.

The x, y and z rows specified in the GDF file filename must be sorted in ascending order to allow the code to directly interpolate from a memory map of the file. This significantly enhances performance especially when the same map is used multiple times. Gridlines do not need to be equidistant where the overhead of using nonequidistant meshlines is $O \big ( \mathrm { l o g } \big ( \mathrm { m a x } \big ( N _ { x } , N _ { y } , N _ { z } \big ) \big ) \big )$ with $N _ { \mathrm { x } } , N _ { \mathrm { y } }$ and $N _ { z }$ the number of meshlines in respectively the x, y and z-directions.

To calculate the fields, first the eight datapoints around the particle position are determined. They are numbered 1 to 8 as shown in Figure 4-17.

![](images/d7aeae48cd5ebf7ddc3164f2770ee37256546d7f1e415f7a37ef4c4225ab2373.jpg)

<details>
<summary>text_image</summary>

8
7
5
t
(x,y,z)
6
u
v
Δz
4
1
Δx
2
3
Δy
Δx
</details>

Figure 4-17: Datapoints around the particle position (x,y,z).

The relative distances t, u and v are subsequently calculated using:

$$
t = \frac {(x - x _ {1})}{\Delta x} t ^ {\prime} = 1 - t
$$

$$
u = \frac {(y - y _ {1})}{\Delta y} u ^ {\prime} = 1 - u \tag {4.123}
$$

$$
v = \frac {(z - z _ {1})}{\Delta z} v ^ {\prime} = 1 - v
$$

Bilinear interpolation of the electric field yields:

$$
E _ {x} = t ^ {\prime} u ^ {\prime} v ^ {\prime} E x _ {1} + t u ^ {\prime} v ^ {\prime} E x _ {2} + t u v ^ {\prime} E x _ {3} + t ^ {\prime} u v ^ {\prime} E x _ {4} + t ^ {\prime} u ^ {\prime} v E x _ {5} + t u ^ {\prime} v E x _ {6} + t u v E x _ {7} + t ^ {\prime} u v E x _ {8}
$$

$$
E _ {y} = t ^ {\prime} u ^ {\prime} v ^ {\prime} E y _ {1} + t u ^ {\prime} v ^ {\prime} E y _ {2} + t u v ^ {\prime} E y _ {3} + t ^ {\prime} u v ^ {\prime} E y _ {4} + t ^ {\prime} u ^ {\prime} v E y _ {5} + t u ^ {\prime} v E y _ {6} + t u v E y _ {7} + t ^ {\prime} u v E y _ {8}
$$

$$
E _ {z} = t ^ {\prime} u ^ {\prime} v ^ {\prime} E z _ {1} + t u ^ {\prime} v ^ {\prime} E z _ {2} + t u v ^ {\prime} E z _ {3} + t ^ {\prime} u v ^ {\prime} E z _ {4} + t ^ {\prime} u ^ {\prime} v E z _ {5} + t u ^ {\prime} v E z _ {6} + t u v E z _ {7} + t ^ {\prime} u v E z _ {8} \quad [ 4. 1 2 4 ]
$$

The electric field is continuous in all directions.

## 4.7.13 Map3D\_TM

map3D\_TM(ECS,mapfile.gdf,x,y,z,Ex,Ey,Ez,Bx,By,Bz,ffac,phi,w) ;

Reads a 3D rectangular field map for a standing electromagnetic wave pattern from the specified GDF-file.

<table><tr><td>ECS</td><td>Element Coordinate System.</td></tr><tr><td>mapfile</td><td>Filename of GDF-file containing the fields.</td></tr><tr><td>x</td><td>Name of array in the file specifying the x coordinates.</td></tr><tr><td>y</td><td>Name of array in the file specifying the y coordinates.</td></tr><tr><td>z</td><td>Name of array in the file specifying the z coordinates.</td></tr><tr><td>Ex</td><td>Name of array in the file specifying the electric field in the x direction.</td></tr><tr><td>Ey</td><td>Name of array in the file specifying the electric field in the y direction.</td></tr><tr><td>Ez</td><td>Name of array in the file specifying the electric field in the z direction.</td></tr><tr><td>Bx</td><td>Name of array in the file specifying the magnetic field in the x direction.</td></tr><tr><td>By</td><td>Name of array in the file specifying the magnetic field in the y direction.</td></tr><tr><td>Bz</td><td>Name of array in the file specifying the magnetic field in the z direction.</td></tr><tr><td>ffac</td><td>Multiplication factor for the field.</td></tr><tr><td>phi</td><td>Phase offset: φ.</td></tr><tr><td>w</td><td>Angular frequency: ω.</td></tr></table>

The electromagnetic fields of this element are given by:

$$
\mathbf {E} = \cos (\omega t + \varphi) \mathbf {E} _ {\text { int }}
$$

$$
\mathbf {B} = - \sin (\omega t + \varphi) \mathbf {B} _ {\text { int }} \tag {4.125}
$$

where $\mathbf { E } _ { \mathrm { i n t } }$ and $\mathbf { B } _ { \mathrm { i n t } }$ are obtained by trilinear interpolation of the fields specified in mapfile. Pleaase see map3D\_E and map3D\_B for a description of the interpolation equations.

To keep map3D\_TM as versatile as possible, no assumptions are made as to the names of the columns in the GDFfile specifying the data. Therefore the names of the columns in the GDF-file have to be specified on the commandline.

The x, y and z rows specified in the GDF file filename must be sorted in ascending order to allow the code to directly interpolate from a memory map of the file. This significantly enhances performance especially when the same map is used multiple times. Gridlines do not need to be equidistant where the overhead of using nonequidistant meshlines is $O \big ( \mathrm { l o g } \big ( \mathrm { m a x } \big ( N _ { x } , N _ { y } , N _ { z } \big ) \big ) \big )$ with $N _ { \mathrm { x } } , N _ { \mathrm { y } }$ and $N _ { z }$ the number of meshlines in respectively the x, y and z-directions.

Example:

```javascript
Map3D_TM("wcs", "z", 1, "EBmap.gdf",
    "x", "y", "z", "Ex", "Ey", "Ez", "Bx", "By", "Bz",
    1.0, 0.0, 2998e6);
```

Where the file EBmap.gdf is created from the ASCII file EBfield.txt:

13. # Example EBfield. r in [mm], E in [V/m] and B in [Gauss]

<table><tr><td>14.</td><td>x</td><td>y</td><td>z</td><td>Ex</td><td>Ey</td><td>Ez</td><td>Bx</td><td>By</td><td>Bz</td></tr><tr><td>15.</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td></tr><tr><td>16.</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td></tr></table>

Conversion from ASCII to GDF format and conversion of the units to the MKS system used by GPT are done simultaneously by ASCI2GDF with the following command: