# Asset loading and data migration

Identify the package, object path and class of each dependency. A hard reference can load a large dependency tree. A soft reference defers resolution. For primary assets inspect ID, type scan paths, bundles, chunk and cook rules. Check dynamic paths against an actual cooked target. For asynchronous requests distinguish a pending load from a missing asset, retain loaded objects for as long as needed and release the owning handle when finished.

## Renaming an exposed property

Locate serialized overrides in derived Blueprints and placed instances. For reflected names evaluate a narrowly scoped Core Redirect or an explicit versioned migration. An asset move has a separate package redirector workflow. Neither mechanism alone proves that changed field types or SaveGame schemas are compatible.

Load a pre-change fixture with a non-default value, check the resolved field and dependent graphs, then save an authorized copy and reopen it. Verify the value and references on a fresh load. Report missing fixture or cooked evidence. Avoid project-wide resaves or deleting redirects without a compatibility decision.
