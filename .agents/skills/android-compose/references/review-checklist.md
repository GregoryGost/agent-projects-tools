# Android Compose critical review

Review the actual affected source/configuration, callers and final snapshot; record exact path/symbol, contract, failure sequence, consequence, correction and verification. Try to disprove findings against actual versions and callers.

- [ ] Determine actual Compose, compiler plugin, Material and navigation versions, module/variant, state owner, lifecycle, UX contract, device/window configuration and active Kotlin Flow materials. Compose does not imply a particular navigation library or architecture.
- [ ] Use unidirectional state and explicit actions; hoist state to the lowest common owner that needs it. Keep composable rendering free of uncontrolled I/O and mutations; scope side effects, keys, collectors, coroutine work and disposal to real ownership.
- [ ] Treat stability, identity, equality, lazy keys, saved-state payload and navigation arguments as contracts. No blanket stability annotations or performance claims from recomposition counts alone.
- [ ] Respect existing design system and Material version; support relevant window sizes, font scale, RTL, insets, accessibility semantics and interaction states. No new UI framework or library by default.
- [ ] Validate behavior on final saved snapshot with supported tooling, semantics and representative runtime window/API/variant matrix; measure jank with an appropriate non-debug build when required. Report missing checks as NOT VERIFIED.

## Task-specific coverage

- [ ] Compose architecture and UDF: Review event delivery/recreation against actual caller and use previews/tests with independent fake state. See [reference](compose-architecture-and-udf.md).
- [ ] State and state hoisting: Check repeated input, concurrent producer update, state retention and removal. Do not assert state is saved merely because remember was used. See [reference](state-and-state-hoisting.md).
- [ ] Recomposition, stability and identity: Measure relevant release-like frame timing, traces and compiler reports before optimization; recomposition count alone is not a performance regression. See [reference](recomposition-and-stability.md).
- [ ] Compose side effects and lifecycle: Test key changes, removal, navigation, stop/start and stale callbacks. No generic LaunchedEffect(Unit) workaround for incorrect owners. See [reference](side-effects-and-lifecycle.md).
- [ ] State saving and restoration: Use state-restoration test helpers when selected and real recreation/process-death tests where required; test changed data and default values. See [reference](state-saving-and-restoration.md).
- [ ] Material 3 and theming: Verify light/dark, dynamic/fallback, font scale, error/loading/disabled and representative configurations; compare approved visual references. See [reference](material3-and-theming.md).
- [ ] Components and modifiers: Check sizing in narrow/wide containers, large text, pointer and accessibility interaction; use preview or actual layout inspection for the final component. See [reference](components-and-modifiers.md).
- [ ] Navigation and back stack: Test direct launch/deep link, back/up, duplicate navigation, recreation, nested stacks and denied/malformed route; validate manifest links and external caller trust. See [reference](navigation-and-back-stack.md).
- [ ] Adaptive layouts and window sizes: Test required compact/medium/expanded and applicable larger widths, compact height, landscape, resizing/fold where supported, large font and keyboard; record actual window size, not marketing device name. See [reference](adaptive-layouts.md).
- [ ] Window insets and edge-to-edge: Check gesture and three-button navigation, keyboard shown/hidden, rotation, cutout and target-specific edge-to-edge behavior. See [reference](window-insets-and-edge-to-edge.md).
- [ ] Accessibility and semantics: Test semantics and real TalkBack/keyboard where required; visual screenshot or content description alone is not accessibility acceptance. See [reference](accessibility-and-semantics.md).
- [ ] Lazy layouts and lists: Test reorder/insert/delete, scroll restoration, heterogeneous items, empty/large lists and rapid updates. See [reference](lazy-layouts-and-lists.md).
- [ ] Animations and gestures: Test interruptions, rapid toggles, cancellation, multi-touch and deterministic clock-driven tests if supported. See [reference](animations-and-gestures.md).
- [ ] Graphics and custom drawing: Validate on representative densities/sizes, rapid data updates, idle rendering and measured frame timing; test hit mapping and accessible actions. See [reference](graphics-and-custom-drawing.md).
- [ ] Compose performance and profiling: Record device, build, data, iterations and before/after distributions; avoid claiming improvement from noisy single run. See [reference](performance-and-profiling.md).
- [ ] Views interoperability: Test repeated attachment/recycling, navigation and configuration changes, and actual interoperability rather than previews alone. See [reference](views-interoperability.md).
- [ ] Previews and UI tooling: Verify preview if available, then relevant emulator/physical-device runtime; no forced IDE or plugin install. See [reference](previews-and-ui-tooling.md).

Report PASS, FAIL, NOT VERIFIED or not applicable per required check, with command, variant/device if relevant, artifact/snapshot and limitations. No invented gates or passing claims.
