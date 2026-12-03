# Logging and observability

Fastify integrates Pino. Enable/configure logging when creating the app according to project policy. In v5, a custom logger instance belongs in loggerInstance rather than the old instance-as-logger option; check exact version. Use request.log for request-correlated logs and app.log for lifecycle/background work; avoid redundant global console output. Prefer structured context, stable event names/messages, severity and the standard error field supported by the configured logger. Avoid double logging the same failure at each layer.

## Correlation and disclosure

- Decide request ID generation and whether an incoming header is trusted; a supplied request ID is not a verified identity. Sanitize/limit external correlation values where required, avoid collisions and preserve trace relationships. Verify requestIdHeader/genReqId behavior and proxy policy.
- Keep secrets out of log fields, messages, URLs/query strings and error causes. Pino redaction operates on structured paths, not arbitrary interpolated strings; test configured serializers and actual output for authorization, cookies, passwords, API keys and private data. Do not log full request bodies by default or enable verbose production logs as a diagnostic shortcut.
- Use child loggers with bounded relevant context. A request logger must not leak user or tenant data into unrelated requests. Avoid unsafe serializers that can throw or access missing fields; check log destination/transport ownership, buffering, flush and backpressure.
- Follow project log level, retention, access and disclosure policy. Pretty formatting for local diagnostics is optional, not a requirement for production.

## Metrics and tracing (if selected)

Observe request duration, rate, errors, resource saturation, event-loop lag and external dependency latency using existing instrumentation. Prefer bounded route templates and status/method labels over raw URLs, resource IDs, request IDs or user identifiers. Verify metric units, histograms and cardinality. Correlate trace context across supported clients and jobs without exporting secrets or trusting arbitrary external trace headers as identity. Verify initialization order/instrumentation coverage and flush/close owned telemetry exporters. @fastify/otel and OpenTelemetry SDK are possible integrations; don't require them, start an exporter or change production log policy outside the request.

## Example

```ts
import type { FastifyRequest } from 'fastify'

export function logLookupFailure(request: FastifyRequest, err: Error) {
  request.log.warn({ err, operation: 'item_lookup' }, 'Item lookup failed')
}
```

Only log an error object when its configured serialization/redaction and content are safe; otherwise log a sanitized error code/context. Do not copy this example into a handler that already logs the failure.

Review startup, request, error and shutdown logs together; verify effective log config and safe structured payloads. Metrics/traces are optional, not proof of correct service behavior.

Sources: [Fastify Logging](https://fastify.dev/docs/latest/Reference/Logging/), [Pino](https://getpino.io/), [Pino redaction](https://github.com/pinojs/pino/blob/main/docs/redaction.md), [@fastify/otel](https://github.com/fastify/otel), [OpenTelemetry JS](https://opentelemetry.io/docs/languages/js/).
