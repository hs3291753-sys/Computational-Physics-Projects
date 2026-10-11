# --- STEP 1: LOAD FILTERED SCIENTIFIC DATA ---
#  short-listed stars data for our resurch
import pandas as pd

# --- STEP 1: LOAD FILTERED SCIENTIFIC DATA ---
# short-listed stars data for our resurch
filtered_star_data = {
    "Star_Name": ["Proxima Centauri", "Alpha Centauri"],
    "Distance_LightYears": [4.24, 4.37],
    "Has_Exoplanets": [True, True],
    "Star_Mass_SunUnits": [0.122, 1.100]
}
#  convert into dataframe
research_df = pd.DataFrame(filtered_star_data)
print("--- Data ready for export ---")
print(research_df)
print("\n" + "="*40 + "\n")
# --- STEP 2: EXPORTING DATA TO EXTERNAL FILES ---

# 1. Exporting as a Professional CSV File (Excel format)
# This command automatically creates an output file in your folder.
research_df.to_csv("target_stars_report.csv", index=False)
print("✔ Success: 'target_stars_report.csv' has been generated!")

# 2. Exporting as a Plain Text Report (.txt) for quick reading
# Fill in this blank space (___) yourself!
# Hint: Just like the line above, use research_df.to_string() to save it inside a text file.
with open("scientific_summary.txt", "w") as text_file:
    text_file.write(research_df.to_string())

print("✔ Success: 'scientific_summary.txt' has been generated!")