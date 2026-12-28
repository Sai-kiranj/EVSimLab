# EVSimLab - Integrated BMS: SOC, Energy and Threshold Fault Checks
import matplotlib.pyplot as plt

voltage_v, capacity_ah = 350, 50
initial_soc, current_a, duration_h = 100, 20, 1
temperature_c = 30
limits = {"max_voltage": 420, "min_voltage": 280, "max_temp": 45, "max_current": 100}

used_ah = current_a * duration_h
soc = max(0, min(100, initial_soc - used_ah / capacity_ah * 100))
energy_kwh = voltage_v * capacity_ah * soc / 100 / 1000
faults = []
if voltage_v > limits["max_voltage"]: faults.append("OVERVOLTAGE")
if voltage_v < limits["min_voltage"]: faults.append("UNDERVOLTAGE")
if temperature_c > limits["max_temp"]: faults.append("OVERTEMPERATURE")
if abs(current_a) > limits["max_current"]: faults.append("OVERCURRENT")

print("========== EVSIMLAB INTEGRATED BMS ==========")
print(f"Voltage: {voltage_v} V | Current: {current_a} A | Temperature: {temperature_c} °C")
print(f"Remaining SOC: {soc:.2f}%")
print(f"Remaining energy (nominal estimate): {energy_kwh:.2f} kWh")
print("Battery status:", "FAULT DETECTED" if faults else "NORMAL")
for fault in faults: print("WARNING:", fault)
print("=============================================")

plt.bar(["Remaining SOC"], [soc])
plt.ylim(0, 100)
plt.ylabel("SOC (%)")
plt.title("EV Battery State of Charge")
plt.grid(axis="y")
plt.tight_layout()
plt.show()
