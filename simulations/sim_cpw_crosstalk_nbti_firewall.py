import numpy as np
import matplotlib.pyplot as plt

pitch_um = np.linspace(40, 400, 100)
xtalk_bare_dB = np.maximum(-15 - 0.085 * pitch_um, -75)
xtalk_shielded_dB = np.maximum(-25 - 0.14 * pitch_um, -90)

T_hot, T_cold = 0.100, 0.010
A_cross = (10e-6) * (0.5e-6)
L_bridge_mm = np.linspace(0.5, 10.0, 100)
L_bridge_m = L_bridge_mm * 1e-3

Q_NbTi_nW = (1e-4 * A_cross * (T_hot - T_cold) / L_bridge_m) * 1e9
Q_In_nW   = (5e-2 * A_cross * (T_hot - T_cold) / L_bridge_m) * 1e9
Q_Cu_nW   = (2.0  * A_cross * (T_hot - T_cold) / L_bridge_m) * 1e9

fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=300)
fig.suptitle("Millikelvin On-Chip / Chip-to-Chip Link: Crosstalk & Thermal Firewall", fontsize=13, fontweight='bold')

ax = axes[0]
ax.plot(pitch_um, xtalk_bare_dB, 'tab:red', lw=2.0, ls='--', label='Bare CPW (no airbridges)')
ax.plot(pitch_um, xtalk_shielded_dB, 'tab:blue', lw=2.2, label='Shielded CPW (airbridges + TSV fence)')
ax.axhline(-45, color='tab:green', ls=':', lw=1.8, label='Target Isolation (-45 dB)')
ax.set_title("Adjacent Trace Crosstalk vs. Pitch"); ax.set_xlabel("Center-to-Center Trace Pitch (µm)"); ax.set_ylabel("Crosstalk S₂₁ (dB)")
ax.set_ylim(-95, -10); ax.grid(True, alpha=0.3); ax.legend(fontsize=8)

ax = axes[1]
ax.semilogy(L_bridge_mm, Q_Cu_nW, 'tab:orange', lw=2.0, ls='-.', label='Copper Trace (normal metal)')
ax.semilogy(L_bridge_mm, Q_In_nW, 'tab:purple', lw=2.0, ls='--', label='Pure Indium Trace (horizontal)')
ax.semilogy(L_bridge_mm, Q_NbTi_nW, 'tab:green', lw=2.4, label='NbTi Trace (thermal firewall)')
ax.axhline(10.0, color='tab:gray', ls=':', label='10 nW/line Budget Ref')
ax.set_title("Phonon Heat Leak (100 mK → 10 mK per trace)"); ax.set_xlabel("Horizontal Bridge Length (mm)"); ax.set_ylabel("Heat Load at QPU (nW)")
ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig("docs/assets/fig3_cpw_crosstalk_firewall.png", dpi=300, bbox_inches='tight')
plt.close()
