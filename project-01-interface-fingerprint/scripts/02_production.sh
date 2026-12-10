#!/usr/bin/env bash
# Step 2 - production MD + PBC post-processing + a representative frame for PRODIGY.
# Run AFTER 01_prepare_gromacs.sh. Usage:
#   bash scripts/02_production.sh [workdir] [config.yaml] [gpu|cpu]
set -euo pipefail

WORK="${1:-run}"
CONFIG="${2:-config.yaml}"
MODE="${3:-gpu}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MDP="$HERE/mdp"

cfg() { grep -E "^$1:" "$CONFIG" | head -1 | sed -E "s/^$1:[[:space:]]*//; s/[[:space:]]*#.*//"; }
PROD="$(cfg prod_steps)"; PROD="${PROD:-50000000}"

cd "$WORK"
echo "[1/3] grompp + production mdrun ($PROD steps, mode=$MODE)"
gmx grompp -f "$MDP/md.mdp" -c npt.gro -t npt.cpt -p topol.top -o md.tpr

if [ "$MODE" = "gpu" ]; then
  gmx mdrun -deffnm md -nsteps "$PROD" -nb gpu -pme gpu -bonded gpu -update gpu
else
  gmx mdrun -deffnm md -nsteps "$PROD"
fi

echo "[2/3] remove PBC and center on protein"
printf "Protein\nSystem\n" | gmx trjconv -s md.tpr -f md.xtc -o md_nopbc.xtc -pbc mol -center

echo "[3/3] dump last frame as PDB (for PRODIGY / inspection)"
printf "System\n" | gmx trjconv -s md.tpr -f md_nopbc.xtc -o frame_last.pdb -dump 1000000000

cat <<MSG
Done. Analyze with:
  python scripts/03_analyze_interface.py --traj $WORK/md_nopbc.xtc --top $WORK/npt.gro \\
         --system-json $WORK/system.json --outdir $WORK/analysis
  python scripts/04_affinity_prodigy.py --struct $WORK/frame_last.pdb \\
         --receptor <recvChain> --ligand <ligChain>   # reassign chains if lost
  python scripts/05_report.py --indir $WORK/analysis
MSG
