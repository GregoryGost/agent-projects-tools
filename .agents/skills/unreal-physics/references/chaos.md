# Chaos simulation and authored bodies

For instability check scale, starting penetration, center of mass, damping, friction, restitution and constraint axes or limits before increasing solver cost. Inspect Physics Asset body placement and collision between adjacent bodies. Distinguish a one-off impulse from a sustained force and verify how the chosen API applies it over substeps. Check the timestamp of an async result before consuming it on another thread.

Use a short, approved Chaos Visual Debugger recording to compare shapes, contacts and constraints near the first divergence. Reproduce in a small scene at two frame rates. For tunneling compare a swept movement path and targeted CCD where supported. Record tolerances instead of requiring identical floating-point replay.

For Chaos Cloth check simulation mesh, weight maps, collision bodies and LOD transitions. For Geometry Collections inspect clustering, anchoring, fields and damage thresholds. Verify the initial state, trigger and reset on an isolated instance before altering shared assets.
