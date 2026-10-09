import numpy as np
import matplotlib.pyplot as plt
# --- STEP 1: WAVE CONSTANTS
L = 1.0
N = 100
dx = L / (N - 1)
c = 1.0
dt = 0.005
# Spatial grid points 
x_grid = np.linspace(0, L, N)
# Initial displacement 
u = np.exp(-100 * (x_grid - 0.5)**2)
# wave equation requires two time steps of previous data,
u_old = u.copy()
u_next = np.zeros(N)
# --- STEP 2: THE WAVE SIMULATION LOOP ---
# Calculate the Courant Number (For stability check)
C2 = (c * dt / dx) ** 2

# Run the simulation for 300 time steps
for t in range(300):
    
    # Run the wave function for interior points (1 to N-2)
    for i in range(1, N - 1):
        u_next[i] = 2 * u[i] - u_old[i] + C2 * (u[i+1] - 2 * u[i] + u[i-1])
        
    # Boundary Conditions: Fix both ends of the string at 0
    u_next[0] = 0.0
    u_next[N-1] = 0.0
    
    # Advance time steps (Shift data for the next loop)
    u_old = u.copy()
    u = u_next.copy()
    
    # Track wave position and plot graph every 100 steps
    if t % 100 == 0:
        plt.plot(x_grid, u, label=f"Time step: {t}")
        # --- STEP 3: SCIENTIFIC VISUALIZATION & AESTHETICS ---
plt.title("1D Wave Equation Simulation: Pulse Propagation", fontsize=14, fontweight='bold')
plt.xlabel("Spatial Position along the Rope (Meters)", fontsize=12)
plt.ylabel("Wave Displacement (Amplitude)", fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc="upper right")

# Display the graph on the screen
plt.show()