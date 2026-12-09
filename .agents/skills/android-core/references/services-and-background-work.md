# Services and background work

- Choose operation lifetime first: in-process scope, bound component, started/foreground service, or durable scheduled work. Service callbacks run on the main thread unless work is explicitly moved. A foreground service is not an unlimited worker or process immortality guarantee.

- Distinguish startId, started versus bound ownership and onUnbind/stop semantics. For FGS verify target/device launch restrictions, type and permissions, notification/channel and promotion deadline; handle denied starts. Never choose an unrelated type to evade restrictions.

- Use WorkManager for eligible deferrable persistent work, not an exact timer or continuously running VPN. Define constraints, idempotency, retries/backoff and unique work policy when required.

- Check cancellation, repeated start, partial startup, process restart, background restriction and clean stop; stop only owned work and report missing runtime evidence.

## Primary sources

- https://developer.android.com/develop/background-work/background-tasks
- https://developer.android.com/develop/background-work/services
- https://developer.android.com/develop/background-work/services/fgs
- https://developer.android.com/topic/libraries/architecture/workmanager
