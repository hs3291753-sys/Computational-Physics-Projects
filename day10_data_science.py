import pandas as pd
# --- STEP 1: RAW SCIENTIFIC DATASET ---
# raw telescope data of 5 different stars
star_data = {
        "Star_Name": ["Sirius", "Proxima Centauri", "Betelgeuse", "Vega", "Alpha Centauri"],
        "Distance_LightYears": [8.6, 4.24, 642.5, 25.0, 4.37],
        "Has_Exoplanets": [False, True, False, False, True],
        "Star_Mass_SunUnits": [2.06, 0.122, 16.5, 2.135, 1.1]
    }

# Convert Python data into a professional Pandas DataFrame (Table)
df = pd.DataFrame(star_data)

# Print and view the full database
print("--- Full Telescope Star Database ---")
print(df)
print("\n" + "="*40 + "\n")
# --- STEP 2: DATA FILTERING ---
# Filter 1: Only the stars that are closer than 30 Light Years
close_stars = df[df["Distance_LightYears"] < 30.0]
print("--- Stars closer than 30 Light Years ---")
print(close_stars)
print("\n" + "="*40 + "\n")

# Filter 2 Challenge: Only the stars that have Exoplanets (Has_Exoplanets == True)
exoplanet_stars = df[df["Has_Exoplanets"] == True]

print("--- Stars with Discovered Exoplanets ---")
print(exoplanet_stars)