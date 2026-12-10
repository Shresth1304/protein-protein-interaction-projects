# Project 7 — Antibody affinity maturation in silico

**Pitch:** Take an antibody–antigen complex and computationally mature it —
propose CDR mutations that improve binding, rank them with ΔΔG methods, and
validate the ranking against known affinity-matured variants.

## Why it matters (industry)
Antibodies are the largest class of biologic drugs, and affinity maturation
(plus developability) is a core, well-funded workflow at every therapeutic
antibody company. A pipeline that proposes and ranks beneficial CDR mutations —
and flags developability liabilities — maps directly onto an industrial job.

## Publication angle
Benchmarking ΔΔG predictors (physics + ML) specifically on *antibody* interfaces
is an active niche (general PPI predictors often underperform on the flexible,
loop-dominated CDR region). A focused antibody-interface ΔΔG benchmark, or a
retrospective "could we have found the matured variant?" study, is publishable.
Antibody-specific ML (e.g. structure-based ΔΔG optimizers) is a 2025 hot topic.

## Modern methods & open-source tools
- Antibody structures from **SAbDab**; number with **ANARCI**; identify CDRs.
- ΔΔG ranking: **FoldX**, **flex ddG (Rosetta)**, MM/GBSA, and an antibody-aware
  ML predictor; ensemble them.
- MD of parent vs matured complex to rationalize improvements (new contacts,
  rigidified loop).
- Developability flags: aggregation propensity, charge patches, unpaired Cys.

## Data
Antibody–antigen pairs in **SAbDab** that also appear in **SKEMPI 2.0** with
measured affinity-maturation ΔΔG; the antibody benchmark sets from recent
literature.

## Milestones
1. Curate parent/matured antibody pairs with measured ΔΔG.
2. Build the ΔΔG ensemble pipeline; run on CDR mutations.
3. Retrospective test: do your top-ranked mutations include the real matured ones?
4. MD to explain the top hits; add developability screen.
5. Write up the antibody-specific benchmark.

## Deliverables
An antibody affinity-maturation + developability pipeline, a retrospective
benchmark table, and a paper on antibody-interface ΔΔG prediction.

## Success metrics
Experimentally beneficial mutations enriched in your top-ranked set vs random;
honest reporting of the CDR-H3 failure cases.

## Skills you gain
Antibody structural bioinformatics (numbering, CDRs), antibody-specific ΔΔG,
developability thinking — a directly hireable biologics skill set.

## Difficulty / compute
Advanced. GPU for MD; ΔΔG tools are light.

## Key references
- Dunbar et al., *SAbDab*, Nucleic Acids Res. 2014.
- Dunbar & Deane, *ANARCI*, Bioinformatics 2016.
- Jankauskaitė et al., *SKEMPI 2.0*, Bioinformatics 2019.
- Barlow et al., *flex ddG*, J. Phys. Chem. B 2018.
- Recent antibody ΔΔG optimizer work (see `references.md`).
