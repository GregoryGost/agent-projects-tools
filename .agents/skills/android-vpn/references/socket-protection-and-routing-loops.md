# Protected transport and routing loops

- For app-owned VpnService, keep outer transport sockets out of the tunnel. Call the correct protect(socket/datagram socket/raw FD) before connecting/using that transport; check boolean result and fail setup safely if false (e.g. lost preparation). Protect each replacement socket, including engine-created transport where required.

- protect affects that socket, not every DNS lookup or connection in the process. Do not protect user/application payload sockets indiscriminately or call allowBypass to fix a transport loop. Bind to chosen underlying Network before connect as appropriate and resolve endpoint on the matching network.

- Trace actual inner versus outer traffic and socket owner; ensure reconnect, DNS, pre-connect and network handover use the intended path. No assumption process-wide binding is harmless.

- Test transport after full-tunnel route install, replacement and revoked permission; observe no recursive TUN traffic and intended endpoint reachability; fail rather than silently bypassing policy.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/Network
- https://developer.android.com/develop/connectivity/vpn
