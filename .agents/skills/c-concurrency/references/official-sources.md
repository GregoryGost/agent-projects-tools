# Concurrency primary sources

Start with c-core/references/official-sources.md for WG14 editions/corrections and CERT CON/SIG/API/POS/WIN. The applicable ISO clauses for multithreaded executions, atomics and threads depend on edition; public drafts are not published text. [WG14 DR 431](https://www.open-std.org/JTC1/SC22/wg14/www/docs/dr_431.htm) records the atomic aggregate comparison problem; consult its resolution and the selected published edition.

- [POSIX.1-2024](https://pubs.opengroup.org/onlinepubs/9799919799/): Base Definitions memory synchronization, pthread functions and signal/cancellation contracts. Verify actual libc/OS implementation and supported older POSIX version.
- [Microsoft synchronization](https://learn.microsoft.com/en-us/windows/win32/sync/synchronization), [processes and threads](https://learn.microsoft.com/en-us/windows/win32/procthread/processes-and-threads), [Interlocked functions](https://learn.microsoft.com/en-us/windows/win32/sync/interlocked-variable-access): Windows-specific contracts.
- [GCC atomic builtins](https://gcc.gnu.org/onlinedocs/gcc/_005f_005fatomic-Builtins.html), [Clang language extensions](https://clang.llvm.org/docs/LanguageExtensions.html): implementation extensions, not portable ISO promises.
- [Clang ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html), [GCC instrumentation](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html): supported dynamic detection and limitations. Use selected versions and actual architecture.
- For exact memory-order legality, release sequence, consume, feature availability, POSIX clocks or vendor semantics consult version-matched primary texts; do not infer them from C++ examples or treat incomplete public access as verification.
