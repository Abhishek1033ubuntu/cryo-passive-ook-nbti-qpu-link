import numpy as np
import matplotlib.pyplot as plt

L_fiber_m = 2.0
alpha_fiber_dB_per_m = 0.002
connector_loss_dB = 1.5
P_laser_launch_uW = 50.0

P_opt_at_chip_uW = P_laser_launch_uW * 10**(-(alpha_fiber_dB_per_m * L_fiber_m + connector_loss_dB) / 10)
Q_fiber_cond_uW = (0.5 * np.pi * (62.5e-6)**2 * (300 - 1) / L_fiber_m) * 1e6

N_lines = np.logspace(1, 4, 50)
configs = [
    ("Baseline: 50% Duty, 1λ/fiber", 0.50, 1, "tab:red", "--"),
    ("25% RZ-OOK, 4× WDM",           0.25, 4, "tab:orange", "-."),
    ("15% RZ-OOK, 4× WDM",           0.15, 4, "tab:blue", "-"),
    ("10% RZ-OOK, 8× WDM",           0.10, 8, "tab:green", "-"),
]

fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=300)
fig.suptitle("Downlink Thermal Cost Reduction: WDM + Duty-Cycle Trim (N = 10 to 10,000)", fontsize=13, fontweight="bold")

ax = axes[0]
for label, d, wdm, color, ls in configs:
    P_heat_per_line_uW = (P_opt_at_chip_uW * d) + (Q_fiber_cond_uW / wdm)
    Total_1K_mW = N_lines * P_heat_per_line_uW * 1e-3
    ax.loglog(N_lines, Total_1K_mW, color=color, ls=ls, lw=2.2, label=f"{label} ({Total_1K_mW[-1]:.1f} mW @10k)")

ax.axhline(1000.0, color="black", ls=":", lw=1.6, label="~1,000 mW (1 W) Stage Cap")
ax.set_title("1 K Stage Total Heat Load vs. Line Count (N)")
ax.set_xlabel("Number of Control Lines (N)")
ax.set_ylabel("Total Heat Load at 1 K (mW)")
ax.grid(True, which="both", alpha=0.3)
ax.legend(fontsize=8, loc="upper left")

ax = axes[1]
labels_bar = [f"{int(d*100)}% DC\n({w}× WDM)" for _, d, w, _, _ in configs]
opt_loads_mW  = [10000 * (P_opt_at_chip_uW * d) * 1e-3 for _, d, w, _, _ in configs]
cond_loads_mW = [10000 * (Q_fiber_cond_uW / w) * 1e-3 for _, d, w, _, _ in configs]

x = np.arange(len(configs))
ax.bar(x, opt_loads_mW, width=0.55, color="tab:blue", label="Optical Absorption Heat (mW)")
ax.bar(x, cond_loads_mW, width=0.55, bottom=opt_loads_mW, color="tab:orange", label="Fiber Conductive Leak (mW)")

for i in range(len(configs)):
    total = opt_loads_mW[i] + cond_loads_mW[i]
    ax.text(x[i], total + 4, f"{total:.1f} mW", ha="center", va="bottom", fontsize=9, fontweight="bold")

ax.set_xticks(x)
ax.set_xticklabels(labels_bar, fontsize=8.5)
ax.set_title("1 K Heat Breakdown at N = 10,000 Lines")
ax.set_ylabel("Heat Load at 1 K (mW)")
ax.grid(True, axis="y", alpha=0.3)
ax.legend(fontsize=8.5)

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig("docs/assets/fig5_wdm_duty_cycle_optimization.png", dpi=300, bbox_inches="tight")
plt.close()
