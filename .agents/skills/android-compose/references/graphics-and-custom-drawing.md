# Graphics and custom drawing

- Use Canvas/DrawScope and explicit coordinate units; distinguish dp, pixels, density and available size. Cache pure geometry only with correct size/data/density dependencies.

- Keep draw code free of blocking work and uncontrolled allocations; use drawWithCache only for measurable benefit. Prefer phase-local state reads for high-frequency charts rather than whole-screen state churn.

- Represent missing/out-of-range data, clipping, scaling and sampling explicitly; custom interactive graphics require semantics/alternative accessible labels.

- Validate on representative densities/sizes, rapid data updates, idle rendering and measured frame timing; test hit mapping and accessible actions.

## Primary sources

- https://developer.android.com/develop/ui/compose/graphics/draw/overview
- https://developer.android.com/develop/ui/compose/graphics/draw/modifiers
