# Graph design and C++ boundaries

Use a Level Blueprint for genuinely level-specific wiring and a class or component for reusable behavior. A function gives a typed call boundary and local state. A macro expands at each site, so inspect repeated evaluation and latent behavior in its actual graph. Check cost and side effects of pure nodes used by several consumers. Keep execution flow readable, name intent and avoid reorganizing unrelated regions.

For one known receiver consider a direct reference. For multiple implementations consider an interface. For a notification use a dispatcher and pair registration with teardown. Check whether a cast introduces an unintended asset dependency. Trace re-entry if a latent action finishes after travel or owner replacement.

## Native signature change

Check Blueprint visibility, event implementation, return values, metadata, pin defaults and constructed instances. Inspect child overrides, function libraries, connected nodes and saved values. Test a pre-existing non-default instance as well as a fresh one. Retain the current language split unless measurements or explicit requirements support a move.
