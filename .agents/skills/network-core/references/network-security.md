# Network trust boundaries and overload

Identify trusted ingress origin separately from packet-provided labels; validate authenticated peer and allowed source/destination against actual policy. Treat malformed input, amplification, spoofing, queue/memory exhaustion and unintended bypass as failure cases. Restrict privileges and captures, redact secrets and sensitive endpoints/payloads. Do not weaken cipher, authentication, firewall, IPv6 or DNS policy as an error recovery. Missing protection/fallback policy is an unresolved design gap.

Use the actual project contract and version-matched [primary sources](official-sources.md).
