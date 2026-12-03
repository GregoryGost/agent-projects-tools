# Deployment, startup, shutdown and cancellation

Separate buildApp (composition without listen) from the runtime entrypoint (listen, exit/signal policy). Validate required configuration and initialize required dependencies before accepting traffic; don't start external work merely by importing a module. Bind host/port, TLS/proxy and readiness based on declared deployment, not a universal 0.0.0.0 default. Preserve systemd/container/orchestrator configuration; do not create or change deployment resources without authorization. Serverless adapter lifetimes differ; verify actual platform guidance instead of copying long-running process signal logic.

## Lifecycle ownership

- ready completes registration/boot; listen also binds the network. onReady runs during startup before requests, onListen is not used by ready/inject and is not the place for essential initialization.
- close initiates Fastify shutdown. Use preClose to release resources preventing closure (e.g. owned long-lived sockets/streams when appropriate), drain/terminate active work according to the selected close policy, then onClose for resources that must remain available until requests complete (e.g. owned DB pools). Verify hook order and forceCloseConnections/return503OnClosing behavior of the installed version.
- Define ownership for each resource, including injected/borrowed clients; only the owner closes it. Register cleanup as soon as acquisition permits; if boot partially fails, explicitly roll back acquisitions not yet registered/owned. Cleanup must be safe for partial initialization and repeated shutdown calls.
- Handle SIGTERM/SIGINT at the process boundary according to deployment policy. Await a single shutdown sequence, set/report failure and bound teardown with the declared deadline; avoid process.exit while responses/logs/resources are still flushing unless forced shutdown policy requires it. Remove owned signal listeners when appropriate. close-with-grace is an optional helper, not required. Coordinate readiness/draining with upstream routing and orchestrator grace period when applicable.

## Deadlines and cancellation

| Boundary | Meaning |
| --- | --- |
| connectionTimeout | Socket inactivity, not overall route time. |
| requestTimeout | Time to receive the request, not handler execution deadline. |
| headersTimeout | Node HTTP server header receive timeout; check applicable server/protocol options, not assumed a Fastify route option. |
| keepAliveTimeout | Idle keep-alive interval between requests (protocol/version dependent). |
| handlerTimeout | In supporting Fastify releases, app-level route lifecycle deadline; default/error and exclusions vary. Check installed version. |
| pluginTimeout | Plugin boot timeout; not an HTTP deadline. |
| upstream timeout | Client/DB/queue-specific connect/operation/deadline and cancellation behavior. |
| shutdown budget | Service-wide grace/drain deadline with an explicit forced-stop policy. |

Recent Fastify releases document handlerTimeout, request.signal, a default 503 timeout response and cooperative cancellation. Older v5 releases may lack those APIs. Verify actual declarations/docs before use; 404/custom not-found handlers and hijacked replies have special behavior. Aborting a signal does not forcibly interrupt JavaScript or drivers that ignore it. Bound upstream work, propagate supported signals and handle late completions/side effects safely. Client disconnect observation (onRequestAbort, raw request/response events and version-specific request.signal) is not a universal cancellation guarantee, especially after request body completion; test the actual real-network path. Remove owned listeners/timers. Do not add a second timeout framework when the existing implementation meets the contract.

## Deployment and diagnostics review

Inspect reverse proxy limits/trust, load balancer/ingress deadlines, readiness vs liveness if defined, graceful shutdown, log destination and resource budgets. Use project-declared deployment configuration and health checks; do not introduce database integrity sweeps, extra probes, monitoring or Kubernetes merely for a Fastify service. Verify readiness, startup failure, active-request drain, long-lived stream/WS termination, failure during close and repeat start/stop with tests when relevant. Only stop task-owned servers, children, containers and resources; check actual exit or port release where observable. Report unresolved cleanup separately from functional test results.

Sources: [Server](https://fastify.dev/docs/latest/Reference/Server/), [Hooks](https://fastify.dev/docs/latest/Reference/Hooks/), [Recommendations](https://fastify.dev/docs/latest/Guides/Recommendations/), [client abort](https://fastify.dev/docs/latest/Guides/Detecting-When-Clients-Abort/), [Node HTTP](https://nodejs.org/api/http.html), [close-with-grace](https://github.com/mcollina/close-with-grace).
