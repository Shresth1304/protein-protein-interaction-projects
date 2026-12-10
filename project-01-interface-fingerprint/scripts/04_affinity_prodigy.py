#!/usr/bin/env python3
"""Step 4 - predicted binding affinity with PRODIGY (contact-based, fast).

PRODIGY estimates binding affinity (DG, Kd) from the interfacial contacts of a
single structure. Run it on the crystal complex as a baseline, and/or on a
representative frame from your MD trajectory (extract one with
`gmx trjconv -dump` or MDTraj).

IMPORTANT PRODIGY syntax: groups are SPACE-separated; chains within a group are
comma-joined. Two partners A and D -> `--selection A D`  (NOT `A,D`, which means
one group of both chains and yields "no contacts").

Usage:
    python 04_affinity_prodigy.py --struct run/complex.pdb            # chains from system.json
    python 04_affinity_prodigy.py --struct frame.pdb --receptor A --ligand B
"""
import argparse
import json
import os
import re
import subprocess
import sys


def load_chains(args):
    if args.receptor and args.ligand:
        return args.receptor, args.ligand
    sj = os.path.join(os.path.dirname(args.struct), "system.json")
    if os.path.exists(sj):
        info = json.load(open(sj))
        return info["receptor_chain"], info["ligand_chain"]
    sys.exit("Give --receptor/--ligand or ensure system.json is beside the structure.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--struct", required=True)
    ap.add_argument("--receptor")
    ap.add_argument("--ligand")
    ap.add_argument("--temperature", default="25.0")
    ap.add_argument("--outdir", default="run/analysis")
    args = ap.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    rec, lig = load_chains(args)
    cmd = ["prodigy", args.struct, "--selection", rec, lig,
           "--temperature", args.temperature]
    print("Running:", " ".join(cmd))
    proc = subprocess.run(cmd, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    if proc.returncode != 0 or "Predicted binding affinity" not in out:
        print(out)
        sys.exit("PRODIGY failed - check chain IDs (space-separated groups) and that contacts exist.")

    dg = re.search(r"Predicted binding affinity.*?:\s*([-\d.]+)", out)
    kd = re.search(r"Predicted dissociation constant.*?:\s*([\d.eE+-]+)", out)
    ics = re.search(r"No\. of intermolecular contacts:\s*([\d.]+)", out)
    result = {
        "structure": os.path.basename(args.struct),
        "receptor_chain": rec, "ligand_chain": lig,
        "temperature_C": float(args.temperature),
        "dG_kcal_per_mol": float(dg.group(1)) if dg else None,
        "Kd_M": float(kd.group(1)) if kd else None,
        "n_intermolecular_contacts": float(ics.group(1)) if ics else None,
    }
    with open(os.path.join(args.outdir, "affinity.json"), "w") as fh:
        json.dump(result, fh, indent=2)
    print(json.dumps(result, indent=2))
    print("\nNote: PRODIGY is a fast empirical estimate. It is accurate to ~1-2 "
          "kcal/mol on typical complexes but underestimates extreme-affinity "
          "outliers (e.g. barnase-barstar's fM binding). Use it for ranking and "
          "a sanity baseline, not as ground truth.")


if __name__ == "__main__":
    main()
