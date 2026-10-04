import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: PHYSICS CONCEPTS AND INPUTS ---
g = 9.8           # Gravity (m/s^2)
v0 = 50.0         # Initial velocity of the rocket (m/s)
angle = 45.0      # Launch angle in degrees
k = 0.5         # Air resistance coefficient (Drag)

# --- STEP 2: INITIAL SETUP ---
# Convert angle to radians for computer calculation
theta = np.radians(angle)

# Break initial velocity into X (horizontal) and Y (vertical) components
vx = v0 * np.cos(theta)
vy = v0 * np.sin(theta)

# Set starting position of the rocket on the ground
x = 0.0
y = 0.0

# Create lists (record books) to store the data points for the graph
x_points = [x]
y_points = [y]

# Time step (calculating new position every 0.01 seconds)
dt = 0.01

# --- STEP 3: SIMULATION LOOP (EULER'S METHOD) ---
# Keep looping as long as the rocket is above the ground (y >= 0)
while y >= 0:
    # Calculate the total current speed of the rocket
    v = np.sqrt(vx**2 + vy**2)
    
    # Calculate the new acceleration with aerodynamic drag
    ax = -k * v * vx
    ay = -g - (k * v * vy)
    
    # Update the velocity for the next time step
    vx = vx + ax * dt
    vy = vy + ay * dt
    
    # Update the position for the next time step
    x = x + (vx * dt)
    y = y + (vy * dt)
    
    # Save the new position to our lists
    x_points.append(x)
    y_points.append(y)

# --- STEP 4: VISUALIZATION ---
plt.figure(figsize=(8, 5))
plt.plot(x_points, y_points, color='darkgreen', linewidth=2, label='With Air Resistance')
plt.title("Rocket Trajectory with Aerodynamic Drag", fontsize=14, fontweight='bold')
plt.xlabel("Horizontal Distance (Meters)")
plt.ylabel("Vertical Height (Meters)")
plt.grid(True, linestyle='--')
plt.legend()
plt.show()
