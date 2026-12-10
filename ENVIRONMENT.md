# Environment & toolchain

Everything here is open source. You can start every Tier-1 project on a laptop
CPU; Tiers 2–3 want a GPU for production MD and ML inference. Where you have no
local GPU, free/cheap options are Google Colab, a university cluster, or a
spot/preemptible cloud GPU.

## Core simulation & analysis stack

| Purpose | Tool | Notes |
|---------|------|-------|
| MD engine (production) | [GROMACS](https://www.gromacs.org/) | Ships the GROMOS, AMBER, CHARMM force fields; GPU-accelerated |
| MD engine (scriptable) | [OpenMM](https://openmm.org/) | Python-native, ideal for custom free-energy / alchemy code |
| GROMOS proper | [gromosXX / md++](https://github.com/biomos) | The biomos reference code, for GROMOS-faithful work |
| Trajectory analysis | [MDAnalysis](https://www.mdanalysis.org/), [MDTraj](https://www.mdtraj.org/) | Contacts, SASA, RMSD/RMSF, H-bonds |
| Enhanced sampling | [PLUMED](https://www.plumed.org/) | Metadynamics, umbrella sampling, CVs; patches GROMACS/OpenMM |
| End-point free energy | [gmx_MMPBSA](https://valdes-tresanco-ms.github.io/gmx_MMPBSA/) | MM/PBSA & MM/GBSA on GROMACS trajectories |
| Coarse-grained | [Martini 3](http://cgmartini.nl/) + [GōMartini](https://github.com/Martini-Force-Field-Initiative) | Cheap association PMFs, large assemblies |

## Modern ML / structure stack

| Purpose | Tool | Notes |
|---------|------|-------|
| Complex structure prediction | [AlphaFold3](https://github.com/google-deepmind/alphafold3), [AlphaFold-Multimer](https://github.com/google-deepmind/alphafold), [Boltz-2](https://github.com/jwohlwend/boltz) | Boltz-2 adds an affinity module; all run complexes |
| De novo binder design | [BindCraft](https://github.com/martinpacesa/BindCraft), [RFdiffusion](https://github.com/RosettaCommons/RFdiffusion) + [ProteinMPNN](https://github.com/dauparas/ProteinMPNN) | BindCraft (Nature 2025) is the strongest open one-shot pipeline |
| Protein language models | [ESM-2/ESMFold](https://github.com/facebookresearch/esm) | Embeddings, zero-shot ΔΔG priors |
| Empirical ΔΔG | [FoldX](https://foldxsuite.crg.eu/) (free for academia), [flex ddG (Rosetta)](https://github.com/Kortemme-Lab/flex_ddG_tutorial) | Baselines for mutational scanning |
| Docking (when no co-fold) | [HADDOCK3](https://github.com/haddocking/haddock3), [LightDock](https://lightdock.org/) | Integrative / data-driven docking |
| Interface scoring | [PRODIGY](https://github.com/haddocking/prodigy), [DockQ](https://github.com/bjornwallner/DockQ) | Affinity estimate; model-vs-native quality |
| Markov State Models | [deeptime](https://deeptime-ml.github.io/) / [PyEMMA](http://emma-project.org/) | Kinetics, metastable states (Project 8) |

## Key public datasets

- **[SKEMPI 2.0](https://life.bsc.es/pid/skempi2)** — 7,085 measured ΔΔG / kinetics on PPI mutations. The benchmark for Projects 3 and 7.
- **[PDBbind](http://www.pdbbind.org.cn/) / [Affinity Benchmark 2.0](https://zlab.umassmed.edu/benchmark/)** — complexes with measured Kd.
- **[SAbDab](https://opig.stats.ox.ac.uk/webapps/sabdab-sabpred/)** — structural antibody database (Project 7).
- **[Docking Benchmark 5.5](https://zlab.umassmed.edu/benchmark/)** — bound/unbound complex pairs.

## Suggested local setup

```bash
# Python side (analysis + ML glue)
python -m venv .venv && source .venv/bin/activate
pip install mdanalysis mdtraj numpy scipy pandas matplotlib \
            torch transformers biopython deeptime

# MD engines: install GROMACS (conda-forge or distro package) and/or OpenMM
conda install -c conda-forge gromacs openmm      # one option
```

Reproducibility is part of the GROMOS-level standard: pin versions, record the
force field and water model, deposit inputs (`.mdp`/`.top`/scripts) alongside
results, and report error bars (block averaging or multiple independent
replicas) on every free-energy number. A ΔG without an uncertainty is not a
result.
