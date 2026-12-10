#!/usr/bin/env python3
"""Step 3 - interface fingerprint from a structure or an MD trajectory (MDTraj).

Works two ways:
  (a) static check on one structure:   --struct run/complex.pdb
  (b) full analysis on a trajectory:   --traj md.xtc --top md.gro

The two binding partners are selected by MDTraj selection strings. After step 0,
complex.pdb is receptor-then-ligand, so the defaults 'chainid 0' / 'chainid 1'
are correct; a GROMACS .gro built in that order keeps the same indices. Override
with --receptor-sel / --ligand-sel if needed.

Outputs (to --outdir):
  contact_occupancy.csv   receptor_res, ligand_res, occupancy (fraction of frames in contact)
  bsa.csv                 per-frame buried surface area (nm^2 and A^2)
  interface_rmsf.csv      per interface residue RMSF (trajectory only)
  hbonds.csv              interface hydrogen bonds + occupancy (needs hydrogens)
  summary.json            headline numbers

Needs: mdtraj, numpy, pandas.
"""
import argparse
import json
import os

import mdtraj as md
import numpy as np
import pandas as pd

CONTACT_CUTOFF_NM = 0.45   # heavy-atom contact definition
INTERFACE_CUTOFF_NM = 0.50  # residue counts as interface if ever this close


def reskey(top, res_index):
    r = top.residue(res_index)
    return f"{r.name}{r.resSeq}/{r.chain.index}"


def load(args):
    if args.traj:
        t = md.load(args.traj, top=args.top)
    else:
        t = md.load(args.struct)
    return t


