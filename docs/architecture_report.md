# Architecture Report: Sub-Kelvin Passive Photonic-to-QPU Transduction Link (4–16 MHz OOK)

**Repository:** `subk-optical-ook-qpu-transduction-poc`  
**Classification:** In-Silica Proof of Concept  
**Author:** Abhishek Singh (ORCID: [0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X))  
**AI Collaboration:** Google Gemini AI  

---

## 1. Executive Summary

This technical report defines a **100% passive cold-stage architecture** for delivering **4–16 MHz On-Off Keying (OOK)** control and signaling envelopes from room temperature (**300 K**) to a millikelvin (**10 mK**) superconducting Quantum Processing Unit (QPU). It operates as an independent companion extension to [`cryo-coax-passive-waveguide-poc`](https://github.com/Abhishek1033ubuntu/cryo-coax-passive-waveguide-poc), which governs the direct 4–18 GHz passive coaxial microwave domain.

## 2. The Passive-Only Cold Stage Rule

> **Design Rule:** No active cryogenic transistors (HEMTs), SQUIDs, or active DC bias networks are placed below 300 K. All pulse shaping, edge pre-emphasis, and SNR margin are generated at **300 K** in the optical domain.

Eliminating active cold-stage amplification prevents two major scaling failure modes:
* **Thermal Runaway:** Active 4 K HEMTs dissipate ~1–10 mW per channel, rapidly saturating cryostat budgets at high line counts.
* **Transduction Delta:** Active bias drift, gain ripple, and self-heating introduce an uncalibrated secondary error channel that must be compensated separately.

## 3. Four-Stage Link Stack (300 K → 10 mK)

| Stage | Physical Medium | Operating Temp | Key Verified Metric |
| :--- | :--- | :--- | :--- |
| **1. Vertical Shaft** | SMF-28 cryo-grade optical fiber (4–16 MHz OOK) | 300 K → 1 K | ~0.92 µW/fiber conductive leak; 17.68 µW/line avg optical heat (50% duty cycle) |
| **2. Transducer** | Passive **NbTiN / NbN** nanowire (or zero-bias photodiode) | ~0.8–1.5 K | τ<sub>reset</sub> ≤ 16 ns, L<sub>k</sub> ≤ 800 nH (50 Ω) for ≥ 80% swing at 16 MHz |
| **3. Lateral Bridge** | Shielded **NbTi** CPW (airbridges + TSV ground fence) | 100 mK → 10 mK | ≤ −45 dB crosstalk at ≥ 143 µm pitch; 2.21 × 10<sup>-5</sup> nW per 2 mm trace |
| **4. QPU Landing** | Vertical **Indium (In)** micro-bumps (h = 20 µm, d = 15 µm) | 10 mK | L<sub>bump</sub> ≈ 15.0 pH; reactance X<sub>L</sub> = 1.51 mΩ at 16 MHz |

## 4. End-to-End Scaling Budget (N = 10,000 Lines)

* **1 K Stage Total Load:** **186.0 mW** against a ~1,000 mW (1 W) stage budget (**~81% thermal headroom**).
* **10 mK Mixing Chamber Load (NbTi Firewall):** **0.0002 µW** against a ~20 µW mixing chamber cap (**five orders of magnitude margin**).
* **Alternative Indium Horizontal Baseline (Reference Only):** **0.1110 µW** at 10,000 lines—confirming NbTi provides a **~500× thermal isolation advantage** over horizontal Indium and **~20,000×** over normal copper.

## 5. Optical Pre-Emphasis at 300 K

To maintain fast rising edges without active cold amplification:
* **Leading-Edge Pre-Emphasis:** Slightly overdrive the initial 2–5 ns of the 300 K laser pulse so the passive sub-K transducer snaps up rapidly without raising steady-state optical power.
* **Duty-Cycle Trimming:** Reducing OOK duty cycle from 50% to 35–40% lowers average 1 K optical absorption heat by 20–30% while preserving 4–16 MHz fundamental SNR.

## 6. Scope Boundaries

* **One-Way Downlink:** Validated for 300 K → QPU control/signaling. Single-photon microwave **uplink/readout** from the 10 mK QPU requires separate quantum-limited amplification or external parametric electro-optic pumping.
* **Harmonic Filtering:** Fast OOK square edges produce harmonics extending into the GHz qubit band (~4–6 GHz); a passive on-chip superconducting L-C low-pass filter (cutoff well below 1 GHz) is recommended at the QPU entry.
