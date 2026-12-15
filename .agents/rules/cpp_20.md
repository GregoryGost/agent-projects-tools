# C++20 rules

Apply only within the targets and configurations of an enabled C++20 Profile in `AGENT_PROJECT.md`. The section must declare `C++20` and the exact `cpp_20.md + cpp-20` pair, including when selected through Active Rules/Active Skills or the `cpp-20` stack profile. A newer compiler, an isolated flag or a task mention cannot select this profile.

## Required skills

- `cpp-20`
- `cpp-core`

Required base rule (independently active)

- `.agents/rules/cpp_core.md`

The mutual `cpp_20.md` and `cpp-20` dependency is intentional. Validate both pairs through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without implicitly enabling them.

## Language and consumer contracts

- Establish the promised standard and effective mode per target, translation unit and consumer from the profile, sources, build commands and CI. A C++20 implementation may still have a C++17 public interface. Preserve the supported minimum, extension policy and ABI for every affected consumer.
- Check feature availability in the actual compiler, standard library and runtime separately. Verify adopted defect fixes where they change behavior. Do not rely on C++23 facilities, vendor extensions or a newer default for a portable C++20 contract.
- Inspect shared inline definitions, templates, exported declarations, layout, overload resolution and linkage across modes. Keep C++20-only dependencies out of the C++17 path. Investigate inconsistent definitions under the one-definition rule (ODR) even when the link succeeds.
- For views, spans and coroutine parameters, prove the backing object survives every use. For suspension, stop callbacks and shared state, identify owners, thread of execution, synchronization, completion and destruction paths.
- Do not change standards, migrate headers to modules, replace threading models, add compatibility layers or install libraries merely because the profile is selected. Respect the current authorization and existing project choices.

## Verification

Use approved commands on affected targets and real consumers. Separate compile, link, diagnostic and runtime evidence. Report failed checks with their diagnostics. Mark unavailable or mismatched required checks NOT VERIFIED and identify the affected configuration. Explain the concrete consequence and smallest compatible remedy.

## Optional coordination

Use `cpp-cmake` for C++ build mechanics, `cpp-testing` for test design, `cpp-style` for formatting and the relevant Qt materials for framework behavior only when independently active and dependency-valid.
