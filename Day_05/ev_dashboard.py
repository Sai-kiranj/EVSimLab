"""EVSimLab integrated EV performance dashboard.

Run from the repository root:
    python Day_05/ev_dashboard.py

The values below reproduce the documented illustrative reference scenario.
This is an educational model, not validated automotive control software.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Reference scenario outputs
vehicle_speed_kmh = 50.0
rolling_resistance_n = 117.72
aerodynamic_drag_n = 77.98
total_resistance_n = 195.70
wheel_power_kw = 2.72

motor_rpm = 3978.87
motor_torque_nm = 6.87
motor_power_kw = 3.18

initial_soc = 60.000
after_drive_soc = 56.972
after_regen_soc = 57.290

regen_power_kw = 20.0
regen_current_a = 57.14
regen_energy_wh = 55.56
regen_soc_gain = 0.317

# Dark dashboard styling
plt.rcParams.update({
    "figure.facecolor": "#101827",
    "axes.facecolor": "#172337",
    "axes.edgecolor": "#34445d",
    "axes.labelcolor": "#dce6f2",
    "xtick.color": "#c6d2e1",
    "ytick.color": "#c6d2e1",
    "text.color": "#f3f6fb",
    "font.family": "DejaVu Sans",
})

fig, axes = plt.subplots(2, 2, figsize=(13, 8.2))
fig.patch.set_facecolor("#101827")
fig.suptitle(
    "EVSimLab  |  INTEGRATED EV SYSTEM",
    fontsize=19, fontweight="bold", color="#f3f6fb", y=0.97
)

def style_panel(ax, title):
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold", pad=12)
    ax.grid(axis="y", linestyle="--", alpha=0.18)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_color("#34445d")

# 1. Vehicle dynamics
ax = axes[0, 0]
style_panel(ax, "01  VEHICLE DYNAMICS")
labels = ["Rolling resistance", "Aerodynamic drag", "Total resistance"]
values = [rolling_resistance_n, aerodynamic_drag_n, total_resistance_n]
bars = ax.barh(labels, values)
ax.invert_yaxis()
ax.set_xlabel("Force (N)")
ax.set_xlim(0, 225)
for bar, value in zip(bars, values):
    ax.text(value + 4, bar.get_y() + bar.get_height() / 2,
            f"{value:.2f} N", va="center", fontsize=9)
ax.text(0.98, 0.05,
        f"Speed: {vehicle_speed_kmh:.0f} km/h   |   Wheel power: {wheel_power_kw:.2f} kW",
        transform=ax.transAxes, ha="right", fontsize=8, color="#a9bdd5")

# 2. Motor operating point
ax = axes[0, 1]
style_panel(ax, "02  MOTOR OPERATING POINT")
ax.scatter([motor_rpm], [motor_torque_nm], s=150, marker="o", zorder=3)
ax.annotate(
    f"{motor_rpm:,.0f} RPM\n{motor_torque_nm:.2f} Nm",
    (motor_rpm, motor_torque_nm),
    xytext=(12, 14), textcoords="offset points", fontsize=10,
)
ax.set_xlabel("Motor speed (RPM)")
ax.set_ylabel("Motor torque (Nm)")
ax.set_xlim(0, 5000)
ax.set_ylim(0, 10)
ax.text(0.04, 0.92, f"Motor / battery-side power: {motor_power_kw:.2f} kW",
        transform=ax.transAxes, fontsize=9, color="#a9bdd5", va="top")

# 3. Battery state of charge
ax = axes[1, 0]
style_panel(ax, "03  BATTERY STATE OF CHARGE")
stages = ["Initial", "After drive", "After regen"]
soc_values = [initial_soc, after_drive_soc, after_regen_soc]
ax.plot(stages, soc_values, marker="o", markersize=8, linewidth=2.5)
ax.set_ylabel("State of charge (%)")
ax.set_ylim(0, 100)
for x, value in enumerate(soc_values):
    ax.annotate(f"{value:.3f}%", (x, value), xytext=(0, 10),
                textcoords="offset points", ha="center", fontsize=9)
ax.text(0.98, 0.06, "BMS status: NORMAL",
        transform=ax.transAxes, ha="right", fontsize=9, color="#a9bdd5")

# 4. Regenerative braking summary
ax = axes[1, 1]
style_panel(ax, "04  REGENERATIVE BRAKING")
ax.axis("off")
metrics = [
    ("Recovered power", f"{regen_power_kw:.2f} kW"),
    ("Charging current", f"{regen_current_a:.2f} A"),
    ("Recovered energy", f"{regen_energy_wh:.2f} Wh"),
    ("SOC improvement", f"+{regen_soc_gain:.3f}%"),
]
for index, (label, value) in enumerate(metrics):
    y = 0.78 - index * 0.19
    ax.text(0.06, y, label, transform=ax.transAxes,
            fontsize=10, color="#a9bdd5", va="center")
    ax.text(0.94, y, value, transform=ax.transAxes,
            fontsize=13, fontweight="bold", ha="right", va="center")
    if index < len(metrics) - 1:
        ax.plot([0.05, 0.95], [y - 0.09, y - 0.09],
                transform=ax.transAxes, color="#34445d", linewidth=0.8)

fig.text(
    0.5, 0.025,
    "EDUCATIONAL SIMULATION  •  Simplified assumptions  •  Not validated automotive/BMS software",
    ha="center", fontsize=8, color="#9aabc0"
)
plt.tight_layout(rect=[0.035, 0.06, 0.98, 0.93])

# Save a reproducible dashboard image alongside the GitHub SVG visual.
output_path = Path(__file__).resolve().parents[1] / "images" / "ev-dashboard.png"
output_path.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output_path, dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor())
print(f"Dashboard image saved to: {output_path}")

plt.show()
