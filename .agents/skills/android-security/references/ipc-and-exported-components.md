# IPC and exported components

- Inspect effective export, component permissions and caller authentication for Activities, Services/Binder/AIDL, Receivers and ContentProviders. Set android:exported explicitly for manifest components as applicable, private where no external contract; exported requires explicit authorization and validated data. Verify target-specific manifest and dynamic receiver flags rather than relying on changing defaults. Intent filter is not authorization.

- On Binder transaction verify real calling UID/permission and authorized identity before clearCallingIdentity; restore in finally. Do not trust supplied package/UID strings, and revalidate caller for each sensitive action; shared UID/delegation may matter.

- Validate parcel sizes, URI, arguments, state and operation authorization; account for concurrent Binder threads and reentrancy. Avoid privileged confused-deputy behavior and broad URI grants.

- Test authorized/untrusted callers, malformed/missing inputs and denied permissions on release variant; no privileged production probes without authorization.

## Primary sources

- https://developer.android.com/privacy-and-security/risks/android-exported
- https://developer.android.com/privacy-and-security/risks/access-control-to-exported-components
- https://developer.android.com/guide/components/aidl
- https://developer.android.com/reference/android/os/Binder
