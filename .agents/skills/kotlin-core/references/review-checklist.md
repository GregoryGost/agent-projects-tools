# Review checklist

Use only relevant checks; trace each finding to code, consumer, platform/version and contract. Inspect complete affected definitions and callers rather than matching keywords.

- Types: meaningful nullability, initialization, casts, generic bounds and external input contracts.
- State: identity vs value semantics, shallow copies, mutable aliases, equality/hash invariants, legal transitions and owner.
- Design: existing dependency direction, simplest coherent design, explicit API/error contracts; no added layers or features outside scope.
- Compatibility: source/binary/behavior, target availability, serialization/interop, public signatures.
- Resources: owned/borrowed, failure paths, partial initialization, release and lifecycle verification.
- Style/docs: project configuration, readable idioms, KDoc and independently active comment-quality requirements.
- Evidence: effective toolchain, selected diagnostics, final-snapshot build/test results or explicit NOT VERIFIED, no unrelated edits.

For async/concurrency and Flow semantics use the appropriate independently active overlay, not an assumed runtime. Classify issues, explain specific consequence and minimal correction, separate preference from mandatory defects. Record exact commands/scope, missing checks and residual risk. Sources: official-sources.md and task-specific references.
