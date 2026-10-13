import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- STEP 1: LOAD FILTERED PHYSICS DATA ---
# Load the 672 particles saved from Day 12
try:
    df_research = pd.read_csv("high_energy_neutral_particles.csv")
    print("✔ Success: Data successfully loaded into the engine!")
except FileNotFoundError:
    print("❌ Error: Day 12 file not found. Generating dummy dataset for fallback.")
    # Fallback dataset if file is missing
    df_research = pd.DataFrame({
        "Energy_MeV": np.random.uniform(800.0, 1000.0, 672)
    })

# --- STEP 2: STATISTICAL ANALYSIS ---
# Calculate the mean (average) particle energy
mean_energy = df_research["Energy_MeV"].mean()

# Calculate the standard deviation (spread/uncertainty) of particle energy
std_energy = df_research["Energy_MeV"].std()

print("Research Statistics Summary:")
print(f"-> Mean Particle Energy: {mean_energy:.2f} MeV")
print(f"-> Energy Standard Deviation: {std_energy:.2f} MeV")
print("=" * 50)
# --- STEP 3: SCIENTIFIC HISTOGRAM VISUALIZATION ---
plt.figure(figsize=(8, 5))

# Plotting the histogram to see energy distribution
plt.hist(df_research["Energy_MeV"], bins=20, color='darkorange', edgecolor='black', alpha=0.7)

# Adding the statistical mean line into the graph
plt.axvline(mean_energy, color='red', linestyle='--', linewidth=2, label=f'Mean Energy: {mean_energy:.1f} MeV')

# Title and Labels using a universal professional naming convention
plt.title("Statistical Energy Distribution of High-Energy Neutral Particles", fontsize=12, fontweight='bold')
plt.xlabel("Particle Energy (MeV)", fontsize=11)
plt.ylabel("Particle Count / Frequency", fontsize=11)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()

# Displaying the output graph
plt.show()