# Pointer selection and asynchronous work

| Relationship | Review |
| --- | --- |
| Borrowed `T*` | Bound use to the guaranteed lifetime of the owner or caller. |
| Persistent `TObjectPtr` | Use an appropriate `UPROPERTY` on a GC-visible owner and verify the full reference chain, including nested structs. |
| `TWeakObjectPtr` | Resolve at use and handle an expired object. |
| `TSoftObjectPtr` | Distinguish an unresolved path from a loaded object and manage residency separately. |
| `TStrongObjectPtr` | Justify retention from native code, release promptly and check cycles. |
| `TSharedPtr` or `TUniquePtr` | Apply native ownership semantics to ordinary C++ resources. |

Use `CreateDefaultSubobject` for constructor subobjects, `NewObject` for appropriate runtime UObjects and world spawning for actors. Check initialization and world validity separately.

For a long computation capture owned immutable inputs, schedule through the project's task system and return to the permitted thread before accessing engine state. Check weak owner, world and request revision at completion. Retaining memory alone gives no cross-thread permission. Remove callbacks on shutdown, avoid waiting on a thread needed for completion and test cancellation in flight. If Live Coding reinstantiates objects, invalidate or rebind cached pointers before continued use.
