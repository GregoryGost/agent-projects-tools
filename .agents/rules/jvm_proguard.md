# JVM ProGuard rules

Select through `jvm_proguard.md` in Active Rules, `jvm-proguard` in Active Stack Profiles or the enabled profile with the exact pair. Check the JVM ProGuard Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `jvm_proguard.md + jvm-proguard` pair even with list or stack selection.

## Required skills

- `jvm-proguard`

## Engineering constraints

- Select ProGuard only for an explicitly transformed JVM artifact. Android AGP builds retain R8 unless a different pipeline is explicitly established.
- Prove reader support, build integration and execution separately. Do not use shrinking or obfuscation as a Java release conversion or a security boundary.
- Keep only justified entry points, names, attributes and resources. Investigate unresolved classes and broad retention. Secure per-build mappings and verify the actual distributable.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
