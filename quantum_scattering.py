import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import expm

# --- STEP 1: DEFINE THE BOX AND GRID ---
L = 10.0      
N = 300       
x = np.linspace(0, L, N)
dx = x[1] - x[0]

# --- STEP 2: INITIAL GAUSSIAN WAVE PACKET ---
x0 = 3.0      
sigma = 0.4   
k0 = 25.0     # Steady momentum
psi = np.exp(-0.5 * ((x - x0) / sigma)**2) * np.exp(1j * k0 * x)
psi /= np.sqrt(np.sum(np.abs(psi)**2) * dx)

# --- STEP 3: ADDING THE POTENTIAL BARRIER (THE NOVELTY) ---
V = np.zeros(N)
barrier_start = 5.0
barrier_end = 5.3
V_height = 300.0  # Barrier strength (Potential energy height)
V[(x >= barrier_start) & (x <= barrier_end)] = V_height

# --- STEP 4: HAMILTONIAN MATRIX MATRIX WITH POTENTIAL ---
main_diag = np.ones(N) * (1.0 / (dx**2)) + V
off_diag  = np.ones(N-1) * (-0.5 / (dx**2))
H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)

# --- STEP 5: TIME EVOLUTION ---
dt = 0.002    
U = expm(-1j * H * dt)

plt.ion()
fig, ax = plt.subplots(figsize=(8, 4))
line, = ax.plot(x, np.abs(psi)**2, color='purple', lw=2, label=r'$|\Psi(x,t)|^2$')
ax.fill_between(x, 0, 1.5, where=(V > 0), color='salmon', alpha=0.4, label='Potential Barrier')

ax.set_xlim(0, L)
ax.set_ylim(0, 1.5)
ax.set_title('Quantum Scattering & Transmission Data Generation', fontweight='bold')
ax.set_xlabel('Position (x)')
ax.set_ylabel('Probability Density')
ax.legend(loc='upper right')
ax.grid(True, linestyle='--', alpha=0.5)

# Running simulation till wave completely scatters
for step in range(350):
    psi = U @ psi
    if step % 2 == 0:
        line.set_ydata(np.abs(psi)**2)
        fig.canvas.draw()
        fig.canvas.flush_events()

plt.ioff()

# --- STEP 6: DATA EXTRACTION (RESEARCH METRICS) ---
prob = np.abs(psi)**2 * dx
# Split grid at barrier center to calculate Reflection and Transmission
barrier_mid_idx = np.argmin(np.abs(x - (barrier_start + barrier_end)/2))

R_coefficient = np.sum(prob[:barrier_mid_idx])
T_coefficient = np.sum(prob[barrier_mid_idx:])

print("\n" + "="*40)
print("     QUANTUM SIMULATION RESULTS")
print("="*40)
print(f"Reflection Coefficient (R)   : {R_coefficient:.4f} ({R_coefficient*100:.2f}%)")
print(f"Transmission Coefficient (T) : {T_coefficient:.4f} ({T_coefficient*100:.2f}%)")
print(f"Total Probability (R + T)    : {R_coefficient + T_coefficient:.4f}")
print("="*40)
