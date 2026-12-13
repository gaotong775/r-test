## MHK_RM1_Floating_MR_Linear_mirror

Mirror regression case: keeps `MirrorRotor = F T` and carries a baseline
generated with the dual-rotor branch (MirrorRotor applied). The original
`MHK_RM1_Floating_MR_Linear` case keeps the upstream no-mirror baseline and is
tagged `expected-fail`.

Test of features for floating multi-rotor MHK turbines

- Two floating MHK RM1 turbines (MHK = 2)
- FRM1 Quad floating platform (dummy SubDyn model)
- ElastoDyn, InflowWind, AeroDyn, HydroDyn, MoorDyn, SeaState, SubDyn, TurbSim
- Blade, tower, and platform DOFs on
- Fixed rotor rotational speeds
- Standard HAT geometry inputs
- Turbulent inflow
- Steady airfoil aerodynamics
- Cavitation turned on

MHK RM1 turbine based on the following reference:
Neary et al., "Methodology for Design and Economic Analysis of Marine Energy 
Conversion (MEC) Technologies", Sandia Report SAND2014-9040, 2014.
