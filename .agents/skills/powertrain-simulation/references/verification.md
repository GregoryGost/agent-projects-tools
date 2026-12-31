# Powertrain Simulation in practice

## A reducer and a slipping clutch

Use `i = ω_in / ω_out`. An ideal steady 4:1 reducer receiving 100 N·m at 120 rad/s delivers 400 N·m at 30 rad/s. Both powers are 12 kW. With 90% forward efficiency, 360 N·m reaches the output and 1.2 kW is lost. During backdrive assign the actual power source first and apply losses in that direction. Never assume a lossless inverse of the forward map.

For a dissipative clutch transferring 50 N·m from a shaft at 100 rad/s to one at 80 rad/s, frictional heating is 1 kW in this example. The signed friction torque must oppose relative motion. At lock, slip loss goes to zero even with transmitted torque. During engagement compare kinetic energy before and after plus applied work. An abrupt speed projection can silently discard energy.

## Branch behavior

For an ideal symmetric open differential compare carrier speed with the mean side speed at the differential, accounting for downstream reductions. Check transmitted torques independently. A locked axle enforces a different speed constraint. Change the resistance on one wheel and record both outputs and chassis reaction. Do not infer the locking model from the animation.

Verify RPM conversion separately using `ω = rpm × 2π / 60`. Check duplicated final-drive reduction, double-counted rotor inertia and stale drive torque after neutral.

## Further reading

- [Project Chrono powertrain models](https://api.chrono.projectchrono.org/vehicle_powertrain.html) and [driveline models](https://api.chrono.projectchrono.org/wheeled_driveline.html) illustrate interfaces and alternative levels of detail.
