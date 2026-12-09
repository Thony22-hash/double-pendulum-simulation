
import numpy as np

#Physical constants (SI units)
g = 9.81
m1, m2 = 1.0, 1.0
l1, l2 = 1.0, 1.0


def double_pendulum_equations(t, y, g=g, m1=m1, m2=m2,
                             l1=l1, l2=l2):
    """
    First-order equations of motion for a double pendulum.

    State vector:
    y = [theta1, omega1, theta2, omega2]
    """

    theta1, omega1, theta2, omega2 = y

    delta = theta1 - theta2

    denominator = 2*m1 + m2 - m2*np.cos(2*delta)

    #Angular acceleration of the first arm
    numerator1 = (
        -g*(2*m1 + m2)*np.sin(theta1)
        - m2*g*np.sin(theta1 - 2*theta2)
        - 2*m2*np.sin(delta)*(
            omega2**2*l2
            + omega1**2*l1*np.cos(delta)
        )
    )

    alpha1 = numerator1 / (l1*denominator)

    #Angular acceleration of the second arm
    numerator2 = (
        2*np.sin(delta)*(
            omega1**2*l1*(m1 + m2)
            + g*(m1 + m2)*np.cos(theta1)
            + omega2**2*l2*m2*np.cos(delta)
        )
    )

    alpha2 = numerator2 / (l2*denominator)

    return [omega1, alpha1, omega2, alpha2]


def compute_total_energy(theta1, omega1, theta2, omega2,
                         g=g, m1=m1, m2=m2, l1=l1, l2=l2):
    """
    Calculate the total mechanical energy (kinetic + potential).
    """

    kinetic = (
        0.5*m1*(l1*omega1)**2
        + 0.5*m2*(
            (l1*omega1)**2
            + (l2*omega2)**2
            + 2*l1*l2*omega1*omega2*np.cos(theta1-theta2)
        )
    )

    potential = (
        -(m1+m2)*g*l1*np.cos(theta1)
        - m2*g*l2*np.cos(theta2)
    )

    return kinetic + potential
