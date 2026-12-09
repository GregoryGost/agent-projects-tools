# UX writing and localization

- Use concise, consistent, task-oriented labels in the declared project language; use verbs for actions and explain consequences when needed. Avoid implementation jargon unless the intended audience needs it.
- Error text identifies what happened, affected action/data and a safe next step. Do not expose secrets, stack traces or false certainty; preserve useful diagnostic identifiers according to policy.
- Use locale-aware string resources, plurals, number/date/unit formatting and bidi handling; do not concatenate fragments that translators cannot reorder.
- Verify long labels, non-Latin scripts and RTL, accessibility names and screen-reader pronunciation. Mirror directional affordances where appropriate, not all symbols or data.
- Preserve existing glossary and approved copy; don't invent new product commitments.

## Primary sources and applicability

- https://developer.android.com/design/ui/mobile
- https://developer.android.com/guide/topics/resources/localization
- https://developer.apple.com/design/human-interface-guidelines/writing

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).
