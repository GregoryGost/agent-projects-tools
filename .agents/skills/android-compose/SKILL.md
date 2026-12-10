---
name: android-compose
description: "Use for Jetpack Compose, Material 3, UI state and effects, recomposition, navigation, adaptive layouts, accessibility, graphics and measured UI performance."
---

# Android Compose

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply android_compose.md only when independently active. File presence, SDK/library presence or mention in a task is not activation.

## Required Dependencies

- android-core
- .agents/rules/android_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering defaults

1. Determine actual Compose, compiler plugin, Material and navigation versions, module/variant, state owner, lifecycle, UX contract, device/window configuration and active Kotlin Flow materials. Compose does not imply a particular navigation library or architecture.
2. Use unidirectional state and explicit actions; hoist state to the lowest common owner that needs it. Keep composable rendering free of uncontrolled I/O and mutations; scope side effects, keys, collectors, coroutine work and disposal to real ownership.
3. Treat stability, identity, equality, lazy keys, saved-state payload and navigation arguments as contracts. No blanket stability annotations or performance claims from recomposition counts alone.
4. Respect existing design system and Material version; support relevant window sizes, font scale, RTL, insets, accessibility semantics and interaction states. No new UI framework or library by default.
5. Validate behavior on final saved snapshot with supported tooling, semantics and representative runtime window/API/variant matrix; measure jank with an appropriate non-debug build when required. Report missing checks as NOT VERIFIED.

Load only relevant references. Verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| Compose architecture and UDF | references/compose-architecture-and-udf.md |
| State and state hoisting | references/state-and-state-hoisting.md |
| Recomposition, stability and identity | references/recomposition-and-stability.md |
| Compose side effects and lifecycle | references/side-effects-and-lifecycle.md |
| State saving and restoration | references/state-saving-and-restoration.md |
| Material 3 and theming | references/material3-and-theming.md |
| Components and modifiers | references/components-and-modifiers.md |
| Navigation and back stack | references/navigation-and-back-stack.md |
| Adaptive layouts and window sizes | references/adaptive-layouts.md |
| Window insets and edge-to-edge | references/window-insets-and-edge-to-edge.md |
| Accessibility and semantics | references/accessibility-and-semantics.md |
| Lazy layouts and lists | references/lazy-layouts-and-lists.md |
| Animations and gestures | references/animations-and-gestures.md |
| Graphics and custom drawing | references/graphics-and-custom-drawing.md |
| Compose performance and profiling | references/performance-and-profiling.md |
| Views interoperability | references/views-interoperability.md |
| Previews and UI tooling | references/previews-and-ui-tooling.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

Coordinate with independently active kotlin-coroutines/kotlin-flow for asynchronous primitives, android-gradle for compiler/build setup, android-testing for platform tests, android-ui-ux for approved Android design decisions and user outcome criteria, and ui-ux-review for additional general UX criteria. No implicit activation.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.
