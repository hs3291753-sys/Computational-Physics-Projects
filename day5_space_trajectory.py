import numpy as np
import matplotlib.pyplot as plt
#---Earth & roket constunts---
R_earth = 6371000.0  # Radius of the Earth (in meters)
g0 = 9.81            # Gravity at the Earth's surface (m/s^2)
k0 = 0.005           # Air resistance coefficient at the surface
v0 = 150.0           # Initial velocity of the rocket (increased to reach higher altitudes)
angle = 60.0         # Launch angle in degrees
theta = np.radians(angle) # Convert the launch angle to radians for calculation
# initial velocity components
vx = v0 * np.cos(theta)
vy = v0 * np.sin(theta)
# Initial position of the rocket on the ground (X=0, Y=0)
x, y = 0.0, 0.0
# Lists to store data points for visualization
x_points = [x]
y_points = [y]
dt = 0.01 # time step
#---step 2: simulation loop (with variable gravity and density)---
while y >=0:
    # 1. Formula for gravity changing with altitude (Inverse Square Law)
    g = g0 * (R_earth / (R_earth + y))**2
    
    # 2. Air density thinning out with altitude (Exponential Decay)
    # As the altitude (y) increases, the air resistance coefficient (k) decreases
    k = k0 * np.exp(-y / 8500.0) 
    
    # Total speed of the rocket
    v = np.sqrt(vx**2 + vy**2)
    
    # New acceleration calculations including altitude-based gravity and drag
    ax = -k * v * vx
    ay = -g - (k * v * vy)
    # Update velocity and position using Euler's Method
    vx = vx + ax * dt
    vy = vy + ay * dt
    x = x + vx * dt
    y = y + vy * dt
    
    # Save the updated coordinates to our tracking lists
    x_points.append(x)
    y_points.append(y)
    # --- STEP 3: VISUALIZATION ---
# --- STEP 4: VISUALIZATION ---
plt.figure(figsize=(8, 5))
plt.plot(x_points, y_points, color='darkblue', linewidth=2, label='Variable G & Drag')
plt.title("Advanced Aerospace Simulation: Variable Gravity & Drag", fontsize=14, fontweight='bold')
plt.xlabel("Horizontal Distance (Meters)")
plt.ylabel("Vertical Height (Meters)")
plt.grid(True, linestyle='--')
plt.legend()
plt.show()
