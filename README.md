# subk-optical-ook-qpu-transduction-poc

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version: v2.0.0](https://img.shields.io/badge/Version-v2.0.0%20Full--Duplex-success.svg)]()
[![Status: In-Silica Proof of Concept](https://img.shields.io/badge/Status-In--Silica%20Proof%20of%20Concept-brightgreen.svg)]()
[![Domain: Cryogenic Photonics & QPU](https://img.shields.io/badge/Domain-Sub--K%20Photonics%20%26%20QPU-blueviolet.svg)]()
[![Passband: 4–16 MHz OOK](https://img.shields.io/badge/Passband-4--16%20MHz%20OOK-orange.svg)]()
[![AI Collaboration: Google Gemini](https://img.shields.io/badge/AI%20Collaboration-Google%20Gemini-4285F4.svg?logo=google&logoColor=white)](https://gemini.google.com/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-A6CE39.svg?logo=orcid&logoColor=white)](https://orcid.org/0009-0004-6913-096X)
[![Sponsor](https://img.shields.io/badge/Sponsor-PayPal-00457C.svg?logo=paypal&logoColor=white)](https://www.paypal.me/Abhishek1033ubuntu)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25625692-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25625692)  

![Sub-Kelvin Full-Duplex Photonic Quantum Link (v2.0.0)](docs/assets/hero_subk_fullduplex_v2.png)

---

## Objective Statement

This repository documents a simulation-first engineering **in-silica proof of concept** for a **bidirectional, full-duplex sub-Kelvin photonic-to-electrical quantum processor (QPU) communication architecture** scalable to **N = 10,000** lines.

* **Downlink (300 K → 10 mK):** A **100% passive** optical-to-electrical **4–16 MHz** On-Off Keying (OOK) control link optimized with **8× WDM multiplexing** and **10% RZ-OOK** duty-cycle trimming. By keeping all pulse shaping, pre-emphasis, and SNR margin at room temperature (**300 K**), it eliminates EM crosstalk, ground loops, and shaft Johnson noise without active cold-stage dissipation.
* **Uplink (10 mK → 300 K):** A **3-stage active readout cascade** pairing a **10 mK TWPA/KIPA** (+18 dB parametric pre-amplifier) → **100 mK NbN/NbTiN nTron** nanocryotron threshold switch → **1 K pulsed BTO-on-Si** electro-optic OOK laser gate.

All verification scripts use **100% open-source Python tools** (zero proprietary/commercial EDA licenses). This project serves as an independent companion extension to [`cryo-coax-passive-waveguide-poc`](https://github.com/Abhishek1033ubuntu/cryo-coax-passive-waveguide-poc) (which handles the direct 4–18 GHz passive coaxial microwave domain).

---

## Key Verified Numerical Bounds (v2.0.0 Full-Duplex @ N = 10,000 Lines)

* **Optimized Downlink (8× WDM + 10% RZ-OOK, 300 K → 1 K):** Cuts 1 K thermal load by **80.4%** vs. the `v1.0.0` baseline (**185.96 mW → 36.51 mW**; **35.36 mW** optical absorption + **1.15 mW** fiber conductive leak), while reducing physical SMF-28 fiber count **8×** (**10,000 → 1,250 fibers**).
* **3-Stage Active Uplink Cascade (10 mK → 1 K):**
  * **10 mK Mixing Chamber (TWPA/KIPA Leak):** **0.20 µW** total (vs. ~20 µW budget — **100× safety margin**).
  * **100 mK Stage (NbN nTron Dynamic Heat):** **0.20 µW** total (vs. ~400 µW budget — **2,000× safety margin**).
  * **1 K Stage (Pulsed BTO-on-Si Gate, 1% Readout Duty):** **10.00 mW** total.
* **Combined Full-Duplex 1 K Budget:** **46.51 mW** total (**~4.65%** of a standard 1,000 mW stage cap) — **~645× more efficient** than a traditional 4 K HEMT baseline (~3 mW/line = **30 W** at 10,000 lines).
* **Sub-K Transducer Cutoff (1 K Stage):** To achieve **≥ 80% modulation depth** at 16 MHz into a 50 Ω load, the passive transducer (NbTiN or NbN nanowire) must satisfy **τ<sub>reset</sub> ≤ 16 ns** and **L<sub>k</sub> ≤ 800 nH**.
* **Stage 2 Quantum-Noise Sensitivity:** With **+18 dB** TWPA gain and **1.0 quanta** added noise (1 µs integration), theoretical SNR reaches **29.9 dB** at **−115 dBm** (3.16 µV RMS post-TWPA) and **14.9 dB** at the **−130 dBm** floor.
* **Open-Source 3D Electro-Thermal nTron Verification (T³ Kapitza):** Quarter-symmetry 3D FVM confirms thermal confinement strictly within the **0.10 × 0.20 µm** choke footprint, a **4.99 K** peak Si substrate rise, resistance recovery by **~2.2 ns**, and cooling to **0.172 K by t = 30 ns**.
* **Shielded NbTi CPW Thermal Firewall & Crosstalk (100 mK → 10 mK):** Periodic airbridges + TSV ground fences suppress **NEXT (`S31`)** to **−57.2 dB at 6.5 GHz** (vs. −32.0 dB unshielded — a **25.2 dB improvement** clearing the −45 dB spec across 4–8 GHz) at **143 µm pitch**, while leaking only **2.21 × 10<sup>-5</sup> nW** per 2.0 mm trace (**~500× quieter** thermally than horizontal Indium).
* **Vertical Chip-to-Chip Interconnect (10 mK QPU Landing):** Pure **Indium (In) micro-bumps** (h = 20 µm, d = 15 µm, L<sub>bump</sub> ≈ 15.0 pH) add a negligible **1.51 mΩ** reactance at 16 MHz.

---

## How We Developed This Paradigm (v1.0.0 → v2.0.0)

1. **First-Principles Sub-Kelvin Physics Reframing (`v1.0.0`):** Shifted photonic transduction framing from room-temperature photoelectric emission to Cooper-pair breaking and superconducting phase transitions (meV / sub-meV scales).
2. **4–16 MHz OOK Time-Domain & Material Screening (`fig1`, `fig2`):** Verified **NbN SNSPD** (τ<sub>reset</sub> = 10 ns) vs. slow **Ti/Au TES** (τ<sub>th</sub> = 2 µs) and extracted the **τ<sub>reset</sub> ≤ 16 ns / L<sub>k</sub> ≤ 800 nH** boundary.
3. **Millikelvin Thermal Firewall & End-to-End Scaling (`fig3`, `fig4`):** Separated vertical **Indium micro-bumps** from horizontal **NbTi CPW** routing and scaled the passive downlink to **N = 10,000** lines.
4. **Downlink WDM & Duty-Cycle Optimization (`fig5`):** Cut the 1 K downlink load by **80.4%** (**185.96 mW → 36.51 mW**) via **8× WDM** and **10% RZ-OOK**.
5. **3-Stage Active Uplink Cascade (`fig6`):** Integrated **TWPA/KIPA → NbN nTron → BTO-on-Si** laser gate, verifying the **46.51 mW** full-duplex 1 K heat budget (**~645×** vs. HEMT).
6. **Quantum-Noise BER & Open-Source 3D Verification (`fig7`, `fig8`, `fig9`):** Added Stage 2 threshold sensitivity analysis, a **3D electro-thermal FVM** unit-cell model with **T³ Kapitza scaling**, and a **coupled NbTi CPW crosstalk** sweep exporting standard Touchstone (`.s4p`) S-parameters.

---

## Global Research Context & Related Work

This independent **in-silica proof of concept** complements ongoing international research in cryogenic photonic links, superconducting nanowire detectors, and electro-optic quantum interconnects:

* **Cryogenic Photonic Links for Superconducting Qubits (NIST / Nature):** F. Lecocq et al., *Control and readout of a superconducting qubit using a photonic link*, Nature 591 (2021) — foundational demonstration of optical fiber links replacing coaxial lines inside dilution refrigerators (referenced in [Photonics21 Quantum Report](https://www.photonics21.org/download/ppp-services/photonics-downloads/Photonics_for_Quantum_final_C2.pdf)).
* **All-Optical Superconducting Qubit Readout (Nature Physics):** G. Arnold et al., *All-optical superconducting qubit readout*, Nature Physics 21 (2025) — demonstrating scalable optical readout architectures for millikelvin superconducting processors (cited via [Photonics21 Quantum Report](https://www.photonics21.org/download/ppp-services/photonics-downloads/Photonics_for_Quantum_final_C2.pdf)).
* **Cryogenic Electro-Optic Interconnects (LiNbO<sub>3</sub>):** *Cryogenic electro-optic interconnect for superconducting devices* ([arXiv:2004.04705](https://arxiv.org/html/2004.04705v2)) and *Cryogenic electro-optic modulation in titanium in-diffused lithium niobate* ([arXiv:2202.00306](https://arxiv.org/html/2022.00306v1)).
* **Quantum-Critical Cryogenic Electro-Optics (Stanford):** C. P. Anderson et al., *Quantum critical electro-optic and piezo-electric nonlinearities*, Science 390, 394–399 (2025) — [Stanford TechFinder Overview](https://techfinder.stanford.edu/technology/enhancing-cryogenic-electro-optic-and-piezo-electric-performance-tuning-quantum).
* **Silicon Photonics & Cryogenic BaTiO<sub>3</sub> / SNSPD Integration (MIT):** *The emerging applications of silicon photonics* ([MIT PDF](https://web.mit.edu/~hujuejun/www/My%20Papers/Journal%20Papers/The%20emerging%20applications%20of%20silicon%20photonics.pdf)).
* **SNSPD Kinetic Inductance & Reset Time Fundamentals:** *Superconducting Nanowire Single-Photon Detector (SNSPD) with ~2 ns Reset Time* ([arXiv:2104.09446](https://arxiv.org/pdf/2104.09446)) and Yale Prober Lab thesis on SNSPD kinetic inductance ([Yale PDF](https://proberlab.yale.edu/sites/default/files/files/Annunziata_Thesis.pdf)).

---

## Methodological Notes & Honest Limitations

* **Theoretical Quantum-Noise Floor (`fig7`):** BER curves reflect an ideal matched-filter quantum-noise limit (`n_add = 1.0` quanta). Real superconducting switches exhibit a dark-count / cosmic-ray / switching-jitter floor typically around 10<sup>-5</sup> to 10<sup>-7</sup>.
* **Explicit 3D FVM Guard (`fig8`):** Peak NbN transient temperature during the 1 ns gate burst is numerically bounded at **30.0 K** to prevent explicit-solver overflow; spatial confinement, Si substrate rise (**4.99 K**), and recovery to **0.172 K by t = 30 ns** remain physically representative.
* **Coupled CPW Model (`fig9`):** Uses a symmetric lossless coupled-line model with airbridge/TSV shielding suppression factors. Full 3D foundry-PDK eigenmode and thermal-contraction stress analyses are deferred to the pre-fabrication phase.

---

## Repository Structure

```text
subk-optical-ook-qpu-transduction-poc/
├── .gitignore
├── CITATION.cff                               # v2.0.0 metadata
├── LICENSE                                    # MIT License
├── README.md                                  # v2.0.0 Full-Duplex documentation
├── References.md                              # IP-protection notice (references on request)
├── docs/
│   ├── architecture_report.md                 # v1.0.0 downlink report
│   ├── full_duplex_v2_report.md               # v2.0.0 full-duplex & 3D verification summary
│   ├── material_selection_matrix.md
│   └── assets/
│       ├── hero_subk_photonic_qpu_link.png            # v1.0.0 simplex hero diagram
│       ├── hero_subk_fullduplex_v2.png                # v2.0.0 full-duplex hero diagram
│       ├── fig1_ook_4_16mhz_snspd_vs_tes.png
│       ├── fig2_tau_lk_thermal_sweep.png
│       ├── fig3_cpw_crosstalk_firewall.png
│       ├── fig4_end_to_end_10k_scaling.png
│       ├── fig5_wdm_duty_cycle_optimization.png       # 8x WDM + 10% RZ-OOK trim
│       ├── fig6_uplink_ntron_bto_fullduplex.png       # 3-stage uplink + 46.51 mW budget
│       ├── fig7_ntron_sensitivity_and_electrothermal.png # BER vs quanta & 1D recovery
│       ├── fig8_3d_ntron_electrothermal.png           # 3D FVM choke map & T³ Kapitza
│       └── fig9_3d_cpw_crosstalk_airbridge.png        # CPW NEXT/FEXT & pitch sweep
├── results/
│   ├── fig8_3d_ntron_trace.csv                # 3D electro-thermal time trace (T, R)
│   └── nbti_cpw_pair_143um.s4p                # Touchstone 4-port S-parameters (0.5–12 GHz)
├── simulations/
│   ├── sim_ook_4_16mhz_transducer.py
│   ├── sim_material_sweep_lk_thermal.py
│   ├── sim_cpw_crosstalk_nbti_firewall.py
│   ├── sim_optical_to_qpu_end_to_end.py
│   ├── sim_wdm_duty_cycle_sweep.py
│   ├── sim_uplink_ntron_bto_cascade.py
│   ├── sim_ntron_sensitivity_electrothermal.py
│   ├── sim_3d_ntron_electrothermal_fvm.py
│   └── sim_3d_cpw_crosstalk_airbridge.py
└── notes/
    └── hardware_validation_checklist.md

```

---

## AI Collaboration & Attribution

This research, simulation workflow, and documentation were developed through human-in-the-loop independent R&D collaboration between **Abhishek Singh** and **Google Gemini AI**. All physical boundary assumptions, simulation scripts, and numerical claims are open for independent replication and verification.

* **Author:** Abhishek Singh UIDAI: 9414 9122 9013 (Independent Researcher, Rewa, Madhya Pradesh, India)
* **ORCID:** [https://orcid.org/0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)
* **GitHub:** [https://github.com/Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)
* **License:** [MIT License](https://www.google.com/search?q=LICENSE)
* **References Policy:** See [`References.md`](References.md) (detailed literature citations available on request).
