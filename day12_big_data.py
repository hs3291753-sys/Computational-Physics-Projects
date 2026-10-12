import numpy as np
import pandas as pd

# --- STEP 1: GENERATE LARGE DATASET (10,000 Particles) ---
N_particles = 10000

# Setting a random seed so results stay consistent
np.random.seed(42)

# Generating random energy levels (in Mega Electron-Volts, MeV) between 10 and 1000
energy = np.random.uniform(10.0, 1000.0, N_particles)

# Generating random charge states (-1, 0, or +1) for each particle
charge = np.random.choice([-1, 0, 1], size=N_particles)

# Creating the large database dictionary
big_data = {
    "Particle_ID": np.arange(1, N_particles + 1),
    "Energy_MeV": energy,
    "Charge": charge
}

# Converting into a Pandas DataFrame
df_large = pd.DataFrame(big_data)

# Printing the first 10 rows to verify structure
print("--- First 10 Rows of the 10,000 Particle Dataset ---")
print(df_large.head(10))
print("\n" + "="*50 + "\n")
# --- STEP 2: HIGH-ENERGY FILTERING ---
# Filter Challenge: Energy > 800.0 AND Charge == 0
# Fill in this blank space with both conditions!
high_energy_neutral = df_large[(df_large["Energy_MeV"] > 800.0) & (df_large["Charge"] == 0)]

print(f"Total High-Energy Neutral Particles Found: {len(high_energy_neutral)}")
print("\n--- First 5 Rows of Filtered Research Data ---")
print(high_energy_neutral.head(5))

# Exporting the filtered massive dataset to a new CSV file
high_energy_neutral.to_csv("high_energy_neutral_particles.csv", index=False)
print("\n✔ Success: 'high_energy_neutral_particles.csv' has been generated!")