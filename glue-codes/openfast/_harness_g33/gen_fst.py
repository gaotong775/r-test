#!/usr/bin/env python3
"""G3-③ pose/coaxial-counter-rotating harness fst generator.

Three configurations reusing the shared ED/AD dat copied from _harness_2rot:
  A coax_cr   : coaxial counter-rotating, vertical z separation (net torque ~0)
  B side_ss   : side-byise same-direction, x offset (pose landing check)
  C coinc_ss : coincident same-direction (same-sign torque baseline)
"""
import os, re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent / "_harness_2rot" / "harness_2rot.fst"
tpl = BASE.read_text().splitlines()

# rotor tuple: (SpinDir, RPM, Azimuth deg, (x,y,z), [9 DCM numbers])
IDENT = "1 0 0  0 1 0  0 0 1"
CONFIGS = {
    "coax_cr": {
        "title": "G3-③ coaxial counter-rotating, vertical z separation; net torque near zero",
        "rotors": [
            ( 1, 12.1, 0.0, (0.0, 0.0,  8.0), IDENT),
            (-1, 12.1, 0.0, (0.0, 0.0, -8.0), IDENT),
        ],
    },
    "side_ss": {
        "title": "G3-③ side-by-side same-direction, x offset; pose landing check",
        "rotors": [
            ( 1, 12.1, 0.0, (-15.0, 0.0, 0.0), IDENT),
            ( 1, 12.1, 0.0, ( 15.0, 0.0, 0.0), IDENT),
        ],
    },
    "coinc_ss": {
        "title": "G3-③ coincident same-direction baseline; same-sign torque control",
        "rotors": [
            ( 1, 12.1, 0.0, (0.0, 0.0, 0.0), IDENT),
            ( 1, 12.1, 0.0, (0.0, 0.0, 0.0), IDENT),
        ],
    },
}

def tail(rotors):
    out = ["!===== F59 explicit rotor block (trailing, optional) ===========================",
           "! R# : SpinDir (+1/-1) | RotSpeed RPM | Azimuth deg | HubPos(x y z) m | HubDCM(9, column-stored)"]
    for i, (sd, rpm, az, pos, dcm) in enumerate(rotors, 1):
        out.append(f"! R{i}")
        out.append(f"{sd:+d}")
        out.append(f"{rpm}")
        out.append(f"{az:.1f}")
        out.append(f"   {pos[0]:.1f} {pos[1]:.1f} {pos[2]:.1f}")
        out.append(f"   {dcm}")
    return "\n".join(out)

for name, cfg in CONFIGS.items():
    lines = list(tpl)
    lines[0] = f"------- OpenFAST G3-③ harness: {name} -------"
    lines[1] = cfg["title"]
    # OutFileFmt 3 = both text + binary
    for j, ln in enumerate(lines):
        if ln.strip().startswith("4") and "OutFileFmt" in ln:
            lines[j] = ln.replace("4", "3", 1)
        if ln.strip().startswith("0") and "WrVTK" in ln:
            lines[j] = ln.replace("0", "1", 1)  # init-only VTK for pose coordinate check
    # drop everything from the F59 comment marker onward, append generated tail
    cut = next(j for j, ln in enumerate(lines) if ln.startswith("!===== F59"))
    body = lines[:cut]
    text = "\n".join(body) + "\n" + tail(cfg["rotors"]) + "\n\n[End of file.]\n"
    (HERE / f"{name}.fst").write_text(text)
    print("wrote", f"{name}.fst")
