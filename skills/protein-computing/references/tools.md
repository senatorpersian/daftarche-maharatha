# Protein-Based Computing — Design & Verify Tool Stack

The standard loop for building a protein computation component is: **generate backbone → inverse fold to sequence → verify structure → wire into circuit**. These are tools, not "computing" papers (those are in papers.md).

## Generate backbones

| Tool | What it does | Source |
|---|---|---|
| **RFdiffusion** | Generative diffusion model for de novo protein backbone design (binders, symmetric oligomers, enzyme scaffolds, motif scaffolding). ~100× higher binder success than Rosetta. | Watson et al. 2023 *Nature* 620, 1089. https://github.com/RosettaCommons/RFdiffusion |
| **Rosetta / PyRosetta** | Physics-based protein modeling, design, scoring, docking. The legacy workhorse. | RosettaCommons. https://www.pyrosetta.org |

## Inverse fold (backbone → sequence)

| Tool | What it does | Source |
|---|---|---|
| **ProteinMPNN** | Message-passing neural network for inverse folding; 52.4% sequence recovery on native backbones, ~200× faster than Rosetta, multi-chain/symmetry aware. The standard sequence-design tool. | Dauparas et al. 2022 *Science* 378, 49. https://github.com/dauparas/ProteinMPNN |

## Verify structure

| Tool | What it does | Source |
|---|---|---|
| **AlphaFold2** | Atomic-accuracy 3D structure prediction from sequence + MSA (~0.96 Å backbone in CASP14). The verification gold standard. 2024 Nobel Prize (Chemistry). | Jumper et al. 2021 *Nature* 596, 583. https://github.com/deepmind/alphafold |
| **ESMFold** | Single-sequence, MSA-free, ~60× faster than AlphaFold2. Use for high-throughput screening of many designs; 617M+ structures in the ESM Metagenomic Atlas. | Lin et al. 2023 *Science* 379, 1123. https://github.com/facebookresearch/esm |

## Visualize

| Tool | What it does | Source |
|---|---|---|
| **ChimeraX** | Interactive 3D molecular visualization & analysis. | UCSF RBVI. https://www.rbvi.ucsf.edu/chimerax |
| **PyMOL** | Molecular visualization and rendering. | Schrödinger. https://pymol.org |

## Typical cycle

1. **RFdiffusion** → design a binder / cage / heterodimer backbone for your logic function.
2. **ProteinMPNN** → fill in the sequence that folds to that backbone.
3. **AlphaFold2** (accurate) or **ESMFold** (fast) → confirm the designed sequence folds as intended.
4. Wire the verified component into a **CHOMP** protease or **degron** framework, or a **LOCKR** cage, to build the circuit.
5. Test in vitro → yeast → mammalian / primary cells.

For optogenetic control of a signaling cascade, the design target is a light-gated interaction (PhyB-PIF, CRY2-CIBN) driving a kinase (e.g. Opto-SOS → Ras/Erk MAPK).