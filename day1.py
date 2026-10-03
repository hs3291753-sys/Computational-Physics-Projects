# Kinematics Calculator
print("--- Displacement Calculator ---")

u = float(input("Enter initial velocity (10) in m/s: "))
a = float(input("Enter acceleration (a) in m/s^2: "))
t = float(input("Enter time (t) in seconds: "))

# Formula: s = u*t + 0.5*a*t^2
displacement = (u * t) + (0.5 * a * (t ** 2))

print("The total displacement (s) is:", displacement, "meters")
