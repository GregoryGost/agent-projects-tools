# netem impairment design

Apply tc netem only to explicitly owned lab egress, with actual direction, delay/jitter/loss/duplicate/reorder/rate parameters and optional supported seed. Loss/reorder timing depends on qdisc placement and kernel timers; verify actual impairment, including reverse direction where required. netem is not a full network model; account for TCP behavior and queue capacity. Avoid modifying root qdisc on host or shared links. Record setup/teardown and observed counters; do not claim deterministic result from configured percent alone.

Verify the actual selected version and [primary sources](official-sources.md).
