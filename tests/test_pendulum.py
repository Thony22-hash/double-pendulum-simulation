
import numpy as np

from physics import double_pendulum_equations, compute_total_energy


def test_static_equilibrium():
    """A pendulum hanging vertically should remain at rest."""

    y = [0.0, 0.0, 0.0, 0.0]

    dydt = double_pendulum_equations(0, y)

    assert np.allclose(dydt, [0.0, 0.0, 0.0, 0.0])


def test_energy_at_initial_condition():
    """Check the total energy for a known initial configuration."""

    theta1 = np.pi / 2
    omega1 = 0.0
    theta2 = np.pi / 4
    omega2 = 0.0

    energy = compute_total_energy(
        theta1, omega1, theta2, omega2
    )

    expected_energy = (
        -9.81 * np.cos(np.pi / 2)
        -9.81 * np.cos(np.pi / 4)
    )

    assert np.isclose(energy, expected_energy)


def test_energy_is_finite():
    """Energy calculation should return a finite value."""

    energy = compute_total_energy(
        np.pi / 3, 0.5, np.pi / 4, -0.2
    )

    assert np.isfinite(energy)


def test_equations_return_four_components():
    """The equations should return four first-order derivatives."""

    y = [0.5, 0.1, 0.3, -0.2]

    dydt = double_pendulum_equations(0, y)

    assert len(dydt) == 4
    assert np.all(np.isfinite(dydt))
