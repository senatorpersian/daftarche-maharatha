---
name: brain-computer-interfaces
description: Brain-computer interfaces (BCI/BMI) — systems that read brain activity to control devices (brain→computer) and stimulate the brain to restore sensation (computer→brain). Use when working on neural decoding, intracortical implants (BrainGate, Utah array, Neuralink N1), ECoG speech neuroprostheses, motor/speech/text BCIs, bidirectional BCIs with intracortical microstimulation, EEG-BCI pipelines (EEGNet, BCI2000, MNE), or sensory prostheses (cochlear implant, Argus II retinal). Covers the full brain↔computer loop including the "vice versa" afferent direction. Part of the biocomputing skills cluster — see also protein-computing (optogenetics bridge), cellular-computing, and biocomputing-overview.
---

# Brain-Computer Interfaces

Technologies that bridge brain and machine in **both directions**: recording neural activity to decode intended movement/speech/text (brain→computer), and delivering stimulation to evoke percepts or control neural activity (computer→brain). The user's "relate a computer to a brain and vice versa" is the core of this skill — the loop is only complete with the afferent (stimulation) limb.

## The mental model

A BCI is a closed loop: **acquire → feature-extract → decode → actuate → (optionally) feed back**. The "vice versa" is microstimulation — delivering current back into somatosensory cortex so the user *feels* what the robot touched. The three landmark papers below trace: founding human proof → performance benchmark → the bidirectional loop.

1. **Founding** — first human intracortical BCI decodes imagined movement to a cursor (Hochberg 2006)
2. **Performance** — RNN decodes attempted handwriting at ~90 chars/min, rivaling smartphones (Willett 2021)
3. **Bidirectional / vice versa** — motor decoding + ICMS of somatosensory cortex gives tactile feedback, doubling speed (Flesher 2021)

## When to use this skill

- Designing or reasoning about neural decoders (Kalman filter, RNN, transformer)
- Intracortical implants (Utah array / BrainGate, Neuralink N1, Neuropixels)
- ECoG / speech neuroprostheses (text, synthesized voice, avatar)
- Bidirectional BCIs and intracortical microstimulation (ICMS)
- Non-invasive EEG-BCI pipelines (EEGNet, BCI2000, MNE-Python, OpenBCI)
- Sensory prostheses (cochlear implant CIS, Argus II retinal)
- Long-term durability / translational (at-home independent use)

## References (load on demand)

- **`references/papers.md`** — the 3 landmark papers (founding → performance benchmark → bidirectional) with full annotation: title, authors, year, venue, DOI, contribution, why it matters. Read for primary sources or citations.
- **`references/glossary.md`** — ~20 core terms (BCI/BMI, ECoG, LFP, Utah array, Neuropixels, motor cortex, decoding, closed-loop, ICMS, somatosensory cortex, RNN, CIS, Argus II, PRIME, BrainGate…). Read when a term is unfamiliar.
- **`references/tools.md`** — platforms and datasets: BrainGate, Blackrock, Neuralink N1/R1, Neuropixels, BCI2000, OpenBCI, EEGNet, MNE-Python, plus public datasets. Read when picking hardware/software or data.

## Quick-start: BCI pipeline

1. **Acquire** — choose signal by invasiveness: EEG (scalp, low-res) → ECoG (cortical surface) → intracortical (Utah array / Neuralink / Neuropixels, single-unit).
2. **Preprocess** — MNE-Python for EEG/ECoG; spike-sort / threshold for intracortical.
3. **Decode** — Kalman filter (continuous cursor), RNN/transformer (handwriting, speech), EEGNet (EEG classification).
4. **Actuate** — cursor, robotic arm, text, synthesized speech, avatar.
5. **Feed back (vice versa)** — ICMS of somatosensory cortex for touch; visual/audio closed-loop for adaptation.

## Related skills

- `protein-computing` — optogenetics (ChR2, Boyden 2005) is the shared bridge: a light-gated protein switch used both as a protein-computing element and a BCI actuator.
- `cellular-computing` — gene circuits / cellular sensors are the biological-input counterpart to BCIs' neural input.
- `biocomputing-overview` — how the cluster fits together (brain ↔ computer ↔ cell ↔ protein).