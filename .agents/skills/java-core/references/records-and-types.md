# Records, sealed types and generics

A record fixes component references. Validate and normalize compact-constructor parameters before implicit assignment. Copy mutable inputs on entry and avoid returning mutable internals. `List.copyOf` rejects null elements and shares the elements. Arrays need both a copying policy and explicit content equality if value semantics are required.

Check generated `equals`, `hashCode` and `toString` for identity, scale and secrets. Review Lombok-generated methods after processing, particularly on bidirectional associations. Avoid unstable keys. A new permitted subtype can break exhaustive consumers, including binaries compiled before the change.

Use bounded wildcards for producers and consumers when they make callers safer. Keep unchecked casts localized with proof of the runtime type. Check erased signatures, inference and overload resolution with a real caller.
