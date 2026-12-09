# Emulators and managed devices

- Use configured AVD/system image/API/ABI and hardware acceleration/headless support in actual runner; Gradle-managed devices are optional. Provision images/licenses only under authorization.

- Start only owned emulator, identify serial, wait with deadline for ADB and actual boot readiness (e.g. sys.boot_completed plus required services). Device online is not boot completed.

- Use isolated writable data/snapshot policy and unique ports where needed. Don't wipe shared AVDs or rely on stale snapshots; record page-size image and device properties for native checks.

- Stop owned emulators and collectors on success/failure; report unavailable acceleration/image/boot as NOT VERIFIED, not PASS.

## Primary sources

- https://developer.android.com/studio/run/emulator-commandline
- https://developer.android.com/studio/test/managed-devices
