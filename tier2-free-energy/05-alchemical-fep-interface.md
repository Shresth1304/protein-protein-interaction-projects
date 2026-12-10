# Project 5 — Alchemical FEP for an interface mutation / modulator

**Pitch:** Use rigorous alchemical free-energy perturbation (FEP/TI with MBAR) to
compute the ΔΔG of a specific interface mutation, or the binding ΔG of a small
PPI modulator, to near-chemical accuracy.

## Why it matters (industry)
Alchemical FEP is the gold standard the pharma industry actually uses for lead
optimization (Schrödinger's FEP+ is the commercial analog). Being able to run
the *open-source* equivalent — and get it to converge — is a high-value,
hard-to-fake skill. For PPIs specifically, relative FEP between two interface
mutants is the most defensible ΔΔG you can compute.

## Publication angle
A clean open-source alchemical PPI ΔΔG study — validated against SKEMPI for
mutations, or against ITC data for a molecular glue / PPI inhibitor — is
publishable, especially with a careful treatment of convergence, soft-core
parameters, and finite-size/charge-change corrections (a known hard problem for
charged mutations). Venue: *JCTC*, *J. Chem. Inf. Model.*

## Modern methods & open-source tools
- **OpenMM** + **openmmtools** / **perses**, or **GROMACS** alchemical `.mdp`,
  for the thermodynamic cycle.
- **MBAR** via **pymbar** / **alchemlyb** for free-energy estimation and
  automated convergence/decorrelation.
- A proper double-decoupling or relative-mutation thermodynamic cycle; apply
  charge-change corrections where needed (Rocklin/Adelman style).
- Validate against SKEMPI ΔΔG (mutations) or measured Kd (modulator).

## Data
A small set of single-point interface mutations with SKEMPI values, or one PPI
modulator with a measured affinity.

## Milestones
1. Define the thermodynamic cycle; choose λ schedule and soft-core settings.
2. Run alchemical transformations with adequate sampling per window.
3. MBAR analysis with decorrelation + convergence checks; error bars.
4. Compare to experiment; apply corrections; analyze discrepancies.
5. Write up with full methodological transparency.

## Deliverables
A reproducible alchemical pipeline, converged ΔΔG/ΔG values with uncertainties,
and a methods paper.

## Success metrics
ΔΔG within ~1 kcal/mol of experiment for neutral mutations, with honest
treatment of the harder charged cases. Reproducible across replicas.

## Skills you gain
Alchemical free energy, thermodynamic cycles, MBAR, λ scheduling, finite-size
corrections — the deepest and most employable free-energy skill set.

## Difficulty / compute
Expert. GPU essential. This is the hardest project; do Projects 3–4 first.

## Key references
- Mey et al., *Best practices for alchemical free energy calculations* (LiveCoMS 2020).
- Shirts & Chodera, *MBAR*, J. Chem. Phys. 2008.
- Gapsys et al., *Large-scale FEP for protein mutations* (pmx), 2021.
- Rocklin et al., *Charge-change corrections in free energy*, J. Chem. Phys. 2013.
