import matplotlib.pyplot as plt

# Data for X-axis (Time) and Y-axis (Displacement)
time_data = [1, 2, 3, 4, 5]
displacement_data = [6.0, 14.0, 24.0, 36.0, 50.0]  # Output from previous calculation

# Plotting the graph with markers and color
plt.plot(time_data, displacement_data, marker='o', color='blue')

# Adding professional labels and title to the graph
plt.xlabel("Time (seconds)")
plt.ylabel("Displacement (meters)")
plt.title("Rocket Motion Model (Displacement vs Time)")

# Display grid lines and show the graph on screen
plt.grid(True)
plt.show()