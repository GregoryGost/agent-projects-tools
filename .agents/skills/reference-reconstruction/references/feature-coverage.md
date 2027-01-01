# Review properties in both directions

Use this procedure for the fidelity requested in the brief. For a local edit cover the changed region and affected dependencies. Group genuinely equivalent repeats with the count and exceptions. Use a short table in the current report unless the project already maintains a suitable register. No new file or tool is required.

## 1. Inventory the originals before inspecting the model

Identify the intended use, variant, source snapshot, allowed simplifications and criteria. Divide the views into identifiable regions using stable boundaries or datums. Sweep each region for outer and internal contours, contacts, transitions, openings, visible background, counts and irregular spacing. Separate inspected, hidden, ambiguous and unexamined regions. Look for an overlooked region before declaring the survey complete.

Record each significant property with its location on the original, observed cue, plausible interpretations, visibility, method and uncertainty. Record the evidence that could rule out a competing explanation. Trace the origins of fitted and withheld observations using [camera and evidence checks](camera-and-evidence.md). Keep a directly specified design constraint distinct from a dimension inferred from pixels.

## 2. Compare the same state and purpose

Fix the candidate revision, representation, units, variant, pose, evaluation stage and relevant dependencies. Identify the actual result even if the source and evaluated objects have identical names.

1. For each original property find the corresponding result, measure or inspect it, and give the expected and actual state. Include local signed errors and units where supported. Identify an omission only when the property is established and the relevant result has been inspected.
2. Independently sweep the result by region, including recesses, closed gaps, back faces where observable, repeated details and modifier output. Account for each material form or void with evidence, a justified deduction or a scoped project decision. Record visibility per view. A feature outside one field of view may be established by another. A clear view of uninterrupted background where it would have appeared can contradict it.
3. Reconcile both lists. A link records a comparison, including a failed one. Preserve conflicts and revisit unexplored regions. Explain which checks are independent. Compare the technical quality of the mesh separately.

Example with an illustrative recess, section B and a calibrated view of the same variant:

| Property | Original evidence | Evaluated state | Conclusion |
| --- | --- | --- | --- |
| Mouth | Plan, edges at 40 and 60 mm | Same edges | Mouth matches |
| Left ledge | Section B, 5 mm | 8 mm | +3 mm |
| Right ledge | Section B, 5 mm | 2 mm | −3 mm |
| Floor | Obscured by debris in the photo | Rounded | Undetermined from this view |
| Gap beside recess | Visible strip of background in the side view | Filled by a bridge | Inspect the added volume against that view |

The two ledge errors are consistent with one displaced step. Verify the section and datums before attributing a cause. Do not count the symptoms twice when scoring that cause.

## 3. Check a correction

Compare the old and new states with the same registration. Inspect the repaired property, volume added or removed, altered edges, neighboring contacts and empty space. Repeat both directions for the affected region. Recheck dependent sections, occurrences, poses, drawing views and delivered representations where relevant. Report unavailable stages. Retain unaffected evidence only with a reason it still applies. Never copy a previous verdict to a changed property.

## Optional consistency check

From this skill directory run `python3 scripts/reference_coverage.py` with a UTF-8 JSON object on standard input. The following example has one fitted observation, one independent check of the same property and an approved preview exception for an unknown. The output retains the unknown and the exception, with no open issues.

```json
{
  "revision": "sources-A/model-B/preview",
  "observations": [
    {"id": "a", "property": "step.left.width", "origin": "photo7/left-span", "use": "fit"},
    {"id": "b", "property": "step.left.width", "origin": "sectionB/left-span", "use": "check"},
    {"id": "c", "property": "floor.radius", "origin": "photo7/hidden-floor", "use": "unknown"}
  ],
  "features": [
    {"id": "m", "property": "step.left.width"}
  ],
  "links": [
    {"observation": "a", "feature": "m", "result": "match", "revision": "sources-A/model-B/preview"},
    {"observation": "b", "feature": "m", "result": "match", "revision": "sources-A/model-B/preview"}
  ],
  "exceptions": [
    {"side": "observation", "id": "c", "revision": "sources-A/model-B/preview",
     "decision": "Preview brief §2", "reason": "Hidden floor omitted for this view"}
  ]
}
```

- For the basic check supply the exact fields shown, using nonempty strings without outer whitespace. Arrays may be empty, but at least one inventory entry must exist. Use one scope per run. Set `revision` to the current identity of the sources, result and relevant conditions. Each link or decision retains the revision actually reviewed. Recheck affected records before changing their revision.
- Give observations and model features unique IDs within each list. Use one row per property, with the same precise `property` key on each side. Include side, occurrence or region where a distinction matters. One observation can support several explicitly equivalent occurrences. Several observations can check one feature. Use one link per compared pair.
- Use `origin` for the underlying observation (original plus landmark or measurement), preserved across aliases, crops and mirrors. Record each property once per origin. Two coordinates of one corner can check distinct properties but still share one origin. Never split the same origin between fitting and checking, even across properties. Independent landmarks can share an image but still share camera uncertainty.
- Use `fit` for direct or indirect solution inputs, `check` for withheld evidence and `unknown` for obscured or ambiguous properties. A hidden property cannot confirm geometry. A fitted match without a current independent comparison on the same feature is flagged as `fit_only`. A conflicting or inconclusive check is reported as `mismatch` or `unresolved` and remains open.
- For a depth hidden in one view, link that `unknown` observation as `unresolved`. It stays in `unknown_observations`. A current independent `check` with a `match` on that exact feature (e.g. a compatible section) can establish the depth without an exception. Never assert a match or mismatch from the hidden view. If the view itself is mandatory, track that separate requirement explicitly.
- Report `match`, `mismatch` or `unresolved` per link from the actual inspection. A link must compare the same property. Supply an exception only for an unlinked `observation` or `feature` with an explicit project decision and reason for this scope. Never waive a mandatory check or hide a defect. If a placeholder is modeled for an unknown, account for the original uncertainty and the substitute separately.
- Exit 0 means no open consistency issues. Exit 1 reports gaps, unsupported forms, incompatible properties, unresolved or conflicting evidence, reused origins, fit-only checks or stale records. Exit 2 rejects malformed input, including duplicate fields, dangling links and conflicting exceptions. A stale record must be inspected again. A gap is a review lead, not proof of a defect.

For a whole-source holdout involving predicted or virtual data, use the optional [source lineage extension](source-lineage.md). It checks overlap of declared original inputs across origins.

This helper sees only declared rows. It cannot discover an item missing from both inventories, verify image interpretation, derive provenance, authorize a decision or approve a model. Use `scripts/reference_comparison.py` separately for already matched image points.
