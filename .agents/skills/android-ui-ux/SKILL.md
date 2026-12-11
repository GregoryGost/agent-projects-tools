---
name: android-ui-ux
description: "Use for Android mobile UI/UX design, Material 3 and Expressive, adaptive layout, accessibility, interaction design, design systems and platform-aware Apple HIG adaptation, independent of UI toolkit."
---

# Android UI/UX

Read AGENTS.md, AGENT_PROJECT.md and approved product/design documents. Apply android_ui_ux.md only when independently active. The skill supports design-only, implementation and read-only review of existing interfaces; the current request determines allowed actions. File presence, SDK/library presence or mention of UI/HIG is not activation.

Scope: mobile Android apps on supported phones, tablets, foldables and resizable windows. Specialized Wear OS, TV, Automotive and XR interfaces require their own applicable design contracts and official guidance; this skill does not claim coverage of them. For hybrid apps distinguish native and embedded web behavior.

## Required Dependencies

- apple-hig-design

Validate the complete transitive closure through material_dependencies.md before applying this skill; the Apple skill must be independently active through its exact Active Skills entry. Its own apple_design.md rule is not required.

## Workflow

1. Establish authorized scope, user outcome, app surface, approved design contract, actual toolkit, supported OS/window/input/accessibility matrix and known gaps. Separate requirements, evidence, assumptions and proposed changes.
2. Use Android platform behavior and applicable accessibility/security requirements as constraints; Material guidance and existing design tokens as appropriate; Apple HIG for transferable design intent. Read relevant HIG references and applicable official source sections. Do not copy iOS metrics, assets, APIs, gestures or visual style as Android requirements.
3. Define journeys, navigation, hierarchy, components/tokens, content, adaptive behavior and meaningful state/recovery before changing UI. Preserve task-critical density, accessibility and actual domain outcomes; no speculative features, migrations, telemetry or new libraries.
4. Choose accessible native/project components when suitable; design alternatives for touch, complex gestures, focus, text enlargement, localization, themes, system insets and motion as applicable. Resolve conflicting requirements explicitly, never weaken applicable requirements or silently change an approved design.
5. Produce observable acceptance criteria and verify the final saved snapshot for authorized implementation within the actual device/window/API/variant matrix. Design-only work reviews the design, not an imaginary runtime. Screenshots, previews and successful builds alone do not prove UX, accessibility or performance.
6. Report location, user outcome, evidence, source/requirement, consequence, smallest correction and verification; required unavailable checks are NOT VERIFIED. Preserve request routing, architecture gates, tool/device ownership and cleanup. No implicit activation or installations.

## Reference routing

Load only relevant references; use exact component/platform sources for disputed or version-dependent claims.

| Topic | Reference |
| --- | --- |
| Design principles and decision authority | references/design-principles.md |
| User research and user flows | references/ux-research-and-user-flows.md |
| Information architecture | references/information-architecture.md |
| Design system and tokens | references/design-system-and-tokens.md |
| Material 3 and Expressive | references/material3-and-expressive.md |
| Apple HIG adaptation for Android | references/apple-hig-adaptation.md |
| Visual hierarchy and composition | references/visual-hierarchy-and-composition.md |
| Typography and readability | references/typography-and-readability.md |
| Color and theming | references/color-and-theming.md |
| Shapes, surfaces and elevation | references/shapes-surfaces-and-elevation.md |
| Spacing and layout | references/spacing-and-layout.md |
| Adaptive design | references/adaptive-design.md |
| Navigation and system behavior | references/navigation-and-system-behavior.md |
| Components and interaction patterns | references/components-and-patterns.md |
| Touch, gestures and input | references/touch-gestures-and-input.md |
| Motion and haptics | references/motion-and-haptics.md |
| Accessibility and inclusive design | references/accessibility-and-inclusive-design.md |
| Forms, settings and onboarding | references/forms-settings-and-onboarding.md |
| Interaction states and feedback | references/interaction-states-and-feedback.md |
| UX writing and localization | references/ux-writing-and-localization.md |
| System UI and notifications | references/system-ui-and-notifications.md |
| Data visualization | references/data-visualization.md |
| Privacy and trust | references/privacy-and-trust.md |
| Perceived performance | references/perceived-performance.md |
| Prototyping and design handoff | references/prototyping-and-design-handoff.md |
| Usability and visual testing | references/usability-and-visual-testing.md |
| Critical review | references/review-checklist.md |
| Primary sources | references/official-sources.md |

## Optional coordination

Independently active android-core owns OS/architecture, android-compose owns Compose implementation, android-testing owns test mechanics/device evidence, android-security owns trust/enforcement and android-vpn owns VPN domain state. Independently active ui-ux-review supplies additional general review criteria; its browser checks apply only to web surfaces. apple_design.md is optional. No Compose, Views framework, test tool, Material migration, accessibility service installation or external design tool is implied.
