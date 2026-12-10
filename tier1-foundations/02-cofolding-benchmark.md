# Project 2 — Co-folding benchmark: can AF3 / Boltz rank interfaces?

**Pitch:** Systematically test whether modern co-folding models (AlphaFold3,
AlphaFold-Multimer, Boltz-2) predict PPI complexes correctly *and* whether their
confidence scores say anything about binding affinity.

## Why it matters (industry)
Every company now runs AF3/Boltz on their targets and treats the confidence
scores (ipTM, pDockQ, Boltz affinity) as if they mean something. Recent work
shows the scores are good for *structure* but unreliable for *affinity ranking*.
Knowing precisely where these models can and cannot be trusted is directly
valuable — it stops teams from chasing false positives.

## Publication angle
Highly timely and genuinely publishable. Independent, careful benchmarks of AF3
vs AF-Multimer vs Boltz-2 on a clean, non-leaked complex set — correlating
confidence metrics against measured Kd/ΔΔG — are being published right now
(2025). A clear, reproducible benchmark with an honest "the scores do/don't
track affinity" conclusion is a real contribution. Venue: *Briefings in
Bioinformatics*, *Bioinformatics*, or a strong preprint.

## Modern methods & open-source tools
- Run **AlphaFold3**, **AlphaFold-Multimer**, and **Boltz-2** on a complex set.
- Score model quality against native with **DockQ**; compute **pDockQ** and read
  out **ipTM/pTM** and Boltz's affinity head.
- Correlate each score with measured affinity (Affinity Benchmark 2.0 / PDBbind)
  and with ΔΔG (SKEMPI).
- Guard against **training-set leakage**: filter to complexes released after the
  models' training cutoffs, or cluster by sequence identity.

## Data
Affinity Benchmark 2.0 + PDBbind (measured Kd); SKEMPI 2.0 (ΔΔG); a temporal
hold-out set of recent PDB complexes.

## Milestones
1. Assemble a leakage-controlled benchmark set with measured affinities.
2. Generate predictions from all three models; standardize outputs.
3. Compute DockQ / pDockQ / ipTM; tabulate.
4. Correlation analysis: confidence vs structural accuracy, confidence vs affinity.
5. Write up, emphasizing failure modes and the leakage control.

## Deliverables
A reproducible benchmark harness, a results table/figure set, and a short paper
with a defensible conclusion about affinity-ranking reliability.

## Success metrics
Clean separation of the two questions (structure accuracy vs affinity ranking),
with leakage explicitly controlled — that rigor is the contribution.

## Skills you gain
Running the modern structure stack, DockQ/pDockQ scoring, leakage-aware
benchmarking, statistics of correlation, scientific skepticism about ML metrics.

## Difficulty / compute
Intermediate. GPU needed for inference (or hosted/Colab). Analysis is CPU.

## Key references
- Abramson et al., *Accurate structure prediction of biomolecular interactions with AlphaFold3*, Nature 2024.
- Evans et al., *Protein complex prediction with AlphaFold-Multimer*, bioRxiv 2021.
- Wohlwend et al., *Boltz-1/Boltz-2*, 2024–2025.
- Basu & Wallner, *DockQ*, PLoS ONE 2016.
- Bryant et al., *pDockQ*, Nat. Commun. 2022.
- 2025 AF3 affinity-ranking assessments (see `references.md`).
