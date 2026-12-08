# Bounded fuzz and property checks

- Use only project-owned or explicitly authorized isolated local targets with supported existing tooling. Select narrow byte/parser/codec/container APIs where input variation meaningfully tests their documented behavior.
- Define an independent invariant/oracle (valid result, error contract, round-trip where specified, no supported sanitizer findings); respect API preconditions. Handle arbitrary input lengths safely in the harness, not by forcing undefined caller behavior.
- Use small relevant seeds, deterministic reproducers and finite run/time/memory limits. Avoid network/production dependencies, destructive inputs to live systems, and unbounded resource consumption. Restore/reset mutable harness state and release owned resources every iteration.
- Select already approved LibFuzzer/AFL++/other runner, instrumentation and corpus policy; no automatic dependency installs or persistent fuzz infrastructure. Check target linkage, coverage and sanitizer compatibility.
- Treat findings as reproducible defects only after independent diagnosis of target versus harness/environment. Preserve minimal safe regression input and rerun final snapshot. No claim that finite fuzzing proves memory safety.
- Consult selected tool docs via official-sources.md; use c-core buffer/UB contracts.
