# Components and modifiers

- Design reusable components around minimal state, callbacks, optional slots and Modifier parameter. Apply external modifier once at the intended outer node; order affects drawing, layout, clipping, hit testing and semantics.

- Keep component sizing cooperative with parent constraints. Avoid hardcoded pixel coordinates and unnecessary nested layouts; separate visual padding from touch target and layout boundaries.

- Use layout/draw modifiers in appropriate phases; preserve clickable semantics and focus behavior instead of pointer-only custom handlers.

- Check sizing in narrow/wide containers, large text, pointer and accessibility interaction; use preview or actual layout inspection for the final component.

## Primary sources

- https://developer.android.com/develop/ui/compose/modifiers
- https://developer.android.com/develop/ui/compose/layout
