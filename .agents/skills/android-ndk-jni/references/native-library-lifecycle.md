# Native library and runtime lifecycle

- Distinguish app process/ART library/class loader lifetime from session-owned native resources. JNI_OnUnload is not a reliable general shutdown hook; its context may be constrained. Use explicit component stop with thread/callback drain and released references.

- Do not dlclose/unload while any thread, callback, pointer, TLS destructor or runtime can execute code in the library. Reinitialization is a documented API contract, not assumed after unloading or failed load.

- For an actual Go c-shared library coordinate active go-cgo: do not unload or try to restart a resident Go runtime; stop only owned session resources and leave library/runtime resident for process lifetime.

- Validate repeat sessions, failed startup, owner teardown and process restart. A successful stop does not prove a library can unload.

## Primary sources

- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/invocation.html
- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/ndk/guides/stable_apis
- https://pkg.go.dev/cmd/cgo
