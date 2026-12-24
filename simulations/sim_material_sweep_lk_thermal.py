import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 2e9
t_end = 1.5e-6
t = np.arange(0, t_end, 1/fs)
f_target = 16e6
R_load = 50.0

def make_ook_laser(t_arr, freq, duty=0.5):
    sq = 0.5 * (signal.square(2 * np.pi * freq * t_arr, duty=duty) + 1.0)
    b, a = signal.butter(1, 1 / (2 * np.pi * 2e-9 * (fs / 2)), btype='low')
    return np.clip(signal.lfilter(b, a, sq), 0, 1)

def simulate_transducer(t_arr, p_opt, tau_rise, tau_fall):
    dt = t_arr[1] - t_arr[0]
    v_out = np.zeros_like(t_arr)
    for i in range(1, len(t_arr)):
        tau = tau_rise if p_opt[i] > v_out[i-1] else tau_fall
        v_out[i] = v_out[i-1] + ((p_opt[i] - v_out[i-1]) / tau) * dt
    return v_out

def get_fundamental_amp(sig, fs_hz, target_hz):
    steady = sig[int(0.5e-6 * fs_hz):]
    N = len(steady)
    yf = np.abs(np.fft.rfft((steady - np.mean(steady)) * np.hanning(N))) / (N / 2)
    xf = np.fft.rfftfreq(N, 1 / fs_hz)
    return yf[np.argmin(np.abs(xf - target_hz))], (np.max(steady) - np.min(steady))

p_opt_16m = make_ook_laser(t, f_target)
tau_sweep_ns = np.logspace(0, 2, 30)
fund_amps, mod_depths, L_k_nH = [], [], []
for tau_ns in tau_sweep_ns:
    v_out = simulate_transducer(t, p_opt_16m, 0.5e-9, tau_ns * 1e-9)
    amp, depth = get_fundamental_amp(v_out, fs, f_target)
    fund_amps.append(amp); mod_depths.append(depth)
    L_k_nH.append((tau_ns * 1e-9 * R_load) * 1e9)

P_peak_uW = np.logspace(-3, 2, 100)
P_avg_uW = P_peak_uW * 0.5

fig, axes = plt.subplots(1, 3, figsize=(16, 4.8), dpi=300)
fig.suptitle("Sub-K 16 MHz OOK Material Sweep, Kinetic Inductance & Thermal Load", fontsize=13, fontweight='bold')

ax = axes[0]
ax.semilogx(tau_sweep_ns, np.array(mod_depths)*100, 'tab:blue', lw=2.2, label='Peak-to-Trough Swing')
ax.axhline(80, color='tab:green', ls='--', alpha=0.8, label='80% Swing Target')
ax.axvline(10, color='tab:gray', ls=':', alpha=0.8, label='NbN Ref (10 ns)')
ax.set_title("16 MHz Modulation Depth vs. τ_reset"); ax.set_xlabel("Recovery Time τ_reset (ns)"); ax.set_ylabel("Modulation Depth (%)")
ax.set_ylim(0, 105); ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8)

ax = axes[1]
l1, = ax.semilogx(tau_sweep_ns, fund_amps, 'tab:purple', lw=2.2, label='16 MHz FFT Amp (left)')
ax.set_title("FFT Amplitude & 50-Ω Kinetic Inductance"); ax.set_xlabel("Recovery Time τ_reset (ns)")
ax.set_ylabel("16 MHz AC Amplitude (a.u.)", color='tab:purple'); ax.grid(True, which='both', alpha=0.3)
ax2 = ax.twinx()
l2, = ax2.loglog(tau_sweep_ns, L_k_nH, 'tab:orange', lw=2.0, ls='--', label='Max L_k (right)')
ax2.set_ylabel("Max Kinetic Inductance L_k (nH)", color='tab:orange')
ax.legend([l1, l2], [l1.get_label(), l2.get_label()], loc='center left', fontsize=8)

ax = axes[2]
ax.loglog(P_peak_uW, P_avg_uW, 'tab:red', lw=2.2, label='Avg Heat Load (50% OOK)')
ax.axhline(1.0, color='tab:blue', ls='--', label='100 mK Channel Limit (~1 µW)')
ax.axhline(100.0, color='tab:green', ls='--', label='1 K Stage Limit (~100 µW)')
ax.set_title("Sub-K Photonic Thermal Load"); ax.set_xlabel("Peak Laser Power in Duct (µW)"); ax.set_ylabel("Average Heat Load at Transducer (µW)")
ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig("docs/assets/fig2_tau_lk_thermal_sweep.png", dpi=300, bbox_inches='tight')
plt.close()
