# Project 1 — PPI interface fingerprint & hotspot map (runnable pipeline)

A complete, HPC-ready pipeline that takes one protein–protein complex and
produces a rigorous, dynamic picture of its interface: which residues hold it
together, how stable the contacts are, how much surface is buried, and an
affinity estimate. Built for a **university cluster with SLURM + environment
modules + GROMACS**, with a Python analysis stack.

See [`../tier1-foundations/01-ppi-interface-fingerprint.md`](../tier1-foundations/01-ppi-interface-fingerprint.md)
for the scientific rationale. This folder is the implementation.

> **Verified:** the fetch → clean → interface-analysis → affinity → report chain
> was run end-to-end on the barnase–barstar crystal structure (PDB 1BRS). It
> correctly recovers the known hotspots (barnase Lys27/Arg59/Phe56 ↔ barstar
> Asp35/Trp38/Trp44), BSA ≈ 1560 Å², PRODIGY ΔG ≈ −11.3 kcal/mol. The GROMACS
> MD steps are written for your cluster and are the only part not run here.

---

## What you get

```
run/analysis/
├── contact_occupancy.csv   # every interface residue pair + fraction of frames in contact
├── bsa.csv                 # buried surface area per frame
├── interface_rmsf.csv      # per-residue flexibility (trajectory only)
├── hbonds.csv              # cross-interface H-bonds (trajectory only)
├── summary.json            # headline numbers
├── fingerprint.png         # figure (contacts + BSA + RMSF)
└── report.md               # the write-up
```

## Pipeline

| Step | Script | Runs on | Needs |
|------|--------|---------|-------|
| 0 | `scripts/00_fetch_clean.py` | login node | internet to RCSB, Biopython |
| 1 | `scripts/01_prepare_gromacs.sh` | compute | GROMACS |
| 2 | `scripts/02_production.sh` | GPU node | GROMACS |
| 3 | `scripts/03_analyze_interface.py` | compute | MDTraj |
| 4 | `scripts/04_affinity_prodigy.py` | login/compute | prodigy-prot |
| 5 | `scripts/05_report.py` | login/compute | matplotlib |

Steps 3–5 also run on the **crystal structure alone** (`--struct run/complex.pdb`),
so you can sanity-check the interface *before* committing cluster time to MD.

---

## Quick start on a SLURM cluster

```bash
# 0. one-time: create the Python env (GROMACS comes from a module)
conda env create -f env/environment.yml && conda activate ppi
#    then edit env/modules.sh with your site's `module load` lines

# 1. fetch + clean + a FREE static sanity check (no MD, ~1 min)
python scripts/00_fetch_clean.py --config config.yaml --workdir run
python scripts/03_analyze_interface.py --struct run/complex.pdb --outdir run/analysis
python scripts/04_affinity_prodigy.py --struct run/complex.pdb
python scripts/05_report.py --indir run/analysis
#    look at run/analysis/report.md — does the interface make sense?

# 2. full MD (edit the #SBATCH lines first), then analysis
sbatch slurm/md_gpu.sbatch
#    when it finishes:
sbatch slurm/analyze.sbatch
```

### Before you submit, edit these
- `slurm/*.sbatch` — `--partition`, `--gres`, `--account`, `--time` for your site.
- `env/modules.sh` — your cluster's exact `module load gromacs/...` and conda activate.
- `config.yaml` — force field / water model that exist in your GROMACS build, and
  **`prod_steps`** (start with `5000000` = 10 ns for a first real run, not 100 ns).

---

## Choosing the system (`config.yaml`)

Default is **barnase–barstar (1BRS)** — the canonical PPI benchmark with rich
SKEMPI mutation data, which you will reuse in Projects 3 and 7. Leave
`receptor_chain`/`ligand_chain` blank and step 0 auto-detects the interacting
pair by contacts. To study your own target, change `pdb_id` (and chains if the
PDB has several copies).

Good alternative anchors: `4ZQK` (PD-1/PD-L1, checkpoint therapy), `6M0J`
(SARS-CoV-2 RBD–ACE2).

---

## Notes, caveats, and the GROMOS-level standard

- **Replicas, not one run.** One trajectory is an anecdote. Run **3 independent
  replicas** (change `gen_seed`, already `-1` = random) and report mean ± spread
  on every number. The analysis scripts take a `--outdir`, so point each replica
  at its own folder and average.
- **Chain IDs after GROMACS.** GROMACS drops chain letters, so trajectory
  analysis selects partners by residue range via `--system-json` (handled for
  you). For PRODIGY on an MD frame you must reassign chains A/B — see the note in
  `02_production.sh`.
- **PRODIGY is a fast baseline, not truth.** It is good for ranking and a sanity
  check (~1–2 kcal/mol on typical complexes) but underestimates extreme-affinity
  outliers like barnase–barstar. For real ΔΔG numbers, that is Project 3
  (MM/PBSA) and Project 5 (FEP).
- **Force field honesty.** Record the force field, water model, and GROMACS
  version in your write-up. Pin them. A ΔG or BSA without those is not
  reproducible.

## Equilibration protocol (what the scripts do)

pdb2gmx → dodecahedron box (1.0 nm) → solvate → neutralize + 0.15 M NaCl →
steepest-descent minimization → 100 ps NVT (V-rescale, position-restrained) →
100 ps NPT (C-rescale barostat) → production (Parrinello-Rahman), Verlet
cut-offs, PME, LINCS on H-bonds, 2 fs timestep. Standard, modern, and defensible.
