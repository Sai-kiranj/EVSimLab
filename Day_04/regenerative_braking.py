# EVSimLab - Simplified Regenerative Braking
import math
import matplotlib.pyplot as plt

motor_rpm = 3000
max_regen_torque_nm = 100
regen_efficiency = 0.85
battery_voltage = 350
max_regen_power_w = 20000
braking_time_s = 10
brake_inputs = [0, 25, 50, 75, 100]
powers_kw, energies_wh = [], []
omega = 2 * math.pi * motor_rpm / 60

print("========== EV REGENERATIVE BRAKING ==========")
for brake in brake_inputs:
    torque = max_regen_torque_nm * brake / 100
    electrical_power = min(torque * omega * regen_efficiency, max_regen_power_w)
    charging_current = electrical_power / battery_voltage
    energy_wh = electrical_power * braking_time_s / 3600
    powers_kw.append(electrical_power / 1000)
    energies_wh.append(energy_wh)
    print(f"Brake: {brake:3d}% | Regen torque: {torque:6.1f} Nm | Power: {electrical_power/1000:6.2f} kW | Charge current: {charging_current:6.2f} A | Energy: {energy_wh:6.2f} Wh")
print("=============================================")

plt.plot(brake_inputs, powers_kw, marker="o")
plt.xlabel("Brake input (%)"); plt.ylabel("Recovered electrical power (kW)")
plt.title("Regenerative Braking Power"); plt.grid(True); plt.tight_layout(); plt.show()
plt.plot(brake_inputs, energies_wh, marker="o")
plt.xlabel("Brake input (%)"); plt.ylabel("Recovered energy (Wh)")
plt.title("Energy Recovered During 10 s"); plt.grid(True); plt.tight_layout(); plt.show()
