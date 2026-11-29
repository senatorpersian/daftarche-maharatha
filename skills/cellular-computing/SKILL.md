---
name: cellular-computing
description: "Synthetic biology & cellular computing — engineering living cells to perform computation via genetic circuits: logic gates, oscillators, memory, state machines, CRISPR-based logic (CRISPRi/a, CRISPRlator, DOMINO), recombinase state machines, RNA toehold switches, multicellular distributed logic, and design automation (Cello: Verilog→DNA). Use when working on gene circuits, biocircuits, repressilators, toggle switches, synthetic cell-state classifiers, logic-gated CAR-T / synNotch cell therapy, or the DBTL design-build-test-learn loop. Covers the transcriptional layer that protein circuits (see protein-computing) sit on top of and outrun. Part of the biocomputing skills cluster — see also brain-computer-interfaces and biocomputing-overview."
---

# Cellular Computing (Synthetic Biology)

Engineering living cells to compute: genetic circuits built from promoters, repressors, activators, recombinases, CRISPR, and RNA that implement logic, memory, oscillation, and classification *inside* a cell or across a microbial consortium. This is the transcriptional layer — slower than protein circuits but far more programmable and scalable.

## The mental model

A cell is a computer whose "code" is DNA, whose "logic gates" are transcription factors, and whose "memory" is DNA rearrangement (recombinases) or base edits (CRISPR base editors). The field has a clean three-step lineage:

1. **Oscillation** — three repressors in a ring generate periodic output (repressilator, Elowitz 2000)
2. **Memory** — two mutually repressing promoters hold a stable bit (toggle switch, Gardner 2000)
3. **Automation** — a Verilog→DNA compiler builds 60 circuits with no manual tuning (Cello, Nielsen/Voigt 2016)

From these three primitives everything else follows: logic gates (NOR is functionally complete), recombinase state machines (record input *order*), CRISPRi/a programmable regulation, toehold RNA switches, multicellular distributed logic, and logic-gated cell therapy (synNotch CAR-T).

## When to use this skill

- Designing or reasoning about gene circuits, biocircuits, genetic logic gates
- Oscillators (repressilator, CRISPRlator), toggle switches, bistable memory
- Recombinase-based permanent memory / sequential state machines
- CRISPRi / CRISPRa regulation and CRISPR-based logic
- RNA circuits (toehold switches, riboregulators)
- Multicellular / distributed cellular computing (NOR-gate consortia, AHL wires)
- Logic-gated cell therapy (synNotch, AND-gated CAR-T)
- Design automation: Cello (Verilog→DNA), iBioSim, TinkerCell, SBOL/SBML

## References (load on demand)

- **`references/papers.md`** — the 3 landmark papers (oscillator → memory → automation) with full annotation: title, authors, year, venue, DOI, contribution, why it matters. Read for primary sources or citations.
- **`references/glossary.md`** — ~25 core terms (gene circuit, promoter, repressor/activator, repressilator, toggle switch, recombinase, CRISPRi/a, toehold switch, riboregulator, logic gate, synNotch, CAR, state machine, retroactivity, DBTL, transcriptor…). Read when a term is unfamiliar.
- **`references/tools.md`** — design automation & standards: Cello (Verilog→DNA), iBioSim, TinkerCell, SBOL/SBML/SynBioHub, plus CRISPRi/a and recombinase toolkits. Read when picking design tools or standards.

## Quick-start: DBTL design loop

The standard synthetic-biology workflow is the **DBTL** (Design–Build–Test–Learn) cycle:

1. **Design** — specify the logic function (truth table / Verilog); assign and connect gates with Cello or iBioSim; pick an insulation strategy (ribozymes, terminators).
2. **Build** — synthesize DNA (promoters + RBSs + CDSs + terminators), assemble (Gibson/Type IIS), transform into host (E. coli / yeast / mammalian).
3. **Test** — measure output (GFP fluorescence, RNA-seq, flow cytometry) vs predicted truth table.
4. **Learn** — fit a kinetic model to discrepancies, update the gate characterization, iterate.

**Scaling rule of thumb:** single-cell circuits plateau around ~10 gates/cell (retroactivity, burden); beyond that, partition across a communicating microbial consortium (Tamsir 2011; Padmakumar 2024 ran 110 gates across 66 strains for a 2-bit MD5 hash).

## Related skills

- `protein-computing` — the post-translational layer: faster, operates *on top of* these gene circuits. synNotch (Morsut 2016) and the protein logic-gate lineage bridge the two.
- `brain-computer-interfaces` — cellular sensors / cell-state classifiers are the biological-input counterpart to BCIs' neural input.
- `biocomputing-overview` — how the cluster fits together (brain ↔ computer ↔ cell ↔ protein).