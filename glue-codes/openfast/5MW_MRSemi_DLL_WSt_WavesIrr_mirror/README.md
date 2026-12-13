## 5MW_MRSemi_DLL_WSt_WavesIrr_mirror

Mirror regression case for the twin-rotor semi-submersible. It keeps
`MirrorRotor = F T` and carries a baseline generated with the dual-rotor
branch, where the reverse-rotation semantics are applied. The original
`5MW_MRSemi_DLL_WSt_WavesIrr` case keeps the upstream no-mirror baseline and
is tagged `expected-fail`.

Example of a twin-rotor semi-submersible with a shared flexible substructure.
The original case animation is not duplicated here.

Reference:

- Wang, L., Jonkman, J., Slaughter, D., Platt, A., Wiley, W., and Ross, H.
  (2025), OpenFAST development for improved hydro-elastics of multi-member
  support structures [presentation], NAWEA/WindTech 2025, Richardson, TX,
  October 15-17.
