# EVSimLab - Summary Performance Dashboard
import matplotlib.pyplot as plt

# Illustrative outputs from the integrated reference scenario
rolling_n, drag_n = 117.72, 77.98
motor_power_kw, motor_torque_nm = 3.18, 6.87
initial_soc, after_drive_soc, final_soc = 60.0, 56.972, 57.290
regen_power_kw, regen_energy_wh = 20.0, 55.56

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].bar(["Rolling", "Aerodynamic"], [rolling_n, drag_n])
axes[0, 0].set(title="Road Load Components", ylabel="Force (N)")
axes[0, 1].bar(["Power (kW)", "Torque (Nm)"], [motor_power_kw, motor_torque_nm])
axes[0, 1].set(title="Motor Operating Point", ylabel="Value (different units)")
axes[1, 0].bar(["Initial", "After drive", "After regen"], [initial_soc, after_drive_soc, final_soc])
axes[1, 0].set(title="Battery State of Charge", ylabel="SOC (%)", ylim=(0, 100))
axes[1, 1].bar(["Power (kW)", "Energy (Wh)"], [regen_power_kw, regen_energy_wh])
axes[1, 1].set(title="Regenerative Braking", ylabel="Value (different units)")
for ax in axes.flat: ax.grid(axis="y", alpha=0.3)
fig.suptitle("EVSimLab - Electric Vehicle Performance Summary")
plt.tight_layout()
plt.show()
