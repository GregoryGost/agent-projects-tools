# Make, Meson and existing build systems

- Read actual Makefiles/includes, selected make implementation, target graph, compiler variables, dependency generation, shell/quoting, conditional platform flags and CI. GNU Make features are not universal POSIX make.
- Preserve project override and environment semantics; distinguish CPPFLAGS, CFLAGS, LDFLAGS and LDLIBS where used, compile versus link rules and ordering. Use explicit target dependencies; don't rewrite the build system to force a convention.
- For Meson inspect project language/default_options, c_std, target overrides, native/cross files, compiler checks, dependency versions and existing test registration. Check exact Meson version and effective backend command.
- Make/Meson configuration, dry-run, generated files and dependency discovery may have side effects; honor request routing, do not download subprojects or regenerate whole build state by default.
- Use actual selected build/diagnostic database or provider, not an assumed CMake workflow. Re-run affected target and authorized checks with reported config, version and commands.
