import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# --- STEP 1: MODEL FUNCTION & RAW EXPERIMENTAL DATA ---
# Physics Model: Linear Relationship (y = m * x)
def linear_model(x, m):
    return m * x

# Generating 50 dummy experimental galaxy data points
np.random.seed(42)
x_distance = np.linspace(1, 10, 50)  # Distance in Megaparsecs (Mpc)
# Real velocity with added random experimental noise/error
y_velocity = 70.0 * x_distance + np.random.normal(0, 50, 50) 
# --- STEP 2: MATHEMATICAL REGRESSION (CURVE FITTING) ---
# The curve_fit() function takes the model and real data inputs
# Fill in the blanks! Hint: Pass x_distance and y_velocity along with linear_model
params, covariance = curve_fit(linear_model, x_distance, y_velocity)

# Extracting the optimized physics constant (slope 'm')
hubble_constant = params[0]

print(f"--- Optimized Physics Regression Summary ---")
print(f"Calculated Hubble Constant (m): {hubble_constant:.2f} km/s/Mpc")
print("="*50)

# --- STEP 3: SCIENTIFIC GRAPH VISUALIZATION ---
plt.figure(figsize=(8, 5))

# Plotting the raw scattered experimental data points
plt.scatter(x_distance, y_velocity, color='darkblue', alpha=0.6, label='Scattered Telescope Data')

# Plotting the perfectly fitted smooth physics curve line
plt.plot(x_distance, linear_model(x_distance, hubble_constant), color='crimson', linewidth=2.5, label=f'Fitted Model Line (m={hubble_constant:.1f})')

# Professional Research Formatting
plt.title("Galactic Velocity Curve Fitting via SciPy", fontsize=12, fontweight='bold')
plt.xlabel("Galactic Distance (Megaparsecs)", fontsize=11)
plt.ylabel("Recessional Velocity (km/s)", fontsize=11)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()

# Display final mathematical output graph
plt.show()
