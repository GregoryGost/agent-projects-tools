# CPack and packaging boundaries

- Use existing CPack configuration only when packaging is in scope. Identify generator, platform, configuration, install rules, components, staging layout, runtime dependencies and package metadata. CPack generators differ from build generators.
- Package artifacts follow install rules and generator-specific behavior; check component packaging, permissions, symlinks, licensing, runtime dependencies and intended paths. Do not assume all generators accept the same variables.
- Select actual CPackConfig.cmake, preset or project command; configure/build/test/install/package are distinct acceptance stages. Package creation may execute scripts, consume tools and write artifacts; no automatic installer execution, signing, deployment or publishing.
- Validate expected manifest/content and isolated install/consumer or runtime only when authorized; report untested package platforms/configurations and unavailable packaging tools.
Sources: [cpack CLI](https://cmake.org/cmake/help/latest/manual/cpack.1.html), [CPack module](https://cmake.org/cmake/help/latest/module/CPack.html), [CPack generators](https://cmake.org/cmake/help/latest/manual/cpack-generators.7.html).
