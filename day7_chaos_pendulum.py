import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: PHYSICS CONSTANTS & INITIAL CONDITIONS ---
g = 9.81            # Acceleration due to gravity (m/s^2)
L1 = 1.0            # Length of first rod (meters)
L2 = 1.0            # Length of second rod (meters)
m1 = 1.0            # Mass of first bob (kg)
m2 = 1.0            # Mass of second bob (kg)

# Initial angles (in degrees) - Change these to see different chaotic shapes!
th1 = 120.1
th2 = -10.0

# Convert degrees to radians
omega1 = 0.0        # Initial angular velocity of pendulum 1
omega2 = 0.0        # Initial angular velocity of pendulum 2
theta1 = np.radians(th1)
theta2 = np.radians(th2)

dt = 0.01           # Time step for numerical integration
time_steps = 2000   # How long the simulation runs

# Lists to store the path of the second (bottom) bob
x2_points = []
y2_points = []

# --- STEP 2: THE CHAOS SIMULATION LOOP ---
for i in range(time_steps):
    dtheta = theta1 - theta2
    
    # Lagrangian Mechanics Differential Equations (Simplified for computer)
    num1 = -g * (2 * m1 + m2) * np.sin(theta1) - m2 * g * np.sin(theta1 - 2 * theta2) - 2 * np.sin(dtheta) * m2 * (omega2**2 * L2 + omega1**2 * L1 * np.cos(dtheta))
    den1 = L1 * (2 * m1 + m2 - m2 * np.cos(2 * theta1 - 2 * theta2))
    alpha1 = num1 / den1  # Angular acceleration 1
    
    num2 = 2 * np.sin(dtheta) * (omega1**2 * L1 * (m1 + m2) + g * (m1 + m2) * np.cos(theta1) + omega2**2 * L2 * m2 * np.cos(dtheta))
    den2 = L2 * (2 * m1 + m2 - m2 * np.cos(2 * theta1 - 2 * theta2))
    alpha2 = num2 / den2  # Angular acceleration 2
    
    # Update Velocities (Euler Method)
    omega1 += alpha1 * dt
    omega2 += alpha2 * dt
    
    # Update Angles
    theta1 += omega1 * dt
    theta2 += omega2 * dt
    
    # Convert angles to Cartesian Coordinates (X, Y) for plotting
    x1 = L1 * np.sin(theta1)
    y1 = -L1 * np.cos(theta1)
    
    x2 = x1 + L2 * np.sin(theta2)
    y2 = y1 - L2 * np.cos(theta2)
    
    # Save the path of the second bob
    x2_points.append(x2)
    y2_points.append(y2)

# --- STEP 3: GRAPH PLOTTING ---
plt.figure(figsize=(7, 7))
plt.plot(x2_points, y2_points, color='crimson', linewidth=1, label='Chaotic Trace (Bob 2)')
plt.scatter(0, 0, color='black', s=100, label='Origin (Pivot)')

plt.title(f"Double Pendulum Chaos Theory\nInitial Angles: {th1}°, {th2}°", fontsize=14, fontweight='bold')
plt.xlabel("X Position (Meters)")
plt.ylabel("Y Position (Meters)")
plt.grid(True, linestyle=':', alpha=0.5)
plt.legend()
plt.axis('equal')
plt.show()
