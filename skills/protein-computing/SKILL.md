---
name: protein-computing
description: Protein-based computing — engineering proteins to perform computation (logic gates, circuits, neural networks) inside or outside living cells. Use when working on designed protein logic, protease circuits (CHOMP), de novo protein switches (LOCKR), synNotch receptors, optogenetic signaling switches, protein-level neural networks (Perceptein), or the AlphaFold/RFdiffusion/ProteinMPNN design-verify loop for building protein computation components. Covers the lineage from Boolean protein logic to in-cell protein neural networks. Part of the biocomputing skills cluster — see also brain-computer-interfaces, cellular-computing, and biocomputing-overview.
---

# Protein-Based Computing

Engineering proteins as the active computing substrate — logic gates, composable circuits, and neural networks built from protein–protein interactions, proteases, kinases, and de novo designed binders, operating at the post-translational layer (faster than gene circuits).

## The mental model

A cell is already a computer made of proteins. Signaling cascades are analog filters, kinases/phosphatases are write/erase logic, allostery is a switch. Protein-based computing *engineers* that substrate deliberately: design orthogonal protein–protein interactions so that inputs (binders, protease cleavage, light) produce defined Boolean or analog outputs (activation, degradation, localization, death).

The field has a clear three-step lineage, each a landmark paper:

1. **Logic gates** — designed protein heterodimers implement AND/OR/NAND/NOR/XNOR (Chen 2020)
2. **Circuits** — composable viral proteases implement fast post-translational logic + analog filters + a cancer-killer (Gao 2018, CHOMP)
3. **Neural networks** — a winner-take-all protein network classifies inputs and triggers cell death (Chen 2024, Perceptein)

## When to use this skill

- Designing or reasoning about protein logic gates / protein circuits
- Building post-translational (faster-than-transcriptional) computation in cells
- synNotch / CAR-T combinatorial antigen sensing
- Optogenetic control of signaling (light-gated kinases, MAPK)
- De novo protein switch design (LOCKR, coiled-coils)
- Choosing the design+verify tool stack (RFdiffusion → ProteinMPNN → AlphaFold)

## References (load on demand)

- **`references/papers.md`** — the 3 landmark papers (logic → circuits → neural network) with full annotation: title, authors, year, venue, DOI, contribution, why it matters. Read when you need the primary sources or to cite them.
- **`references/glossary.md`** — ~25 key terms (allostery, phosphorylation, two-component system, MAPK, recombinase, optogenetics, synNotch, LOCKR, CHOMP, Perceptein, inverse folding, degron, orthogonality…). Read when a term is unfamiliar.
- **`references/tools.md`** — the design→verify stack: RFdiffusion (generate backbones), ProteinMPNN (inverse fold to sequence), AlphaFold2 / ESMFold (verify structure), Rosetta/PyRosetta, ChimeraX/PyMOL. Read when picking tools for a design cycle.

## Quick-start design loop

For a new protein computation component:

1. **Specify** the logic function and inputs (binders / protease sites / light).
2. **Design backbone** with RFdiffusion (binder / cage / heterodimer).
3. **Sequence** with ProteinMPNN (inverse folding).
4. **Verify** with AlphaFold2 (or ESMFold for speed) that the design folds as intended.
5. **Build the circuit** by wiring the designed component into a protease (CHOMP) or degron framework.
6. **Test** in vitro, then yeast, then mammalian / primary cells.

## Related skills

- `cellular-computing` — the transcriptional layer (gene circuits, repressilator, CRISPR logic) that protein circuits sit on top of and outrun.
- `brain-computer-interfaces` — neural interfaces; optogenetics (ChR2, Boyden 2005) is the shared bridge between protein switches and brain control.
- `biocomputing-overview` — how the cluster fits together (brain ↔ computer ↔ cell ↔ protein).