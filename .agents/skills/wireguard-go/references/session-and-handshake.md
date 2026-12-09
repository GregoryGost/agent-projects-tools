# Handshake, rekey, timers and keepalive

WireGuard initiates handshakes as needed and rotates keys using its built-in timers. PersistentKeepalive is optional for NAT/firewall reachability; it is not an application health check. Do not trigger continuous handshakes or layer an extra rekey FSM. Distinguish last-handshake timestamp, encrypted bytes and verified application traffic; account for silent idle peers. Bound retries/reconnect at session layer only where needed; handle endpoint unreachable and key rotation according to policy.

Verify the actual selected version and [primary sources](official-sources.md).
