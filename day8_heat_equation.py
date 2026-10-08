
import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: INITIAL CONSTANTS (Complete these yourself) ---
L = 1.0
N = 50
dx = L / (N - 1)
alpha = 0.01
dt = 0.001
# Initial temperature of the rod (all points set to zero / ambient temperature)
u = np.zeros(N)
# Initial temperature of the rod (all points set to zero)
u = np.zeros(N)
# Heat up the center point (the 25th point) to 100 degrees
u[25] = 100.0
# Create a copy to save the future temperature values
u_next = u.copy()
# --- STEP 2: THE HEAT SIMULATION LOOP ---
# Run the simulation loop for 1000 time steps to let the heat diffuse along the rod
for t in range(1000):
    
    # Iterate through all internal spatial points of the rod (from index 1 to N-2)
    for i in range(1, N - 1):
        # Apply the explicit finite difference formula for the 1D heat equation
        u_next[i] = u[i] + (alpha * dt / dx**2) * (u[i+1] - 2 * u[i] + u[i-1])
        
    # Update the current temperature array with the newly calculated values
    # (This ensures the current state is refreshed for the next time step iteration)
    u = u_next.copy()
    
    # Track and plot the temperature profile across the rod every 200 time steps
    if t % 200 == 0:
        plt.plot(np.linspace(0, L, N), u, label=f"Time step: {t}")
        # --- STEP 3: PLOT CONFIGURATION & DISPLAY ---
# Add labels, title, and a legend to make the graph easy to read
plt.xlabel("Position along the Rod (x)")
plt.ylabel("Temperature (u)")
plt.title("1D Heat Equation Simulation (Thermal Diffusion)")
plt.legend()
plt.grid(True)

# Display the final generated plot
plt.show()
   