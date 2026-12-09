# Diagnostics, counters and route explanation

For each important ingress/egress/action expose appropriate counters and reason codes, including session/generation, matched rule/source/prefix, endpoint and reject reason when safe. Provide an explain-route/test trace only when justified; it must reflect actual policy and state, not an independent inaccurate simulator. Sample/rate-limit diagnostics, avoid per-packet logging and sensitive payloads/keys. Capture at authorized points with direction, time, offload and drops; counters cannot independently prove absence of leaks. No automatic sniffer, remote telemetry, UI, API or storage subsystem.

Use the actual project contract and version-matched [primary sources](official-sources.md).
