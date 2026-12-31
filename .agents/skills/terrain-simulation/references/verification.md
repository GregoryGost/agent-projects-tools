# Terrain Simulation in practice

## A pressure patch straddling a seam

For a flat horizontal patch with uniform normal stress of 20 kPa over 0.12 m², the resultant magnitude is 2400 N. If two tiles each cover half, each contributes 1200 N. Check the first moment about a known axis too. Double ownership of a strip can shift the center of pressure even when a final normalization forces the correct total.

Move the patch by half a cell at unchanged load. Compare integrated forces and location across the boundary. Refine the cell size at fixed time step, then refine time at fixed spatial resolution. For inclined surfaces transform local tractions and use the area definition of the chosen stress model.

## Repeated travel

Record the initial cross-section, maximum penetration, profile after unloading and second-pass history. State the elapsed recovery time. Approach the same patch after a streaming transition and after save and reload. Compare against uninterrupted travel, including compaction and shear history if persistent. A restored decal alone cannot establish that the contact solver saw the same surface.

Inspect a stationary load and a translating wheel separately. If both solver and terrain supply a complete reaction, isolate their contributions using an authorized test. If the surface is purely cosmetic, limit acceptance to the requested visible result.

## Further reading

- [Project Chrono terrain models](https://api.chrono.projectchrono.org/vehicle_terrain.html) describes surface and deformable terrain approaches and their restrictions.
