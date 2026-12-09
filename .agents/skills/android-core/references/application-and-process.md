# Application and process ownership

- Application is process-scoped, not an installed-app singleton across multiple processes; inspect android:process and actual IPC. A process can disappear without final callbacks. Do not persist essential state only in globals, services or ViewModel.

- Keep startup small and defer expensive initialization; distinguish application Context from themed/window-bound Context. Never retain a short-lived component through singleton, listener or static field.

- Reconstruct persistent data from its authoritative store on restart. Treat cached process state and pending operations as disposable unless the product requires explicit durable recovery.

- Validate cold start, recreation and real process restart; do not treat force-stop, rotation and OS process reclaim as equivalent.

## Primary sources

- https://developer.android.com/guide/components/activities/process-lifecycle
- https://developer.android.com/guide/topics/manifest/application-element
