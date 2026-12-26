# Logging and tracing

Verify a compatible SLF4J provider and Logback configuration. Avoid bridge loops and duplicate appenders. Use parameterized structured events with controlled fields. Restore prior MDC after asynchronous work and test Reactor or OpenTelemetry context across boundaries. Avoid duplicate spans from manual and agent instrumentation.

Loki labels should describe stable dimensions. Keep high-cardinality correlation values in controlled fields where allowed. Check GELF encoding, transport, payload size, loss behavior, TLS and backpressure. Bound asynchronous appenders and test drain on shutdown. Redact before data reaches any sink.
