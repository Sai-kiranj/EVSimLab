# EVSimLab - Motor-to-Wheel Powertrain
import math
motor_torque = 200
motor_rpm = 3000
gear_ratio = 9
gear_efficiency = 0.95
wheel_radius = 0.30
vehicle_mass = 1200

wheel_torque = motor_torque * gear_ratio * gear_efficiency
wheel_rpm = motor_rpm / gear_ratio
speed_ms = 2 * math.pi * wheel_radius * wheel_rpm / 60
tractive_force = wheel_torque / wheel_radius
ideal_acceleration = tractive_force / vehicle_mass

print("========== POWERTRAIN SIMULATION ==========")
print(f"Wheel torque: {wheel_torque:.2f} Nm")
print(f"Wheel RPM: {wheel_rpm:.2f}")
print(f"Vehicle speed: {speed_ms*3.6:.2f} km/h")
print(f"Tractive force: {tractive_force:.2f} N")
print(f"Ideal acceleration: {ideal_acceleration:.2f} m/s^2")
print("===========================================")
