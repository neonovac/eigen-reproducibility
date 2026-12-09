# EIGEN Project - Reproducibility

[EIGEN](https://eigen-project.org/) is an independent research programme investigating how adaptive functions may emerge from local neural mechanisms. Its experimental approach uses simulated spiking neural networks, local plasticity, internal regulatory dynamics and sensorimotor interaction to examine how experience can shape subsequent behaviour.

This repository makes selected experimental results accessible for scientific scrutiny. It provides self-contained verification packages, each with an explicit scientific question, documented methods, reference observations and a defined scope of reproducibility. It is separate from the ongoing research platform.

## Experiment catalogue

| Package | Research question | Verification available |
| --- | --- | --- |
| [D3-G](experiments/d3-g/README.md) | Does the source of plasticity modulation during acquisition affect subsequent feeding frequency under common test modulation? | Statistical recalculation |

### D3-G - Acquisition history and subsequent behaviour

D3-G compares three acquisition histories using 24 independent simulated neural network instances, paired across conditions and evaluated in two environments:

- **Own consequences (PROPRE):** modulation derived from the agent's own consequences.
- **Constant modulation (CONSTANT):** modulation held at a matched constant.
- **Donor modulation (AUTRE):** modulation obtained from a dedicated donor in the same environment.

The historical counts of test episodes meeting the feeding criterion were 243/336, 112/336 and 134/336, respectively. Statistical inference uses paired network-level contrasts rather than treating individual episodes as independent observations. The subsequent test uses common modulation within each matched network and environment, with plasticity remaining active.

[Explore the D3-G package](experiments/d3-g/README.md) for the protocol, reference scores, standalone checker and execution instructions.

## Scope of reproducibility

Each package declares which of the following forms of verification it supports:

| Level | Meaning |
| --- | --- |
| Statistical recalculation | Recompute statistics and decision rules from archived derived observations. |
| Experimental replay | Regenerate observations using the original implementation and experimental configuration. |
| Independent replication | Evaluate the same hypothesis in an independently constructed study. |

The current D3-G package supports statistical recalculation. Agreement with archived statistics does not independently establish the validity of the original observations, reproduce their generation, or demonstrate a causal mechanism. The experiment documentation identifies the historical validity conditions, exploratory selection and limitations that must be considered when interpreting the result.

## Using the repository

1. Select an experiment from the catalogue.
2. Read its README, protocol and stated limitations.
3. Follow the package-specific instructions to verify file integrity and run the analysis in the documented environment.
4. Record the exact repository revision, software versions and any discrepancies when reporting your findings.

The D3-G checker was verified using CPython 3.11.15 and NumPy 2.4.4 on Linux x86-64. It needs neither a GPU nor the original simulation code. Instructions and expected output are provided in the [package README](experiments/d3-g/README.md).

## Package organisation

Each experiment has its own directory under `experiments/`. The D3-G package includes a protocol, a reference data schema, archived paired scores, a standalone verifier, pinned analysis dependencies and a SHA-256 integrity manifest. The manifest checks file integrity, not independent authenticity of the historical observations.

## Citation and contact

**Author:** Jean Philippe Bouteille, EIGEN Project.

Please use [CITATION.cff](CITATION.cff) for citation metadata and identify the experiment package and exact repository revision used.

Scientific background, results and research programme: [eigen-project.org](https://eigen-project.org/)

Contact: [contact@eigen-project.org](mailto:contact@eigen-project.org)

## Licensing and availability

See [LICENSING.md](LICENSING.md) and [COPYRIGHT.md](COPYRIGHT.md) for the licensing scope and attribution requirements. Licenses apply to explicitly authorised releases within their stated scope.
