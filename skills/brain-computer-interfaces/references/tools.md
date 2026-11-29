# Brain-Computer Interfaces — Tools, Platforms & Datasets

## Hardware / electrode systems

| Platform | What it is | Notes |
|---|---|---|
| **BrainGate / BrainGate2** | Multi-site clinical trial consortium (Brown, Stanford, MGH, Case Western, Providence, UC Davis, Emory/GaTech) running intracortical BCI trials with Utah arrays in motor cortex. | Source of most high-profile human speech/motor decoding results. |
| **Blackrock Neurotech** | Manufacturer of the Utah array and NeuroPort data-acquisition system. | Used in BrainGate and most human intracortical studies. |
| **Neuralink N1 + R1 Robot** | Wireless 1,024-electrode implant with robotically-inserted threads. | PRIME trial NCT06429735. First fully wireless, robotically-inserted, high-channel-count consumer BCI. |
| **Neuropixels (IMEC/Janelia/HHMI)** | CMOS-integrated silicon probes (384 ch / 960 sites) for large-scale freely-moving electrophysiology. | Neuropixels 2.0 / Ultra variants now standard in systems neuroscience. |
| **OpenBCI / Ultracortex** | Open-source EEG hardware (Cyton 8-ch, CytonDaisy 16-ch, Ganglion 4-ch) and 3D-printable headsets. | openbci.com · github.com/openbci/ultracortex |
| **Medtronic Activa PC+S** | Fully implanted ECoG BCI platform used in long-term at-home studies. | 5-year durability demonstrated (Davis 2025). |

## Software / decoders

| Tool | What it does | Source |
|---|---|---|
| **BCI2000** | Open-source general-purpose BCI platform (Source / SignalProc / UserApp / Operator, ~15 ms latency). | Schalk et al. 2004. bci2000.org |
| **EEGNet** | Compact CNN (depthwise + separable convolutions) generalizing across P300/ERN/MRCP/SMR paradigms; default EEG deep-learning baseline. | Lawhern et al. 2018. github.com/vlawhern/arl-eegmodels |
| **MNE-Python** | Open-source EEG/MEG/ECoG analysis; the standard preprocessing pipeline for non-invasive BCI. | Gramfort et al. 2013/2024. mne.tools |
| **Kalman filter / ReFIT** | Continuous-cursor decoder (and its closed-loop re-optimization variant). | Pandarinath et al. 2017. |
| **RNN / transformer decoders** | Sequential decoding of handwriting and speech from spike trains. | Willett 2021 (handwritingBCI); Card 2026 (transformer, 125k-word vocab). |

## Datasets

| Dataset | What | Link |
|---|---|---|
| Willett handwritingBCI neural data | Intracortical spikes + attempted-handwriting labels (participant T5). | Dryad: https://doi.org/10.5061/dryad.wh70rxwmv |
| UCSF BRAVO multimodal decoding | ECoG speech/avatar decoding code. | github.com/UCSF-Chang-Lab-BRAVO/multimodal-decoding |
| OpenNeuro | Public EEG/MEG datasets. | openneuro.org |

## Quick decoder selection

| Goal | Signal | Decoder |
|---|---|---|
| Continuous cursor / robotic arm | Intracortical spikes | Kalman filter / ReFIT |
| Handwriting / text | Intracortical spikes | RNN (Willett 2021) |
| Speech (text/voice/avatar) | ECoG | RNN / transformer (Metzger 2023, Card 2026) |
| EEG classification (P300/SMR) | Scalp EEG | EEGNet |
| Sensory feedback ("vice versa") | ICMS in S1 | torque-sensor→current mapping (Flesher 2021) |