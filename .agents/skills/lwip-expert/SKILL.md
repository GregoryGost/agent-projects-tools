---
name: lwip-expert
description: "Use for lwIP TCP/IP stack integration, NO_SYS/tcpip_thread, raw/netconn/socket APIs, pbuf ownership, netif, timers, memory pools, PPP and L2TP."
---

# lwIP Expert

Own lwIP C integration, port/config, PPP/L2TP and exact stack resource/thread contracts. Not a general kernel routing, IPsec or VPN policy engine.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply lwip_expert.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md
- c-core
- .agents/rules/c_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Identify exact lwIP tag/fork, lwipopts.h, port/sys_arch, enabled protocols/APIs, NO_SYS/core-locking, callbacks and scheduler. Verify actual feature and ABI matrix before assuming upstream behavior.
2. Respect execution context: raw API and core-owned state require the documented core thread/lock or single main loop; netconn/socket thread-safety has per-object restrictions. Do not block core callbacks or call unsupported APIs from IRQ/foreign threads.
3. Prove each pbuf chain/reference, headroom, mutable lifetime, ownership on enqueue, callback return, send failure and custom free. Bound pools and queues, use actual API semantics and avoid unverified zero-copy.
4. Model netif/PCB/PPP lifecycle, timers, cancellation and callback context. Distinguish PPP link, auth and network protocol readiness; verify L2TP role/version/features and separate IPsec security from L2TP/PPP.
5. Handle loss, timer scheduling, fragmentation, backpressure, memory allocation failure and teardown on actual port. No silent protocol downgrade, unprotected L2TP fallback or unsafe cross-language pointer retention.
6. Validate authorized target build/runtime, real packet exchange and selected PPP/L2TP peer interoperability, core-thread assertions, memory/pbuf/PCB balance and repeated shutdown. Do not claim support from header presence.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| Stack APIs and architecture | references/lwip-architecture.md |
| Build options and platform port | references/lwipopts-configuration.md |
| NO_SYS, core thread and locking | references/threading-model.md |
| Raw TCP/UDP PCB contracts | references/raw-api.md |
| Sequential and socket APIs | references/netconn-and-sockets.md |
| pbuf chains, refs and custom buffers | references/pbuf-ownership.md |
| Pools, allocation failure and limits | references/memory-pools.md |
| Network interface and packet I/O | references/netif-lifecycle.md |
| Timeouts and clock integration | references/timers-and-timeouts.md |
| PPP phases, authentication and address readiness | references/ppp-architecture.md |
| PPP PCB ownership and teardown | references/ppp-lifecycle.md |
| PPP over L2TP upstream scope | references/pppol2tp.md |
| L2TP and IPsec boundaries | references/l2tp-ipsec-boundary.md |
| Packet copies, statistics and runtime evidence | references/zero-copy-and-diagnostics.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active c-concurrency/c-testing/c-build/cmake-core, go-cgo/android-ndk-jni for actual native boundaries, ipsec-strongswan for IPsec, network-dataplane for pipeline, network-testing for labs and android-vpn for platform policy. No IPsec or Android activation is implied.