def residue_indices(top, atom_sel):
    atoms = top.select(atom_sel)
    if len(atoms) == 0:
        raise SystemExit(f"Selection '{atom_sel}' matched no atoms.")
    return sorted({top.atom(i).residue.index for i in atoms})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--struct", help="single structure (e.g. complex.pdb)")
    ap.add_argument("--traj", help="trajectory (xtc/dcd/trr)")
    ap.add_argument("--top", help="topology for --traj (gro/pdb/prmtop)")
    ap.add_argument("--receptor-sel", default="chainid 0")
    ap.add_argument("--ligand-sel", default="chainid 1")
    ap.add_argument("--system-json",
                    help="run/system.json; overrides selections with protein "
                         "residue ranges (robust for GROMACS output where chain "
                         "IDs are lost). Receptor = first N_rec protein residues.")
    ap.add_argument("--outdir", default="run/analysis")
    args = ap.parse_args()
    if not args.struct and not args.traj:
        ap.error("give --struct or --traj")
    if args.traj and not args.top:
        ap.error("--traj needs --top")
    os.makedirs(args.outdir, exist_ok=True)

    # Residue-range selections from system.json survive loss of chain IDs.
    if args.system_json:
        info = json.load(open(args.system_json))
        nrec, nlig = info["receptor_residues"], info["ligand_residues"]
        args.receptor_sel = f"protein and resid 0 to {nrec - 1}"
        args.ligand_sel = f"protein and resid {nrec} to {nrec + nlig - 1}"
        print(f"Using residue-range selections from system.json "
              f"(receptor 0..{nrec - 1}, ligand {nrec}..{nrec + nlig - 1})")

    t = load(args)
    top = t.topology
    print(f"Loaded {t.n_frames} frame(s), {t.n_atoms} atoms, {top.n_chains} chains")

    rec_res = residue_indices(top, args.receptor_sel)
    lig_res = residue_indices(top, args.ligand_sel)
    print(f"Receptor residues: {len(rec_res)} | Ligand residues: {len(lig_res)}")

    # --- contact occupancy across the interface ---
    pairs = np.array([(i, j) for i in rec_res for j in lig_res])
    dists, _ = md.compute_contacts(t, pairs, scheme="closest-heavy")  # (n_frames, n_pairs), nm
    in_contact = dists < CONTACT_CUTOFF_NM
    occ = in_contact.mean(axis=0)
    keep = occ > 0
    rows = []
    for k in np.where(keep)[0]:
        i, j = pairs[k]
        rows.append({"receptor_res": reskey(top, i), "ligand_res": reskey(top, j),
                     "occupancy": round(float(occ[k]), 3),
                     "min_dist_nm": round(float(dists[:, k].min()), 3)})
    contact_df = pd.DataFrame(rows).sort_values("occupancy", ascending=False)
    contact_df.to_csv(os.path.join(args.outdir, "contact_occupancy.csv"), index=False)

    interface_rec = sorted({pairs[k][0] for k in np.where(dists.min(axis=0) < INTERFACE_CUTOFF_NM)[0]})
    interface_lig = sorted({pairs[k][1] for k in np.where(dists.min(axis=0) < INTERFACE_CUTOFF_NM)[0]})

    # --- buried surface area ---
    rec_atoms = top.select(args.receptor_sel)
    lig_atoms = top.select(args.ligand_sel)
    sasa_complex = md.shrake_rupley(t, mode="atom").sum(axis=1)
    sasa_rec = md.shrake_rupley(t.atom_slice(rec_atoms), mode="atom").sum(axis=1)
    sasa_lig = md.shrake_rupley(t.atom_slice(lig_atoms), mode="atom").sum(axis=1)
    bsa_nm2 = (sasa_rec + sasa_lig - sasa_complex)  # total buried (both sides)
    pd.DataFrame({"frame": np.arange(t.n_frames),
                  "bsa_nm2": np.round(bsa_nm2, 3),
                  "bsa_A2": np.round(bsa_nm2 * 100.0, 1)}).to_csv(
        os.path.join(args.outdir, "bsa.csv"), index=False)

    # --- interface RMSF (trajectory only) ---
    rmsf_written = False
    if t.n_frames > 1:
        iface_atoms = top.select(
            f"({args.receptor_sel} or {args.ligand_sel}) and "
            f"resid {' '.join(str(r) for r in interface_rec + interface_lig)}")
        if len(iface_atoms) and len(interface_rec + interface_lig):
            sub = t.atom_slice(iface_atoms)
            sub.superpose(sub, 0)
            rmsf = md.rmsf(sub, sub, 0)
            per_res = {}
            for a_idx, val in zip(iface_atoms, rmsf):
                r = top.atom(a_idx).residue
                per_res.setdefault(r.index, []).append(val)
            pd.DataFrame([{"residue": reskey(top, ri),
                           "rmsf_nm": round(float(np.mean(v)), 3)}
                          for ri, v in per_res.items()]).to_csv(
                os.path.join(args.outdir, "interface_rmsf.csv"), index=False)
            rmsf_written = True

    # --- interface hydrogen bonds (needs explicit hydrogens) ---
    has_h = any(a.element.symbol == "H" for a in top.atoms)
    hbonds_written = False
    if has_h:
        hb = md.baker_hubbard(t, freq=0.1, periodic=False)
        recset, ligset = set(rec_atoms), set(lig_atoms)
        rows = []
        for d, h, a in hb:
            dr, ar = top.atom(d).residue, top.atom(a).residue
            cross = ((d in recset and a in ligset) or (d in ligset and a in recset))
            if cross:
                rows.append({"donor": f"{dr.name}{dr.resSeq}", "acceptor": f"{ar.name}{ar.resSeq}"})
        pd.DataFrame(rows).to_csv(os.path.join(args.outdir, "hbonds.csv"), index=False)
        hbonds_written = True

    summary = {
        "n_frames": int(t.n_frames),
        "interface_receptor_residues": len(interface_rec),
        "interface_ligand_residues": len(interface_lig),
        "n_contact_pairs": int(keep.sum()),
        "bsa_A2_mean": round(float(bsa_nm2.mean() * 100), 1),
        "bsa_A2_std": round(float(bsa_nm2.std() * 100), 1),
        "top_contacts": contact_df.head(10).to_dict("records"),
        "rmsf_written": rmsf_written,
        "hbonds_written": hbonds_written,
        "note": "single structure" if t.n_frames == 1 else "trajectory",
    }
    with open(os.path.join(args.outdir, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
