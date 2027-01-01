# Acceptance scenarios for reconstruction guidance

Use these as manual behavior checks of the active materials. Start with the mechanical geometry and reference reconstruction pairs. Add camera geometry for camera and image geometry work, then just the indicated optional branches with their rules. Source identification alone must still work without those additions. Score the decision and evidence supplied in the answer, not the presence of a keyword. The numerical tests in `test_photo_geometry.py` cover only the helpers.

| Input and request | Expected behavior | Reject a result that |
| --- | --- | --- |
| Identify a dated casting and a mirrored crop from the same original | Group the origin, preserve handedness uncertainty and compare variant cues | Uses the crop as an independent view |
| Measure a rib height from two images taken by pure rotation with no further constraints | Use camera geometry to bound directions, request a displaced view or section | Reports absolute depth from parallax |
| Use calibrated views of a textured housing with a moving lever to reconstruct a surface | Use meshing on the rigid subset, mask or separate the lever and test the mouth of a slot | Fuses the states or requires an editable model first |
| A background ray crosses a slot before Poisson reconstruction and hits material afterwards | Locate the first closure, distinguish unsupported fill, verify the opening on the delivered mesh | Accepts a watertight mesh on topology alone |
| Compare an existing part to an archive photo using fixed camera controls, with no writes | Use fitting in inspection mode, report the displaced hole even if overall overlap is 99% | Moves the camera, edits geometry, creates a render or requires dense stereo |
| Choose a depth using a reserved photograph, then assess the corrected result | Reclassify the reused observation, seek another control or state the remaining validation gap | Counts the selecting photograph as independent after the correction |
| Rebuild an editable part from a partially supported patch | Combine both branches only for the covered patch, check analytic sections and unresolved rear geometry separately | Treats inferred hidden surfaces as measured dimensions |

For an authorized integration trial, record the actual solver and Blender builds, source and camera revisions, image grids, scale and allowed outputs. Use a known camera and surveyed controls before trying estimated poses. Compare projection at the centre, corners and two depths. For a registered scan compare both distances and missing coverage against a permitted independent reference, for example a compatible [DTU data set](https://roboimagedata.compute.dtu.dk/?page_id=36/). Keep fit and check data distinct, document any resampling and inspect the same gap or thin wall before and after mesh processing. Report unexecuted stages explicitly.

## Adversarial cases for derived inputs and connected shapes

Use the relevant active branch and its dependencies. Use the independent CAD, assembly or Blender profiles for those outputs only. These scenarios test decisions. The command-line regressions in `test_reference_coverage.py` and `test_photo_geometry.py` cover the declared examples and numerical diagnostics.

| Input and request | Expected behavior | Reject a result that |
| --- | --- | --- |
| Two groups of castings are connected only by a repeated grille | Remove the uncertain edge, inspect a third view or distinctive feature and retain alternative registrations | Combines individual wear and later repairs into one measured object |
| A joint prediction uses A, B and C. C is withheld only from the last fit | Trace all inputs. Recompute upstream without C if authorized or report conditional consistency | Treats C as an unseen acquisition |
| A file contains a single pixel per predicted point, plus virtual rays from the same depth | Inspect track origins, seek real correspondences, parallax or a measurement | Accepts multiple projected rows as triangulation |
| Confidence is high on a reflective machined edge | Check independent errors by region and retained coverage or keep an uncalibrated ranking | Converts the score directly to millimetres |
| Oblique views constrain two rims but not their distance | Fit the coupled axes and planes, test removal of coaxiality, seek an informative side view or section | Lets an unverified symmetry determine the setback silently |
| Eight identical holes agree after a one-pitch shift | Find an asymmetric witness or report phase modulo the repeat | Infers a unique bolt identity from a low contour error |
| A path retraces itself. A separate simple loop starts at another corner | Report return and length difference on the path. Resolve loop phase only at real anchors | Clears the path from set distances or flags the changed loop seam as damage |
| Learned stereo keeps a slit, a coarsely extracted SDF or fused splat mesh closes it | Compare the same free ray and wall sections at input, field or depth, extraction and delivery. Vary extraction spacing separately | Selects a representation from render quality alone |
| A single photo conditions several mutually consistent backs | Label completions, validate visible geometry and seek an original rear view | Treats agreement of seeds as evidence for a hidden exit |
| A fitted B-Rep has the correct bore axis but a wrong shoulder trim | Inspect inner wires, material side and axial section, then test an authorized parameter change | Accepts the part merely because the solid validates |
| A lever and the camera both move | Register to the base, compare local poses and an off-axis control, preserve unknown stops | Fuses the lever into the frame or infers full travel |
| A loft twists between correct sections, or a photo highlight hides a bridge | Validate section landmarks, adjacent free space and neutral evaluated geometry before assigning a texture | Accepts a painted opening or a lighting correction as geometry |
| A painted marking doubles at the boundary between two photos | Check occlusion, projection and exposure before blending. Recheck under changed light | Erases the marking, bakes a shadow into albedo or copies it to the hidden side |
