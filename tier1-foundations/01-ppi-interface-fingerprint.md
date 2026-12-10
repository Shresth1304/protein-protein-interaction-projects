# Project 1 — PPI interface fingerprint & hotspot map

**Pitch:** Take one protein–protein complex and produce a rigorous, dynamic
picture of its interface — which residues actually hold it together, how stable
the contacts are, and which mutations would break it.

## Why it matters (industry)
Before anyone designs a drug, antibody, or mutant against an interface, they
need to know *where the interface really is* and *which residues are hotspots*.
Crystal structures give a static snapshot; a simulated interface tells you which
contacts are real vs crystallographic artifacts and which are druggable. This
"target assessment" step is the first thing a biologics or PPI-modulator team
does, and doing it well is a transferable, paid skill.

## Publication angle
On its own this is a strong methods/blog write-up or a figure in a larger paper.
It becomes publishable if you compare **computational alanine scanning** (MM/GBSA
or FoldX) against experimental hotspots from SKEMPI for several complexes and
report where the cheap method succeeds and fails. Venue: *Journal of Chemical
Information and Modeling*-style methods note, or a preprint.

## Modern methods & open-source tools
- Pick an anchor system (barnase–barstin, PD-1/PD-L1, or RBD–ACE2).
- Run 3× independent **100–500 ns MD** replicas (GROMACS, AMBER ff14SB or GROMOS
  54A7, TIP3P/SPC water).
- Interface analysis with **MDAnalysis/MDTraj**: buried SASA, contact maps,
  H-bond/salt-bridge occupancy, interface RMSF.
- **Computational alanine scanning** via `gmx_MMPBSA` (per-residue decomposition)
  and/or **FoldX** `PositionScan`.
- Affinity estimate with **PRODIGY**.

## Data
One complex from the PDB with a SKEMPI 2.0 entry (so you have measured ΔΔG for
mutations to compare against).

## Milestones
1. Clean, protonate, solvate, equilibrate the complex; document every choice.
2. Production MD, 3 replicas; confirm stability (RMSD plateau, interface intact).
3. Compute the interface fingerprint (contacts, SASA, H-bonds, occupancies).
4. Rank hotspots by per-residue ΔΔG; overlay experimental SKEMPI hotspots.
5. Write up: a figure-complete report with error bars.

## Deliverables
Reproducible pipeline (inputs + scripts), an interface fingerprint figure set,
and a ranked hotspot table with computed-vs-measured comparison.

## Success metrics
Stable trajectories; your top computed hotspots overlap experimental ones
(aim for the known hotspots appearing in your top-5 per-residue contributions).

## Skills you gain
MD setup done correctly, trajectory analysis, end-point decomposition, honest
benchmarking, reproducibility discipline. **This project is the foundation for
everything else.**

## Difficulty / compute
Entry. Setup + analysis on CPU; production MD wants a GPU but short runs are
feasible on CPU or Colab.

## Key references
- Jankauskaitė et al., *SKEMPI 2.0*, Bioinformatics 2019 (DOI 10.1093/bioinformatics/bty635).
- Valdés-Tresanco et al., *gmx_MMPBSA*, J. Chem. Theory Comput. 2021.
- Xue et al., *PRODIGY*, Bioinformatics 2016.
- Kastritis & Bonvin, *On the binding affinity of macromolecular interactions*, J. R. Soc. Interface 2013.
