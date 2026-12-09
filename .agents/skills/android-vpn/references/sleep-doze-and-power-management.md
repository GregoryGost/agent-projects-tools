# Sleep, Doze and power management

- Treat screen off, Doze, app standby, background restrictions, process death and network idle/handover as distinct conditions. FGS does not grant unlimited network access or wakefulness; verify actual API/device policy and engine behavior.

- Use only needed keepalive/reconnect cadence and supported APIs, avoid perpetual wake locks or polling. If wake lock is justified, define bounded ownership, timeout/release and measure impact; no blanket battery-optimization exemption request.

- Resume by re-evaluating desired state, consent, network and session health; do not restart after explicit user stop. Handle timers using monotonic time as appropriate and account for delayed execution.

- Test screen-off/idle and actual Doze on authorized device, wake/reconnect and battery/CPU impact; restore any test-only power settings, report OEM coverage.

## Primary sources

- https://developer.android.com/training/monitoring-device-state/doze-standby
- https://developer.android.com/develop/background-work/background-tasks/awake
- https://developer.android.com/develop/connectivity/vpn
