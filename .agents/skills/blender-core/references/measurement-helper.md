# Evaluated mesh diagnostic

The optional `scripts/measure_geometry.py` reads one unambiguous Object Mode mesh in the current view layer. It rejects a shared mesh in Edit Mode even if the named object is in Object Mode. Pending edits through another object may be absent from the evaluated result. Leave the editor state intact and defer that measurement until a stable revision is available. Verify the approved Blender binary, file, dependency paths, exact patch and active execution policy first. Inspect the script before use. Do not run tools with side effects forbidden by the request. The script does not invoke operators, change frame or selection, realize instances, save a scene or write an output file. The host can have separate effects such as caches.

For an authorized background read of a trusted saved scene the command shape from this skill directory is

```sh
blender --background --disable-autoexec /approved/source.blend --python-exit-code 1 --python scripts/measure_geometry.py -- --object Plate --mm-per-unit 1000 --span 0 1
```

Replace the binary, file, object, conversion and optional repeated `--span` pairs. Confirm argument support for the actual build. The example assumes a verified metre per Blender unit. Do not infer this from a unit label alone. Check exit status and the `MEASUREMENT ` JSON line amidst Blender output. Disabling automatic execution can leave scripted drivers unevaluated. Treat affected measurements as unverified. For live work use only an approved execution route and current state.

The script applies the linear part of the evaluated world transform to calculate spans and sizes, adding translation only to absolute bounds. Use the reported sizes directly. Subtracting large rounded world coordinates can lose small differences. The calculation cannot recover precision already lost in source vertices, modifier results or transforms. Inspect such features near a local datum and check against the primary dimensions. The script clears the temporary mesh. Each span references two **evaluated** vertex indices for this exact snapshot. Check their physical meaning independently before comparing values. They are unstable across topology changes. Axis-aligned bounds capture rotation and can overstate part length. The diagnostic covers the object's mesh component only. Check dependency graph instances and non-mesh components separately. Edge-use counts do not prove orientation, watertightness, absence of intersections, scale accuracy or CAD validity.
