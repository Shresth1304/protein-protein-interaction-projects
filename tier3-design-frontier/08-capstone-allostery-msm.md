# Project 8 — Capstone: allostery & conformational selection at an interface

**Pitch:** Study how binding at one site reshapes the conformational ensemble and
influences a distant site — using long MD and Markov State Models to quantify
allosteric coupling and the kinetics of interface formation.

## Why it matters (industry)
Allosteric PPI modulation (stabilizing or blocking an interface from a distant
pocket) is a major strategy for "undruggable" targets, and molecular glues work
by exactly this kind of conformational effect. Quantifying allosteric pathways
and the metastable states an interface samples is cutting-edge and sits right in
the GROMOS tradition of extracting physics from long trajectories.

## Publication angle
A capstone-grade, clearly publishable study: a Markov State Model of
association/dissociation for a real complex, or a demonstration of conformational
selection vs induced fit at an interface, with allosteric coupling quantified.
Venue: *JCTC*, *PNAS*-adjacent biophysics, or *Nat. Commun.* if the system is
high-profile.

## Modern methods & open-source tools
- **Adaptive / ensemble long MD** (GROMACS or OpenMM), many short trajectories.
- **Markov State Models** with **deeptime** / **PyEMMA**: featurization (contacts,
  TICA), clustering, lag-time/implied-timescale validation, PCCA+ metastable
  states, mean first-passage times.
- Allosteric coupling via dynamic network analysis / mutual information
  (e.g. **correlationplus**, dynamic cross-correlation, community detection).
- Optional: tie back to a designed allosteric modulator from Project 6.

## Data
A complex with evidence of allostery or multiple interface conformations; or your
anchor system from Project 1 carried all the way through.

## Milestones
1. Generate broad sampling (adaptive seeding from multiple states).
2. Build and *validate* an MSM (implied timescales, CK test).
3. Extract metastable states, fluxes, and interface on/off kinetics.
4. Allosteric network analysis linking the interface to a distal site.
5. Synthesize into a capstone paper.

## Deliverables
A validated MSM, a kinetic/allosteric map of the interface, and a flagship
paper tying together the skills from all prior projects.

## Success metrics
A statistically validated MSM (not just a pretty clustering), with timescales
and pathways you can defend; a clear allosteric-coupling result.

## Skills you gain
Large-scale sampling strategy, MSM theory and validation, kinetics, network-based
allostery — the full arc from structure to dynamics to function.

## Difficulty / compute
Expert. Substantial GPU time (many trajectories). The true "GROMOS-level"
capstone.

## Key references
- Prinz et al., *Markov models of molecular kinetics*, J. Chem. Phys. 2011.
- Husic & Pande, *Markov State Models: from an art to a science*, JACS 2018.
- Hoffmann et al., *deeptime*, Mach. Learn.: Sci. Technol. 2022.
- Scherer et al., *PyEMMA 2*, JCTC 2015.
