import numpy as np
import matplotlib.pyplot as plt

# =========================================================================
# Open-Source 3D Electro-Thermal FVM Unit-Cell Model: NbN nTron on Si
# Geometry: Quarter-symmetry 3D choke (100 nm x 200 nm x 5 nm) on Si slab
# Physics:  3D heat diffusion + T^3 Kapitza interface + NbN R(T) transition
# =========================================================================

# 3D Spatial Grid (quarter-symmetry: x in [0, 1.0 um], y in [0, 1.0 um], z in [0, 0.5 um])
nx, ny, nz = 21, 21, 8
Lx, Ly, Lz = 1.0e-6, 1.0e-6, 0.5e-6  # meters
dx, dy, dz = Lx / (nx - 1), Ly / (ny - 1), Lz / (nz - 1)

x_um = np.linspace(0, Lx * 1e6, nx)
y_um = np.linspace(0, Ly * 1e6, ny)

# Bath & NbN film parameters
T_bath = 0.100          # 100 mK stage
T_c    = 10.0           # NbN critical temperature (K)
dT_w   = 0.35           # Transition width (K)
R_n    = 5000.0         # Normal-state choke resistance (Ohms)
d_film = 5e-9           # 5 nm NbN thickness

# Silicon substrate & NbN film thermal properties
k_si   = 2.0            # W/(m*K) effective phonon conductivity in thin slab
C_si   = 5.0e3          # J/(m^3*K) effective volumetric heat capacity
C_nbn  = 2.0e4          # J/(m^3*K)
k_nbn  = 0.5            # W/(m*K)

# Choke footprint mask on top surface (z = 0): 0.10 um x 0.20 um quarter-cell
X, Y = np.meshgrid(np.linspace(0, Lx, nx), np.linspace(0, Ly, ny), indexing='ij')
choke_mask = (X <= 0.10e-6) & (Y <= 0.20e-6)
choke_area = np.sum(choke_mask) * dx * dy

# 3D Temperature array for Si substrate (nx, ny, nz) and 2D NbN film (nx, ny)
T_si  = np.full((nx, ny, nz), T_bath)
T_nbn = np.full((nx, ny), T_bath)
T_map_peak = T_nbn.copy()

# Numerically stable timestep for explicit 3D FVM + stiff T^3 Kapitza coupling
dt = 0.5e-12            # 0.5 ps timestep
t_end_ns = 35.0
n_steps = int((t_end_ns * 1e-9) / dt)
save_every = 100

t_log, T_peak_log, R_log, T_sub_log = [], [], [], []
I_bias = 20e-6
max_T_seen = T_bath

for step in range(n_steps):
    t_ns = step * dt * 1e9

    # Drive current envelope: 1 ns gate trigger (t = 1..2 ns) then shunt decay
    if 1.0 <= t_ns < 2.0:
        I_choke = I_bias * 2.5
    elif 2.0 <= t_ns < 6.0:
        I_choke = I_bias * 0.25
    else:
        I_choke = I_bias

    # Temperature-dependent local NbN resistance
    frac_n = 0.5 * (1.0 + np.tanh((T_nbn - T_c) / dT_w))
    R_eff = R_n * np.mean(frac_n[choke_mask])

    # Local 3D Joule heating density inside the choke (W/m^3)
    Q_joule = np.zeros((nx, ny))
    P_tot = (I_choke ** 2) * (R_eff + (150.0 if 1.0 <= t_ns < 1.25 else 0.0))
    if choke_area > 0:
        Q_joule[choke_mask] = P_tot / (choke_area * d_film)

    # T^3 Kapitza boundary conductance with exact implicit-style relaxation limiter
    T_avg_int = np.clip(0.5 * (T_nbn + T_si[:, :, 0]), T_bath, 30.0)
    h_kapitza = 2.0e3 * (T_avg_int ** 3)  # W/(m^2*K)
    # Limit heat transfer per step so NbN and Si top layer cannot overshoot each other
    alpha_eff = h_kapitza * dt * (1.0 / (C_nbn * d_film) + 1.0 / (C_si * dz))
    dT_int = T_nbn - T_si[:, :, 0]
    q_int = h_kapitza * dT_int / (1.0 + alpha_eff)

    # 2D Lateral Laplacian on NbN film
    lap_nbn = (
        (np.roll(T_nbn, -1, axis=0) - 2*T_nbn + np.roll(T_nbn, 1, axis=0)) / dx**2 +
        (np.roll(T_nbn, -1, axis=1) - 2*T_nbn + np.roll(T_nbn, 1, axis=1)) / dy**2
    )
    lap_nbn[0, :] = lap_nbn[1, :]; lap_nbn[-1, :] = 0.0
    lap_nbn[:, 0] = lap_nbn[:, 1]; lap_nbn[:, -1] = 0.0

    # Update NbN film temperature
    dT_nbn = ((k_nbn * lap_nbn + Q_joule - q_int / d_film) / C_nbn) * dt
    T_nbn = np.clip(T_nbn + dT_nbn, T_bath, 30.0)
    T_nbn[-1, :] = T_bath; T_nbn[:, -1] = T_bath  # Far-field bath BC

    # 3D Diffusion inside Si substrate slab
    lap_si = (
        (np.roll(T_si, -1, axis=0) - 2*T_si + np.roll(T_si, 1, axis=0)) / dx**2 +
        (np.roll(T_si, -1, axis=1) - 2*T_si + np.roll(T_si, 1, axis=1)) / dy**2 +
        (np.roll(T_si, -1, axis=2) - 2*T_si + np.roll(T_si, 1, axis=2)) / dz**2
    )
    flux_top = np.zeros_like(T_si)
    flux_top[:, :, 0] = q_int / dz
    T_si = np.clip(T_si + ((k_si * lap_si + flux_top) / C_si) * dt, T_bath, 30.0)
    # Outer & bottom bath boundary conditions (100 mK)
    T_si[-1, :, :] = T_bath; T_si[:, -1, :] = T_bath; T_si[:, :, -1] = T_bath
    T_si[0, :, :] = T_si[1, :, :]; T_si[:, 0, :] = T_si[:, 1, :]  # Symmetry planes

    curr_max = np.max(T_nbn)
    if curr_max > max_T_seen:
        max_T_seen = curr_max
        T_map_peak = T_nbn.copy()

    if step % save_every == 0:
        t_log.append(t_ns)
        T_peak_log.append(curr_max)
        R_log.append(R_eff / 1e3)
        T_sub_log.append(np.max(T_si[:, :, 0]))

