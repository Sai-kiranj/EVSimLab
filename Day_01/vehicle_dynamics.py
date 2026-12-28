# EVSimLab - Vehicle Dynamics
mass = 1200
speeds_kmh = [50, 100]
crr, rho, cd, area, efficiency, g = 0.01, 1.225, 0.30, 2.2, 0.90, 9.81

rolling_force = mass * g * crr
print("========== VEHICLE DYNAMICS ==========")
for speed_kmh in speeds_kmh:
    speed_ms = speed_kmh / 3.6
    drag_force = 0.5 * rho * cd * area * speed_ms**2
    total_force = rolling_force + drag_force
    wheel_power = total_force * speed_ms
    battery_power = wheel_power / efficiency
    print(f"\nSpeed: {speed_kmh} km/h")
    print(f"Rolling resistance: {rolling_force:.2f} N")
    print(f"Aerodynamic drag: {drag_force:.2f} N")
    print(f"Total resistance: {total_force:.2f} N")
    print(f"Wheel power: {wheel_power/1000:.3f} kW")
    print(f"Battery power: {battery_power/1000:.3f} kW")
print("======================================")
