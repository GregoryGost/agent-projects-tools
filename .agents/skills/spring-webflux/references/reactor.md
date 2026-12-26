# Demand and scheduler boundaries

Keep blocking JDBC, JPA, Jedis and synchronous file calls off the event loop. Wrap unavoidable work lazily, for example with `Mono.fromCallable`, schedule the source on the approved bounded worker scheduler and enforce a downstream budget. A scheduler change alone cannot make a driver cancellable.

Choose `concatMap` for serial work or bound `flatMap` concurrency and prefetch. Ordered output can still accumulate waiting results. Include retries and hot producers in capacity estimates. Avoid detached `subscribe()` calls in managed request paths. Use Reactor Context for per-subscription state.
