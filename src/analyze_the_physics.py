
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

from physics import double_pendulum_equations, compute_total_energy


# Physical parameters: g, m1, m2, l1, l2
parameters = (9.81, 1.0, 1.0, 1.0, 1.0)

# Initial conditions
y0_1 = [np.pi/2, 0.0, np.pi/4, 0.0]
y0_2 = [np.pi/2 + 0.001, 0.0, np.pi/4, 0.0]

# Simulation time
t_span = (0, 30)
t_eval = np.linspace(0, 30, 3000)


# Solve the equations for both initial conditions
sol1 = solve_ivp(
    double_pendulum_equations,
    t_span,
    y0_1,
    t_eval=t_eval,
    args=parameters,
    method="RK45",
    rtol=1e-8,
    atol=1e-8
)

sol2 = solve_ivp(
    double_pendulum_equations,
    t_span,
    y0_2,
    t_eval=t_eval,
    args=parameters,
    method="RK45",
    rtol=1e-8,
    atol=1e-8
)

if not sol1.success or not sol2.success:
    raise RuntimeError("One or both integrations failed.")


# Extract the first trajectory
theta1 = sol1.y[0]
omega1 = sol1.y[1]
theta2 = sol1.y[2]
omega2 = sol1.y[3]


# Calculate total mechanical energy
energy = compute_total_energy(
    theta1, omega1, theta2, omega2, *parameters
)

# Relative energy drift
energy_drift = (energy - energy[0]) / abs(energy[0])

print("\nENERGY CONSERVATION ANALYSIS")
print("----------------------------")
print(f"Initial energy: {energy[0]:.10f} J")
print(f"Final energy:   {energy[-1]:.10f} J")
print(
    "Maximum relative energy error: "
    f"{np.max(np.abs(energy_drift)):.6e}"
)


# Calculate angular separation between the two trajectories
delta1 = np.arctan2(
    np.sin(sol1.y[0] - sol2.y[0]),
    np.cos(sol1.y[0] - sol2.y[0])
)

delta2 = np.arctan2(
    np.sin(sol1.y[2] - sol2.y[2]),
    np.cos(sol1.y[2] - sol2.y[2])
)

delta_theta = np.sqrt(delta1**2 + delta2**2)


# Plot 1: Energy conservation
plt.figure(figsize=(8, 5))
plt.plot(sol1.t, energy_drift)
plt.xlabel("Time (s)")
plt.ylabel("Relative energy error")
plt.title("Energy Conservation")
plt.grid(True)
plt.tight_layout()


# Plot 2: Sensitivity to initial conditions
plt.figure(figsize=(8, 5))
plt.plot(sol1.t, delta_theta)
plt.xlabel("Time (s)")
plt.ylabel("Angular separation (rad)")
plt.title("Sensitivity to Initial Conditions")
plt.grid(True)
plt.tight_layout()


# Plot 3: Phase-space trajectory
plt.figure(figsize=(8, 5))
plt.plot(theta1, omega1, color="crimson", linewidth=0.7)
plt.xlabel(r"$\theta_1$ (rad)")
plt.ylabel(r"$\omega_1$ (rad/s)")
plt.title("Double Pendulum Phase Space")
plt.grid(True)
plt.tight_layout()

plt.show()
