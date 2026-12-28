# EVSimLab - Basic EV Battery and Range Model
battery_voltage = 350
battery_capacity_ah = 50
consumption_wh_per_km = 150

battery_energy_wh = battery_voltage * battery_capacity_ah
battery_energy_kwh = battery_energy_wh / 1000
estimated_range_km = battery_energy_wh / consumption_wh_per_km

print("========== EV BASIC MODEL ==========")
print(f"Battery energy: {battery_energy_kwh:.2f} kWh")
print(f"Assumed consumption: {consumption_wh_per_km} Wh/km")
print(f"Estimated range: {estimated_range_km:.2f} km")
print("====================================")
