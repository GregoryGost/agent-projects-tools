# Previews and UI tooling

- Build previewable content from explicit fake UI state; avoid real network, storage or DI initialization in preview. Use supported preview parameters for light/dark, font scale, size and empty/error/loading states.

- Preview and Layout Inspector depend on actual Compose/Studio tooling. Distinguish rendering preview from runtime, semantics and instrumentation; do not introduce preview-only production behavior to hide design errors.

- Select actual device/window/API and saved snapshot for runtime inspection. IDE unavailability is a limitation, not permission to claim clean diagnostics.

- Verify preview if available, then relevant emulator/physical-device runtime; no forced IDE or plugin install.

## Primary sources

- https://developer.android.com/develop/ui/compose/tooling/previews
- https://developer.android.com/develop/ui/compose/tooling/debug
