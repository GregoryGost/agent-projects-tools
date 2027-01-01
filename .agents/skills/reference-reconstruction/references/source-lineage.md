# Trace a proposed shape back to the original observations

## Decide which views can share geometry

Build a small view graph for mixed sources. A list of pairs is enough. Collapse crops, mirrors, rescans and synthetic extensions into their parent history. Retain the actual transform for each usable crop. Overlapping photographs from different exposures have different rays only when the viewpoint changes.

| Relationship | What can be shared | What stays separate |
| --- | --- | --- |
| Same unit and rigid state | Matching physical points, consistent surface patches | Camera parameters unless shared calibration is justified |
| Same unit, different states | Fixed frame and local geometry of a rigid part | Pose of each moving part, flexible or damaged regions |
| Different units with verified common interface | Documented nominal interface and applicable dimensions | Individual wear, repairs, casting variation, rays and dense scans |
| Similar or uncertain variant | A candidate interpretation and a list of discriminating features | Geometry, dating, scale and identity until established |

For each proposed edge identify the overlapping *regions*, anchors and contrary evidence. Require more than a repetitive patch. Follow a distinctive mark through a third view when available. Remove a suspect link and inspect the resulting groups. If two otherwise separate groups depend on a single ambiguous match, report the alternative alignments or keep the groups separate. Never force a disconnected group into a convenient scale. A poor global match can still leave a useful local profile.

## Reserve evidence before choosing the method

1. Name the property and level of independence. A new pick on the same exposure can test a local fit while sharing lens and pose errors. A test on an unseen acquisition needs all its derivatives removed before matching, pose or depth estimation, joint inference, alignment, tuning and candidate selection. Exclude neighbouring near-duplicates as a group when the claim concerns a new viewpoint.
2. Trace back through every step. A depth map predicted jointly from A, B and C inherits **all three**, even if only A is exported. A virtual ray inherits its point and camera inputs. Keep the model revision, weights, crop and processing stage with this history. A held-out row in a file after global adjustment is only a conditional check. Repeat the affected solve without the source where authorized or state that limitation.
3. For an unseen image needing a pose after freezing the model, use unrelated control landmarks. Disclose the local registration and shared errors. This can check other properties conditionally, but the image has participated in pose fitting. Keep physical checks such as a surveyed span independent of any scale fit.
4. Distinguish model inputs, discarded hypotheses and genuinely untouched observations. If a check drives a correction, include it among fit inputs in the next revision. Keep a failure visible even when the observation can no longer count as independent.

## Optional acquisition-level check

Use this stricter variant of [the coverage diagnostic](feature-coverage.md) when complete original acquisition IDs are known and the claim requires disjoint source sets. From this skill directory pipe the following UTF-8 JSON to `python3 scripts/reference_coverage.py`. The optional `provenance` field extends the top level only. Existing input without it still checks exact origin reuse at landmark level.

```json
{
  "revision":"model-4",
  "observations":[
    {"id":"p","property":"pad.offset","origin":"depth-A","use":"fit"},
    {"id":"q","property":"pad.offset","origin":"B/pad","use":"check"}
  ],
  "features":[{"id":"f","property":"pad.offset"}],
  "links":[
    {"observation":"p","feature":"f","result":"match","revision":"model-4"},
    {"observation":"q","feature":"f","result":"match","revision":"model-4"}
  ],
  "exceptions":[],
  "provenance":{
    "fit_inputs":["calibration-K"],
    "origins":{
      "depth-A":{"kind":"predicted","sources":["A","B"]},
      "B/pad":{"kind":"observed","sources":["B"]}
    }
  }
}
```

- Map every declared `origin` exactly once. Use `observed` for a real picked pixel, survey or documented measurement, `predicted` for an estimate, `virtual` for a constructed projection and `synthetic` for generated content. Retain the underlying landmark ID across direct copies. Different predictions may have different IDs.
- Flatten the history yourself. Each `sources` list contains a nonempty set of original acquisition IDs, including shared upstream inputs relevant to the claim. Use stable IDs across all records. Add inputs used outside the observation list to `fit_inputs` (possibly empty). Use one review scope with one independence requirement. If ancestry is unknown, report the gap and withhold the independence claim.
- Give derived origins distinct IDs. An ID declared as predicted, virtual or synthetic anywhere in this inventory is invalid in any `sources` or `fit_inputs` list (exit 2). For example, replace the intermediate `depth-A` with its acquisition IDs A and B. A direct measurement can use its own original ID.
- The example exits 1 with `shared_fit_source` for B and `fit_only` for f. A measured span from an untouched source could replace q after a real comparison. Only `observed` checks disjoint from all fit sources count. A non-observed check raises `indirect_check` even if disjoint. Neither failure cancels a mismatch. A fit without an eligible comparison remains open. Missing origin records, empty source lists, unknown kinds and duplicate IDs within a list exit 2.
- This is a declared-set check. It cannot infer missing ancestors, identify two differently named copies or certify that a picked feature really measures the property. Two checks sharing a camera are still correlated. Use the existing report to explain shared assumptions.
