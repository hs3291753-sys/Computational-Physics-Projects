import numpy as np
import scipy.fft as fft
import matplotlib.pyplot as plt

# 1. Simulation Parameters
Nx = 1024
L = 100.0
x = np.linspace(-L/2, L/2, Nx)
dx = x[1] - x[0]
k = fft.fftfreq(Nx, d=dx) * 2 * np.pi

Dt = 0.01
Nsteps = 2000
t_array = np.arange(Nsteps) * Dt
hbar = 1.0
m = 1.0

# Barrier setup
V0 = 300.0
VI = 10.0
barrier_mask = (x >= -2.0) & (x <= 2.0)

# Kinematics Operator
K_op = np.exp(-1j * (hbar * k**2) * (Dt / (2 * m)))

# Frequencies to test for Research Paper
frequencies_to_test = [0.5, 2.0, 10.0]

plt.figure(figsize=(10, 6))

# Loop over different frequencies
for omega in frequencies_to_test:
    # Reset wave packet for each frequency run
    x0 = -20.0
    k0 = 5.0
    sigma = 3.0
    psi = (1.0 / (sigma * np.sqrt(np.pi))**0.5) * np.exp(-0.5 * ((x - x0) / sigma)**2) * np.exp(1j * k0 * x)
    
    norm_history = []
    
    print(f"Running simulation for omega = {omega}...")
    
    for step in range(Nsteps):
        t = step * Dt
        V_real = V0 * np.cos(omega * t) * barrier_mask
        V_imag = -VI * barrier_mask
        V = V_real + 1j * V_imag
        
        V_op = np.exp(-1j * V * (Dt / 2.0) / hbar)
        
        # Split-Operator step
        psi *= V_op
        psi_k = fft.fft(psi)
        psi_k *= K_op
        psi = fft.ifft(psi_k)
        psi *= V_op
        
        norm = np.sum(np.abs(psi)**2) * dx
        norm_history.append(norm)
        
    # Plotting each frequency curve
    plt.plot(t_array, norm_history, label=r'$\omega$ = ' + str(omega), linewidth=2)

plt.title("Effect of Barrier Frequency on Quantum Survival Probability", fontsize=14)
plt.xlabel("Time (scaled)", fontsize=12)
plt.ylabel(r"Norm Survival Probability $\int |\Psi|^2 dx$", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)
plt.tight_layout()
plt.savefig('frequency_comparison_plot.png', dpi=300)
print("All simulations done! Comparison plot saved as 'frequency_comparison_plot.png'")
plt.show()
