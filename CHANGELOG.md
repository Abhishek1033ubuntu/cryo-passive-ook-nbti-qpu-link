# Changelog

All notable changes to `subk-optical-ook-qpu-transduction-poc` are documented in this file.

## [2.0.0] - 2026-12-25
### Added
- Full-duplex bidirectional architecture combining passive downlink with 3-stage active uplink cascade (`TWPA/KIPA → NbN nTron → BTO-on-Si`).
- `simulations/sim_wdm_duty_cycle_sweep.py` and `docs/assets/fig5_wdm_duty_cycle_optimization.png` (8× WDM + 10% RZ-OOK optimization).
- `simulations/sim_uplink_ntron_bto_cascade.py` and `docs/assets/fig6_uplink_ntron_bto_fullduplex.png` (46.51 mW full-duplex 1 K heat budget).
- `simulations/sim_ntron_sensitivity_electrothermal.py` and `docs/assets/fig7_ntron_sensitivity_and_electrothermal.png` (Stage 2 BER & 1D recovery).
- `simulations/sim_3d_ntron_electrothermal_fvm.py`, `docs/assets/fig8_3d_ntron_electrothermal.png`, and `results/fig8_3d_ntron_trace.csv` (open-source 3D FVM with T³ Kapitza spreading).
- `simulations/sim_3d_cpw_crosstalk_airbridge.py`, `docs/assets/fig9_3d_cpw_crosstalk_airbridge.png`, and `results/nbti_cpw_pair_143um.s4p` (coupled NbTi CPW crosstalk & Touchstone export).
- `docs/full_duplex_v2_report.md` and `docs/assets/hero_subk_fullduplex_v2.png`.

### Changed
- Upgraded `README.md` and `CITATION.cff` to `v2.0.0` (2026-12-25).
- Retained `References.md` IP-protection notice unchanged.

## [1.0.0] - Initial Release
### Added
- Passive 4–16 MHz OOK sub-Kelvin photonic-to-QPU downlink PoC (`fig1`–`fig4`), NbTi CPW thermal firewall, and Indium micro-bump interconnect modeling.
