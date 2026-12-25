import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erfc

# =========================================================
# 1. Stage 2 Sensitivity Stress Test (nTron vs Quantum Noise)
# =========================================================
k_B = 1.380649e-23
h   = 6.62607015e-34
f_ro = 6.5e9                  # 6.5 GHz readout resonator midpoint
G_twpa_dB = 18.0              # Stage 1 TWPA gain
n_add = 1.0                   # Added noise quanta (0.5 quantum limit + ~0.5 margin)
T_q = h * f_ro / k_B          # Single-photon equivalent temp (~0.312 K at 6.5 GHz)
N_0 = h * f_ro * (0.5 + n_add)  # Noise power spectral density (W/Hz) referred to input

P_in_dBm = np.linspace(-130, -105, 200)
P_in_W   = 10**((P_in_dBm - 30) / 10)
P_out_twpa_dBm = P_in_dBm + G_twpa_dB
V_out_twpa_uV  = np.sqrt(10**((P_out_twpa_dBm - 30) / 10) * 50.0) * 1e6

# Integration windows (400 ns fast readout vs 1 us standard readout)
tau_int_list = [400e-9, 1.0e-6]

# =========================================================
# 2. 1D Coupled Electro-Thermal Hotspot Recovery (NbN nTron)
# =========================================================
# Coupled ODE: C_th * dT/dt = I(t)^2 * R(T) - G_th * (T - T_bath)
T_bath = 0.100     # 100 mK stage
T_c    = 10.0      # NbN thin-film critical temp (K)
dT_w   = 0.25      # Superconducting transition width (K)
R_n    = 5000.0    # Normal-state hotspot resistance (Ohms)
I_bias = 20e-6     # 20 uA bias current
C_th   = 2.0e-15   # Effective local heat capacity (J/K)
G_th   = 2.0e-7    # Thermal conductance to substrate (W/K) -> tau_th = C/G = 10 ns

dt = 1e-11         # 10 ps timestep
t_ns = np.arange(0, 60.0, dt * 1e9)
t_s = t_ns * 1e-9

T = np.zeros_like(t_s); T[0] = T_bath
R = np.zeros_like(t_s)
I_arr = np.zeros_like(t_s)

# Trigger pulse from t = 2 ns to 3 ns (1 ns duration)
for i in range(1, len(t_s)):
    # Drive pulse injects brief excess current to initiate hotspot, then holds I_bias
    if 2.0 <= t_ns[i] < 3.0:
        I_arr[i] = I_bias * 2.5
    elif 3.0 <= t_ns[i] < 10.0:
        I_arr[i] = I_bias * 0.2  # Shunted to 50-Ohm / BTO gate load
    else:
        I_arr[i] = I_bias

    # Smooth superconducting-to-normal resistance transition
    R[i-1] = R_n * 0.5 * (1.0 + np.tanh((T[i-1] - T_c) / dT_w))
    P_joule = (I_arr[i-1]**2) * R[i-1]
    P_cool  = G_th * (T[i-1] - T_bath)
    dT = ((P_joule - P_cool) / C_th) * dt
    # Seed initial hotspot nucleation at t = 2 ns (gate trigger energy)
    if 2.0 <= t_ns[i] < 2.2:
           dT += 65.0 * dt * 1e9 * 1.0   # Nucleate hotspot above 10 K T_c
    T[i] = max(T_bath, T[i-1] + dT)
R[-1] = R_n * 0.5 * (1.0 + np.tanh((T[-1] - T_c) / dT_w))

# =========================================================
# Plot Both Targeted Checks
# =========================================================
fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.2), dpi=300)
fig.suptitle("v1.1.0 Targeted Stress Tests: nTron Trigger Sensitivity & 1D Electro-Thermal Recovery", fontsize=12.5, fontweight="bold")

# Panel 1: Single-Shot SNR & BER vs Input Power
ax = axes[0]
for tau_int, color, ls in zip(tau_int_list, ["tab:orange", "tab:blue"], ["--", "-"]):
    BW = 1.0 / (2.0 * tau_int)
    SNR_lin = P_in_W / (N_0 * BW)
    BER = 0.5 * erfc(np.sqrt(SNR_lin / 2.0))
    label = f"τ_int = {tau_int*1e9:.0f} ns (BER @ −115 dBm: {BER[np.argmin(np.abs(P_in_dBm+115))]:.1e})"
    ax.semilogy(P_in_dBm, np.maximum(BER, 1e-12), color=color, ls=ls, lw=2.2, label=label)

ax.axhline(1e-3, color="tab:green", ls=":", lw=1.6, label="99.9% Fidelity Target (BER = 10⁻³)")
ax.axvline(-115, color="tab:gray", ls="-.", lw=1.3, label="Midpoint QPU (−115 dBm / 3.16 µV)")
ax.set_title("Stage 2 Binary Threshold Error Rate (n_add = 1.0 quanta)")
ax.set_xlabel("Raw QPU Output Power (dBm, before TWPA)")
ax.set_ylabel("False-Trigger / Bit Error Rate (BER)")
ax.set_ylim(1e-10, 1.0)
ax.set_xlim(-130, -105)
ax.grid(True, which="both", alpha=0.3)
ax.legend(fontsize=8, loc="lower left")

# Panel 2: Coupled Electro-Thermal Hotspot Recovery
ax = axes[1]
l1, = ax.plot(t_ns, T, "tab:red", lw=2.2, label="Hotspot Temp T (K, left)")
ax.axhline(T_c, color="black", ls="--", lw=1.2, label=f"NbN T_c = {T_c:.1f} K")
ax.set_title("1D Electro-Thermal Hotspot Recovery (100 mK Stage)")
ax.set_xlabel("Time (ns)")
ax.set_ylabel("Local Film Temperature (K)", color="tab:red")
ax.set_xlim(0, 60)
ax.grid(True, alpha=0.3)

ax2 = ax.twinx()
l2, = ax2.plot(t_ns, R / 1e3, "tab:blue", ls="--", lw=1.8, label="Resistance R (kΩ, right)")
ax2.set_ylabel("Channel Resistance (kΩ)", color="tab:blue")

lines = [l1, l2]
ax.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig("docs/assets/fig7_ntron_sensitivity_and_electrothermal.png", dpi=300, bbox_inches="tight")
plt.show()

# Print numeric summary
idx_115 = np.argmin(np.abs(P_in_dBm + 115))
idx_130 = np.argmin(np.abs(P_in_dBm + 130))
BW_1us  = 1.0 / (2.0 * 1e-6)
SNR_115_dB = 10 * np.log10(P_in_W[idx_115] / (N_0 * BW_1us))
SNR_130_dB = 10 * np.log10(P_in_W[idx_130] / (N_0 * BW_1us))
print(f"Input -115 dBm (3.16 µV post-TWPA) -> SNR (1 µs): {SNR_115_dB:.1f} dB")
print(f"Input -130 dBm (0.56 µV post-TWPA) -> SNR (1 µs): {SNR_130_dB:.1f} dB")
print(f"Peak Hotspot Temp: {np.max(T):.2f} K | Temp at t=50 ns: {T[np.argmin(np.abs(t_ns-50))]:.3f} K (bath = {T_bath} K)")
