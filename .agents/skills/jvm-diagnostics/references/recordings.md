# JFR, threads and memory

Use target-supported `jcmd` help and impact descriptions. Bound JFR duration and size, check event thresholds and dropped events, and inspect with JDK Mission Control. Correlate allocation stacks, lock waits, parks and I/O with workload phases. Select a virtual-thread-aware dump for virtual threads.

Native Memory Tracking needs startup configuration and has limited coverage of third-party allocations. Compare baseline and deltas. A heap dump may pause the process, exhaust disk and expose secrets. Require appropriate authorization, storage and deletion policy. Do not enable costly diagnostics by default.
