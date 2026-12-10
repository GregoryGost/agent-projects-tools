# lwIP Expert rules

Activate only through exact lwip_expert.md Active Rules entry, lwip-expert Active Stack Profiles entry, or enabled lwIP Expert Profile naming the exact pair. File presence is not activation.

## Required skills

- lwip-expert
- network-core
- c-core

Required rules (independently active):
- .agents/rules/network_core.md
- .agents/rules/c_core.md

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Identify exact lwIP tag/fork, lwipopts.h, port/sys_arch, enabled protocols/APIs, NO_SYS/core-locking, callbacks and scheduler. Verify actual feature and ABI matrix before assuming upstream behavior.
- Respect execution context: raw API and core-owned state require the documented core thread/lock or single main loop; netconn/socket thread-safety has per-object restrictions. Do not block core callbacks or call unsupported APIs from IRQ/foreign threads.
- Prove each pbuf chain/reference, headroom, mutable lifetime, ownership on enqueue, callback return, send failure and custom free. Bound pools and queues, use actual API semantics and avoid unverified zero-copy.
- Model netif/PCB/PPP lifecycle, timers, cancellation and callback context. Distinguish PPP link, auth and network protocol readiness; verify L2TP role/version/features and separate IPsec security from L2TP/PPP.
- Handle loss, timer scheduling, fragmentation, backpressure, memory allocation failure and teardown on actual port. No silent protocol downgrade, unprotected L2TP fallback or unsafe cross-language pointer retention.
- Validate authorized target build/runtime, real packet exchange and selected PPP/L2TP peer interoperability, core-thread assertions, memory/pbuf/PCB balance and repeated shutdown. Do not claim support from header presence.

- Use focused lwip-expert references. Coordinate with independently active c-concurrency/c-testing/c-build/cmake-core, go-cgo/android-ndk-jni for actual native boundaries, ipsec-strongswan for IPsec, network-dataplane for pipeline, network-testing for labs and android-vpn for platform policy. No IPsec or Android activation is implied.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.
