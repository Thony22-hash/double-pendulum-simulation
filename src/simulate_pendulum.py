
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Import the shared equations of motion
from physics import double_pendulum_equations


# Physical parameters: g, m1, m2, l1, l2
parameters = (9.81, 1.0, 1.0, 1.0, 1.0)


# Initial conditions: [theta1, omega1, theta2, omega2]
y0 = [np.pi/2, 0.0, np.pi/4, 0.0]


# Simulation time
t_span = (0, 30)
t_eval = np.linspace(0, 30, 3000)


# Numerical integration using RK45
sol = solve_ivp(
    double_pendulum_equations,
    t_span,
    y0,
    t_eval=t_eval,
    args=parameters,
    method='RK45',
    rtol=1e-8,
    atol=1e-8
)


# Check integration success
if not sol.success:
    raise RuntimeError(sol.message)


print("Simulation completed successfully.")
print(f"Number of time steps: {len(sol.t)}")


# Plot phase space (Bob 1)
plt.figure(figsize=(8, 5))
plt.plot(sol.y[0], sol.y[1], color='crimson', lw=0.7)
plt.title("Double Pendulum Phase Space (Bob 1)")
plt.xlabel(r"$\theta_1$ (rad)")
plt.ylabel(r"$\omega_1$ (rad/s)")
plt.grid(True)
plt.tight_layout()
plt.show()