t_log = np.array(t_log)
T_peak_log = np.array(T_peak_log)
R_log = np.array(R_log)
T_sub_log = np.array(T_sub_log)

# Save CSV results
np.savetxt(
    "docs/assets/fig8_3d_ntron_trace.csv",
    np.column_stack([t_log, T_peak_log, T_sub_log, R_log]),
    delimiter=",",
    header="time_ns,T_peak_nbn_K,T_si_surface_K,R_choke_kOhm",
    comments=""
)

# =========================================================================
# Plot 2-Panel 3D Verification Figure
# =========================================================================
fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.2), dpi=300)
fig.suptitle("Open-Source 3D Electro-Thermal Verification: NbN nTron on Si (T³ Kapitza Spreading)", fontsize=12.5, fontweight="bold")

# Panel 1: 2D Top-Surface Temperature Map at Peak
ax = axes[0]
im = ax.imshow(
    T_map_peak.T, origin="lower", extent=[0, 1.0, 0, 1.0],
    cmap="inferno", aspect="auto"
)
cbar = plt.colorbar(im, ax=ax)
cbar.set_label("NbN Surface Temp T (K)")
if np.max(T_map_peak) > T_c:
    ax.contour(x_um, y_um, T_map_peak.T, levels=[T_c], colors="cyan", linewidths=1.4, linestyles="--")
ax.set_title(f"3D Choke Top-Surface Temp Map @ Peak ({max_T_seen:.2f} K)")
ax.set_xlabel("x (µm, quarter-symmetry)")
ax.set_ylabel("y (µm, quarter-symmetry)")

# Panel 2: Recovery Curve (T_peak, Si substrate, & R_choke)
ax = axes[1]
l1, = ax.plot(t_log, T_peak_log, "tab:red", lw=2.2, label="3D NbN Peak Temp T (K, left)")
l2, = ax.plot(t_log, T_sub_log, "tab:orange", lw=1.8, ls="-.", label="Si Substrate Top T (K, left)")
ax.axhline(T_c, color="black", ls="--", lw=1.2, label=f"NbN T_c = {T_c:.1f} K")
ax.set_title("3D Hotspot Recovery & Resistance Switching (100 mK Bath)")
ax.set_xlabel("Time (ns)")
ax.set_ylabel("Temperature (K)", color="tab:red")
ax.set_xlim(0, t_end_ns)
ax.grid(True, alpha=0.3)

ax2 = ax.twinx()
l3, = ax2.plot(t_log, R_log, "tab:blue", ls="--", lw=1.8, label="Choke Resistance R (kΩ, right)")
ax2.set_ylabel("Choke Resistance (kΩ)", color="tab:blue")

lines = [l1, l2, l3]
ax.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig("docs/assets/fig8_3d_ntron_electrothermal.png", dpi=300, bbox_inches="tight")
plt.show()

print(f"3D Peak NbN Temp: {np.max(T_peak_log):.2f} K | Peak Si Top Temp: {np.max(T_sub_log):.2f} K")
print(f"Peak Choke Resistance: {np.max(R_log):.2f} kOhm | Temp @ t=30 ns: {T_peak_log[np.argmin(np.abs(t_log-30))]:.3f} K")
