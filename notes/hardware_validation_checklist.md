# Hardware Validation Checklist (Bench & Cryostat Transition)

**Repository:** `subk-optical-ook-qpu-transduction-poc`  
**Status:** Pre-Fabrication In-Silica Checklist  

---

## 1. Room-Temperature (300 K) Optical Bench Checks
- [ ] Verify laser modulator rise/fall time ≤ 2 ns across continuous 4–16 MHz OOK sweep.
- [ ] Measure total optical link insertion loss (vacuum feedthrough + cryo ferrule); confirm loss ≤ 1.5 dB target.
- [ ] Test leading-edge pre-emphasis pulse shaping and duty-cycle trim (35–40% vs. 50%).

## 2. 1 K Stage Transducer Verification
- [ ] Confirm NbTiN / NbN thin-film kinetic inductance (L<sub>k</sub> ≤ 800 nH into 50 Ω) and recovery time (τ<sub>reset</sub> ≤ 16 ns).
- [ ] Record time-domain modulation depth at 4 MHz, 10 MHz, and 16 MHz; verify ≥ 80% peak-to-trough swing at 16 MHz.
- [ ] Verify steady-state 1 K stage temperature stability under full peak optical launch power (≤ 200 µW/line budget at 1 K).

## 3. Millikelvin (100 mK → 10 mK) Firewall & Interconnect Checks
- [ ] Measure adjacent-line crosstalk (S<sub>21</sub>) across shielded NbTi CPW traces (airbridges + TSV ground fence); confirm ≤ −45 dB at ≥ 145 µm pitch.
- [ ] Confirm Indium micro-bump flip-chip shear integrity and superconducting transition below 3.4 K.
- [ ] Validate cold-stage passive L-C low-pass filter attenuation in the 4–6 GHz qubit band to reject OOK edge harmonics.
- [ ] Verify baseline 10 mK mixing chamber temperature delta with link active vs. idle.

## 4. Scope Reminder
- [ ] Confirm system integration treats this link strictly as a **one-way downlink** (300 K → QPU). Single-photon uplink/readout remains on separate amplified/parametric paths.
