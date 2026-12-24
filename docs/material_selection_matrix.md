# Material Selection Matrix (Sub-Kelvin OOK Transduction & mK Transport)

**Repository:** `subk-optical-ook-qpu-transduction-poc`  
**Classification:** In-Silica Proof of Concept  

---

## 1. Sub-Kelvin Photonic Transducer Candidates (4–16 MHz OOK Passband)

Target boundary from `simulations/sim_material_sweep_lk_thermal.py` (50 Ω readout load, ≥ 80% modulation depth at 16 MHz ceiling): **τ<sub>reset</sub> ≤ 16 ns** and **L<sub>k</sub> ≤ 800 nH**.

| Material / Alloy | Operating Temp (T<sub>op</sub>) | Typical τ<sub>reset</sub> | Sheet Kinetic Inductance (L<sub>k,□</sub>) | 4–16 MHz Passband Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **NbTiN** (Niobium Titanium Nitride) | 0.8–4.2 K | **4–10 ns** | ~40–100 pH/□ | **Primary Selection** — Flattest gain across 4–16 MHz; crisp edges, >90% swing at 16 MHz. |
| **NbN** (Niobium Nitride) | 0.8–4.2 K | **5–12 ns** | ~80–150 pH/□ | **Strong Alternative** — Verified 96.1% swing at τ<sub>reset</sub> = 9.2 ns; robust at 1 K stage. |
| **MoSi** (Molybdenum Silicide) | 0.8–2.0 K | 15–30 ns | ~250–400 pH/□ | **Borderline** — Clean at 4 MHz, noticeable roll-off near 16 MHz unless geometry is shortened. |
| **WSi** (Tungsten Silicide) | 0.8–1.8 K | 25–60 ns | ~400–600 pH/□ | **Unsuitable (Single-Wire)** — Requires parallel-pixel / interleaved array to clear 16 MHz. |
| **Ti/Au Bilayer** (TES) | 50–150 mK | 1–100 µs (τ<sub>th</sub>) | N/A (thermal) | **Rejected for 4–16 MHz** — Saturates into a flat DC plateau above kHz rates. |

---

## 2. Millikelvin Signal-Transport & Interconnect Materials (100 mK → 10 mK)

| Role | Selected Material | Key mK Property | Engineering Rationale |
| :--- | :--- | :--- | :--- |
| **Horizontal Thermal Firewall** | **NbTi** (CPW / Flex) | T<sub>c</sub> ≈ 10 K; k ≈ 10<sup>-4</sup> W/(m·K) | Zero DC ohmic loss + **~500× lower phonon heat leak** than horizontal Indium (2.21 × 10<sup>-5</sup> nW per 2 mm trace). |
| **Vertical Chip-to-Chip Bump** | **Pure Indium (In)** | T<sub>c</sub> ≈ 3.4 K; soft/ductile at 10 mK | Absorbs thermal contraction stress; h = 20 µm, d = 15 µm adds only **1.51 mΩ** reactance at 16 MHz. |
| **On-Chip Ground / Trace** | **α-Ta** or **Nb** | Low native-oxide TLS loss | Protects qubit coherence (T<sub>1</sub>, T<sub>2</sub>) on high-resistivity silicon or sapphire. |
| **Dielectric Substrate** | **HR-Si (>10 kΩ·cm)** or **Sapphire** | tan δ < 10<sup>-6</sup>–10<sup>-7</sup> at 10 mK | Suppresses dielectric phase noise and substrate crosstalk modes. |
| **Crosstalk Shielding** | **Airbridges + TSV Ground Fence** | Ground-plane stitching | Drops −45 dB isolation pitch from ~350 µm (bare CPW) down to **~143 µm**. |
