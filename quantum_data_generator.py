import numpy as np
from scipy.linalg import expm
import pandas as pd

# --- CONFIGURATION ---
L = 10.0      
N = 200       # Points optimized for faster background simulation
x = np.linspace(0, L, N)
dx = x[1] - x[0]

x0 = 3.0      
sigma = 0.4   
k0 = 25.0     
dt = 0.002    
steps = 350

barrier_start = 5.0
barrier_end = 5.3
barrier_mid_idx = np.argmin(np.abs(x - (barrier_start + barrier_end)/2))

# Testing 6 different barrier strengths for the research paper
barrier_heights = [0.0, 100.0, 200.0, 300.0, 400.0, 500.0]
results_list = []

print("Starting batch simulation for research dataset...")

for V_max in barrier_heights:
    psi = np.exp(-0.5 * ((x - x0) / sigma)**2) * np.exp(1j * k0 * x)
    psi /= np.sqrt(np.sum(np.abs(psi)**2) * dx)
    
    V = np.zeros(N)
    V[(x >= barrier_start) & (x <= barrier_end)] = V_max
    
    main_diag = np.ones(N) * (1.0 / (dx**2)) + V
    off_diag  = np.ones(N-1) * (-0.5 / (dx**2))
    H = np.diag(main_diag) + np.diag(off_diag, k=1) + np.diag(off_diag, k=-1)
    U = expm(-1j * H * dt)
    
    for _ in range(steps):
        psi = U @ psi
        
    prob = np.abs(psi)**2 * dx
    R = np.sum(prob[:barrier_mid_idx])
    T = np.sum(prob[barrier_mid_idx:])
    
    results_list.append({
        "Barrier Height (V_max)": V_max,
        "Reflection (R)": round(R, 4),
        "Transmission (T)": round(T, 4),
        "Total (R+T)": round(R + T, 4)
    })
    print(f"✔ Simulation successful for V_max = {V_max}")

# --- GENRATE DATAFRAME & PRINT ---
df = pd.DataFrame(results_list)
print("\n" + "="*55)
print("       FINAL RESEARCH DATASET FOR THE PAPER")
print("="*55)
print(df.to_string(index=False))
print("="*55)
