# Critical review

- [ ] Identify exact gVisor module revision, Go/toolchain compatibility, selected stack protocols, NIC/link endpoints, addresses, route table, transport endpoints and actual platform. Treat APIs as revision-dependent; standalone netstack does not imply runsc sandbox isolation.
- [ ] Prove packet injection/egress, PacketBuffer refs, views, headroom and mutation contracts for each API and error path. Bound queues and work; no premature reuse, double DecRef, or unsupported zero-copy.
- [ ] Distinguish IP forwarding from TCP/UDP relay and local delivery. Verify actual route, address ownership, forwarding, spoofing/promiscuous settings, endpoint/source selection and allowed egress; no universal raw-IP capability from relay.
- [ ] Follow exact TCP ForwarderRequest completion and endpoint creation contract, UDP forwarder separately, waiter/readiness and gonet semantics. Bound pending requests and flows, handle deadlines, partial stream I/O, datagram boundaries, half-close and cancellation.
- [ ] Close endpoints, wake blocked I/O, drain/release buffers, remove link resources and wait for actual worker completion in verified order. Account for MTU/checksums/offload and protocol/family limitations; no fallback bypass.
- [ ] Verify authorized actual stack with positive/negative traffic, malformed packets, unsupported protocol/family, concurrent teardown and resource checks; record selected version and actual data path rather than build alone.

- [ ] For selected forwarder/channel APIs, test successful, refused and failed endpoint creation, exactly-once TCP completion, UDP request consumption/rejection and no deferred use of a released request. Verify short-count writes, release on queue-full/cancel, ingress racing Close, and notification teardown; do not assume Close/Wait stops an external injector.
- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.
