# Cellular Computing — 3 Landmark Papers

The three field-defining papers, tracing **oscillator → memory → design automation**.

---

## 1. Elowitz & Leibler (2000) — The Repressilator

- **Title:** A synthetic oscillatory network of transcriptional regulators
- **Authors:** Michael B. Elowitz, Stanislas Leibler
- **Year:** 2000 — *Nature* 403, 335–338
- **DOI:** https://doi.org/10.1038/35002125

**Key contribution.** Built the first synthetic oscillator in *E. coli* — three transcriptional repressors (LacI, TetR, λ-cI) wired in a negative-feedback ring, with GFP readout. Periods of hours, transmitted across cell divisions; noisy due to intrinsic stochasticity.

**Why it matters.** One of the two founding papers of synthetic biology (with the toggle switch). Established "rational network design" — predict a network topology from a mathematical model, then build it from known parts — and made the repressilator the benchmark motif for oscillator engineering and stochastic-noise studies.

---

## 2. Gardner, Cantor & Collins (2000) — Genetic Toggle Switch

- **Title:** Construction of a genetic toggle switch in *Escherichia coli*
- **Authors:** Timothy S. Gardner, Charles R. Cantor, James J. Collins
- **Year:** 2000 — *Nature* 403, 339–342
- **DOI:** https://doi.org/10.1038/35002131

**Key contribution.** A synthetic bistable network of two mutually repressing promoters (LacI/cI or LacI/TetR), flipped between states by transient IPTG / aTc / heat induction. A bifurcation-theory condition predicts the cooperativity and promoter-strength balance required for bistability.

**Why it matters.** Demonstrated forward-engineered, addressable **cellular memory** — a stable 1-bit register in living cells. The other founding paper of synthetic biology and the template for all subsequent bistable/state-holding circuits (recombinase toggles, CRISPRi toggles).

---

## 3. Nielsen, Der, Shin, … Voigt (2016) — Cello

- **Title:** Genetic circuit design automation
- **Authors:** Alec A. K. Nielsen, Bryan S. Der, Jonghyeon Shin, et al. (Christopher A. Voigt)
- **Year:** 2016 — *Science* 352, aac7341
- **DOI:** https://doi.org/10.1126/science.aac7341

**Key contribution.** **Cello** compiles a Verilog specification + "user constraints file" into a DNA sequence: it parses the text, assigns and connects repressor-based NOR gates insulated by ribozymes/terminators, balances constraints, and simulates. 60 circuits (880 kbp) were built as-specified; 45/60 fully correct, 92% of 412 output states matched prediction.

**Why it matters.** The first end-to-end **electronic-design-automation analog for biology** — Verilog → DNA, no manual tuning. The keystone tool of the field; Cello 2.1 later compiled a 2-bit MD5 hash across 66 communicating strains (Padmakumar 2024, 110 gates, 1.1 Mb). This is the paper that turned circuit design from hand-craft into compilation.

---

## Supporting lineage (context only, not in the top-3)

**Logic & distributed computing**
- **Tamsir, Tabor & Voigt 2011 *Nature*** — multicellular NOR gates wired by AHL; all 16 two-input Boolean functions. doi:10.1038/nature09565
- **Moon et al. 2012 *Nature*** — layered orthogonal AND gates to 4-input in a single cell. doi:10.1038/nature11516
- **Bonnet et al. 2013 *Science*** — the "transcriptor": recombinase-based amplifying logic gates (transistor analog). doi:10.1126/science.1232758
- **Siuti et al. 2013 *Nat Biotechnol*** — recombinase logic + permanent memory, all 16 two-input functions. doi:10.1038/nbt.2510
- **Roquet et al. 2016 *Science*** — recombinase state machines recording input *order*. doi:10.1126/science.aad8559
- **Green et al. 2014 *Cell*** — toehold switches, de novo RNA regulators. doi:10.1016/j.cell.2014.10.002
- **Padmakumar et al. 2024 *Nat Chem Biol*** — 2-bit MD5 hash across 66 strains; scaling beyond ~10 gates/cell. doi:10.1038/s41589-024-01622-w

**CRISPR logic & memory**
- **Qi et al. 2013 *Cell*** — CRISPRi (dCas9 repression), the foundational toolkit. doi:10.1016/j.cell.2013.02.022
- **Santos-Moreno et al. 2020 *Nat Commun*** — the CRISPRlator, CRISPRi ring oscillator. doi:10.1038/s41467-020-16574-1
- **Tang & Liu 2018 *Science*** — CAMERA, rewritable analog cellular memory. doi:10.1126/science.aap8992
- **Farzadfard & Lu 2019 *Mol Cell*** — DOMINO, single-nucleotide read-write state machine. doi:10.1016/j.molcel.2018.11.015
- **Yim et al. 2021 *Nat Chem Biol*** — direct digital→biological storage in CRISPR arrays. doi:10.1038/s41589-020-00711-4

**Mammalian / human-cell computing & cell therapy**
- **Xie et al. 2011 *Science*** — RNAi-based cancer cell-state classifier (AND/NOT) → selective apoptosis. doi:10.1126/science.1205527
- **Ausländer et al. 2012 *Nature*** — programmable single-cell mammalian biocomputer (half-adder). doi:10.1038/nature11149
- **Morsut et al. 2016 *Cell*** — synNotch receptors (swappable sensor→output). doi:10.1016/j.cell.2016.01.012
- **Roybal et al. 2016 *Cell*** — AND-gated synNotch CAR-T (dual-antigen tumor killing). doi:10.1016/j.cell.2016.09.011
- **Tousley et al. 2023 *Nature*** — LINK CAR, logic-gated CAR-T via signalling cooperativity. doi:10.1038/s41586-023-05778-2

**Living therapeutics (translational reality check)**
- **Synlogic SYNB1934 / SYNPHENY-3 (PKU)** — engineered *E. coli* Nissle; safe but failed Phase 3 efficacy (discontinued 2024). NCT05764239. A cautionary milestone: no engineered bacterial therapeutic has yet cleared Phase 2/3 efficacy.