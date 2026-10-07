import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: VARIABLES & CONSTANTS ---
GM = 1.0       # Gravitational constant times Sun's mass
x = 1.0        # Initial X position of the planet
y = 0.0        # Initial Y position of the planet
vx = 0.0       # Initial velocity in X direction
vy = 1.0       # Initial velocity in Y direction (Try changing this to 1.2 later!)
dt = 0.001     # Small time step

# Empty lists to store data points for plotting
x_points = []
y_points = []

# --- STEP 2: THE ORBIT LOOP (Euler-Cromer Method) ---
# Running the loop 10,000 times to complete the orbit simulation
for i in range(10000):
    # 1. Calculate the distance (r) from the Sun at (0,0)
    r = np.sqrt(x**2 + y**2)
    
    # 2. Calculate Gravitational Acceleration components
    ax = -GM * x / (r**3)
    ay = -GM * y / (r**3)
    
    # 3. Update Velocities
    vx = vx + ax * dt
    vy = vy + ay * dt
    
    # 4. Update Positions
    x = x + vx * dt
    y = y + vy * dt
    
    # 5. Save the updated positions into lists
    x_points.append(x)
    y_points.append(y)

# --- STEP 3: GRAPH VISUALIZATION ---
plt.figure(figsize=(7, 7))  # Perfectly square frame to see exact shape of orbit

# 1. Plot the trajectory path of the planet
plt.plot(x_points, y_points, color='blue', linewidth=2, label='Planet Orbit')

# 2. Draw the Sun at the center (0,0) as a big yellow dot
plt.scatter(0, 0, color='yellow', s=200, edgecolor='orange', zorder=5, label='Sun')

# Aesthetic styling for a professional research look
plt.title("Planetary Motion Simulation (Kepler's Law)", fontsize=14, fontweight='bold')
plt.xlabel("X Position (Astronomical Units)", fontsize=12)
plt.ylabel("Y Position (Astronomical Units)", fontsize=12)
plt.axhline(0, color='black', linewidth=0.5, linestyle='--')
plt.axvline(0, color='black', linewidth=0.5, linestyle='--')
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper right')
plt.axis('equal')  # Ensures a perfect circle doesn't look stretched like an oval

# Display the output window
plt.show() 