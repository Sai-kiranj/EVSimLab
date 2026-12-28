# EVSimLab - Coulomb Counting SOC Demonstration
battery_voltage = 350
battery_capacity_ah = 50
initial_soc = 100
current_a = 20
time_hours = 1

used_capacity_ah = current_a * time_hours
remaining_soc = max(0, initial_soc - used_capacity_ah / battery_capacity_ah * 100)
remaining_energy_kwh = battery_voltage * battery_capacity_ah * remaining_soc / 100 / 1000

print("========== EVSIMLAB BMS ==========")
print(f"Battery Voltage: {battery_voltage} V")
print(f"Battery Current: {current_a} A")
print(f"Temperature: 30 °C")
print(f"Remaining SOC: {remaining_soc:.1f} %")
print(f"Remaining Energy: {remaining_energy_kwh:.1f} kWh")
print("==================================")
