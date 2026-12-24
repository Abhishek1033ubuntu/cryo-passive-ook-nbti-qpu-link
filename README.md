# subk-optical-ook-qpu-transduction-poc

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status: In-Silica Proof of Concept](https://img.shields.io/badge/Status-In--Silica%20Proof%20of%20Concept-brightgreen.svg)]()
[![Domain: Cryogenic Photonics & QPU](https://img.shields.io/badge/Domain-Sub--K%20Photonics%20%26%20QPU-blueviolet.svg)]()
[![Passband: 4–16 MHz OOK](https://img.shields.io/badge/Passband-4--16%20MHz%20OOK-orange.svg)]()
[![AI Collaboration: Google Gemini](https://img.shields.io/badge/AI%20Collaboration-Google%20Gemini-4285F4.svg?logo=google&logoColor=white)](https://gemini.google.com/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0009-0004-6913-096X)
[![Sponsor](https://img.shields.io/badge/Sponsor-PayPal-00457C.svg?logo=paypal&logoColor=white)](https://www.paypal.me/Abhishek1033ubuntu)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25601667-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25601667)  


![Sub-Kelvin Passive Photonic-to-QPU Transduction Link](docs/assets/hero_subk_photonic_qpu_link.png)

---

## Objective Statement

This repository documents a simulation-first engineering **in-silica proof of concept** for a **100% passive, sub-Kelvin photonic-to-electrical transduction and QPU signaling architecture** operating across the **4–16 MHz** On-Off Keying (OOK) control band.

By shifting all pulse shaping, pre-emphasis, and SNR margin to room temperature (**300 K**) in the optical domain and eliminating active cryogenic electronics (HEMT amplifiers, SQUID readout bias lines, and active transistors) below 300 K, this architecture prevents self-heating, transduction drift, and thermal runaway when scaling toward **N = 10,000** quantum control lines. It serves as an independent companion extension to [`cryo-coax-passive-waveguide-poc`](https://github.com/Abhishek1033ubuntu/cryo-coax-passive-waveguide-poc) (which handles the direct 4–18 GHz passive coaxial microwave domain).

---

## Key Verified Numerical Bounds

* **Optical Fiber Transport (300 K → 1 K):** Standard SMF-28 cryo-grade fiber carrying a 4–16 MHz OOK laser envelope yields **~0.92 µW/fiber** conservative conductive heat leak and **17.68 µW/line** average optical absorption heat (at 50% duty cycle, ~35.36 µW peak at chip).
* **Sub-K Transducer Cutoff (1 K Stage):** To achieve **≥ 80% modulation depth** at the 16 MHz ceiling into a 50 Ω load, the passive transducer (NbTiN or NbN nanowire) must satisfy **τ<sub>reset</sub> ≤ 16 ns** and **L<sub>k</sub> ≤ 800 nH**.
* **Thermal Firewall Bridge (100 mK → 10 mK):** A shielded **NbTi Coplanar Waveguide (CPW)** with superconducting airbridges and TSV ground fences reaches **≤ −45 dB** crosstalk isolation at **≥ 143 µm** center-to-center pitch while leaking only **2.21 × 10<sup>-5</sup> nW** per 2.0 mm trace (**~500× quieter** thermally than horizontal Indium and **~20,000× quieter** than normal copper).
* **Vertical Chip-to-Chip Interconnect (10 mK QPU Landing):** Pure **Indium (In) micro-bumps** (h = 20 µm, d = 15 µm, L<sub>bump</sub> ≈ 15.0 pH) add a negligible **1.51 mΩ** reactance at 16 MHz.
* **Scaling Headroom (N = 10,000 Lines):** Total 1 K stage thermal load reaches **186.0 mW** (vs. ~1,000 mW budget), while the 10 mK mixing chamber load across the NbTi firewall is just **0.0002 µW** (vs. ~20 µW budget).

---

## How We Developed This Paradigm (Step-by-Step)

1. **First-Principles Sub-Kelvin Physics Reframing:** Evaluated how photonic-to-electrical transduction shifts below 1 K—moving from room-temperature valence-electron ejection (photoelectric effect) to Cooper-pair breaking and superconducting phase transitions (meV / sub-meV energy scales), and verifying the split between incoherent envelope detection (SNSPD, TES, MKID) and phase-coherent transduction (SIS/HEB, Pockels electro-optic, piezo-optomechanical, 90° optical hybrid).
2. **4–16 MHz OOK Time-Domain & FFT Screening:** Built a Python/Colab impulse-response simulation (`simulations/sim_ook_4_16mhz_transducer.py`) comparing fast superconducting nanowires (**NbN SNSPD**, τ<sub>reset</sub> = 10 ns) against slow thermal detectors (**Ti/Au TES**, τ<sub>th</sub> = 2 µs) across 4–16 MHz OOK, confirming that TES smears the envelope into a DC plateau while SNSPDs cleanly preserve the full passband.
3. **Material-Sweep, Kinetic Inductance & Thermal Load Checks:** Swept τ<sub>reset</sub> from 1 ns to 100 ns (`simulations/sim_material_sweep_lk_thermal.py`) to extract the exact **τ<sub>reset</sub> ≤ 16 ns / L<sub>k</sub> ≤ 800 nH** boundary and established the 100 mK (2.0 µW peak) vs. 1 K (200 µW peak) optical heat-load caps.
4. **Millikelvin On-Chip Transport & Thermal Firewall Modeling:** Separated vertical chip-to-chip bonding (**Indium micro-bumps**) from horizontal routing (**NbTi CPW thermal firewall**) in `simulations/sim_cpw_crosstalk_nbti_firewall.py`, proving the ~500× thermal advantage of NbTi over horizontal Indium and the ~2.4× pitch reduction from airbridges + TSV fences.
5. **End-to-End 300 K → 10 mK Scaling & Passive-Only Rule:** Unified fiber conduction, optical absorption, transducer limits, and the NbTi firewall in `simulations/sim_optical_to_qpu_end_to_end.py` up to **N = 10,000** lines under a strict **Passive-Only Cold Stage Rule** (zero active HEMTs, SQUIDs, or DC bias networks below 300 K).

---

## Global Research Context & Related Work

This independent **in-silica proof of concept** complements ongoing international research in cryogenic photonic links, superconducting nanowire detectors, and electro-optic quantum interconnects:

* **Cryogenic Photonic Links for Superconducting Qubits (NIST / Nature):** F. Lecocq et al., *Control and readout of a superconducting qubit using a photonic link*, Nature 591 (2021) — foundational demonstration of optical fiber links replacing coaxial lines inside dilution refrigerators (referenced in [Photonics21 Quantum Report](https://www.photonics21.org/download/ppp-services/photonics-downloads/Photonics_for_Quantum_final_C2.pdf)).
* **All-Optical Superconducting Qubit Readout (Nature Physics):** G. Arnold et al., *All-optical superconducting qubit readout*, Nature Physics 21 (2025) — demonstrating scalable optical readout architectures for millikelvin superconducting processors (cited via [Photonics21 Quantum Report](https://www.photonics21.org/download/ppp-services/photonics-downloads/Photonics_for_Quantum_final_C2.pdf)).
* **Cryogenic Electro-Optic Interconnects (LiNbO<sub>3</sub>):** *Cryogenic electro-optic interconnect for superconducting devices* ([arXiv:2004.04705](https://arxiv.org/html/2004.04705v2)) and *Cryogenic electro-optic modulation in titanium in-diffused lithium niobate* ([arXiv:2202.00306](https://arxiv.org/html/2202.00306v1)).
* **Quantum-Critical Cryogenic Electro-Optics (Stanford):** C. P. Anderson et al., *Quantum critical electro-optic and piezo-electric nonlinearities*, Science 390, 394–399 (2025) — [Stanford TechFinder Overview](https://techfinder.stanford.edu/technology/enhancing-cryogenic-electro-optic-and-piezo-electric-performance-tuning-quantum).
* **Silicon Photonics & Cryogenic BaTiO<sub>3</sub> / SNSPD Integration (MIT):** *The emerging applications of silicon photonics* ([MIT PDF](https://web.mit.edu/~hujuejun/www/My%20Papers/Journal%20Papers/The%20emerging%20applications%20of%20silicon%20photonics.pdf)).
* **SNSPD Kinetic Inductance & Reset Time Fundamentals:** *Superconducting Nanowire Single-Photon Detector (SNSPD) with ~2 ns Reset Time* ([arXiv:2104.09446](https://arxiv.org/pdf/2104.09446)) and Yale Prober Lab thesis on SNSPD kinetic inductance ([Yale PDF](https://proberlab.yale.edu/sites/default/files/files/Annunziata_Thesis.pdf)).

---

## Scope Boundaries & Honest Limitations

* **One-Way Downlink:** This passive 4–16 MHz OOK architecture is optimized for **300 K → QPU control/signaling**. Single-photon microwave **uplink/readout** from the 10 mK QPU still requires quantum-limited amplification or external parametric electro-optic pumping.
* **Passive Cold Stage Only:** Thermal scaling budgets exclude active cryogenic HEMTs, SQUIDs, or DC bias networks; introducing active readout stages later will shift the dominant thermal bottleneck to those devices.

---

## Repository Structure

```text
subk-optical-ook-qpu-transduction-poc/
├── README.md
├── CITATION.cff
├── LICENSE
├── References.md
├── docs/
│   ├── architecture_report.md
│   ├── material_selection_matrix.md
│   └── assets/
│       ├── hero_subk_photonic_qpu_link.png
│       ├── fig1_ook_4_16mhz_snspd_vs_tes.png
│       ├── fig2_tau_lk_thermal_sweep.png
│       ├── fig3_cpw_crosstalk_firewall.png
│       └── fig4_end_to_end_10k_scaling.png
├── simulations/
│   ├── sim_ook_4_16mhz_transducer.py
│   ├── sim_material_sweep_lk_thermal.py
│   ├── sim_cpw_crosstalk_nbti_firewall.py
│   └── sim_optical_to_qpu_end_to_end.py
└── notes/
    └── hardware_validation_checklist.md

```

---

## AI Collaboration & Attribution

This research, simulation workflow, and documentation were developed through human-in-the-loop independent R&D collaboration between **Abhishek Singh** and **Google Gemini AI**. All physical boundary assumptions, simulation scripts, and numerical claims are open for independent replication and verification.

* **Author:** Abhishek Singh (UIDAI: 9414 9122 9013) (Independent Researcher, Rewa, Madhya Pradesh, India)
* **ORCID:** [https://orcid.org/0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)
* **GitHub:** [https://github.com/Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)
* **License:** [MIT License](https://www.google.com/search?q=LICENSE)
* **References Policy:** See [`References.md`](References.md) (detailed literature citations available on request).
