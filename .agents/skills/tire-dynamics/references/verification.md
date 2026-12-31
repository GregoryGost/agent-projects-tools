# Tire Dynamics in practice

## What one measurement establishes

A hypothetical tire carries 3000 N at 0.020 m static compression. Relative to a known zero-force origin the secant stiffness is 150000 N/m. This point does not identify tangent stiffness, damping, behavior under unloading or pressure dependence. A tire with preload needs a defined reference. Check more loads and a transient before fitting additional parameters.

## Contact speed and signs

For a straight wheel define positive angular speed for forward travel. If `R` is the effective rolling radius, the illustrative driving speed difference is `R ω - V` with `V` the hub speed along the surface relative to the moving ground. At `R = 0.4 m`, `ω = 10 rad/s` and `V = 4 m/s` it is zero. At `ω = 0` the locked wheel slides forward and friction on the wheel should oppose that slide. Verify the signed reverse case under the chosen convention. For a general contact use the full point velocity in a common frame.

## Combined slip

For a model that explicitly assumes an isotropic friction circle, a 2 kN normal load and coefficient 0.6 give a 1.2 kN resultant limit. Simultaneous 1 kN longitudinal and lateral demands exceed it despite each component passing separately. Use the actual calibrated envelope for anisotropic or deformable surfaces. At separation inspect force, stale contact history, wheel spin and residual visual deformation independently.

## Further reading

- [Project Chrono tire models](https://api.chrono.projectchrono.org/wheeled_tire.html) describes model classes, slip conventions and terrain compatibility.
