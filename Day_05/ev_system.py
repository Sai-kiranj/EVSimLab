# EVSimLab - Integrated, simplified longitudinal EV energy model
import math

# Assumed vehicle and road parameters
mass_kg, speed_kmh, wheel_radius_m = 1200, 50, 0.30
gear_ratio, gear_efficiency = 9, 0.95
crr, rho, cd, frontal_area, gravity = 0.01, 1.225, 0.30, 2.2, 9.81
motor_efficiency = 0.90

# Battery assumptions
battery_voltage_v, battery_capacity_ah = 350, 50
initial_soc_pct, battery_temperature_c = 60, 30
max_voltage_v, min_voltage_v, max_temperature_c = 420, 280, 45

# Constant-speed driving over 10 minutes (illustrative)
speed_ms = speed_kmh / 3.6
rolling_n = mass_kg * gravity * crr
drag_n = 0.5 * rho * cd * frontal_area * speed_ms**2
resistance_n = rolling_n + drag_n
wheel_power_w = resistance_n * speed_ms
battery_power_w = wheel_power_w / (gear_efficiency * motor_efficiency)
motor_rpm = speed_ms / (2 * math.pi * wheel_radius_m) * 60 * gear_ratio
motor_torque_nm = wheel_power_w / (2 * math.pi * motor_rpm / 60) * gear_ratio / (gear_efficiency * motor_efficiency)
drive_time_h = 10 / 60
energy_used_wh = battery_power_w * drive_time_h
nominal_battery_wh = battery_voltage_v * battery_capacity_ah
soc_used_pct = energy_used_wh / nominal_battery_wh * 100
soc_after_drive = max(0, initial_soc_pct - soc_used_pct)

# Separate 10-second regenerative event, with power and current constraints
regen_rpm, regen_torque_nm, regen_efficiency = 3000, 100, 0.85
max_regen_power_w, max_charge_current_a = 20000, 60
regen_mechanical_w = regen_torque_nm * (2 * math.pi * regen_rpm / 60)
regen_electrical_w = min(regen_mechanical_w * regen_efficiency, max_regen_power_w)
charge_current_a = min(regen_electrical_w / battery_voltage_v, max_charge_current_a)
regen_energy_wh = battery_voltage_v * charge_current_a * 10 / 3600
soc_recovered_pct = regen_energy_wh / nominal_battery_wh * 100
final_soc_pct = min(100, soc_after_drive + soc_recovered_pct)

faults = []
if battery_voltage_v > max_voltage_v: faults.append("OVERVOLTAGE")
if battery_voltage_v < min_voltage_v: faults.append("UNDERVOLTAGE")
if battery_temperature_c > max_temperature_c: faults.append("OVERTEMPERATURE")

print("\n========== EVSIMLAB INTEGRATED EV SYSTEM ==========")
print("\n--- VEHICLE DYNAMICS ---")
print(f"Vehicle speed: {speed_kmh} km/h")
print(f"Rolling resistance: {rolling_n:.2f} N")
print(f"Air drag: {drag_n:.2f} N")
print(f"Total resistance: {resistance_n:.2f} N")
print(f"Wheel power: {wheel_power_w/1000:.2f} kW")
print("\n--- MOTOR PERFORMANCE ---")
print(f"Motor RPM: {motor_rpm:.2f}")
print(f"Motor torque required (power-based): {motor_torque_nm:.2f} Nm")
print(f"Battery-side power required: {battery_power_w/1000:.2f} kW")
print("\n--- BATTERY MANAGEMENT ---")
print(f"Battery voltage: {battery_voltage_v} V")
print(f"Battery current: {battery_power_w/battery_voltage_v:.2f} A")
print(f"Battery temperature: {battery_temperature_c} C")
print(f"Initial SOC: {initial_soc_pct:.2f}%")
print(f"SOC after driving: {soc_after_drive:.3f}%")
print("\n--- REGENERATIVE BRAKING ---")
print(f"Recovered power: {regen_electrical_w/1000:.2f} kW")
print(f"Charging current: {charge_current_a:.2f} A")
print(f"Recovered energy: {regen_energy_wh:.2f} Wh")
print(f"SOC recovered: {soc_recovered_pct:.3f}%")
print("\n--- FINAL BATTERY STATUS ---")
print(f"Final SOC: {final_soc_pct:.3f}%")
print("Battery status:", "FAULT DETECTED" if faults else "NORMAL")
for fault in faults: print("WARNING:", fault)
print("\nNote: constant-speed, simplified model; regen is a separate idealized event.")
print("===================================================")
