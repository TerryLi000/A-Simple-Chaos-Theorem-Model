  ____   ___  _   _ ____  _     _____
 |  _ \ / _ \| | | | __ )| |   | ____|
 | | | | | | | | | |  _ \| |   |  _|
 | |_| | |_| | |_| | |_) | |___| |___
 |____/ \___/ \___/|____/|_____|_____|

  ____  _____ _   _ ____  _   _ _    _   _ __  __
 |  _ \| ____| \ | |  _ \| | | | |  | | | |  \/  |
 | |_) |  _| |  \| | | | | | | | |  | | | | |\/| |
 |  __/| |___| |\  | |_| | |_| | |__| |_| | |  | |
 |_|   |_____|_| \_|____/ \___/|_____\___/|_|  |_|

 ─────────────────────────────────────────────────
        CHAOTIC DYNAMICS · PHYSICS SIMULATION
 ─────────────────────────────────────────────────
 # Implementation Principles & Mathematical Derivation

## 1. Intro

This program simulates the motion of a double pendulum based on Newtonian mechanics and numerical computation. The system consists of two point masses connected by two rigid, massless rods.

By applying Newton's Second Law, we derive two simultaneous equations of motion. NumPy is used to solve these equations and obtain the instantaneous angular accelerations. The angular velocities and angular positions are then updated numerically at each time step.

CMU Graphics is used to visualize the motion of the system.

## 2. Physical Model

### Assumptions

- Both pendulum balls are treated as point masses.
- Both rods are rigid and massless.
- The motion is restricted to a two-dimensional plane.
- Friction and air resistance are neglected.
- Gravitational acceleration is constant.
- Both angles are measured from the downward vertical direction.

### Physical Variables

| Symbol | Python Variable | Description |
|---|---|---|
| $m_1$ | `m_1` | Mass of the first ball |
| $m_2$ | `m_2` | Mass of the second ball |
| $l_1$ | `l_1` | Length of the first rod |
| $l_2$ | `l_2` | Length of the second rod |
| $\theta_1$ | `theta_1` | Angle of the first rod |
| $\theta_2$ | `theta_2` | Angle of the second rod |
| $\omega_1$ | `w_1` | Angular velocity of the first rod |
| $\omega_2$ | `w_2` | Angular velocity of the second rod |
| $\alpha_1$ | `a_1` | Angular acceleration of the first rod |
| $\alpha_2$ | `a_2` | Angular acceleration of the second rod |
| $g$ | `g` | Gravitational acceleration |
| $\Delta t$ | `dt` | Numerical time step |

## 3. Mathematical Derivation

### 3.1 Position of the Two Masses

We define the fixed pivot as the origin, with the positive x-axis pointing right and the positive y-axis pointing upward.

The position of the first mass is:

$$
x_1=l_1\sin\theta_1
$$

$$
y_1=-l_1\cos\theta_1
$$

Since the second mass is connected to the first mass, its position is:

$$
x_2=l_1\sin\theta_1+l_2\sin\theta_2
$$

$$
y_2=-l_1\cos\theta_1-l_2\cos\theta_2
$$

### 3.2 Velocity

Taking the first derivative of position with respect to time gives the velocity.

The angular velocity is defined as:

$$
\omega_i=\frac{d\theta_i}{dt}
$$

For the first mass:

$$
v_{1x}=l_1\omega_1\cos\theta_1
$$

$$
v_{1y}=l_1\omega_1\sin\theta_1
$$

For the second mass:

$$
v_{2x}=l_1\omega_1\cos\theta_1+l_2\omega_2\cos\theta_2
$$

$$
v_{2y}=l_1\omega_1\sin\theta_1+l_2\omega_2\sin\theta_2
$$

### 3.3 Acceleration

Taking the derivative of velocity with respect to time gives the acceleration.

The angular acceleration is defined as:

$$
\alpha_i=\frac{d\omega_i}{dt}
$$

Using the product rule, the acceleration of the first mass is:

$$
a_{1x}=l_1\alpha_1\cos\theta_1-l_1\omega_1^2\sin\theta_1
$$

$$
a_{1y}=l_1\alpha_1\sin\theta_1+l_1\omega_1^2\cos\theta_1
$$

Similarly, the acceleration of the second mass is:

$$
a_{2x}=a_{1x}+l_2\alpha_2\cos\theta_2-l_2\omega_2^2\sin\theta_2
$$

$$
a_{2y}=a_{1y}+l_2\alpha_2\sin\theta_2+l_2\omega_2^2\cos\theta_2
$$

### 3.4 Newton's Second Law

According to Newton's Second Law:

$$
\sum\vec{F}=m\vec{a}
$$

Let $T_1$ and $T_2$ represent the signed constraint forces exerted by the first and second rods.

For the first mass, the horizontal and vertical equations are:

$$
-T_1\sin\theta_1+T_2\sin\theta_2=m_1a_{1x}
$$

$$
T_1\cos\theta_1-T_2\cos\theta_2-m_1g=m_1a_{1y}
$$

For the second mass:

$$
-T_2\sin\theta_2=m_2a_{2x}
$$

$$
T_2\cos\theta_2-m_2g=m_2a_{2y}
$$

Since we are interested in the angular accelerations rather than the constraint forces, we eliminate the unknown forces by projecting the equations onto the directions perpendicular to the rods.

### 3.5 First Equation of Motion

Treating both masses as a single system eliminates the internal force $T_2$.

The horizontal equation becomes:

$$
-T_1\sin\theta_1=m_1a_{1x}+m_2a_{2x}
$$

The vertical equation becomes:

$$
T_1\cos\theta_1-(m_1+m_2)g=m_1a_{1y}+m_2a_{2