# Android UI/UX rules

Activate only through exact android_ui_ux.md Active Rules entry, android-ui-ux Active Stack Profiles entry, or enabled Android UI/UX Profile naming the exact pair. File presence is not activation.

## Required skills

- android-ui-ux
- apple-hig-design

Validate the complete transitive dependency closure through material_dependencies.md. Select apple-hig-design independently in Active Skills; apple_design.md is not required.

## Design and verification constraints

- Determine actual user outcome, approved design, affected journeys, UI toolkit, supported OS/window/input configurations, accessibility baseline and allowed changes. Do not silently redesign, add features, collect data, install tools or change dependencies.
- Respect Android system behavior, applicable accessibility/security requirements and existing design contract. Use Material guidance according to the actual design system/version; apply Apple HIG as transferable reasoning, never an iOS implementation contract. Attribute material adaptations and report conflicts.
- Use coherent semantic tokens and appropriate component roles, preserve necessary data density and define observable state, recovery, navigation, input and adaptive behavior. Do not claim success before the authoritative outcome supports it.
- Check actual interaction bounds, semantics, text scaling, contrast, alternatives to color/gestures, focus, relevant themes, localization, insets and motion. Verify supported platform/version exceptions; do not assert conformance without evidence.
- Verify authorized changes on the final saved snapshot with representative applicable runtime and accessibility evidence; screenshots, previews and builds alone are insufficient. For design-only tasks review the design and identify runtime evidence not performed. Required unavailable checks are NOT VERIFIED.
- Coordinate only with independently active android-core, android-compose, android-testing, android-security, android-vpn, ui-ux-review and apple_design.md. Native UI is not a browser surface. Preserve request routing, architecture gates, resource ownership and cleanup.
