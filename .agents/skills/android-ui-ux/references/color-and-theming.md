# Color and theming

- Map meaning to semantic color roles and paired foregrounds rather than raw brand hex values. Define fallback and theme behavior for light, dark and dynamic palettes supported by the project. Dynamic color is an Android 12+ capability; check the actual toolkit/OS availability and brand policy, not a universal requirement. Use semantic pairs (such as primary/onPrimary and surface/onSurface) only as defined by the active design system.
- Check rendered contrast over actual composited backgrounds, including images, scrims, transparency and gradients; status and selection must also have text, icon or shape cues.
- Google accessibility guidance recommends 4.5:1 for text below 18sp regular or 14sp bold, 3:1 for qualifying larger text; do not interpret these as universal legal thresholds. Apply the project's required criteria and their exceptions, including non-text contrast where relevant.
- Respect system/theme preferences and don't introduce a toggle or override without authorization. Validate system-bar icon visibility.
- Record exact color pairs, state/theme and method of contrast measurement; one palette sample does not prove all screens.

## Primary sources and applicability

- https://developer.android.com/guide/topics/ui/accessibility/apps
- https://developer.android.com/develop/ui/compose/designsystems/material3
- https://developer.android.com/design/ui/mobile/guides/styles/themes
- https://www.w3.org/TR/wcag2ict/
- https://developer.android.com/design/ui/mobile/guides/styles/color

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
