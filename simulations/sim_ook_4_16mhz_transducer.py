import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 2e9
t_end = 1.5e-6
t = np.arange(0, t_end, 1/fs)
f_low, f_high = 4e6, 16e6

def make_ook_laser(t_arr, freq):
    sq = 0.5 * (signal.square(2 * np.pi * freq * t_arr, duty=0.5) + 1.0)
    tau_mod = 2e-9
    b, a = signal.butter(1, 1 / (2 * np.pi * tau_mod * (fs / 2)), btype='low')
    return np.clip(signal.lfilter(b, a, sq), 0, 1)

def simulate_transducer(t_arr, p_opt, tau_rise, tau_fall, gain=1.0, noise_std=0.02):
    dt = t_arr[1] - t_arr[0]
    v_out = np.zeros_like(t_arr)
    for i in range(1, len(t_arr)):
        target = gain * p_opt[i]
        tau = tau_rise if target > v_out[i-1] else tau_fall
        v_out[i] = v_out[i-1] + ((target - v_out[i-1]) / tau) * dt
    rng = np.random.default_rng(42)
    return v_out + rng.normal(0, noise_std, size=len(t_arr))

def get_fft(sig, fs_hz):
    N = len(sig)
    win = np.hanning(N)
    yf = np.abs(np.fft.rfft((sig - np.mean(sig)) * win)) / (N / 2)
    xf = np.fft.rfftfreq(N, 1 / fs_hz) / 1e6
    return xf, yf

p_opt_4m  = make_ook_laser(t, f_low)
p_opt_16m = make_ook_laser(t, f_high)

v_snspd_4m  = simulate_transducer(t, p_opt_4m,  0.5e-9, 10e-9, 1.0, 0.02)
v_snspd_16m = simulate_transducer(t, p_opt_16m, 0.5e-9, 10e-9, 1.0, 0.02)
v_tes_4m    = simulate_transducer(t, p_opt_4m,  20e-9, 2000e-9, 1.0, 0.01)
v_tes_16m   = simulate_transducer(t, p_opt_16m, 20e-9, 2000e-9, 1.0, 0.01)

fig, axes = plt.subplots(2, 2, figsize=(14, 9), dpi=300)
fig.suptitle("Sub-K Photonic OOK Transduction: 4 MHz vs. 16 MHz (Fast SNSPD vs. Slow TES)", fontsize=14, fontweight='bold')

ax = axes[0, 0]
ax.plot(t*1e9, p_opt_4m, 'k--', alpha=0.5, label='Laser OOK Envelope (4 MHz)')
ax.plot(t*1e9, v_snspd_4m, 'tab:blue', lw=1.8, label='NbN SNSPD (τ_reset = 10 ns)')
ax.plot(t*1e9, v_tes_4m, 'tab:red', lw=1.8, label='Ti/Au TES (τ_th = 2 µs)')
ax.set_title("Time Domain — 4 MHz OOK"); ax.set_xlabel("Time (ns)"); ax.set_ylabel("Normalized Signal (a.u.)")
ax.set_xlim(0, 1000); ax.grid(True, alpha=0.3); ax.legend(loc='upper right', fontsize=8)

ax = axes[0, 1]
ax.plot(t*1e9, p_opt_16m, 'k--', alpha=0.5, label='Laser OOK Envelope (16 MHz)')
ax.plot(t*1e9, v_snspd_16m, 'tab:blue', lw=1.8, label='NbN SNSPD (τ_reset = 10 ns)')
ax.plot(t*1e9, v_tes_16m, 'tab:red', lw=1.8, label='Ti/Au TES (τ_th = 2 µs)')
ax.set_title("Time Domain — 16 MHz OOK"); ax.set_xlabel("Time (ns)")
ax.set_xlim(0, 400); ax.grid(True, alpha=0.3); ax.legend(loc='upper right', fontsize=8)

xf, yf_s4 = get_fft(v_snspd_4m, fs); _, yf_t4 = get_fft(v_tes_4m, fs)
ax = axes[1, 0]
ax.plot(xf, yf_s4, 'tab:blue', lw=1.8, label='NbN SNSPD Spectrum')
ax.plot(xf, yf_t4, 'tab:red', lw=1.8, label='Ti/Au TES Spectrum')
ax.set_title("Recovered Electrical Spectrum — 4 MHz OOK"); ax.set_xlabel("Frequency (MHz)"); ax.set_ylabel("AC Amplitude (a.u.)")
ax.set_xlim(0, 50); ax.grid(True, alpha=0.3); ax.legend(fontsize=8)

xf, yf_s16 = get_fft(v_snspd_16m, fs); _, yf_t16 = get_fft(v_tes_16m, fs)
ax = axes[1, 1]
ax.plot(xf, yf_s16, 'tab:blue', lw=1.8, label='NbN SNSPD Spectrum')
ax.plot(xf, yf_t16, 'tab:red', lw=1.8, label='Ti/Au TES Spectrum')
ax.set_title("Recovered Electrical Spectrum — 16 MHz OOK"); ax.set_xlabel("Frequency (MHz)")
ax.set_xlim(0, 50); ax.grid(True, alpha=0.3); ax.legend(fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig("docs/assets/fig1_ook_4_16mhz_snspd_vs_tes.png", dpi=300, bbox_inches='tight')
plt.close()
