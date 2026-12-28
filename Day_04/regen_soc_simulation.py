# EVSimLab - Regenerative Braking and Battery SOC
import math

battery_voltage = 350
battery_capacity_ah = 50
initial_soc = 60
motor_rpm = 3000
regen_torque_nm = 100
regen_efficiency = 0.85
braking_time_s = 10
max_regen_power_w = 20000
max_charging_current_a = 60

omega = 2 * math.pi * motor_rpm / 60
mechanical_power_w = regen_torque_nm * omega
recovered_power_w = min(mechanical_power_w * regen_efficiency, max_regen_power_w)
charging_current_a = min(recovered_power_w / battery_voltage, max_charging_current_a)
energy_wh = battery_voltage * charging_current_a * braking_time_s / 3600
nominal_energy_wh = battery_voltage * battery_capacity_ah
soc_increase = energy_wh / nominal_energy_wh * 100
final_soc = min(100, initial_soc + soc_increase)

print("========== EV REGENERATIVE SOC SIMULATION ==========")
print(f"Initial Battery SOC: {initial_soc:.2f}%")
print(f"Motor RPM: {motor_rpm}")
print(f"Regenerative Torque: {regen_torque_nm} Nm")
print(f"Recovered Power: {recovered_power_w/1000:.2f} kW")
print(f"Charging Current: {charging_current_a:.2f} A")
print(f"Recovered Energy: {energy_wh:.2f} Wh")
print(f"SOC Increase: {soc_increase:.3f}%")
print(f"Final Battery SOC: {final_soc:.3f}%")
print("====================================================")
