# protein-protein-interaction-projects

A publication- and industry-oriented project roadmap for reaching serious
research competence in **protein–protein interaction (PPI)** studies — built in
the spirit of groups like [GROMOS/biomos](https://www.gromos.net/), whose
identity is *rigorous, physics-based biomolecular simulation and free-energy
calculation*.

The through-line of this roadmap: **pair classical physics (molecular dynamics,
free energy) with the modern ML stack (AlphaFold3, Boltz-2, BindCraft /
RFdiffusion).** That combination — a physicist's rigor applied to AI-generated
hypotheses — is exactly where high-impact PPI work sits in 2026, and it is
where most purely-ML groups are weakest.

Every project here is open-source end to end, designed to produce a
**preprint/paper-shaped deliverable** and a result an industrial group
(biologics, antibody engineering, molecular-glue / PPI-modulator discovery)
would actually use.

---

## How to read this

Eight projects across three tiers. Each tier assumes the previous one. Each
project is a self-contained brief (`tierN-*/NN-*.md`) with the same structure:

- **Pitch** — one line
- **Why it matters (industry)** — who pays for this and why
- **Publication angle** — what the paper claims, and plausible venues
- **Modern methods & open-source tools**
- **Data**
- **Milestones** — concrete, phased
- **Deliverables**
- **Success metrics** — how you know it worked
- **Skills you gain**
- **Difficulty / compute** — CPU-friendly vs GPU-needed
- **Key references** — real, load-bearing

See [`ENVIRONMENT.md`](ENVIRONMENT.md) for the open-source toolchain and
compute notes, and [`references.md`](references.md) for the full reading list.

---

## The roadmap

### Tier 1 — Foundations: *describe an interface rigorously*
| # | Project | Core skill | Compute |
|---|---------|-----------|---------|
| 1 | [PPI interface fingerprint & hotspot map](tier1-foundations/01-ppi-interface-fingerprint.md) · **[runnable pipeline ▶](project-01-interface-fingerprint/)** | MD + interface analysis + computational alanine scanning | CPU→light GPU |
| 2 | [Co-folding benchmark: can AF3/Boltz rank interfaces?](tier1-foundations/02-cofolding-benchmark.md) | Structure prediction, DockQ/pDockQ, honest benchmarking | GPU (inference) |

### Tier 2 — Free energy: *put a number on binding* (the GROMOS core)
| # | Project | Core skill | Compute |
|---|---------|-----------|---------|
| 3 | [MM/PBSA & ΔΔG vs SKEMPI 2.0](tier2-free-energy/03-mmpbsa-skempi-ddg.md) | End-point free energy, mutational scanning, benchmarking | GPU |
| 4 | [Binding free energy & kinetics by enhanced sampling](tier2-free-energy/04-pmf-association-enhanced-sampling.md) | Umbrella sampling / metadynamics, PMF, Martini 3 | GPU |
| 5 | [Alchemical FEP for an interface mutation / modulator](tier2-free-energy/05-alchemical-fep-interface.md) | Rigorous alchemical free energy (TI/MBAR) | GPU |

### Tier 3 — Design & frontier: *make a new binder and prove it*
| # | Project | Core skill | Compute |
|---|---------|-----------|---------|
| 6 | [De novo binder design → physics validation loop](tier3-design-frontier/06-denovo-binder-design-validate.md) | BindCraft/RFdiffusion + MD/FEP filtering | GPU |
| 7 | [Antibody affinity maturation in silico](tier3-design-frontier/07-antibody-affinity-maturation.md) | CDR ΔΔG, SAbDab, developability | GPU |
| 8 | [Capstone: allostery & conformational selection at an interface](tier3-design-frontier/08-capstone-allostery-msm.md) | Long MD, Markov State Models, allosteric coupling | GPU |

---

## A realistic path

- **Months 1–2:** Projects 1–2. You learn to run and trust a simulation, read an
  interface, and benchmark honestly. Output: a solid methods repo + a blog-grade
  write-up.
- **Months 3–6:** Projects 3–5. This is the GROMOS-level core — free energy done
  correctly. Each of 3–5 is independently publishable as a methods/benchmark
  paper if done carefully on a clean target set.
- **Months 6–12:** Projects 6–8. Design something new, validate it with the
  physics you learned, and you have a flagship result.

Do **one target system well** across several projects rather than many systems
shallowly. Suggested anchor systems (all with rich public data): barnase–barstin,
the SARS-CoV-2 RBD–ACE2 interface, PD-1/PD-L1, or an antibody–antigen pair from
SAbDab. Pick one in Project 1 and carry it forward.

---

## What this is not

This is a research roadmap, not a course with graded answers. The projects are
deliberately open-ended because that is what real PPI research looks like. Where
a project says "benchmark against X," the honest negative result (method X does
*not* predict Y) is often the more publishable finding — say so plainly.

## License

MIT — see [LICENSE](LICENSE). Project briefs are documentation; adapt freely.
