# Package operations and undo

Inventory package paths and referencers with the Asset Registry or Editor facilities. Check registry readiness and live unsaved objects before assuming a reference is absent. With One File Per Actor, edits can affect external packages without changing the map file. Distinguish project, plugin and engine mounts.

Use the operation's supported transaction and property change path. When writing a custom undoable tool, record affected objects before mutation, including owned subobjects where needed. Check derived data and dependent views refresh. Verify Undo and Redo only on an isolated change you own. A transaction cannot undo arbitrary disk writes or source-control submissions.

## Moving an asset

Inspect hard and soft references, configured paths and string-based lookups. Move through the Editor, examine redirectors, then verify dependent loads. Redirector fixup may resave many packages. Preview that set and leave it alone if outside scope. Core Redirects address reflected names separately. If a target already contains user edits, avoid a combined save unless that outcome is authorized.
