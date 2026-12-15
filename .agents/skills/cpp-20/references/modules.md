# Named modules and their consumers

## Establish the interface

- Identify each named module's single primary interface, interface partitions, implementation partitions and ordinary implementation units. Map imports and re-exports. Only units of that module may import its partitions. Its primary interface must export all interface partitions directly or indirectly.
- Check **visibility** for name lookup separately from **reachability** of declarations and definitions used to instantiate templates or enforce constraints. A private import can make declarations reachable without making their namespace names visible to clients. Use `export import` only for intended public dependencies.
- For exported templates, inline definitions and default arguments, check needed definitions at the consumer and dependencies on translation-unit-local entities. Investigate declarations attached to different modules before moving a declaration between a header and a module.
- A global module fragment can accommodate textual includes that depend on macros. A private module fragment belongs to a primary interface that must be the module's only unit. Do not combine it with separate implementation units or partitions.

## Preserve other modes

Importing a named module does not export its preprocessing macros. A directly imported header unit can expose macros and has its own compilation context. Check configuration macros, include order and support before replacing textual inclusion. C++20 named modules do not guarantee support for `import std;`, which was standardized for C++23.

A C++17 consumer cannot depend on C++20 import syntax. Preserve the supported header path and check linkage, shared definitions and ownership if both interfaces are provided. Do not move an existing library to modules solely because its implementation uses C++20.

## Consumer checks

Compile a real importer using only the intended interface, instantiate exported templates and link required implementation objects. Check a change to an interface and the affected rebuild. Confirm compiler, scanner, generator and binary module interface compatibility per configuration. For CMake-specific file sets, scanning and export limitations, use the independently active `cpp-cmake` module reference. Keep the project's actual build system.
