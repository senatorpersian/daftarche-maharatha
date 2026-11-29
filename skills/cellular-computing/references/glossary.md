# Cellular Computing — Glossary

| Term | Definition |
|---|---|
| **gene circuit** | A network of engineered regulatory DNA elements that implements a function inside a cell. |
| **promoter** | DNA sequence upstream of a gene where RNA polymerase initiates transcription. |
| **repressor** | A protein that binds an operator and blocks transcription (LacI, TetR, cI). |
| **activator** | A protein that boosts transcription from a promoter (AraC, CRP). |
| **repressilator** | A ring of N repressors, each repressing the next, that oscillates (Elowitz & Leibler 2000). |
| **toggle switch** | Two mutually repressing genes forming a bistable 1-bit memory (Gardner 2000). |
| **recombinase** | Enzyme that irreversibly inverts or excises DNA between recognition sites (Bxb1, φC31 integrases). |
| **CRISPRi** | dCas9 + sgRNA sterically repressing transcription (Qi 2013). |
| **CRISPRa** | dCas9 fused to an activator domain (or σ⁵⁴-based in bacteria) to activate transcription. |
| **toehold switch** | De novo designed RNA regulator that activates translation by strand displacement via a single-stranded toehold (Green 2014). |
| **riboregulator** | Small RNA that controls translation/transcription of a target transcript. |
| **ribozyme** | Catalytic RNA; used to insulate genetic context (e.g., in Cello gates). |
| **logic gate** | Genetic device computing a Boolean function (AND, OR, NOT, NAND, NOR, XOR, XNOR, N-IMPLY). |
| **AND / OR / NOT / XOR** | Boolean functions; NOR and NAND are functionally complete (any circuit reachable by composition). |
| **oscillator** | Circuit producing periodic output (repressilator, CRISPRlator). |
| **biocircuit** | Any engineered biological network performing computation or control. |
| **transcription factor (TF)** | Protein regulating gene expression by binding DNA. |
| **operon** | Cluster of genes co-transcribed from one promoter (prokaryotic). |
| **plasmid** | Extrachromosomal circular DNA used to carry engineered circuits. |
| **transistor / transcriptor** | Electronic vs. biological (Bonnet 2013) 3-terminal amplifying device controlling a downstream flux. |
| **synNotch** | Synthetic Notch receptor with swappable extracellular sensor and intracellular transcriptional output (Morsut 2016). |
| **CAR** | Chimeric antigen receptor programming T cells; AND-gated variants (LINK CAR, SPLIT CAR) implement dual-antigen logic. |
| **state machine** | Sequential circuit whose output depends on input history stored in memory (Roquet 2016). |
| **retroactivity** | Loading of a TF by many downstream binding sites — a key scaling burden that caps ~10 gates/cell. |
| **DBTL cycle** | Design–Build–Test–Learn loop, the standard synthetic-biology workflow, supported by Cello, iBioSim, TinkerCell, SBOL, SBML. |