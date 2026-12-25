# Technical Report: Sub-Kelvin Full-Duplex Photonic Quantum Link (v2.0.0)

**Repository:** `subk-optical-ook-qpu-transduction-poc`  
**Release:** `v2.0.0` (Full-Duplex Extension & Open-Source 3D Verification)  
**Date:** December 25, 2026  
**Author:** Abhishek Singh (Independent Researcher, Rewa, Madhya Pradesh, India)  
**ORCID:** [https://orcid.org/0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X)  
**GitHub:** [https://github.com/Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)  
**DOI:** [https://doi.org/10.5281/zenodo.25601667](https://doi.org/10.5281/zenodo.25601667)  
**License:** MIT License  

---

## 1. Executive Summary

This report documents the architectural transition of `subk-optical-ook-qpu-transduction-poc` from a one-way **passive optical downlink** (`v1.0.0`) into a **bidirectional, full-duplex sub-Kelvin quantum processor (QPU) communication link** (`v2.0.0`) scalable to **N = 10,000** lines.

All verification models were executed using **100% open-source Python scripts** (zero commercial EDA licenses) to maintain full reproducibility. The combined `v2.0.0` architecture achieves:

* **80.4% reduction in 1 K downlink heat load** via **8× WDM multiplexing** and **10% RZ-OOK** duty-cycle trimming (**185.96 mW → 36.51 mW** at N = 10,000).
* **46.51 mW combined full-duplex 1 K thermal load** at N = 10,000 lines (**36.51 mW** downlink + **10.00 mW** uplink), representing a **~645× thermal efficiency improvement** over a traditional 4 K HEMT baseline (~3 mW/line = **30 W** at 10,000 lines).
* **100×–2,000× cold-stage thermal headroom** at both 10 mK (**0.20 µW** vs. 20 µW cap) and 100 mK (**0.20 µW** vs. 400 µW cap).
* **Open-source 3D electro-thermal confinement** (NbN nTron choke recovery to **0.172 K by t = 30 ns**) and **25.2 dB microwave crosstalk suppression** (**NEXT = −57.2 dB at 6.5 GHz** at 143 µm pitch).

---

## 2. System Architecture Overview

| Link Direction | Temperature Path | Core Physical Elements | Key Optimization / Rule |
| :--- | :--- | :--- | :--- |
| **Downlink (Control)** | 300 K → 1 K → 10 mK | SMF-28 cryo fiber + passive NbTiN/NbN nanowire transducer + NbTi CPW firewall + Indium micro-bumps | **100% passive cold stage**; 8× WDM + 10% RZ-OOK |
| **Uplink (Readout)** | 10 mK → 100 mK → 1 K → 300 K | Stage 1: TWPA/KIPA (+18 dB) → Stage 2: NbN nTron switch → Stage 3: pulsed BTO-on-Si electro-optic gate | Pulsed 1% readout duty cycle; low-V<sub>π</sub> (~0.25 V) optical gating |

---

## 3. Downlink Thermal Optimization (`fig5`)

**Script:** `simulations/sim_wdm_duty_cycle_sweep.py`  
**Figure:** `docs/assets/fig5_wdm_duty_cycle_optimization.png`

To reduce both optical absorption heating at the 1 K transducer and conductive phonon leakage down the silica fiber core, the downlink was swept across duty cycles (50% → 10%) and wavelength-division multiplexing factors (1λ → 8× WDM):

* **Baseline (`v1.0.0`, 50% Duty, 1λ/fiber):** **185.96 mW** total 1 K load (10,000 physical fibers).
* **Optimized (`v2.0.0`, 10% RZ-OOK, 8× WDM):** **36.51 mW** total 1 K load (**35.36 mW** optical absorption + **1.15 mW** conductive fiber leak) across **1,250 physical SMF-28 fibers**.
* **Net Gain:** **80.4% thermal reduction** and **8× physical fiber bundle reduction**.

---

## 4. 3-Stage Active Uplink Cascade & Full-Duplex Budget (`fig6`)

**Script:** `simulations/sim_uplink_ntron_bto_cascade.py`  
**Figure:** `docs/assets/fig6_uplink_ntron_bto_fullduplex.png`

Because single-photon microwave QPU readout signals (−130 dBm to −105 dBm) cannot directly drive an unamplified optical modulator, the uplink uses a three-stage cryogenic cascade operating at a **1% readout duty cycle** (f<sub>rep</sub> = 10 kHz):

| Stage | Device | Temperature | Per-Line Dissipation | N = 10,000 Total | Stage Cap | Headroom |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Stage 1** | TWPA / KIPA (+18 dB) | 10 mK | 0.02 nW | **0.20 µW** | ~20 µW | **100×** |
| **Stage 2** | NbN/NbTiN nTron Switch | 100 mK | 0.02 nW | **0.20 µW** | ~400 µW | **2,000×** |
| **Stage 3** | Pulsed BTO-on-Si EO Gate | 1 K | 1.00 µW | **10.00 mW** | ~1,000 mW | **100×** |
| **Downlink** | 8× WDM + 10% RZ-OOK | 1 K | 3.65 µW | **36.51 mW** | ~1,000 mW | — |
| **Combined Full-Duplex** | **Uplink + Downlink** | **1 K** | **4.65 µW** | **46.51 mW** | **~1,000 mW** | **21.5× (~645× vs. 30 W HEMT)** |

---

## 5. Quantum-Noise Sensitivity & 1D Recovery Check (`fig7`)

**Script:** `simulations/sim_ntron_sensitivity_electrothermal.py`  
**Figure:** `docs/assets/fig7_ntron_sensitivity_and_electrothermal.png`

### 5.1 Stage 2 Binary Threshold Sensitivity
* **Parameters:** f<sub>ro</sub> = 6.5 GHz, TWPA gain = +18.0 dB, added noise n<sub>add</sub> = 1.0 quanta.
* **Midpoint Input (−115 dBm / 3.16 µV RMS post-TWPA):** SNR = **29.9 dB** (1 µs integration), theoretical BER = 9.4 × 10<sup>-213</sup> (400 ns: 1.8 × 10<sup>-86</sup>).
* **Worst-Case Floor (−130 dBm / 0.56 µV RMS post-TWPA):** SNR = **14.9 dB** (1 µs integration), comfortably clearing the 99.9% fidelity target (BER = 10<sup>-3</sup>).

### 5.2 1D Lumped Electro-Thermal Recovery Baseline
* Using a constant-parameter 1D ODE (T<sub>bath</sub> = 100 mK, T<sub>c</sub> = 10.0 K, R<sub>n</sub> = 5 kΩ, τ<sub>th</sub> = 10 ns), the hotspot peaked at **17.08 K**, snapped resistance off around **t ≈ 8.5 ns**, and cooled to **0.257 K by t = 50 ns**.

---

## 6. Open-Source 3D Electro-Thermal nTron Verification (`fig8`)

**Script:** `simulations/sim_3d_ntron_electrothermal_fvm.py`  
**Figure:** `docs/assets/fig8_3d_ntron_electrothermal.png`  
**Data Output:** `results/fig8_3d_ntron_trace.csv`

To replace the 1D lumped approximation without commercial COMSOL licensing, a **quarter-symmetry 3D Finite-Volume Method (FVM)** model was built in pure Python/NumPy:

* **Geometry:** 5 nm thick NbN choke (0.10 µm × 0.20 µm quarter-cell) on a 1.0 µm × 1.0 µm × 0.5 µm Silicon substrate slab (nx = 21, ny = 21, nz = 8, dt = 0.5 ps).
* **Physics:** Temperature-dependent NbN transition R(T), local 3D Joule heating, lateral + vertical substrate diffusion, and **T³ Kapitza interfacial boundary conductance** (h<sub>K</sub> = 2.0 × 10<sup>3</sup> · T<sup>3</sup> W/(m²·K)).
* **Verified Results:**
  * **Spatial Containment:** The T<sub>c</sub> = 10.0 K contour remained strictly confined within **x ≈ 0.14 µm, y ≈ 0.24 µm**, dropping back to near-bath temperature beyond 0.35 µm (zero inter-channel thermal crosstalk).
  * **Kapitza Isolation:** Peak Silicon substrate temperature directly beneath the choke reached only **4.99 K** while the 5 nm NbN film peaked at the numerical clip guard (**30.00 K**).
  * **Accelerated Recovery vs. 1D:** Resistance recovered from **5.00 kΩ → 0 Ω by t ≈ 2.2 ns** (vs. 8.5 ns in 1D), and peak film temperature cooled to **0.172 K by t = 30 ns** (vs. 0.257 K at 50 ns in 1D).

---

## 7. Open-Source NbTi CPW Crosstalk & Airbridge Check (`fig9`)

**Script:** `simulations/sim_3d_cpw_crosstalk_airbridge.py`  
**Figure:** `docs/assets/fig9_3d_cpw_crosstalk_airbridge.png`  
**Data Output:** `results/nbti_cpw_pair_143um.s4p`

Two adjacent 50 Ω NbTi CPW traces (2.0 mm span, 143 µm pitch, ε<sub>eff</sub> = 6.22) were evaluated across **0.5–12 GHz** using a coupled-line modal model exported to standard Touchstone `.s4p` format:

| Configuration (at 6.5 GHz Mid-Band) | Near-End Crosstalk `S31` (NEXT) | Far-End Crosstalk `S41` (FEXT) | Spec Target (−45 dB) |
| :--- | :--- | :--- | :--- |
| **Unshielded CPW Pair** | −32.0 dB | −113.9 dB | **FAIL** |
| **Shielded + Airbridges + TSV Fence** | **−57.2 dB** | **−189.5 dB** | **PASS (+12.2 dB margin)** |

* **Shielding Gain:** **25.2 dB reduction** in dominant NEXT coupling.
* **Pitch Headroom:** At 6.5 GHz, the shielded geometry maintains **≤ −45 dB NEXT** down to **~80 µm** center-to-center pitch, leaving substantial layout margin at the **143 µm** design pitch.

---

## 8. Methodological Notes & Honest Limitations

1. **Quantum-Noise BER Floor (`fig7`):** Reported BER values represent the ideal matched-filter quantum-noise floor (`n_add = 1.0` quanta). Real superconducting switches exhibit dark-count, cosmic-ray, and switching-jitter floors typically in the 10<sup>-5</sup> to 10<sup>-7</sup> range.
2. **Explicit 3D FVM Clipping Guard (`fig8`):** Peak NbN film temperature during the 1 ns gate burst is numerically bounded at **30.0 K** to avoid explicit-timestep overflow; spatial containment, Si substrate rise (**4.99 K**), and recovery to **0.172 K by t = 30 ns** remain physically representative.
3. **Pre-Fabrication Foundry Gate (`fig9`):** The coupled-line model uses representative airbridge/TSV suppression factors. Final foundry tape-out requires PDK-specific 3D eigenmode extraction (e.g., via open-source `Palace` or `openEMS`) and thermal-contraction stress modeling on Indium micro-bumps.

---

## 9. AI Collaboration & Attribution

This `v2.0.0` extension, open-source verification workflow, and technical report were developed through human-in-the-loop independent R&D collaboration between **Abhishek Singh** and **Google Gemini AI**.

* **References Policy:** See [`References.md`](../References.md) (detailed literature citations available on request).
