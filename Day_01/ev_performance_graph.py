# EVSimLab - Speed vs Battery Power
import numpy as np
import matplotlib.pyplot as plt

mass, crr, rho, cd, area, efficiency, g = 1200, 0.01, 1.225, 0.30, 2.2, 0.90, 9.81
speed_kmh = np.linspace(10, 150, 100)
speed_ms = speed_kmh / 3.6
rolling = mass * g * crr
drag = 0.5 * rho * cd * area * speed_ms**2
battery_power_kw = (rolling + drag) * speed_ms / efficiency / 1000

plt.plot(speed_kmh, battery_power_kw)
plt.xlabel("Vehicle speed (km/h)")
plt.ylabel("Estimated battery power (kW)")
plt.title("EVSimLab: Speed vs Battery Power")
plt.grid(True)
plt.tight_layout()
plt.show()
