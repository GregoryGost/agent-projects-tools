# Critical review

- [ ] Identify exact Go module revision, device/TUN/Bind implementation, peer/config ownership, OS capabilities, addresses, endpoint route and supported protocol. Verify actual upstream APIs and license.
- [ ] Preserve upstream WireGuard cryptography, handshake, rekey, timers and UDP semantics; no homemade crypto, TCP switch, parallel rekey or protocol downgrade. Distinguish device started, peer handshake, and observed data plane.
- [ ] Prove tun.Device and conn.Bind buffer/offset/batch, event, socket and Close/wakeup contracts for the selected revision. Bound queues and ensure cleanup of device, peers, TUN, UDP sockets and goroutines without double close.
- [ ] Reconcile OS or app routes and AllowedIPs (outbound longest prefix and inbound source authorization) including IPv6/default/exclusions, peer overlap and outer endpoint reachability. Prevent routing loops and unauthorized fallback during config updates and handover.
- [ ] Protect and bind outer sockets only as selected platform requires; handle roaming, NAT keepalive, key changes, session generation and stale callbacks. Redact keys and configuration dumps.
- [ ] Verify authorized interoperable peer handshake and real traffic in both directions, negative AllowedIPs, loss/rekey, network change, MTU, teardown and resource balance; report limitations.

- [ ] Test malformed configuration after a destructive replace or partial update, failed rebind, reconciliation of effective device/OS routes and protection of replacement sockets; verify that no raw IPC/parse error discloses keys.
- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.
