# Network and failure injection

- Define failure oracle and select lowest faithful boundary: fake transport for logic, isolated test server for protocol, emulator/physical network changes for actual ConnectivityManager and VPN behavior.

- Inject timeout, disconnect, partial response, retry, authentication failure and cancellation relevant to contract. Use bounded controlled fixtures; no unapproved external load or traffic capture.

- Test IPv4/IPv6, captive portal, DNS, handover or local-network permissions only when required; do not change unrelated network/device or simulate success through a mocked network flag.

- Restore owned network/test resources, record timeline and outcome; distinguish network absence from backend error.

## Primary sources

- https://developer.android.com/develop/connectivity/network-ops/reading-network-state
- https://developer.android.com/studio/run/emulator-console
