# Accessibility and semantics

- Provide meaningful role, state, action and label for interactive content; decorative images may use null contentDescription, meaningful non-text icons need localized labels. Avoid duplicating labels already exposed by text.

- Use standard semantics, focus traversal, touch targets (typically at least 48 dp for touch) and clear state/error announcement. Never convey state by color alone; support large fonts, contrast and keyboard/switch interaction.

- Merge/clear semantics only with a deliberate accessible contract; distinguish merged/unmerged trees for testing. Custom canvas and gesture controls need accessible equivalents.

- Test semantics and real TalkBack/keyboard where required; visual screenshot or content description alone is not accessibility acceptance.

## Primary sources

- https://developer.android.com/develop/ui/compose/accessibility
- https://developer.android.com/develop/ui/compose/accessibility/semantics
- https://developer.android.com/guide/topics/ui/accessibility/apps
