# Simulation Core in practice

## A diagnostic with a known solution

Consider a scalar decay `dx/dt = -k x` with constant `k > 0` in inverse seconds. The solution is `x(t) = x(0) exp(-k t)`. Forward Euler multiplies the old value by `1 - k h` each step of duration `h`. For this equation:

- `0 < k h < 1` gives monotone decay for positive initial state.
- `k h = 1` gives zero after one step, a large finite-step error.
- `1 < k h < 2` alternates signs while decreasing in magnitude.
- `k h = 2` sustains an oscillation. Larger values grow.

Clamping each negative sample to zero can hide the sign defect. Compare raw outputs before applying presentation limits. These bounds describe this example only. Re-evaluate the coupled system, damping, constraints and method in use.

## Step ownership

For a 2 kg body with no other force, a constant 6 N for 0.5 s adds 1.5 m/s to its speed along the force axis. One impulse of 3 N·s has the same final velocity change and a different displacement history. Reapplying that impulse per substep multiplies the error. Compare cumulative impulse, final velocity and trajectory. Record whether the engine already distributes a submitted force.

## Overload

Replay identical timestamped input using smooth frames and a long stall. Record integrated time, queued work, events, discarded duration and render interpolation fraction. A recovered frame rate can conceal lost physical time. Diagnose the first divergent step before tuning the solver.

## Further reading

- [NASA Glenn, temporal convergence](https://www.grc.nasa.gov/WWW/wind/valid/tutorial/tempconv.html) illustrates time-step sensitivity.
- [Box2D simulation](https://box2d.org/documentation/md_simulation.html) gives one example of engine-specific substep semantics.
