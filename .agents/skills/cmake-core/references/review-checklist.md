# CMake evidence-based review checklist

- Scope: actual requirement, smallest sufficient change, no unauthorized new feature, dependency, generator, version, install, deployment or infrastructure.
- Compatibility: minimum and installed version, policies, preset schema, enabled languages, toolchain/platform/architecture, configuration and consumer contract.
- Graph: correct target type, effective usage requirements, static link closure, generated outputs and dependency ordering; no unnecessary global flags or absolute installed paths.
- Dependency resolution: verified package targets, version, provider, provenance, host/target separation and approved acquisition.
- Diagnostics: actual saved source snapshot, compile/link commands, existing compilation DB/provider, generated headers, no claim of unsupported IDE parity.
- Acceptance: relevant configure/generate/build/test/consumer/packaging stages, expected test counts, configuration matrix, incremental/parallel behavior if impacted, exact observed failures and gaps.
- Effects: configure and automatic reconfigure, custom commands/tests, network, filesystem/cache writes and exclusively owned resource cleanup; verify permission before running.
- Report path/line, category (CORRECTNESS, COMPATIBILITY/ABI, RESOURCE, SECURITY, DESIGN, PERFORMANCE or STYLE), concrete evidence, smallest correction and validation. Separate confirmed defects from suspected risks; recheck affected final snapshot after a fix. Required unavailable checks are NOT VERIFIED.
