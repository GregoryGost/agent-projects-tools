# Kotlin core rules

Activate only through the exact kotlin_core.md Active Rules entry, kotlin-core Active Stack Profiles entry, or enabled Kotlin Core Profile naming the exact pair. File presence or mentioning Kotlin is not activation.

## Required skills

- kotlin-core

## Engineering constraints

- Establish effective compiler, languageVersion, apiVersion, stdlib, platform/source set and target-specific runtime/build settings from actual project evidence. Verify API/opt-in compatibility; no implicit upgrade or JVM-only API in common code.
- Respect project style, use Kotlin conventions to fill gaps; prefer meaningful immutable bindings, narrow visibility, clear expressions, explicit contracts and appropriate data/type models. Do not confuse val/read-only collections or shallow copy with deep immutability.
- Preserve meaningful nullability and initialization invariants; validate boundary inputs (including platform types). Do not use unsafe casts, !! or artificial defaults merely to silence errors. A justified invariant is required for unsafe assertions.
- Define state and resource owners, borrowed vs owned resources, cleanup on success/failure and shutdown guarantees; use platform-compatible resource helpers. Do not close shared resources without ownership.
- Preserve public source/binary/behavioral contracts, error semantics and approved scope. No mandatory architecture pattern, extra abstraction, framework, dependency or feature without project need and authorization.
- Apply optional coroutine/Flow/testing overlays only when separately active and dependency-valid. Do not activate Android or any platform-specific stack implicitly.
- Verify using authorized project commands, actual selected diagnostics and saved final snapshot. Required missing/stale/mismatched checks are NOT VERIFIED. No automatic installs, upgrades, broad formatting, blanket suppressions or fix-all.
- When the independent code-comment-quality pair is active, follow its complete documentation coverage, using KDoc and meaningful local/group comments as appropriate.
- Use focused kotlin-core references; give concrete evidence, consequence, minimal correction and validation status. Respect request routing and existing agent/ownership gates.
