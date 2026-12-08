# Test runner and framework selection

- Use the existing runner/framework/version and registrations. A plain C harness, CTest runner, Meson test, Make targets, Unity/CMock (ThrowTheSwitch, not the Unity game engine), cmocka, Check or Criterion are possible choices; none is required.
- Verify language/runtime compatibility, supported targets, mocking/linking policy, fixture lifecycle and discovery. CTest is a runner not a C assertion library; don't assume its availability in non-CMake projects.
- Do not rely on assert in builds with NDEBUG as the sole acceptance assertion. Check runner exit status, test count, actual assertions and fail propagation; avoid dependence on execution order.
- Use project-approved isolated test processes, ports, files and mocks; no arbitrary install, framework migration or production startup. Verify resource cleanup on failure/timeout. See testing-strategy.md.
