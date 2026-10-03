import numpy as np
import matplotlib.pyplot as plt
3 #--- STEP1: PHYSICS INPUTS---
g = 9.81 # Acceleration due to gravity (m/s**2)
v0 = 50.0  # starting speed of rocket velocity in (m/s)
Angle = 30.0 # Projectile launch angle (degrees)
# cahnge angle in radiant ( phython uses radian for trigonometric functions)
theta = np.radians(Angle)
#---step2:  numpy magic (time generation)---
# total time of flight ( formula of time of light: t  = ( 2*v0*sin(theta))/t
t_flight = (2 * v0 * np.sin(theta)) / g
# # Dividing the total time of flight into 100 equal parts using NumPy
t = np.linspace(0, t_flight, 100)
#--- STEP 3: MATHEMATICAL MODELLING (X and Y Coordinates) ---
# Calculating the horizontal distance on the X-axis (x = v0 * cos(theta) * t)
x = v0 * np.cos(theta) * t
# Calculating the vertical height on the Y-axis
y = v0 * np.sin(theta) * t - 0.5 * g * (t ** 2)
# --- STEP 4: RESEARCH GRAPH VISUALIZATION ---
plt.figure(figsize=(8, 5))
plt.plot(x, y, color='purple', linewidth=2, label='Rocket Path')
# creating a professional graph like scientist
# Graph ko ek scientist ki tarah sajana
plt.title("Rocket Trajectory Modelling - Computational Physics", fontsize=14, fontweight='bold')gh
plt.xlabel("Horizontal Distance (Meters)", fontsize=12)
plt.ylabel("Vertical Height (Meters)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
#showing graph
plt.show()


