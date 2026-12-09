# ADB and device management

- Inspect adb devices -l and select explicit -s SERIAL for device-targeted commands; authorize device, package and action (install, launch, grant, clear, settings, network changes). An attached device is not permission to modify it.

- Verify actual APK identity, package/version/signer as relevant; inspect OS/API/ABI and runtime page size when native. Installation can replace data or fail on signing/version mismatch; do not uninstall or clear to fix without consent.

- Use bounded subprocesses; distinguish shell exit status, app/instrumentation outcome and asynchronous operation. Capture targeted/sanitized output, avoid broad dumps of user data.

- Stop only owned ADB shell/logcat sessions and forwards/reverses created for the task; never kill shared ADB server or other devices by default.

## Primary sources

- https://developer.android.com/tools/adb
- https://developer.android.com/tools/apksigner
