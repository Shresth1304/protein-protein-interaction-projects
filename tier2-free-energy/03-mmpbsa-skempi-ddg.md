# Project 3 — MM/PBSA & ΔΔG prediction vs SKEMPI 2.0

**Pitch:** Build an end-point free-energy pipeline that predicts how mutations
change binding affinity, and benchmark it honestly against the 7,085 measured
values in SKEMPI 2.0 — alongside FoldX and an ML baseline.

## Why it matters (industry)
"How does this mutation change binding?" is *the* question in antibody
engineering, affinity maturation, and resistance prediction. MM/PBSA and MM/GBSA
are the workhorse physics methods; teams need to know how accurate they are on
*their* kind of interface and where a faster ML predictor is good enough. A
calibrated, benchmarked ΔΔG pipeline is a genuinely marketable asset.

## Publication angle
A careful comparison — MM/GBSA vs FoldX vs an ESM/ML ΔΔG predictor on a
stratified SKEMPI subset (by interface type, mutation type, flexibility) —
is publishable, especially if you report *where each method wins* rather than a
single leaderboard number. The field keeps rediscovering that ΔΔG benchmarks are
confounded by data leakage and by over-representation of alanine mutations;
addressing that is a contribution.

## Modern methods & open-source tools
- Short MD (or energy-minimized ensembles) per complex; **gmx_MMPBSA** for
  MM/GBSA and MM/PBSA with per-residue decomposition.
- **FoldX** `BuildModel`/`PositionScan` as the empirical baseline.
- An ML baseline: an **ESM-2**-based ΔΔG predictor, or **flex ddG** (Rosetta).
- Proper statistics: Pearson/Spearman, RMSE, and classification of
  stabilizing/destabilizing, with cross-validation **split by complex** (not by
  mutation) to avoid leakage.

## Data
SKEMPI 2.0, stratified into clean subsets (single-point mutations, non-alanine,
distinct complexes).

## Milestones
1. Parse and clean SKEMPI; define leakage-safe splits.
2. Automate structure prep + mutation for each entry.
3. Run MM/GBSA (and PBSA) ΔΔG; run FoldX; run the ML baseline.
4. Benchmark all three per stratum; analyze failure modes.
5. Write up with per-stratum tables and an uncertainty discussion.

## Deliverables
A one-command ΔΔG benchmark pipeline, stratified result tables, and a
methods/benchmark paper.

## Success metrics
Reproduce the known ballpark (MM/GBSA Spearman ≈ 0.4–0.6 on mixed sets) and,
more importantly, show *which strata* are predictable. Honest error bars.

## Skills you gain
End-point free energy done right, mutational modeling, leakage-aware ML
benchmarking, the judgment to distrust a single correlation number.

## Difficulty / compute
Intermediate–advanced. GPU for the MD ensembles; FoldX/ML are cheap.

## Key references
- Jankauskaitė et al., *SKEMPI 2.0*, Bioinformatics 2019.
- Valdés-Tresanco et al., *gmx_MMPBSA*, JCTC 2021.
- Barlow et al., *flex ddG*, J. Phys. Chem. B 2018.
- Schymkowitz et al., *FoldX*, Nucleic Acids Res. 2005.
- Genheden & Ryde, *The MM/PBSA and MM/GBSA methods*, Expert Opin. Drug Discov. 2015.
