# Project 6 — De novo binder design → physics validation loop

**Pitch:** Design brand-new protein binders against a target interface with
BindCraft/RFdiffusion, then use the physics you learned in Tier 2 (MD stability +
MM/GBSA or FEP) to filter and rank them — closing the generate→validate loop that
most ML-only groups skip.

## Why it matters (industry)
De novo binder design is the hottest area in biologics: BindCraft (Nature 2025)
and tools like RFdiffusion can now produce nanomolar binders with modest
screening. But generative models over-produce plausible-looking designs, and the
bottleneck is *triage* — deciding which few to actually synthesize. A physics
filter that raises the experimental hit rate is exactly what a design team needs,
and it is your differentiator: you bring the simulation rigor.

## Publication angle
Strong and current. A paper showing that an MD/free-energy post-filter improves
the in-silico (and ideally in-vitro, via a collaborator) success rate of
BindCraft/RFdiffusion designs against a defined target is very publishable.
Even purely computational — "physics re-ranking changes the top-N set and the
rejected designs fail an orthogonal metric" — is a real result.

## Modern methods & open-source tools
- **BindCraft** (one-shot, hallucination-based) and/or **RFdiffusion +
  ProteinMPNN + AF2 initial-guess** for backbone+sequence generation.
- In-silico filters: AF3/Boltz re-prediction (ipTM/pDockQ), then **MD stability**
  (does the interface survive 100 ns?) and **MM/GBSA** or relative **FEP** ranking.
- Optional developability screen (aggregation, expression liabilities).

## Data
One well-defined target with a known functional site (hotspot residues).
Suggested: a cytokine, a viral surface protein, or a model antigen.

## Milestones
1. Generate 50–200 candidate binders against the target.
2. First-pass ML filter (ipTM/pDockQ) → shortlist.
3. MD stability of the shortlist; drop designs whose interface melts.
4. MM/GBSA or FEP ranking of survivors; pick a final top set.
5. Analyze what physics rejected that ML accepted; write up.

## Deliverables
A design+filter pipeline, a ranked final design set with structures, and a paper
on physics-augmented binder triage. (If you can find a wet-lab collaborator, the
validated hits make it a flagship.)

## Success metrics
A defensible, reproducible triage that measurably changes the top set and whose
rejections fail an independent check. Bonus: experimental confirmation.

## Skills you gain
Generative design tooling, the full design→simulate→rank loop, and the rare
ability to connect ML generation to physical validation.

## Difficulty / compute
Advanced. GPU needed for design and MD.

## Key references
- Pacesa et al., *BindCraft: one-shot design of functional protein binders*, Nature 2025.
- Watson et al., *RFdiffusion*, Nature 2023.
- Dauparas et al., *ProteinMPNN*, Science 2022.
- Bennett et al., *Improving de novo binder design with AF2*, Nat. Commun. 2023.
