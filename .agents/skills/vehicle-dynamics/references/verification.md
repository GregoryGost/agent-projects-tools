# Vehicle Dynamics in practice

## Load balance example

On level ground a rigid two-axle body has weight 12 kN, wheelbase 3 m and center of mass 1 m ahead of the rear support. With no other loads, taking moments about that support gives 4 kN on the front axle and 8 kN on the rear. Equal left and right shares require an additional symmetry assumption. A hitch force behind the rear support changes both totals.

For forward acceleration on level ground with ground-level longitudinal force, negligible pitch acceleration and no other applied moments, the front load reduction is `m a h / L`. Here `h` is center-of-mass height and `L` the wheelbase. Reverse the acceleration sign for braking. If a normal reaction would become negative, revisit unilateral contact and the validity of the two-support assumption.

## Separate likely causes

- Sweep steering at rest. Check inner and outer angles, return to center, joint limits and wheel clearance. For ideal low-speed rolling compare projected wheel axes with the instantaneous turn center.
- Cross a bump on one side. Compare contact order, wheel motion, suspension travel, chassis roll and stop engagement at matched times.
- Brake from matched speed with and without attached load. Compare wheel angular speed, stopping distance and axle reaction histories. A changed visual pitch alone does not identify a load transfer defect.

## Further reading

- [Chrono::Vehicle overview](https://www.projectchrono.org/assets/white_papers/chronoVehicle_IJVP.pdf) illustrates subsystem boundaries.
- [Driveline models](https://api.chrono.projectchrono.org/wheeled_driveline.html) describes alternative coupling choices.
