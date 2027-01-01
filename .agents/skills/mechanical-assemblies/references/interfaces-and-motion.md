# Mechanical interfaces and motion

## Interface matrix

For each pair record occurrence IDs, matching surfaces or axes, reference frame, joint type and intended freedoms, required offset or gap, allowed contact area, limit source, inspection method and status. Reused parts can have distinct placements and handedness. Include service and assembly clearances only when required.

- Revolute joint: centres and axes coincide, one rotation remains. An unconstrained axial slide indicates different kinematics. Confirm the sign and physical stop.
- Slider: preserve travel direction and guard against unintended twist. A cylinder with two pin-mounted ends changes direction and length. Check rod extension, minimum engagement, end angles and side load assumptions separately.
- Closed linkage: select independent inputs, solve dependent angles and lengths and test branch continuity through motion reversal. Watch for singular and over-centre poses, redundant mates or flips. A converged solution at one pose does not establish full travel.

## Dimensional chains

For a simple coaxial bore `[Bmin,Bmax]` and shaft `[Smin,Smax]` the conservative diametral gap interval is `[Bmin−Smax, Bmax−Smin]`. Radial gap is half only under the concentric assumption. Position, tilt, runout and geometric tolerances may dominate. For example, 30.00…30.05 and 29.96…30.02 give −0.02…0.09 in the same units. The nominal assembly alone cannot guarantee free travel. Avoid double-counting common datum errors. Do not apply statistical stacking without a justified distribution and dependence model.

## Pose coverage

1. Include neutral, single-axis limits, simultaneous extremes, travel between them and each requested installation variant. For a steerable oscillating axle combine steering, beam roll and clearance to the body. Include wheel offset, loaded tire state and suspension travel only where applicable.
2. Use bounding volumes to screen candidates conservatively. Confirm candidate contacts on the intended geometry. Check containment as well as intersecting surfaces. Zero surface distance alone cannot distinguish contact from overlap. Record minimum separation or a supported penetration/volume measure and any approximation bounds.
3. Refine near the smallest gap and switches of the nearest features. For discrete sampling report ranges, increments, untested intervals and limiting pose. A continuous claim needs a verified sweep or conservative interval bound, including rotational motion. Swept envelopes may overstate conflicts between synchronously moving parts.
4. Keep a row for each critical result with the exact parameter vector, limiting feature IDs, requirement, measured range, uncertainty and verdict. Distinguish intended contact from interference outside the mating zone. Recheck all dependent states after a change to an axis or offset.

See [CadQuery assemblies](https://cadquery.readthedocs.io/en/stable/assy.html), [build123d joints](https://build123d.readthedocs.io/en/stable/how_to/joints.html), [КОМПАС-3D assembly constraints](https://help.ascon.ru/KOMPAS/25/ru-RU/1024_112_1_1_objekty_sopr.html) and [intersection volume](https://help.ascon.ru/KOMPAS/25/ru-RU/cm_measure_interference_volumes.html).

## Recover compatible states from photographs

Work from verified views and part identities. If camera recovery or model fitting is needed, use the corresponding active procedures. An image sequence does not establish a mechanism by itself.

1. Choose a rigid reference frame visible across states. Establish each camera on that frame independently of the moving detail. If only an isolated wheel is visible, wheel rotation and a camera orbit may be indistinguishable. For a turntable the static background belongs to a different motion group.
2. Separate rigid occurrences, flexible parts and possible repairs or substitutions. Keep one local shape per confirmed rigid part. Record its transform into the base for every observed state. Given local point `p`, pose `T_base_part(s)` and camera `T_cam_base(i)`, predict the camera point as `T_cam_base(i) T_base_part(s) p` with column vectors. Test a known frame point and a point away from the proposed axis. Do not average incompatible states into a single surface.
3. For each candidate joint compare fixed, revolute, prismatic and separate-variant explanations. For rotation check one axis line in the **parent** frame, constant axial coordinates and radii of tracked points, and a common signed angle per transition. For translation test unchanged orientation and parallel displacements. Resolve periodic ambiguity with asymmetric marks. Points on the axis alone give no rotation angle.
4. Predict an unused landmark or observed configuration. For a lever, compare the attachment and the tip against the frame, then verify adjacent clearance. With only two poses, retain possible intermediate paths and unknown stops. A non-rigid hose or loaded tyre needs separate state evidence. Reconcile results with the interface matrix and combined-motion checks above.
5. [StrobeNet](https://arxiv.org/abs/2105.08016) and [ArtSplat](https://arxiv.org/abs/2605.24304) illustrate articulated reconstruction. [SAMPart3D](https://arxiv.org/abs/2411.07184) proposes segmentation on a shape. Confirm boundaries against real joints, contacts and fasteners. Learned labels or apparent motion cannot establish a bearing, travel limit, backlash, strength or permission to animate the scene.
