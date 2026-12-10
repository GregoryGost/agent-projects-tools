# Android Compose rules

Activate only through exact android_compose.md Active Rules entry, android-compose Active Stack Profiles entry, or enabled Android Compose Profile naming the exact pair. File presence is not activation.

## Required skills

- android-compose
- android-core

Required rules (independently active):
- .agents/rules/android_core.md

Validate the complete transitive dependency closure through material_dependencies.md.

## Engineering constraints

- Determine actual Compose, compiler plugin, Material and navigation versions, module/variant, state owner, lifecycle, UX contract, device/window configuration and active Kotlin Flow materials. Compose does not imply a particular navigation library or architecture.
- Use unidirectional state and explicit actions; hoist state to the lowest common owner that needs it. Keep composable rendering free of uncontrolled I/O and mutations; scope side effects, keys, collectors, coroutine work and disposal to real ownership.
- Treat stability, identity, equality, lazy keys, saved-state payload and navigation arguments as contracts. No blanket stability annotations or performance claims from recomposition counts alone.
- Respect existing design system and Material version; support relevant window sizes, font scale, RTL, insets, accessibility semantics and interaction states. No new UI framework or library by default.
- Validate behavior on final saved snapshot with supported tooling, semantics and representative runtime window/API/variant matrix; measure jank with an appropriate non-debug build when required. Report missing checks as NOT VERIFIED.
- Coordinate with independently active kotlin-coroutines/kotlin-flow for asynchronous primitives, android-gradle for compiler/build setup, android-testing for platform tests, android-ui-ux for approved Android design decisions and user outcome criteria, and ui-ux-review for additional general UX criteria. No implicit activation.
- Use focused android-compose references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.
