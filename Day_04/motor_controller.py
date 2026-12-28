# EVSimLab - Illustrative Accelerator-to-Torque Command
import math
import matplotlib.pyplot as plt

max_torque_nm = 200
max_rpm = 6000
max_power_w = 50000
accelerator_inputs = [0, 25, 50, 75, 100]
torques, powers_kw = [], []

print("========== EV MOTOR CONTROLLER ==========")
for accelerator in accelerator_inputs:
    torque = max_torque_nm * accelerator / 100
    rpm = max_rpm * accelerator / 100
    mechanical_power = torque * (2 * math.pi * rpm / 60)
    power = min(mechanical_power, max_power_w)
    torques.append(torque)
    powers_kw.append(power / 1000)
    print(f"Accelerator: {accelerator:3d}% | RPM: {rpm:7.1f} | Torque command: {torque:6.1f} Nm | Power: {power/1000:6.2f} kW")
print("==========================================")

plt.plot(accelerator_inputs, torques, marker="o")
plt.xlabel("Accelerator input (%)"); plt.ylabel("Torque command (Nm)")
plt.title("Illustrative EV Torque Command"); plt.grid(True); plt.tight_layout(); plt.show()
plt.plot(accelerator_inputs, powers_kw, marker="o")
plt.xlabel("Accelerator input (%)"); plt.ylabel("Power (kW)")
plt.title("Illustrative Motor Power"); plt.grid(True); plt.tight_layout(); plt.show()
