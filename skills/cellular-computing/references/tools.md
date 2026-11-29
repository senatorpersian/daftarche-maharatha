# Cellular Computing — Design Automation, Standards & Toolkits

## Design automation (compile spec → DNA)

| Tool | What it does | Source |
|---|---|---|
| **Cello** | Compiles Verilog + user-constraints file → DNA sequence of repressor-based NOR gates (ribozyme/terminator insulated); simulates. v2.1 used for the 66-strain MD5 hash. | Nielsen/Voigt 2016 *Science*. doi:10.1126/science.aac7341 · cellocad.org |
| **iBioSim 3** | Model-based genetic-circuit design with SBML/SBOL/SED-ML; multicellular reaction–diffusion grids. | Watanabe et al. 2018 *ACS Synth Biol* 7, 1938. doi:10.1021/acssynbio.8b00078 |
| **TinkerCell** | Modular visual CAD with Python/C API; stochastic + deterministic simulation. | Chandran et al. 2009 *J Biol Eng* 3, 19. doi:10.1186/1754-1611-3-19 |

## Data standards & repositories

| Standard | What it is | Source |
|---|---|---|
| **SBOL** | Synthetic Biology Open Language — standard exchange format for genetic designs. | Applet et al. 2017 *CSH Perspect Biol* 9, a023978. doi:10.1101/cshperspect.a023978 |
| **SBML** | Systems Biology Markup Language — standard for kinetic models. | Hucka et al. 2003 *Bioinformatics*. |
| **SynBioHub** | Shared design repository (SBOL-native) for depositing/retrieving parts and circuits. | synbiohub.org |
| **SED-ML** | Simulation Experiment Description Markup Language. | Used by iBioSim for reproducible sims. |

## Regulation toolkits (the parts)

| Toolkit | What it is | Key paper |
|---|---|---|
| **CRISPRi / CRISPRa** | dCas9-based programmable repression / activation; multiplexed, reversible. | Qi et al. 2013 *Cell*. doi:10.1016/j.cell.2013.02.022 |
| **Recombinase memory** | Bxb1, φC31, + 32 other orthogonal phage integrases for permanent DNA-state writes. | Yang et al. 2014 *Nat Methods*. doi:10.1038/nmeth.3147 |
| **Toehold switches** | De novo designed, sequence-programmable RNA translation regulators. | Green et al. 2014 *Cell*. doi:10.1016/j.cell.2014.10.002 |
| **synNotch** | Swappable sensor→transcriptional-output mammalian receptor platform. | Morsut et al. 2016 *Cell*. doi:10.1016/j.cell.2016.01.012 |
| **TetR / LacR / AraC parts** | Orthogonal inducible repressor–operator input rails for circuits. | Lutz & Bujard 1997 *NAR*. doi:10.1093/nar/25.6.1203 |

## Scaling guide

| Scale | Strategy | Example |
|---|---|---|
| ≤ ~10 gates | Single cell, repressor NOR gates, insulated | Cello 2016 (up to ~10-gate circuits) |
| 10–110 gates | Partition across communicating strains (AHL / DAPG / M13 phagemid wires) | Tamsir 2011; Padmakumar 2024 (66 strains, 110 gates, 4 channels) |
| Mammalian / therapeutic | synNotch / CAR-T logic; slower but biocompatible | Roybal 2016; Tousley 2023 |
| Permanent memory | Recombinase state machines / CRISPR base editors | Roquet 2016; DOMINO 2019 |

## Typical workflow (DBTL)

1. **Design** — write Verilog (or draw in TinkerCell/iBioSim); compile with **Cello**; export SBOL.
2. **Build** — synthesize DNA, assemble (Gibson / Type IIS), transform host.
3. **Test** — GFP / flow cytometry / RNA-seq vs predicted truth table.
4. **Learn** — fit kinetic model, fix gate mismatches, iterate. Deposit parts in SynBioHub.