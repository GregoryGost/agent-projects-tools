# Ownership, resource lifecycle and cleanup

- For memory, file/stream/socket/handle, mutex, thread, mapping and registered callback define acquisition, initialized/started state, owner, borrow duration, transfer, shutdown and release functions. State whether failure leaves inputs/outputs unchanged, partially initialized or consumed.
- Release only resources actually acquired and still owned, with correct API and order. Close dependents before their owners; cancel/unregister and drain callbacks/workers before releasing reachable state. A close return may indicate a relevant error; do not blindly retry close on platforms where descriptor reuse is possible.
- Keep cleanup paths explicit and short. A forward goto to a local cleanup label is appropriate for staged C acquisition when it reduces duplicated cleanup; avoid jumping into invalid initialization or VLA scope. Alternatively use simple structured returns where they are clearer.
- For partial initialization record completed stages or use safe sentinel values supported by the actual API. Preserve the primary error when cleanup also fails and report cleanup failure as required; never swallow it merely to return success.
- Define init/destroy/reuse/idempotence only when the API actually promises it. Do not call destroy on uninitialized synchronization primitives or double-close a handle. Do not close borrowed/shared resources.
- At FFI/module boundaries document allocator, thread affinity and release function. A caller-owned buffer is not owned simply because the callee stores its address.
- Tool/process cleanup follows AGENTS.md and request routing: track owned temporary sessions, verify shutdown when observable, never kill shared processes by name. No extra production lifecycle features without verified need.
