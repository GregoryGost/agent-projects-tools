---
name: c-testing
description: "Use for native C tests, independent oracles, sanitizers, fuzzing, allocation failure, regression and resource validation."
---

# C Testing — version-aware C engineering

## Activation

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/config. Use c_testing.md only when independently active. File presence or mentioning C is not activation; this skill does not activate rules or other overlays. Respect request routing and declared dependency validation.
## Required Dependencies

- c-core
- .agents/rules/c_core.md

## Workflow

1. Derive independent oracles from original requirements and public contracts; inspect real runner, config, fixtures, CI and supported targets.
2. Select focused unit/integration/ABI/concurrency boundary and relevant negative/size/resource cases. Keep tests scoped and deterministic, and do not treat intentional UB as a contractual input.
3. Use authorized project-selected runner and instrumented configs; verify sanitizer compatibility and actual execution. Fuzz only authorized isolated local targets with bounded runs. Do not install frameworks or create production abstractions for tests.
4. Release owned fixtures/processes even on failure. Recheck final snapshot, exact commands, oracles, results and missing required gates (NOT VERIFIED). Concurrency-specific guidance requires independently active c-concurrency, but tests must still cover applicable concurrency contracts.

## Reference routing

- references/testing-strategy.md — testing strategy.
- references/sanitizers.md — sanitizers.
- references/fuzzing.md — fuzzing.
- references/failure-injection.md — failure injection.
- references/coverage-and-regression.md — coverage and regression.
- references/test-frameworks.md — test frameworks.
- references/official-sources.md — official sources.

Load only relevant references; use official-sources.md for version-sensitive or disputed contracts.

When independently active, network-testing owns isolated topology, fault injection, packet capture and egress evidence. C testing retains language runner, ABI/sanitizer/fuzz and resource validation; selected protocol/stack and network-dataplane materials supply network oracles. No privileged or live-network test is implied.
