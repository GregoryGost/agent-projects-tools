# CI and device matrix

- Derive required combinations from min/target/API behavior, ABI, page size, variants, screen/accessibility and hardware requirements. Avoid meaningless full Cartesian product; specify coverage rationale and untested combinations.

- Pin chosen system image, runner and test dependencies, isolate devices and collect reports/logs/artifact hashes. CI provisioning/remote farms are authorized separately; don't silently change SDKs.

- Use focused tests plus required regression suite on final saved snapshot; record test count, skipped/failures, device properties and original flake. Retry only as documented diagnostic, not to hide failure.

- Mark absent required device/tool/credential or blocked run NOT VERIFIED; cleanup owned infrastructure and don't publish/deploy by default.

## Primary sources

- https://developer.android.com/training/testing/fundamentals/strategies
- https://developer.android.com/studio/test/managed-devices
- https://developer.android.com/tools/adb
