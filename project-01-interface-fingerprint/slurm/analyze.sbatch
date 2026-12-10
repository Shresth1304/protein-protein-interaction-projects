#!/usr/bin/env bash
#SBATCH --job-name=ppi-analyze
#SBATCH --partition=cpu            # <-- EDIT
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=02:00:00
#SBATCH --output=analyze_%j.log
# Run after the MD job finishes:  sbatch slurm/analyze.sbatch
set -euo pipefail
source env/modules.sh 2>/dev/null || true

python scripts/03_analyze_interface.py --traj run/md_nopbc.xtc --top run/npt.gro \
       --system-json run/system.json --outdir run/analysis
python scripts/04_affinity_prodigy.py --struct run/frame_last.pdb \
       --receptor A --ligand B        # EDIT if GROMACS renamed chains
python scripts/05_report.py --indir run/analysis
