# VPN foreground service and notifications

- Verify actual device/target FGS startup/promotion restrictions, manifest declaration, base and type-specific permissions, notification channel and service lifecycle. On applicable Android versions an active/configured VPN may qualify for systemExempted (API 34 type); verify actual criteria, do not declare it as a blanket exemption. Do not misuse dataSync or specialUse to evade restrictions.

- Handle startForegroundService promotion deadline and denied background launches; choose allowed entry and system-started always-on behavior. Android 13+ notification permission affects notification visibility, not requirement to supply FGS notification; verify actual target behavior.

- Publish accurate ongoing state and user stop/control as required; protect PendingIntent and redact secrets. Demote/stop foreground service only at appropriate lifecycle boundary, close owned resources, and do not assume FGS makes process/network immortal.

- Test allowed and denied starts, notification denied, background/foreground transitions, system stop/revoke and repeated service teardown on selected APIs.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/develop/background-work/services/fgs/service-types
- https://developer.android.com/develop/background-work/services/fgs/launch
- https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start
- https://developer.android.com/develop/ui/views/notifications/notification-permission
