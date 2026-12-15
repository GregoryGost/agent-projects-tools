# Editing with the experimental Blueprint Graph DSL

Discover the actual toolset and schema. `UBlueprintDslToolset` names here describe Epic's API, not guaranteed client tool names. Read `Docs` for grammar, `FindNodeReferences` for palette candidates and `Schema` for the chosen node type. Use `Read` on a confirmed asset and the smallest graph or entry scope. An empty scope selects the whole asset. Include positions only when layout matters.

## Small change

Keep canonical text, exact scope and returned revision together. Use `Edit` with ordered unique replacements and the latest revision for that asset and scope. On a stale revision, missing session or ambiguous match, reread and reconcile changes. Do not force replace-all. After success use the returned canonical text or follow the documented omission flag and verify by rereading. On timeout, check current state before retry.

## Structural change

Reserve `Write` for an authorized complete document or large redesign. Its top-level entries use upsert semantics. Omission does not delete an entry. Verify explicit deletions against current grammar. Compare snapshots or use `Diff` when both asset paths exist. Inspect warnings, compile and save only the intended packages. Do not assume a server-side transaction supplies user-visible Undo.
