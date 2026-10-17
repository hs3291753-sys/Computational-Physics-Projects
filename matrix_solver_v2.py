import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

# --- STEP 1: DEFINE THE BOX AND GRID ---
L = 10.0
N = 300
x = np.linspace(0, L, N)
dx = x[1] - x[0]

# --- STEP 2: INITIAL GAUSSIAN WAVE PACKET ---
x0 = 2.5      # Starting further back to build momentum before hitting the barrier
sigma = 0.4
k0 = 25.0     # Increased momentum for better propagation
psi = np.exp(-0.5 * ((x - x0) / sigma)**2) * np.exp(1j * k0 * x)
psi /= np.sqrt(np.sum(np.abs(psi)**2) * dx)

# --- STEP 3: DEFINE THE POTENTIAL BARRIER (THE NOVELTY!) ---
V = np.zeros(N)
# Creating a potential barrier right at the center from 4.8 to 5.2
barrier_mask = (x >= 4.8) & (x <= 5.2)
V[barrier_mask] = 400.0  # Height of the potential barrier

# --- STEP 4: CREATE THE UPDATED HAMILTONIAN MATRIX (H = T + V) ---
main_diag = np.ones(N) * (1.0 / (dx**2)) + V  # Potential Energy term added here!
off_diag  = np.ones(N-1) * (-0.5 / (dx**2))
H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)

# --- STEP 5: TIME EVOLUTION ---
dt = 0.003
U = expm(-1j * H * dt)

# --- STEP 6: LIVE ANIMATION ---
plt.ion()
fig, ax = plt.subplots(figsize=(8, 4))
line, = ax.plot(x, np.abs(psi)**2, color='purple', lw=2, label=r'$|\Psi(x,t)|^2$')

# Highlighting the potential barrier region in red in real-time
ax.fill_between(x, 0, 1.5, where=barrier_mask, color='red', alpha=0.3, label='Potential Barrier')

ax.set_xlim(0, L)
ax.set_ylim(0, 1.5)
ax.set_title('Quantum Tunneling & Reflection from a Potential Barrier', fontweight='bold')
ax.set_xlabel('Position (x)')
ax.set_ylabel('Probability Density')
ax.legend(loc='upper right')
ax.grid(True, linestyle='--', alpha=0.5)

# Simulation running for 300 steps
for step in range(300):
    psi = U @ psi
    line.set_ydata(np.abs(psi)**2)
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(0.005)

plt.ioff()