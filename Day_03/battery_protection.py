# EVSimLab - Threshold-Based Battery Protection Demo
battery_voltage = 350
battery_temperature = 30
battery_current = 20

max_voltage, min_voltage = 420, 280
max_temperature, max_current = 45, 100

print("========== EV BATTERY PROTECTION SYSTEM ==========")
print(f"Battery Voltage: {battery_voltage} V")
print(f"Battery Temperature: {battery_temperature} °C")
print(f"Battery Current: {battery_current} A")

faults = []
if battery_voltage > max_voltage: faults.append("OVERVOLTAGE")
elif battery_voltage < min_voltage: faults.append("UNDERVOLTAGE")
if battery_temperature > max_temperature: faults.append("OVERTEMPERATURE")
if abs(battery_current) > max_current: faults.append("OVERCURRENT")

if faults:
    for fault in faults: print("WARNING:", fault)
else:
    print("Voltage Status: NORMAL")
    print("Temperature Status: NORMAL")
    print("Current Status: NORMAL")
print("===================================================")
