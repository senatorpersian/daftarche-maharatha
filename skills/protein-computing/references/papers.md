# Protein-Based Computing — 3 Landmark Papers

The three field-defining papers, in lineage order: designed protein **logic gates** → composable protease **circuits** → in-cell protein **neural network**.

---

## 1. Chen et al. (2020) — De novo protein logic gates

- **Title:** De Novo Design of Protein Logic Gates
- **Authors:** Zibo Chen, Scott E. Boyken, et al. (David Baker)
- **Year:** 2020 | **Venue:** *Science* 368(6486), 78–84
- **DOI:** https://doi.org/10.1126/science.aay2790

**Key contribution.** Built two- and three-input Boolean gates — **AND / OR / NAND / NOR / XNOR / NOT** — entirely from de novo designed heterodimeric proteins. Gate specificity is encoded by hydrogen-bond networks at the binding interface. Introduced **CIPHR** (cooperative-binding) gates that make the output insensitive to stoichiometric imbalance of inputs. Demonstrated in vitro, in yeast, and in primary human T cells (TIM3 surface control).

**Why it matters.** First proof that full Boolean logic can be realized purely by designed protein–protein interactions, *without* transcription or DNA rearrangement. This is the protein-engineering analog of the electronic logic gate — the foundation layer that everything above (CHOMP circuits, Perceptein networks) builds on.

> Note: an earlier "Dou et al. 2018 *Nature*" is sometimes mis-cited as the protein logic-gate paper; that Dou 2018 paper is actually about a de novo fluorescence-activating β-barrel (doi:10.1038/s41586-018-0509-0). The logic-gates paper is Chen et al. 2020 *Science*.

---

## 2. Gao et al. (2018) — CHOMP protease circuits

- **Title:** Programmable Protein Circuits in Living Cells
- **Authors:** Christina A. Gao, Scott A. Campit, Matthew M. M. Bhatt, et al. (Michael T. Laub / Caltech)
- **Year:** 2018 | **Venue:** *Science* 361(6408), 1252–1258
- **DOI:** https://doi.org/10.1126/science.aat5062

**Key contribution.** **CHOMP** (Circuits of Hacked Orthogonal Modular Proteases) — composable viral proteases (TEV, TVMV, HCV NS3) regulated by leucine-zipper docking and degron stability to implement AND/OR/NOR and all two-input Boolean gates, plus analog **bandpass** and **adaptation** circuits. Delivered as a single transcript. Demonstrated a Ras-selective cancer-killer circuit in mammalian cells.

**Why it matters.** Protein-level (post-translational) computation that is **faster** than transcriptional circuits, single-transcript deliverable, and directly interfaces with endogenous signaling. The most complete general "protein circuit" platform: it shows proteins can do not just Boolean logic but also analog filtering and cell-state classification. The bridge paper between static logic gates (Chen 2020) and the trainable network (Perceptein 2024).

---

## 3. Chen et al. (2024) — Perceptein protein neural network

- **Title:** A Synthetic Protein-Level Neural Network in Mammalian Cells
- **Authors:** Zibo Chen, James M. Linton, Shiyu Xia, et al. (Michael B. Elowitz)
- **Year:** 2024 | **Venue:** *Science* 386(6728), 1244–1250
- **DOI:** https://doi.org/10.1126/science.add8468

**Key contribution.** **Perceptein** — a winner-take-all neural network operating in living cells, built from de novo designed protein heterodimers + split viral proteases (TEVP/TVMVP/HRV3CP). Weighted summation via reversible binding; self-activation via degron cleavage; mutual inhibition via protease cleavage. 8 input species expand to 158 species / 310 reactions. Tunable decision boundaries, output wired to caspase-3 cell death.

**Why it matters.** The first experimental **protein-level neural network** performing classification *inside cells* — fusing the LOCKR / CHOMP / Baker-logic-gate lineage into a trainable, nonlinear decision circuit. The current frontier of protein-based computing: proof that living-cell protein machinery can implement the same architecture as an artificial neural net, with a therapeutic (selective cell killing) output.

---

## Supporting lineage (context only, not in the top-3)

These underpin the three above but are tools/mechanisms rather than the computing landmarks themselves:

- **Langan et al. 2019 *Nature*** — LOCKR de novo protein switches (the "protein transistor" template). doi:10.1038/s41586-019-1432-8
- **Morsut et al. 2016 *Cell*** — synNotch receptors, swappable input→output protein platform for cell therapy. doi:10.1016/j.cell.2016.01.012
- **Boyden et al. 2005 *Nature Neuroscience*** — Channelrhodopsin-2 optogenetics (light-gated protein switch; bridge to brain-computer-interfaces). doi:10.1038/nn1525
- **Toettcher et al. 2013 *Cell*** — Opto-SOS, optogenetic MAPK as a programmable analog filter. doi:10.1016/j.cell.2013.11.004
- **Huang & Ferrell 1996 *PNAS*** — MAPK cascade ultrasensitivity (signaling as signal processing). doi:10.1073/pnas.93.19.10078