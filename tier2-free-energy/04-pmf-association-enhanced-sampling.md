# Project 4 — Binding free energy & kinetics by enhanced sampling

**Pitch:** Compute an actual potential of mean force (PMF) for two proteins
associating, extract the binding free energy and — ideally — the on/off kinetics,
using umbrella sampling or metadynamics.

## Why it matters (industry)
End-point methods (Project 3) are fast but approximate. A PMF along the
association coordinate is the rigorous, GROMOS-school way to get ΔG_bind, and it
exposes the *pathway* and *barriers* — which govern residence time, a property
that often matters more than affinity for a drug. Residence-time-aware design is
a live industrial theme.

## Publication angle
A validated association PMF for a well-characterized complex — with error bars
and convergence analysis — is publishable, particularly if you compare an
all-atom PMF against a cheap **Martini 3 / GōMartini** coarse-grained PMF and
quantify the speed/accuracy trade-off. Coarse-grained PPI free energy is an
active, slightly contested area, so a careful validation is welcome.

## Modern methods & open-source tools
- **Umbrella sampling** along a center-of-mass separation coordinate + **WHAM**
  (GROMACS `gmx wham`), or **well-tempered metadynamics** via **PLUMED**.
- All-atom (GROMACS, GROMOS 54A7 or AMBER) *and* **Martini 3** coarse-grained
  for the same system; compare ΔG and cost.
- Convergence diagnostics: histogram overlap, block averaging, replica spread.
- Optional kinetics: infer rates from metadynamics or run weighted-ensemble
  (**WESTPA**) for k_on/k_off.

## Data
One complex with a measured Kd (Affinity Benchmark / PDBbind) so the computed
ΔG has an experimental anchor.

## Milestones
1. Define the association collective variable; set up windows / bias.
2. All-atom umbrella sampling or metadynamics; check convergence.
3. Build the PMF; extract ΔG_bind with uncertainty; compare to measured Kd.
4. Repeat in Martini 3; compare accuracy and wall-clock cost.
5. (Stretch) estimate k_off; write up.

## Deliverables
Converged PMFs (all-atom + CG), a ΔG-vs-experiment comparison with error bars,
and a methods paper on the accuracy/cost trade-off.

## Success metrics
Converged, overlapping windows; computed ΔG within a few kcal/mol of experiment;
a defensible statement about when CG is "good enough."

## Skills you gain
Enhanced sampling, collective variables, PLUMED, WHAM/MBAR, convergence
discipline, multiscale (all-atom vs coarse-grained) thinking — core GROMOS-level
competence.

## Difficulty / compute
Advanced. GPU strongly recommended; many windows = embarrassingly parallel.

## Key references
- Torrie & Valleau, *umbrella sampling*, J. Comput. Phys. 1977.
- Barducci et al., *Well-tempered metadynamics*, PRL 2008.
- Tribello et al., *PLUMED 2*, Comput. Phys. Commun. 2014.
- Souza et al., *Martini 3*, Nat. Methods 2021.
- Zuckerman & Chong, *Weighted ensemble / WESTPA*, Annu. Rev. Biophys. 2017.
