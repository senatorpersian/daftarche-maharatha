# Brain-Computer Interfaces — Glossary

| Term | Definition |
|---|---|
| **BCI (Brain-Computer Interface)** | A system that records brain activity and translates it into commands for an external device, or delivers stimulation to the brain. |
| **BMI (Brain-Machine Interface)** | Often used interchangeably with BCI; historically more common for invasive/intracortical systems controlling prosthetic limbs or cursors. |
| **ECoG (Electrocorticography)** | Intracranial recording using electrode arrays on the cortical surface (subdural/epidural); higher resolution/SNR than scalp EEG, less invasive than penetrating arrays. |
| **LFP (Local Field Potential)** | Low-frequency extracellular voltage reflecting summed synaptic/dendritic activity of many nearby neurons, recorded alongside single-unit spikes. |
| **Utah Array** | 10×10 grid of 100 silicon microelectrodes (1.5 mm, 400 µm spacing); the workhorse intracortical array in human BCI trials (BrainGate). |
| **Neuropixels** | CMOS-integrated silicon probes (384 channels, 960 sites, 10-mm shank) for high-density, freely-moving, multi-region recording. |
| **Motor cortex (M1)** | Precentral gyrus; plans/executes voluntary movement — the primary decoding site for most motor BCIs. |
| **Premotor dorsal (PMd)** | Anterior to M1; movement planning and reach preparation; often co-recorded with M1. |
| **Decoding** | Inferring intended movement, speech, or cognitive state from recorded neural activity using statistical/ML models. |
| **Encoder/Decoder** | Encoder maps behavior→neural patterns (forward model); decoder reconstructs behavior from neural activity (inverse). In BCI, "decoder" = spikes/fields→output. |
| **Cortical implant** | A device placed on or within cerebral cortex for recording or stimulation (Utah array, ECoG strip, Neuralink threads). |
| **Closed-loop BCI** | Decoded output feeds back to the user in real time (cursor, robotic arm, synthesized speech), enabling learning/adaptation. |
| **Microstimulation (ICMS)** | Intracortical microstimulation; small currents via fine electrodes to evoke localized percepts in somatosensory/other cortex. The "vice versa" afferent limb. |
| **Somatosensory cortex (S1)** | Postcentral gyrus; touch/proprioception — the stimulation target for sensory-restoration BCIs. |
| **Brainstem** | Pons/medulla with cranial-nerve nuclei; strokes here cause locked-in syndrome, a key BCI patient population. |
| **RNN (Recurrent Neural Network)** | Neural network with internal state/memory; widely used for sequential decoding of handwriting and speech. |
| **CIS (Continuous Interleaved Sampling)** | Cochlear-implant strategy with non-overlapping pulses per electrode; foundation of modern auditory prostheses. |
| **Argus II** | 60-electrode epiretinal prosthesis (Second Sight); camera video → retinal stimulation; first FDA-approved visual prosthesis. |
| **PRIME Trial** | Neuralink's first-in-human trial of the robotically-implanted N1 implant (NCT06429735). |
| **BrainGate** | Multi-site intracortical BCI clinical-trial consortium (Brown, Stanford, MGH, Case Western, Providence); source of most high-profile human decoding results. |