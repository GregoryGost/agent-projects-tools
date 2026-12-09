# Physical device testing

- Identify authorized device serial, OS/patch, ABI, hardware features, OEM restrictions and existing data. Reserve emulator and real hardware tests for their actual capabilities; no assumptions about user-owned devices.

- Verify app install/signing, permissions, background behavior, network handover, hardware-backed keys, sensor/device-specific behavior where requirements call for it. Do not enable privileged settings/root or change accounts.

- Test only agreed scenarios, avoid logging identifiers/secrets; preserve unrelated apps/data/settings and restore authorized reversible changes.

- Record exact device and scenario limits; a single model cannot prove behavior across OEMs, and emulator results cannot substitute for required hardware.

## Primary sources

- https://developer.android.com/studio/run/device
- https://developer.android.com/about/versions
