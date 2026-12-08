# Preprocessor, headers and translation units

- Use self-contained headers, supported include guards, direct required includes, narrow public declarations and matching definitions. Do not rely on incidental transitive includes, build order or IDE index.
- Prefer typed functions or static inline helpers for ordinary operations when semantics permit. Function-like macros may evaluate arguments multiple times; parenthesize expansions/arguments where appropriate and handle statement-like macros safely. No unsequenced side effects or surprising control flow in macro arguments.
- Preserve preprocessor feature gates, platform defines, reserved identifier namespaces and documented configuration. Do not invent fallback definitions for missing system APIs or feature macros.
- Understand C inline/external linkage rules under actual dialect (GNU89 differs from ISO C99+). Keep exactly the intended external definition, and use static for TU-private helpers where appropriate. Avoid tentative-definition/linker assumptions such as common symbol merging.
- Public headers require C and C++ compatibility only if the contract promises both. Guard extern "C" with __cplusplus; it does not make C language syntax or layouts universally C++-compatible. Confirm actual consumers.
- Review multiple compilation variants, generated/vendor ownership and macro expansions when relevant; do not globally redefine macros or mass-edit includes to fix a local diagnostic. CERT PRE/DCL/API and compiler docs via official-sources.md.
