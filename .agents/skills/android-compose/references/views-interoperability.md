# Views interoperability

- Use AndroidView/AndroidViewBinding and ComposeView with actual lifecycle/owner when mixing toolkits. Create Views in factory, update idempotently; avoid retaining Activity/View across composition or using update for one-time work.

- Select ViewCompositionStrategy for host lifecycle/recycling and release resources/listeners on disposal/reuse per supported API. Check AndroidView reuse callback semantics for version.

- Preserve focus, insets, accessibility and state across both toolkits; no duplicate event/observer registration or nested ownership confusion.

- Test repeated attachment/recycling, navigation and configuration changes, and actual interoperability rather than previews alone.

## Primary sources

- https://developer.android.com/develop/ui/compose/migrate/interoperability-apis/views-in-compose
- https://developer.android.com/develop/ui/compose/migrate/interoperability-apis/compose-in-views
