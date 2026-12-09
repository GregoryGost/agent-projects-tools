# Permissions and Activity Result API

- Map feature to precise manifest, runtime, special-access or consent contract and device/target thresholds. Request only when needed, explain purpose, handle denial/permanent denial/revocation and partial grants; do not request everything on launch.

- Register Activity Result launchers consistently before the owner reaches its required state; keep request identity and restoration separate from the callback. Use selected platform contracts rather than deprecated startActivityForResult where migration is in scope.

- Re-check grants at the point of use; permission may change between check and operation. Handle SecurityException and lost access; no privileged fallback or settings automation without authorization.

- Check merged manifest and denial, grant, revoke, recreation and limited access on relevant versions; avoid destructive ADB grant/reset on user devices.

## Primary sources

- https://developer.android.com/training/permissions/requesting
- https://developer.android.com/training/basics/intents/result
