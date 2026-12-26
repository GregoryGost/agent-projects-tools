# Stream pipelines

Define encounter order, duplicate-key policy, null handling and mutability of the result. `Stream.toList()` returns an unmodifiable list. Request a concrete mutable collection when mutation is required. Close I/O-backed streams in the consuming scope, including on early termination.

Use stateless transformations. A count may skip intermediate stages, including `peek`. Make business effects explicit. Check identity and associativity of reductions against partitioned inputs. Use parallelism only with measured benefit and a known scheduling and contention model. Avoid blocking I/O in shared fork-join work.
