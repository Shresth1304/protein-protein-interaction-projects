#!/usr/bin/env bash
# Step 1 - build the solvated, neutralized, equilibrated system with GROMACS.
# Run AFTER 00_fetch_clean.py has produced run/complex.pdb.
#
# Usage:  bash scripts/01_prepare_gromacs.sh [workdir] [config.yaml]
# Assumes `gmx` is on PATH (module load gromacs) and mdp/ is one level up.
set -euo pipefail

WORK="${1:-run}"
CONFIG="${2:-config.yaml}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MDP="$HERE/mdp"

# --- read a few scalars from config.yaml (simple grep; no yaml dep in bash) ---
cfg() { grep -E "^$1:" "$CONFIG" | head -1 | sed -E "s/^$1:[[:space:]]*//; s/[[:space:]]*#.*//"; }
FF="$(cfg force_field)";      FF="${FF:-amber99sb-ildn}"
WATER="$(cfg water_model)";   WATER="${WATER:-tip3p}"
BT="$(cfg box_type)";         BT="${BT:-dodecahedron}"
DBOX="$(cfg box_dist_nm)";    DBOX="${DBOX:-1.0}"
CONC="$(cfg salt_conc_M)";    CONC="${CONC:-0.15}"
NVT="$(cfg nvt_steps)";       NVT="${NVT:-50000}"
NPT="$(cfg npt_steps)";       NPT="${NPT:-50000}"

cd "$WORK"
echo "[1/7] pdb2gmx (ff=$FF water=$WATER)"
gmx pdb2gmx -f complex.pdb -o processed.gro -p topol.top -i posre.itp \
            -ff "$FF" -water "$WATER" -ignh

echo "[2/7] define box (bt=$BT d=$DBOX nm)"
gmx editconf -f processed.gro -o box.gro -c -d "$DBOX" -bt "$BT"

echo "[3/7] solvate"
gmx solvate -cp box.gro -cs spc216.gro -o solv.gro -p topol.top

echo "[4/7] add ions (neutralize + $CONC M NaCl)"
gmx grompp -f "$MDP/ions.mdp" -c solv.gro -p topol.top -o ions.tpr -maxwarn 1
printf "SOL\n" | gmx genion -s ions.tpr -o solv_ions.gro -p topol.top \
            -pname NA -nname CL -neutral -conc "$CONC"

echo "[5/7] energy minimization"
gmx grompp -f "$MDP/minim.mdp" -c solv_ions.gro -p topol.top -o em.tpr
gmx mdrun -v -deffnm em

echo "[6/7] NVT equilibration ($NVT steps)"
gmx grompp -f "$MDP/nvt.mdp" -c em.gro -r em.gro -p topol.top -o nvt.tpr \
            -po nvt_out.mdp 2>/dev/null || \
gmx grompp -f "$MDP/nvt.mdp" -c em.gro -r em.gro -p topol.top -o nvt.tpr
gmx mdrun -deffnm nvt -nsteps "$NVT"

echo "[7/7] NPT equilibration ($NPT steps)"
gmx grompp -f "$MDP/npt.mdp" -c nvt.gro -r nvt.gro -t nvt.cpt -p topol.top -o npt.tpr
gmx mdrun -deffnm npt -nsteps "$NPT"

echo "Done. Equilibrated system -> $WORK/npt.gro (+ npt.cpt). Next: 02_production.sh"
