#!/usr/bin/env bash
#SBATCH --job-name=ppi-md
#SBATCH --partition=gpu            # <-- EDIT for your cluster
#SBATCH --gres=gpu:1               # <-- 1 GPU
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --time=24:00:00
#SBATCH --output=md_%j.log
# Submit from the project root:  sbatch slurm/md_gpu.sbatch
set -euo pipefail

# --- EDIT: load your cluster's modules (names vary by site) ---
# module load gromacs/2024-cuda
# module load miniconda; conda activate ppi
source env/modules.sh 2>/dev/null || true

export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-8}

# One-time prep (safe to re-run; comment out if already prepared)
python scripts/00_fetch_clean.py --config config.yaml --workdir run
bash   scripts/01_prepare_gromacs.sh run config.yaml

# Production + post-processing
bash   scripts/02_production.sh run config.yaml gpu
