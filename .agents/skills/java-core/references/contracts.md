# Nullness, time, numbers and failures

Check package or module `@NullMarked` coverage, nullable type arguments and third-party unspecified types. JSpecify describes types for tooling. Validate untrusted data at runtime. Use `Optional` for meaningful absence and keep missing, malformed and failed results distinct.

Use `Instant` for points in time, an explicit zone for local rules, a testable `Clock` and elapsed `System.nanoTime()` differences for in-process budgets. Exercise DST gaps and overlaps. Choose decimal scale and rounding at contract boundaries. `BigDecimal.equals` is scale sensitive.

Close owned handles with try-with-resources, preserve the original cause and suppressed failures. Do not close borrowed resources. Document ownership, effects, cancellation and units in public Javadoc where the signature is insufficient.
