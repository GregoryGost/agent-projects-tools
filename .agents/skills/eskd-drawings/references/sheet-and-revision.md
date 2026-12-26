# From reference sketch to checked issue

## Select a document by purpose

For the Russian profile verify ГОСТ Р 2.102-2023 clause 4.2 and table 1 for the applicable definitions, composition and codes. Choose by information required. Codes in the table identify kinds of documents. Check the rules for the actual designation separately.

| Need | Candidate | What the review should establish |
| --- | --- | --- |
| Ideal contours, curves, coordinates | Теоретический чертёж (ТЧ) | Geometry definition and coordinate basis |
| Envelope and installation interfaces | Габаритный чертёж (ГЧ) | Limiting positions, connecting and mounting information in scope |
| Construction and interaction | Чертёж общего вида (ВО) | Identified parts, arrangement and operating relationship |
| Assembly and control | Сборочный чертёж (СБ) | Assembly information, positions, connections, required interfaces and checks |
| Manufacture and inspect a part | Чертёж детали (ЧД) | Sufficient supported geometry, material, limits and technical requirements |
| Composition | Спецификация (СП) | Occurrences, designations, quantities and positions consistent with the assembly |

An exterior reconstruction is not automatically a ТЧ or a production ЧД. A modeling reference can be a project document with explicitly limited status. Keep unsupported features and assumptions in a connected evidence register. Do not invent a formal code for a project stage.

## Maintain the sheet through modeling

1. **Initial evidence.** Record sources and revision, part identity, side and datum frame. Locate each dimension on primary documentation, a measurement, a derived relation or an explicit project decision. Keep unconfirmed nominal values out of the verified production set. Indicate project draft status without fabricating a signature or filling an unknown factory title block.
2. **Views.** Select the main orientation and the smallest sufficient set of projected, local, auxiliary and sectional views. Check alignment, viewing direction, cut path, lettering, projection convention, visible contours, centre lines, hatching and applicable exceptions for adjacent parts, ribs or fasteners. Show an inclined feature at true shape where necessary. A photograph or perspective render cannot supply a missing section.
3. **Dimensions.** Relate dimensions to functional or process datums. Check hole count, pattern phase, centre distances, diameters, depth, countersink side, thread and engagement where applicable. Distinguish projected and true length. Inspect extension origins, arrowheads, decimals, units, radius/diameter indications, consistency of limits and applicable general requirements. For the 2011 edition check ГОСТ 2.307-2011 clauses 4.2–4.6 and 4.11–4.13 in context, including sufficiency, reference handling, duplication and chains. Apply exceptions only when supported. A reference mark carries its prescribed meaning and does not resolve missing evidence.
4. **Assembly set.** Cross-check positions against the specification, distinct variants and quantities, section continuity, mounting and connection dimensions, movement, installation and relevant technical notes. For a standalone detail do not dimension unrelated surrounding parts. For left/right variants verify the features that actually change side.
5. **Revision.** Keep a chain such as `part revision → feature → view → dimension ID → sheet/zone → issued file revision`. Rebuild before updating downstream views. Check for broken and silently remapped associations, manual text, changed view scales and stale sections. Compare before and after against the decision that caused the change. Track revision and change evidence per applicable procedure. Do not rewrite an approved baseline silently.
6. **Issue.** Compare sheet formats, scales, frames, title fields, sheet numbering, references, line types and weights, font sizes, text overlaps, clipping and print readability at intended size. For an unresolved clause record the exact open check. Return separate geometry, document, exchange and authorization statuses.

## Delivery matrix

| Output requested | Verification on the delivered revision |
| --- | --- |
| Native CAD drawing | Reopen in the verified version. Inspect model links, external references, view update state, dimension associations, inherited styles and actual sheet settings |
| PDF | Verify page count, physical page boxes and plot scale without fit-to-page. Check Cyrillic, diameter and tolerance glyphs, fonts, clipping, strokes and a known printed span |
| DWG or DXF | Use a real supported writer and reader. Check file version, model/paper space, drawing units, viewport scales, layers, styles, dimension entities, overrides and blocks. A flattened page may consist only of geometry and text |
| SVG or PNG | Check viewport and physical dimensions or pixels and intended print resolution, line hierarchy, legibility, fonts and crops. Record whether the output is a preview |

Do not treat PDF vector paths as editable CAD dimensions. A sheet export and a 1:1 manufacturing profile serve different uses. Report unavailable conversions explicitly. Preserve project file naming and requested packaging only.

See FreeCAD [TechDraw](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDraw_Workbench.md), [linked dimensions](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDraw_LinkDimension.md), [dimension repair](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDraw_DimensionRepair.md), [page DXF export](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/TechDraw_ExportPageDXF.md) and [DXF dimension semantics](https://ezdxf.readthedocs.io/en/stable/dxfentities/dimension.html). Check the installed version and inspect the actual output.
