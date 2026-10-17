import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm  # Library for matrix exponentiation

# --- STEP 1: DEFINE THE BOX AND GRID ---
L = 10.0      # Length of the box
N = 300       # Number of grid points reduced for faster calculation
x = np.linspace(0, L, N)
dx = x[1] - x[0] # Exact spatial step size

# --- STEP 2: INITIAL GAUSSIAN WAVE PACKET ---
x0 = 3.0      # Initial starting position set slightly back to allow room for movement
sigma = 0.4   # Packet width
k0 = 20.0     # High momentum component for faster propagation
psi = np.exp(-0.5 * ((x - x0) / sigma)**2) * np.exp(1j * k0 * x)
psi /= np.sqrt(np.sum(np.abs(psi)**2) * dx) # Wavefunction normalization

# --- STEP 3: CREATE THE HAMILTONIAN MATRIX (H) ---
# Building the tridiagonal matrix components
main_diag = np.ones(N) * (1.0 / (dx**2))
off_diag  = np.ones(N-1) * (-0.5 / (dx**2))

# Matrix structure assembly
H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)

# --- STEP 4: TIME EVOLUTION OPERATOR ---
dt = 0.005    # Time step size
# U = exp(-i * H * dt) -> Quantum time evolution operator
U = expm(-1j * H * dt)

# --- STEP 5: INTERACTIVE PLOTTING / ANIMATION ---
plt.ion() # Turn on interactive mode for real-time animation loop
fig, ax = plt.subplots(figsize=(8, 4))
line, = ax.plot(x, np.abs(psi)**2, color='purple', lw=2)

ax.set_xlim(0, L)
ax.set_ylim(0, 1.5)
ax.set_title('Day 2: Live Quantum Wave Packet Dynamics in a Box', fontweight='bold')
ax.set_xlabel('Position (x)')
ax.set_ylabel('Probability Density')
ax.grid(True, linestyle='--', alpha=0.5)

# Time evolution loop running for 200 steps
for step in range(200):
    psi = U @ psi # Matrix multiplication to evolve the wavefunction in time
    
    # Updating the plot data dynamically
    line.set_ydata(np.abs(psi)**2)
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(0.01) # Short pause to render each live frame

plt.ioff()
plt.show()