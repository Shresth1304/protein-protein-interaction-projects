#!/usr/bin/env python3
"""Step 5 - assemble the interface fingerprint into a figure + markdown report.

Reads the CSV/JSON produced by steps 3 and 4 from --indir and writes:
    fingerprint.png   contact-occupancy bar chart, BSA, and RMSF (if present)
    report.md         headline table + top contacts

Usage:
    python 05_report.py --indir run/analysis
"""
import argparse
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--indir", default="run/analysis")
    args = ap.parse_args()

    summary = json.load(open(os.path.join(args.indir, "summary.json")))
    contacts = pd.read_csv(os.path.join(args.indir, "contact_occupancy.csv"))
    bsa = pd.read_csv(os.path.join(args.indir, "bsa.csv"))
    aff_path = os.path.join(args.indir, "affinity.json")
    aff = json.load(open(aff_path)) if os.path.exists(aff_path) else None
    rmsf_path = os.path.join(args.indir, "interface_rmsf.csv")
    rmsf = pd.read_csv(rmsf_path) if os.path.exists(rmsf_path) else None

    # ---- figure ----
    n_panels = 2 + (rmsf is not None)
    fig, axes = plt.subplots(1, n_panels, figsize=(6 * n_panels, 4.2))
    if n_panels == 1:
        axes = [axes]

    top = contacts.head(15).iloc[::-1]
    labels = top["receptor_res"] + " - " + top["ligand_res"]
    axes[0].barh(labels, top["occupancy"], color="#4C78A8")
    axes[0].set_xlabel("contact occupancy")
    axes[0].set_title("Top interface contacts")
    axes[0].set_xlim(0, 1.02)

    if len(bsa) > 1:
        axes[1].plot(bsa["frame"], bsa["bsa_A2"], color="#F58518")
        axes[1].set_xlabel("frame"); axes[1].set_ylabel("buried SASA (A^2)")
    else:
        axes[1].bar(["BSA"], [bsa["bsa_A2"].iloc[0]], color="#F58518")
        axes[1].set_ylabel("buried SASA (A^2)")
    axes[1].set_title(f"Interface area ~ {summary['bsa_A2_mean']:.0f} A^2")

    if rmsf is not None:
        axes[2].bar(range(len(rmsf)), rmsf["rmsf_nm"], color="#54A24B")
        axes[2].set_xticks(range(len(rmsf)))
        axes[2].set_xticklabels(rmsf["residue"], rotation=90, fontsize=6)
        axes[2].set_ylabel("RMSF (nm)"); axes[2].set_title("Interface flexibility")

    fig.tight_layout()
    fig.savefig(os.path.join(args.indir, "fingerprint.png"), dpi=150)
    print("Wrote", os.path.join(args.indir, "fingerprint.png"))

    # ---- markdown ----
    lines = ["# Interface fingerprint report", ""]
    lines += [f"- Frames analyzed: **{summary['n_frames']}** ({summary['note']})",
              f"- Interface residues: **{summary['interface_receptor_residues']}** (receptor) + "
              f"**{summary['interface_ligand_residues']}** (ligand)",
              f"- Contacting residue pairs: **{summary['n_contact_pairs']}**",
              f"- Buried surface area: **{summary['bsa_A2_mean']:.0f} +/- "
              f"{summary['bsa_A2_std']:.0f} A^2**"]
    if aff:
        lines.append(f"- PRODIGY affinity: **{aff['dG_kcal_per_mol']} kcal/mol** "
                     f"(Kd = {aff['Kd_M']:.2e} M)")
    lines += ["", "## Top contacts (by occupancy)", "",
              "| receptor | ligand | occupancy | min dist (nm) |",
              "|---|---|---|---|"]
    for _, r in contacts.head(15).iterrows():
        lines.append(f"| {r['receptor_res']} | {r['ligand_res']} | "
                     f"{r['occupancy']} | {r['min_dist_nm']} |")
    lines += ["", "![fingerprint](fingerprint.png)", ""]
    with open(os.path.join(args.indir, "report.md"), "w") as fh:
        fh.write("\n".join(lines))
    print("Wrote", os.path.join(args.indir, "report.md"))


if __name__ == "__main__":
    main()
