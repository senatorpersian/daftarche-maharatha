---
name: biocomputing-overview
description: Master navigator for the biocomputing skills cluster — computing with and relating brains, computers, cells, and proteins. Use first when a task spans more than one of these (e.g. "how does a cell compute?", "bridge between brain and computer", "protein vs gene circuit", "the full biocomputing landscape") or when unsure which sub-skill applies. Routes to brain-computer-interfaces, cellular-computing, and protein-computing. Defines the shared vocabulary (brain ↔ computer ↔ cell ↔ protein) and lists the 9 canonical landmark papers (3 per sub-domain). The entry point to the cluster.
---

# Biocomputing — Overview & Router

Biocomputing = **using biological substrate to compute, and computing on/with biology**. It spans four entities the user cares about and the relationships between them:

```
        brain  ←──BCI──→  computer
          │                  │
       (neurons)          (silicon)
          │                  │
        cell  ←? circuit?→  protein
```

Every arrow is an active research field. This skill is the **router**: it tells you which sub-skill to load for a given task, and defines the shared vocabulary that connects them.

## The three sub-skills (load on demand)

| Sub-skill | Substrate | Speed layer | What it computes | 3 landmark papers |
|---|---|---|---|---|
| **brain-computer-interfaces** | neurons (wet) + silicon (dry) | milliseconds | movement, speech, text; *and vice versa* (stimulation→sensation) | Hochberg 2006 · Willett 2021 · Flesher 2021 |
| **cellular-computing** | whole living cells (DNA circuits) | minutes–hours | logic, memory, oscillation, classification, cell therapy | Elowitz 2000 (repressilator) · Gardner 2000 (toggle) · Nielsen/Voigt 2016 (Cello) |
| **protein-computing** | proteins (post-translational) | seconds | fast logic, analog filters, in-cell neural networks | Chen 2020 (logic gates) · Gao 2018 (CHOMP) · Chen 2024 (Perceptein) |

## The bridges (why these are one cluster, not three)

The three sub-domains are not isolated — they share components and feed each other:

- **Optogenetics is the protein↔brain bridge.** A single light-gated protein (Channelrhodopsin-2, Boyden 2005) is simultaneously a *protein-computing* switch and a *BCI* actuator for controlling neurons. Toettcher 2013 (Opto-SOS) extends this to MAPK signaling — a protein circuit driven by light.
- **synNotch is the protein↔cell bridge.** Morsut 2016's synthetic Notch receptor is a *protein-level* sensor whose output is *transcriptional* — i.e. it drives a *cellular-computing* gene circuit. Roybal 2016 uses it for AND-gated CAR-T cell therapy.
- **Cell classifiers are the cell↔computer bridge.** Xie 2011 (cancer cell-state classifier) and Ausländer 2012 (mammalian biocomputer) make a *cell* run a logic program that a *computer* would otherwise run — and a BCI's *decoded intent* could in principle drive such a circuit.
- **Speed hierarchy.** Protein circuits (seconds) outrun gene circuits (hours) which outrun whole-cell behaviors. The frontier (Perceptein 2024) fuses them: a protein neural network operating *inside* a cell, built from designed proteins, read out via cell death.

## When to use which (router)

| If the task involves… | Load |
|---|---|
| Reading/writing the brain, neural decoders, implants, prostheses, speech/text from brain activity, sensory feedback | `brain-computer-interfaces` |
| Engineering gene circuits, logic gates in cells, oscillators, memory, CRISPR logic, recombinase state machines, Verilog→DNA | `cellular-computing` |
| Designed protein logic, protease circuits, de novo protein switches, in-cell protein neural networks, the RFdiffusion→ProteinMPNN→AlphaFold design loop | `protein-computing` |
| Optogenetics | `protein-computing` (mechanism) **and** `brain-computer-interfaces` (application) |
| Logic-gated cell therapy (synNotch, CAR-T) | `cellular-computing` (circuit) **and** `protein-computing` (receptor) |
| "Relate a computer to a brain and vice versa and cells and proteins" (the umbrella question) | **this skill** first, then route |

## The 9 canonical papers (3 per sub-domain)

These are the distilled landmark set — the field-defining three from each sub-domain. Full annotation lives in each sub-skill's `references/papers.md`.

**Brain-computer interfaces**
1. Hochberg et al. 2006 *Nature* — first human BrainGate (founding brain→computer). doi:10.1038/nature04970
2. Willett et al. 2021 *Nature* — handwriting BCI, 90 chars/min (performance benchmark). doi:10.1038/s41586-021-03506-2
3. Flesher et al. 2021 *Science* — bidirectional BCI with ICMS (computer→brain, "vice versa"). doi:10.1126/science.abd0380

**Cellular computing**
4. Elowitz & Leibler 2000 *Nature* — the repressilator (synthetic oscillator). doi:10.1038/35002125
5. Gardner, Cantor & Collins 2000 *Nature* — the toggle switch (cellular memory). doi:10.1038/35002131
6. Nielsen, Der, Shin, Voigt 2016 *Science* — Cello, Verilog→DNA design automation. doi:10.1126/science.aac7341

**Protein computing**
7. Chen et al. 2020 *Science* — de novo protein logic gates. doi:10.1126/science.aay2790
8. Gao et al. 2018 *Science* — CHOMP protease circuits. doi:10.1126/science.aat5062
9. Chen et al. 2024 *Science* — Perceptein, in-cell protein neural network. doi:10.1126/science.add8468

## Out of scope (deliberately dropped)

This cluster covers **biocomputing + brain-computer + cells + proteins** as requested. Five adjacent sub-domains were surveyed but dropped to keep the cluster focused and lean — if needed, they can be added as skills later:

- **DNA computing / molecular computing** (strand displacement, DNA origami, DNA data storage) — in-vitro molecular, not cells/brain.
- **Brain organoids / wetware computing** (DishBrain, FinalSpark, organoid intelligence) — living-neuron compute, overlaps BCI.
- **Neuromorphic & bio-inspired hardware** (Loihi, TrueNorth, SpiNNaker, SNNs) — silicon mimicking brain, not biology computing.
- **Computational cell/protein modeling** (whole-cell, AlphaFold as structure, MD, VCell) — *simulating* biology, not *computing with* it.
- **Bioelectronics / memristors / ion channels** (OECTs, PEDOT:PSS, bioFET) — device-physics bridge.

## Cross-cutting design loop

A modern biocomputing project often chains all three layers:

1. **Sense** a biological signal with a protein module (synNotch / optogenetic switch) — `protein-computing`.
2. **Process** it through a gene circuit (logic / memory / classification) — `cellular-computing`.
3. **Interface** the resulting cell state to a machine for readout or control — `brain-computer-interfaces` (or a broader bio-electronic interface).

The shared intellectual move across all three: treat a biological system as an *engineered* information processor, specify its function (truth table / decoder / neural net), and forward-engineer it from characterized parts.