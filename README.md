# Chaotic Double Pendulum: Symbolic Derivation, Numerical Simulation and Physical Analysis

An undergraduate level computational physics project investigating the nonlinear dynamics and chaotic behaviour of a double pendulum.

This project combines analytical mechanics, numerical integration, and computational analysis to study a coupled two-body pendulum system. The equations of motion are derived using Lagrangian mechanics, integrated numerically using SciPy's adaptive Runge–Kutta solver, and examined through energy conservation, sensitivity to initial conditions, phase-space trajectories, and animation.

## 1. Features

- **Symbolic Derivation:** Uses SymPy to construct the Lagrangian and derive the equations of motion through the Euler–Lagrange equations.
- **Numerical Integration:** Solves the resulting first-order system using SciPy's `solve_ivp` with the RK45 method.
- **Energy Conservation:** Evaluates total mechanical energy and monitors relative energy drift during numerical integration.
- **Chaotic Dynamics:** Investigates sensitivity to initial conditions by comparing trajectories with slightly different initial angles.
- **Phase-Space Analysis:** Visualises the relationship between angular position and angular velocity.
- **Animation:** Generates an animated representation of the double pendulum's motion.
- **Automated Testing:** Uses pytest to check equilibrium behaviour, energy calculations, and the structure of the equations of motion.

## 2. Mathematical Formulation

The system consists of two point masses connected by rigid, massless arms of lengths \(l_1\) and \(l_2\). The angles \(\theta_1\) and \(\theta_2\) are measured relative to the downward vertical.

### Position Coordinates

The Cartesian coordinates of the two masses are

\[
x_1=l_1\sin\theta_1,\qquad
y_1=-l_1\cos\theta_1
\]

\[
x_2=l_1\sin\theta_1+l_2\sin\theta_2
\]

\[
y_2=-l_1\cos\theta_1-l_2\cos\theta_2
\]

### Lagrangian Mechanics

The Lagrangian is defined as

\[
L=T-V
\]

where the kinetic energy is

\[
\begin{aligned}
T={}&\frac12m_1l_1^2\omega_1^2\\
&+\frac12m_2\left[
l_1^2\omega_1^2+l_2^2\omega_2^2
+2l_1l_2\omega_1\omega_2
\cos(\theta_1-\theta_2)
\right]
\end{aligned}
\]

and the gravitational potential energy is

\[
V=-(m_1+m_2)gl_1\cos\theta_1
-m_2gl_2\cos\theta_2
\]

Applying the Euler–Lagrange equations,

\[
\frac{d}{dt}\left(\frac{\partial L}{\partial\dot\theta_i}\right)
-\frac{\partial L}{\partial\theta_i}=0
\]

produces two coupled nonlinear second-order differential equations.

These are expressed numerically as a first-order system using the state vector

\[
\mathbf y=
[\theta_1,\omega_1,\theta_2,\omega_2]
\]

## 3. Numerical Methods and Analysis

The equations of motion are integrated using the adaptive RK45 method with specified relative and absolute tolerances.

The numerical results are examined through:

- **Energy conservation:** The relative energy error is calculated as

\[
\epsilon_E(t)=
\frac{E(t)-E(0)}{|E(0)|}
\]

- **Sensitivity to initial conditions:** Two trajectories with a small initial angular difference are compared over time.
- **Phase-space trajectories:** Angular velocity is plotted against angular displacement to investigate the system's dynamical behaviour.

## 4. Project Visualisations

### Double Pendulum Animation

![Double Pendulum Animation](assets/double_pendulum.gif)

### Numerical Analysis

| Energy Conservation | Initial Condition Sensitivity | Phase Space |
|:---:|:---:|:---:|
| ![Energy Drift](assets/energy_drift.png) | ![Sensitivity](assets/chaos_sensitivity.png) | ![Phase Space](assets/phase_space.png) |

## 5. Project Structure

```text
double-pendulum-simulation/
│
├── src/
│   ├── physics.py
│   ├── derive_equations.py
│   ├── simulate_pendulum.py
│   ├── analyze_the_physics.py
│   └── animate_pendulum.py
│
├── tests/
│   ├── conftest.py
│   └── test_pendulum.py
│
├── assets/
│   ├── double_pendulum.gif
│   ├── energy_drift.png
│   ├── chaos_sensitivity.png
│   └── phase_space.png
│
├── requirements.txt
└── README.md
```

## 6. Installation and Execution

### Requirements

- Python 3
- NumPy
- SciPy
- SymPy
- Matplotlib
- pytest

### Installation

Clone the repository:

```bash
git clone https://github.com/Thony22-hash/double-pendulum-simulation.git
cd double-pendulum-simulation
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Run the Project

Run the numerical simulation:

```bash
python src/simulate_pendulum.py
```

Run the physical analysis:

```bash
python src/analyze_the_physics.py
```

Generate the animation:

```bash
python src/animate_pendulum.py
```

Display the symbolic derivation:

```bash
python src/derive_equations.py
```

### Run the Tests

From the project root directory:

```bash
python -m pytest -v
```

## 7. Technologies

- Python
- NumPy
- SciPy
- Sym