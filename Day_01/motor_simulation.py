# EVSimLab - Simplified Constant-Torque / Constant-Power Motor
import numpy as np
import matplotlib.pyplot as plt

max_power_w = 50000
max_torque_nm = 200
max_rpm = 6000
rpm = np.linspace(1, max_rpm, 300)
base_rpm = max_power_w / (max_torque_nm * 2 * np.pi / 60)
torque = np.minimum(max_torque_nm, max_power_w / (rpm * 2 * np.pi / 60))
power_kw = torque * rpm * 2 * np.pi / 60 / 1000

plt.plot(rpm, torque)
plt.xlabel("Motor speed (RPM)")
plt.ylabel("Torque (Nm)")
plt.title("Motor Torque vs RPM")
plt.grid(True)
plt.tight_layout()
plt.show()

plt.plot(rpm, power_kw)
plt.xlabel("Motor speed (RPM)")
plt.ylabel("Mechanical power (kW)")
plt.title("Motor Power vs RPM")
plt.grid(True)
plt.tight_layout()
plt.show()

print(f"Base speed: {base_rpm:.2f} RPM")
print(f"Torque at {max_rpm} RPM: {torque[-1]:.2f} Nm")
