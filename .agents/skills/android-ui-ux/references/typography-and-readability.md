# Typography and readability

- Use project text roles and Android scalable text units (sp); use dp for layout geometry and scalable line height with text. Avoid deriving text size by multiplying a single fontScale factor or using fixed pixel/height assumptions.
- Android 14 supports nonlinear scaling up to 200%; test the available maximum on supported devices and combinations with display size, short windows and long localized text. Do not assume 200% is available on every older OS.
- Choose line heights/weights and wrapping for legibility; avoid truncating required labels, errors and values without an accessible way to recover the full meaning. Do not shrink text to force fit.
- Preserve numerical alignment and meaningful units; support script glyphs, bidi text and plural forms via locale-aware resources.
- Verify actual rendered metrics and screen-reader content. HIG typography roles inform hierarchy, not Android font sizes or font licenses.

## Primary sources and applicability

- https://developer.android.com/about/versions/14/features#non-linear-font-scaling
- https://developer.android.com/guide/topics/ui/accessibility/apps
- https://developer.android.com/develop/ui/compose/designsystems/material3
- https://developer.apple.com/design/human-interface-guidelines/typography

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
