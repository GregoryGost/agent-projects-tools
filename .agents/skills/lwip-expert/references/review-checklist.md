# Critical review

- [ ] Identify exact lwIP tag/fork, lwipopts.h, port/sys_arch, enabled protocols/APIs, NO_SYS/core-locking, callbacks and scheduler. Verify actual feature and ABI matrix before assuming upstream behavior.
- [ ] Respect execution context: raw API and core-owned state require the documented core thread/lock or single main loop; netconn/socket thread-safety has per-object restrictions. Do not block core callbacks or call unsupported APIs from IRQ/foreign threads.
- [ ] Prove each pbuf chain/reference, headroom, mutable lifetime, ownership on enqueue, callback return, send failure and custom free. Bound pools and queues, use actual API semantics and avoid unverified zero-copy.
- [ ] Model netif/PCB/PPP lifecycle, timers, cancellation and callback context. Distinguish PPP link, auth and network protocol readiness; verify L2TP role/version/features and separate IPsec security from L2TP/PPP.
- [ ] Handle loss, timer scheduling, fragmentation, backpressure, memory allocation failure and teardown on actual port. No silent protocol downgrade, unprotected L2TP fallback or unsafe cross-language pointer retention.
- [ ] Validate authorized target build/runtime, real packet exchange and selected PPP/L2TP peer interoperability, core-thread assertions, memory/pbuf/PCB balance and repeated shutdown. Do not claim support from header presence.

- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.
