import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

# --- STEP 1: DEFINE THE BOX AND GRID ---
L = 10.0      
N = 250       
x = np.linspace(0, L, N)
dx = x[1] - x[0]

# --- STEP 2: INITIAL CLEAN WAVE PACKET ---
x0 = 5.0      # Start exactly at center
sigma = 0.4   
k0 = 15.0     # Moderate momentum to track revival easily
psi_initial = np.exp(-0.5 * ((x - x0) / sigma)**2) * np.exp(1j * k0 * x)
psi_initial /= np.sqrt(np.sum(np.abs(psi_initial)**2) * dx)

psi = np.copy(psi_initial)

# --- STEP 3: HAMILTONIAN MATRIX (NO BARRIER FOR PURE REVIVAL) ---
main_diag = np.ones(N) * (1.0 / (dx**2))
off_diag  = np.ones(N-1) * (-0.5 / (dx**2))
H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)

# --- STEP 4: LONG TIME EVOLUTION SETUP ---
dt = 0.002    
U = expm(-1j * H * dt)
steps = 800  # Long simulation to capture the return physics

plt.ion()
fig, ax = plt.subplots(figsize=(8, 4))
line_live, = ax.plot(x, np.abs(psi)**2, color='darkorange', lw=2, label='Evolving Wave')
line_init, = ax.plot(x, np.abs(psi_initial)**2, color='purple', linestyle=':', alpha=0.5, label='Initial State Target')

ax.set_xlim(0, L)
ax.set_ylim(0, 1.5)
ax.set_title('Quantum Wave Packet Dispersion & Revival Tracking', fontweight='bold')
ax.set_xlabel('Position (x)')
ax.set_ylabel('Probability Density')
ax.legend()
ax.grid(True, linestyle='--', alpha=0.5)

overlap_history = []
time_axis = []

print("Running long-term quantum revival simulation...")

for step in range(steps):
    psi = U @ psi
    current_time = step * dt
    
    # Calculate overlap profile with the initial state (Fidelity)
    overlap = np.abs(np.sum(np.conj(psi_initial) * psi * dx))**2
    overlap_history.append(overlap)
    time_axis.append(current_time)
    
    if step % 4 == 0:
        line_live.set_ydata(np.abs(psi)**2)
        fig.canvas.draw()
        fig.canvas.flush_events()

plt.ioff()
plt.close()

# --- STEP 5: FINDING AND PLOTTING REVIVAL TIME ---
exact_revival_idx = np.argmax(overlap_history[100:]) + 100 # Skip initial peak
revival_time = time_axis[exact_revival_idx]
max_fidelity = overlap_history[exact_revival_idx]

print("\n" + "="*45)
print("     QUANTUM REVIVAL ANALYSIS DETECTED")
print("="*45)
print(f"Calculated Revival Time (T) : {revival_time:.4f} time units")
print(f"Peak Revival Accuracy       : {max_fidelity*100:.2f}% similarity")
print("="*45)

# Plotting the Fidelity graph for the paper
plt.figure(figsize=(7, 3.5))
plt.plot(time_axis, overlap_history, color='blue', lw=2)
plt.axvline(x=revival_time, color='red', linestyle='--', label=f'Revival Peak at t={revival_time:.3f}')
plt.title('Quantum Fidelity Profile Over Time', fontweight='bold')
plt.xlabel('Time (t)')
plt.ylabel('Overlap Matrix Value')
plt.legend()
plt.grid(True, alpha=0.4)
plt.show()
