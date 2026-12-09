# CI and reproducible builds

- Use committed Wrapper and approved distribution checksum, pinned toolchain/SDK/NDK and reviewed dependency repositories/locks/verification metadata as selected. Record runner OS/architecture/JDK and effective variants; don't infer bit-for-bit reproducibility without measuring it.

- Provision SDK/emulator and accept licenses only through authorized environment policy. Keep signing keys/credentials outside logs/artifacts; use least CI permissions. Cache by compatible inputs, do not reuse mutable release outputs across identities.

- Use explicit compile/lint/test/package gates and retain reports, artifacts, mapping/symbols and hashes as required; build and device validation are separate. A dry-run or successful sync isn't a test.

- Verify clean isolated CI environment when available; stop owned emulators/log collectors, report blocked checks and don't deploy/publish without authorization.

## Primary sources

- https://docs.gradle.org/current/userguide/gradle_wrapper.html
- https://docs.gradle.org/current/userguide/dependency_verification.html
- https://developer.android.com/build/building-cmdline
- https://developer.android.com/studio/test/managed-devices
