# Custom VPN engine contract

- Select supported protocol/implementation by explicit product need and trusted maintained dependencies; Android VpnService provides packet interface, not automatic WireGuard/IPsec/L2TP implementation. Do not invent cryptography or substitute protocol without authorization.

- Define backend capabilities, endpoint/auth handshake, TUN FD contract, socket protection callback, network migration, routing and state/error events, lifecycle and resource ownership. Verify actual engine API and version; adapter layer only if useful.

- Native engines require selected native language/JNI/cgo materials and real ABI/runtime evidence. Keep private keys/credentials out of logs and review native TLS/crypto policy. Stop component work without unloading resident Go runtime.

- Test success and negative handshake, protected transport, cancellation/start failure, repeat sessions, profile switch and selected route/DNS policy.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/privacy-and-security/cryptography
- https://developer.android.com/ndk/guides/jni-tips
