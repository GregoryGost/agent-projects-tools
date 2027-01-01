# Datums and dimension register

## Set up the frame

For a mounting plate, a seating plane may constrain normal translation and two rotations. A locating bore can fix the in-plane origin. A second noncoincident locator can fix yaw. Check that these reflect the functional contacts. Two round pins may overconstrain an actual assembly. A convenient local frame alone does not define a drawing datum system or GD&T.

Document the direction of every transform. For an orthogonal conversion use `p_target = s R p_source + t` with consistent translation units. Check a known origin, noncollinear directions, an off-plane point, a length and orientation. A reflection flips handedness. Handle winding and oriented axes explicitly. A negative scale does not establish a genuine mirrored part. Nonuniform scaling changes circles and normals. Inspect sections after conversion.

## Minimum register

Use a table in the current report unless the project already maintains a register or requests a file. These illustrative entries use a fictitious bracket in millimetres. They imply no factory values.

| ID and definition | Evidence | Value | Basis, revision and consequences |
| --- | --- | --- | --- |
| P, centre distance A–B | DOCUMENTED | 100 | Original dimension, sheet 1 zone C2 rev A. Controls hole pattern |
| L, plate length | MEASURED | 140 ± 0.3 | Sample S1, identified end planes, repeat range and instrument limit combined as a conservative bound |
| M, equal end margin | DERIVED | 20 nominal | (L−P)/2 conditional on centering. Actual margin unknown without position evidence |
| H, flange height | PHOTO_ESTIMATED | 31…35 | Rectified side view F2, scale and picked edges varied. Does not control fit |
| T, hidden thickness | UNKNOWN | — | Side obscured. Requires a section, direct measure or suitable image |
| T_preview | PROJECT_DECISION | 5 | Preview-only substitute authorized for this revision. T remains unknown |

For every controlled item include subject and variant, feature definition and endpoints, frame, units, value/range, method, source locator and date/revision, dependencies, uncertainty basis, decision owner where applicable, intended use and affected outputs. Add ANALOG_INFERRED for comparisons, CONFLICT for unresolved incompatible inputs. A DERIVED value retains its input classes and assumptions. Do not rank a dimension as reliable solely by number of agreeing derivative sources.

## Properties without a dimension

Use the same register, frame and revision. Split only properties that could change the decision independently. A row can cover equivalent repeats if the count, inspected range and exceptions are explicit. Preserve the source location, evidence class, uncertainty, method and downstream effect for each control. For example, on an illustrative casting at revision B:

| Property | Expected from the original | Observed on the result | Consequence |
| --- | --- | --- | --- |
| Rib presence | Photo P1, upper left, one rib | One rib in the matching view | Presence supported |
| Root footprint | Section A–A, rib ends before the seat | Evaluated section intersects the seat | Correct the root and recheck contact |
| Tip profile | P1, tip hidden behind cover | Rounded tip in mesh | UNKNOWN, seek an end view before claiming the radius |
| Gap beside rib | P2, continuous strip of visible background | Bridge after the fillet | Inspect the offset section and restore the gap if confirmed |

For changes compare old and new sections on the same references. Preserve the distinction between an approved substitute for a particular output and the original property. A visual approximation at a hidden tip cannot settle the fit at the seat.

## Shared scale example

Suppose a reference was entered as 102 mm instead of 100 mm in an otherwise exact similarity reconstruction. Spans of 50 and 200 mm become 51 and 204 mm. The ratio remains 1:4. A mating part reconstructed from the same reference may appear to agree. Record the shared scale source once, mark all dependent values and test against a separately measured length. Correct the common transform before adjusting individual features. Recheck affected origins, pitches, clearances and any derivative issued from the old scale.

## Review decisions

- Keep reported precision separate from storage precision, measurement uncertainty, modeling deviation and manufacturing limits. Do not add independent-looking errors in quadrature without a justified error model. Remeasure against independent anchors where a shared scale bias could cancel in ratios.
- For a requirement `q ≥ L` and supported interval `[a,b]`, evidence supports the requirement when `a ≥ L`, contradicts it when `b < L` and is inconclusive across the boundary. Use the actual project decision rule if one exists. Nominal fit alone cannot settle a tolerance claim.
- Example change path for P: both bore axes → bracket and mate patterns → assembled poses → dimension references → released derivatives. Compare by stable feature IDs after regeneration. Preserve disjoint configurations. A changed label alone should not invalidate independent geometric evidence.
- For metrology terminology consult [BIPM JCGM publications](https://www.bipm.org/en/committees/jc/jcgm/publications). A sensitivity sweep is not a calibrated uncertainty statement.
