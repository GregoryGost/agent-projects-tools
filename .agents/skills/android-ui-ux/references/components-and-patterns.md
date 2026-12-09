# Components and interaction patterns

- Select a component by semantics: button for action, checkbox for independent selection, radio group for exclusive choice, switch for an immediate binary setting, input for editing; confirm actual domain semantics.
- Choose a dialog for a focused modal decision, a sheet for suitable contextual tasks, a snackbar for transient feedback (and undo when supported), inline errors for repair. Never hide persistent critical information in a short-lived message.
- Use labels or accessible names that describe outcomes, clear selected/disabled/loading states, and a visible way to dismiss when appropriate.
- Prefer the current component library; if custom, verify focus, role, state, keyboard, touch and assistive actions in actual runtime.
- Check destructive action distinctions, cancellation, duplicate activation, long content and scroll behavior. Read specific Material/Android guidance for the component and actual version.

## Primary sources and applicability

- https://m3.material.io/
- https://developer.android.com/design/ui/mobile
- https://developer.apple.com/design/human-interface-guidelines/buttons

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
