# EVSimLab - Gear Ratio Analysis
import math

motor_torque = 200       # Nm
motor_rpm = 6000         # RPM
gear_ratios = [7, 9, 12]
gear_efficiency = 0.95
wheel_radius = 0.30      # m
vehicle_mass = 1200      # kg

print("========== EV GEAR RATIO ANALYSIS ==========")
for gear_ratio in gear_ratios:
    wheel_torque = motor_torque * gear_ratio * gear_efficiency
    wheel_rpm = motor_rpm / gear_ratio
    speed_kmh = 2 * math.pi * wheel_radius * wheel_rpm * 60 / 1000
    tractive_force = wheel_torque / wheel_radius
    acceleration = tractive_force / vehicle_mass
    print(f"\nGear ratio: {gear_ratio}:1")
    print(f"Wheel torque: {wheel_torque:.2f} Nm")
    print(f"Wheel RPM: {wheel_rpm:.2f}")
    print(f"Theoretical speed: {speed_kmh:.2f} km/h")
    print(f"Tractive force: {tractive_force:.2f} N")
    print(f"Ideal acceleration: {acceleration:.2f} m/s^2")
print("\nNote: acceleration ignores road load and tyre traction limits.")
print("============================================")
