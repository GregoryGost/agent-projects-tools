# Comparing normalized linear data

Run `python3 scripts/dimension_consistency.py` from this skill directory. Supply UTF-8 JSON on stdin using exactly the fields below. Duplicate names and extra fields, including unit overrides, are rejected. The optional helper only compares prepared values. It cannot open a drawing, identify the right feature, recover units, recognize missing information outside the selected set or determine ЕСКД compliance.

- Choose a single authoritative revision and a nonempty map of **expected** annotated features with stable IDs. Include only dimensions required for the selected comparison. The authority can be a verified measurement or controlled 2D source. Unknown nominal dimensions are outside this numeric check and must remain visible in the report.
- Resolve units and projection first. Use actual linear geometry in mm, not the paper length or a foreshortened view. Obtain the displayed nominal value independently, accounting for manual overrides, scale factors, decimal separators, radius versus diameter and prefixes. Review angular, limit-only, thread and symbolic annotations separately.
- Retain each annotation's actual linked source revision. Identify a label uniquely within its sheet. Use explicit per-row limits for geometric comparison and displayed rounding. These are comparison criteria, never implied manufacturing tolerances. Supply JSON numbers, not strings. Do not select limits just to absorb a discrepancy.

```json
{
  "source_revision": "A2",
  "dimensions_mm": {"pitch": 100.04},
  "annotations": [
    {"sheet": "1", "id": "D3", "feature": "pitch", "source_revision": "A2",
     "geometry_mm": 100.04, "display_mm": 100.0,
     "geometry_limit_mm": 0.001, "display_limit_mm": 0.05}
  ]
}
```

The result gives decimal differences as strings, measured minus authoritative, and reports stale links, unknown features, unrepresented expected features and discrepancies outside inclusive limits. If subtraction would lose precision under the decimal context, the helper rejects that input. Exit 0 means no such discrepancy in the supplied set, 1 means findings and 2 means invalid input. A stale row remains flagged even if its number happens to match. Multiple annotations linked to the same feature still need a separate duplication and reference-dimension review.
