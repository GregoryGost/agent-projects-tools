# Versions, compatibility and policies

- Distinguish installed CMake version, project minimum, selected policy version, dependency minimums, generator availability and preset schema version. Read top-level and nested minimum/policy declarations.
- cmake_minimum_required establishes minimum and policy settings; a minimum...policy_max range is not a maximum supported CMake version. Use only a tested policy range; do not silently raise the minimum or set all policies NEW/OLD to hide failures.
- Resolve deprecation/removal against release notes and the actual affected policy. CMake 4.0 removed compatibility with policy versions older than 3.5; older projects need a deliberate compatibility assessment, not an unconditional upgrade.
- Check command, argument, property, generator expression and module introduction versions independently. Package/SDK/compiler capabilities are not determined by the CMake version alone.
- Use project-declared matrix, including minimum-supported CMake when required; a successful run on latest does not prove older support. For untested matrix entries record NOT VERIFIED.
- Keep policy adjustments local and justified. Policy warnings from dependencies are not automatically permission to patch vendored code or change global behavior.
Sources: [cmake_minimum_required](https://cmake.org/cmake/help/latest/command/cmake_minimum_required.html), [policies](https://cmake.org/cmake/help/latest/manual/cmake-policies.7.html), [release notes](https://cmake.org/cmake/help/latest/release/index.html).
