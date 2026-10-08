import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: PHYSICAL CONSTANTS & SYSTEM SETUP ---
L = 1.0              # Total length of the iron rod (1 meter)
N = 50               # Number of spatial grid points along the rod
dx = L / (N - 1)     # Distance between two consecutive grid points
alpha = 0.01         # Thermal diffusivity coefficient of the material
dt = 0.001           # Time step size for numerical stability

# Initialize temperature array with all points at 0 degrees Celsius
u = np.zeros(N)
u_next = u.copy()

# --- STEP 2: TIME INTEGRATION LOOP (CONTINUOUS CONDUCTION) ---
# Running the simulation for 1500 time steps to observe complete heat transfer
for t in range(50000):
    
    # Boundary Condition: First boundary (Index 0) is continuously heated to 100°C
    u_next[0] = 100.0
    
    # Internal Nodes: Applying the Finite Difference Method for the Heat Equation
    for i in range(1, N - 1):
        u_next[i] = u[i] + (alpha * dt / dx**2) * (u[i+1] - 2*u[i] + u[i-1])
        
    # Boundary Condition: Last boundary (Index N-1) remains unheated initially
    u_next[N-1] = u[N-1]
    
    # Update the temperature profile for the next time step
    u = u_next.copy()
    
    # Capture and plot the spatial temperature profile at regular intervals
    if t % 5000  == 0:
        plt.plot(np.linspace(0, L, N), u, label=f"Time step: {t}")

# --- STEP 3: SCIENTIFIC VISUALIZATION & AESTHETICS ---
plt.figure(figsize=(8, 5))
plt.title("1D Heat Equation Simulation: Continuous Conduction", fontsize=14, fontweight='bold')
plt.xlabel("Spatial Position along the Rod (Meters)", fontsize=12)
plt.ylabel("Temperature (°C)", fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc="upper right")

# Display the final execution plot
plt.show()
