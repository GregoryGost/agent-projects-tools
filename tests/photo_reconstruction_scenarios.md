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
