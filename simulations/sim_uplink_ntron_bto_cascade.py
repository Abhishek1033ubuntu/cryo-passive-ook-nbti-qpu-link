import numpy as np
import matplotlib.pyplot as plt

N_lines = np.logspace(1, 4, 50)
readout_duty = 0.01
f_rep = 10e3

P_in_dBm = -115.0
G_twpa_dB = 18.0
Q_twpa_10mK_per_line_nW = 0.02

I_bias_uA = 20.0
R_hotspot_ohm = 5000.0
t_switch_ns = 1.0
E_ntron_J = (I_bias_uA * 1e-6)**2 * R_hotspot_ohm * (t_switch_ns * 1e-9)
Q_ntron_100mK_per_line_nW = E_ntron_J * f_rep * 1e9

V_gate_V = 0.25
C_bto_F = 20e-15
E_bto_dyn_J = 0.5 * C_bto_F * V_gate_V**2
Q_bto_elec_1K_uW = (E_bto_dyn_J * f_rep) * 1e6
P_opt_uplink_peak_uW = 100.0
Q_bto_opt_1K_uW = P_opt_uplink_peak_uW * readout_duty
Q_bto_total_1K_uW = Q_bto_elec_1K_uW + Q_bto_opt_1K_uW

Q_hemt_4K_mW = N_lines * 3.0
Total_10mK_uW  = N_lines * Q_twpa_10mK_per_line_nW * 1e-3
Total_100mK_uW = N_lines * Q_ntron_100mK_per_line_nW * 1e-3
Total_1K_mW    = N_lines * Q_bto_total_1K_uW * 1e-3

Downlink_1K_mW = N_lines * (36.51 / 10000.0)
FullDuplex_1K_mW = Total_1K_mW + Downlink_1K_mW

fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=300)
fig.suptitle("3-Stage Uplink Cascade (TWPA → nTron → BTO Gate) & Full-Duplex Budget", fontsize=12.5, fontweight="bold")

ax = axes[0]
ax.loglog(N_lines, Total_10mK_uW, "tab:green", lw=2.2, label=f"Stage 1 TWPA Leak @10 mK ({Total_10mK_uW[-1]:.2f} µW @10k)")
ax.loglog(N_lines, Total_100mK_uW, "tab:blue", lw=2.2, label=f"Stage 2 nTron Dyn @100 mK ({Total_100mK_uW[-1]:.4f} µW @10k)")
ax.axhline(20.0, color="tab:red", ls="--", lw=1.6, label="~20 µW 10 mK Mixing Chamber Cap")
ax.axhline(400.0, color="tab:purple", ls=":", lw=1.6, label="~400 µW 100 mK Still/CP Cap")
ax.set_title("Cold-Stage Thermal Load (10 mK & 100 mK)")
ax.set_xlabel("Number of Readout Lines (N)")
ax.set_ylabel("Total Heat Load (µW)")
ax.grid(True, which="both", alpha=0.3)
ax.legend(fontsize=8, loc="upper left")

ax = axes[1]
ax.loglog(N_lines, Q_hemt_4K_mW, "tab:red", ls="--", lw=2.0, label=f"Trad. HEMT (~3 mW/line) ({Q_hemt_4K_mW[-1]/1000:.0f} W @10k)")
ax.loglog(N_lines, Total_1K_mW, "tab:orange", lw=2.0, label=f"Stage 3 BTO Uplink @1 K ({Total_1K_mW[-1]:.1f} mW @10k)")
ax.loglog(N_lines, FullDuplex_1K_mW, "tab:green", lw=2.4, label=f"Combined Full-Duplex @1 K ({FullDuplex_1K_mW[-1]:.1f} mW @10k)")
ax.axhline(1000.0, color="black", ls=":", lw=1.6, label="~1,000 mW (1 W) 1 K Stage Cap")
ax.set_title("1 K Full-Duplex Optical Load vs. Traditional HEMT")
ax.set_xlabel("Number of Control + Readout Lines (N)")
ax.set_ylabel("Total Heat Load (mW)")
ax.grid(True, which="both", alpha=0.3)
ax.legend(fontsize=8, loc="upper left")

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig("docs/assets/fig6_uplink_ntron_bto_fullduplex.png", dpi=300, bbox_inches="tight")
plt.close()
