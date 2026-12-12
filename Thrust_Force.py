import numpy as np
import matplotlib.pyplot as plt


# ==========================================
# ROCKET NOZZLE PERFORMANCE CALCULATOR
# ==========================================

print("======================================")
print("       ROCKET NOZZLE SIMULATOR")
print("======================================")

# ------------------------------------------
# 1. INPUT ROCKET CONSTANTS
# ------------------------------------------

print("\nEnter Rocket Specifications:")

gamma = float(input("Specific heat ratio (gamma): "))
R = float(input("Gas constant R (J/kg/K): "))

Pt = float(input("Total chamber pressure Pt (Pa): "))
Tt = float(input("Total chamber temperature Tt (K): "))

At = float(input("Throat area A* (m^2): "))
Ae = float(input("Exit area Ae (m^2): "))

P0 = float(input("Free stream pressure P0 (Pa): "))


# ------------------------------------------
# 2. BASIC VALIDATION
# ------------------------------------------

if gamma <= 1:
    raise ValueError("Gamma must be greater than 1.")

if R <= 0 or Pt <= 0 or Tt <= 0:
    raise ValueError("R, Pt and Tt must be positive.")

if At <= 0 or Ae < At:
    raise ValueError("Ae must be greater than or equal to At.")

if P0 < 0:
    raise ValueError("Free stream pressure cannot be negative.")


# ------------------------------------------
# 3. MASS FLOW RATE
# ------------------------------------------

# Assumes choked flow at the nozzle throat

mdot = (
    At * Pt / np.sqrt(Tt)
    * np.sqrt(gamma / R)
    * (2 / (gamma + 1)) **
    ((gamma + 1) / (2 * (gamma - 1)))
)


# ------------------------------------------
# 4. EXIT MACH NUMBER
# ------------------------------------------

# Isentropic area-Mach relation:
#
# Ae/At = (1/Me) *
# [2/(gamma+1) *
# (1+(gamma-1)/2 * Me^2)]
# ^((gamma+1)/(2*(gamma-1)))
#
# We solve for the supersonic root using bisection.

area_ratio = Ae / At


def area_mach(M):

    term = (
        2 / (gamma + 1)
        * (1 + (gamma - 1) / 2 * M**2)
    )

    return (1 / M) * term ** (
        (gamma + 1) / (2 * (gamma - 1))
    )


if area_ratio == 1:
    Me = 1.0

else:

    low = 1.000001
    high = 100.0

    for i in range(200):

        mid = (low + high) / 2

        if area_mach(mid) < area_ratio:
            low = mid
        else:
            high = mid

    Me = (low + high) / 2


# ------------------------------------------
# 5. EXIT TEMPERATURE
# ------------------------------------------

Te = Tt / (
    1 + (gamma - 1) / 2 * Me**2
)


# ------------------------------------------
# 6. EXIT PRESSURE
# ------------------------------------------

Pe = Pt * (
    1 + (gamma - 1) / 2 * Me**2
) ** (-gamma / (gamma - 1))


# ------------------------------------------
# 7. EXIT VELOCITY
# ------------------------------------------

Ve = Me * np.sqrt(gamma * R * Te)


# ------------------------------------------
# 8. THRUST
# ------------------------------------------

F = mdot * Ve + (Pe - P0) * Ae


# ------------------------------------------
# 9. SPECIFIC IMPULSE
# ------------------------------------------

g0 = 9.80665

Isp = F / (mdot * g0)


# ------------------------------------------
# 10. RESULTS
# ------------------------------------------

print("\n======================================")
print("          ROCKET RESULTS")
print("======================================")

print(f"Mass Flow Rate       = {mdot:.4f} kg/s")
print(f"Exit Mach Number     = {Me:.4f}")
print(f"Exit Temperature    = {Te:.2f} K")
print(f"Exit Pressure       = {Pe:.2f} Pa")
print(f"Exit Velocity       = {Ve:.2f} m/s")
print(f"Thrust              = {F:.2f} N")
print(f"Specific Impulse    = {Isp:.2f} s")

if Pe > P0:
    print("Nozzle Status       = Underexpanded")
elif Pe < P0:
    print("Nozzle Status       = Overexpanded")
else:
    print("Nozzle Status       = Ideally Expanded")


# ------------------------------------------
# 11. PLOT ROCKET PERFORMANCE
# ------------------------------------------

# Generate exit Mach values from 1 to actual Me

Mach = np.linspace(1, Me, 300)

Temperature = Tt / (
    1 + (gamma - 1) / 2 * Mach**2
)

Pressure = Pt * (
    1 + (gamma - 1) / 2 * Mach**2
) ** (-gamma / (gamma - 1))

Velocity = Mach * np.sqrt(
    gamma * R * Temperature
)

# Calculate corresponding exit area
Area = At * np.array([
    area_mach(m) for m in Mach
])

# Thrust at each exit Mach, with the
# chamber and throat conditions fixed

Thrust = mdot * Velocity + (
    Pressure - P0
) * Area


# ------------------------------------------
# 12. GRAPH
# ------------------------------------------

plt.figure(figsize=(12, 9))

plt.subplot(2, 2, 1)

plt.plot(Mach, Temperature)

plt.xlabel("Exit Mach Number")
plt.ylabel("Temperature (K)")
plt.title("Exit Temperature vs Mach")
plt.grid(True)


plt.subplot(2, 2, 2)

plt.plot(Mach, Pressure)

plt.xlabel("Exit Mach Number")
plt.ylabel("Pressure (Pa)")
plt.title("Exit Pressure vs Mach")
plt.grid(True)


plt.subplot(2, 2, 3)

plt.plot(Mach, Velocity)

plt.xlabel("Exit Mach Number")
plt.ylabel("Velocity (m/s)")
plt.title("Exit Velocity vs Mach")
plt.grid(True)


plt.subplot(2, 2, 4)

plt.plot(Mach, Thrust)

plt.xlabel("Exit Mach Number")
plt.ylabel("Thrust (N)")
plt.title("Thrust vs Exit Mach")
plt.grid(True)


plt.tight_layout()

plt.show()
