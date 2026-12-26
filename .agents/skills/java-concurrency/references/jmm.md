# Publication and queue topology

Identify the happens-before edge for every handoff. Submission publishes earlier actions and successful `Future.get` observes computation results. Later mutations of the submitted object need separate coordination. Volatile visibility does not make a check and update atomic. Protect related fields under one invariant.

For JCTools use a bounded queue matching actual producers and consumers (SPSC, MPSC, SPMC or MPMC). Count retries and fallback writers. Handle failed offers and empty polls, check relaxed-operation semantics and define wakeup and idle behavior. Compare with a standard blocking queue under realistic contention before adopting.
