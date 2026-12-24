import numpy as np
import matplotlib.pyplot as plt

L_fiber_m, alpha_fiber_dB_per_m, connector_loss_dB = 2.0, 0.002, 1.5
P_laser_launch_uW = 50.0
P_opt_at_chip_uW = P_laser_launch_uW * 10**(-(alpha_fiber_dB_per_m * L_fiber_m + connector_loss_dB) / 10)
P_heat_1K_per_line_uW = P_opt_at_chip_uW * 0.5
Q_fiber_cond_uW = (0.5 * np.pi * (62.5e-6)**2 * (300 - 1) / L_fiber_m) * 1e6

N_lines = np.logspace(1, 4, 50)
Total_1K_mW = N_lines * (P_heat_1K_per_line_uW + Q_fiber_cond_uW) * 1e-3
Total_10mK_NbTi_uW = N_lines * 2.21e-5 * 1e-3
Total_10mK_In_uW   = N_lines * 1.11e-2 * 1e-3

fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=300)
fig.suptitle("Sub-K Optical OOK → Transducer → NbTi QPU Link Scaling (N = 10 to 10,000)", fontsize=12.5, fontweight='bold')

ax = axes[0]
ax.loglog(N_lines, Total_1K_mW, 'tab:blue', lw=2.3, label='Optical + Fiber Cond. Load (1 K)')
ax.axhline(1000.0, color='tab:red', ls='--', lw=1.8, label='~1 W (1000 mW) 1 K Stage Budget')
ax.set_title("1 K Stage Thermal Load vs. Line Count (N)"); ax.set_xlabel("Number of Signal Lines (N)"); ax.set_ylabel("Total Heat Load at 1 K (mW)")
ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8.5)

ax = axes[1]
ax.loglog(N_lines, Total_10mK_NbTi_uW, 'tab:green', lw=2.3, label='NbTi Firewall Bridge (100 mK → 10 mK)')
ax.loglog(N_lines, Total_10mK_In_uW, 'tab:purple', lw=2.0, ls='--', label='Pure Indium Horizontal Bridge')
ax.axhline(20.0, color='tab:red', ls='--', lw=1.8, label='~20 µW Mixing Chamber Cap')
ax.set_title("10 mK QPU Stage Load vs. Line Count (N)"); ax.set_xlabel("Number of Signal Lines (N)"); ax.set_ylabel("Total Heat Load at 10 mK (µW)")
ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8.5)

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig("docs/assets/fig4_end_to_end_10k_scaling.png", dpi=300, bbox_inches='tight')
plt.close()
