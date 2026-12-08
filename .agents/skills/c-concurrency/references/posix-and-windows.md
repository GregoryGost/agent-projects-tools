# Platform concurrency boundaries

- ISO C11+ <threads.h> and <stdatomic.h> availability varies with edition, implementation, compiler and libc; verify actual target features and link flags. ISO C threads do not define pthread or Win32 extensions.
- POSIX: verify pthread_create/join/detach, mutex/condition and cancellation contracts; many pthread functions return error codes directly rather than set errno. Clock selection, timed wait semantics, robust mutex recovery and thread attributes require the selected POSIX/runtime version.
- Windows: verify thread creation API (including CRT-sensitive choice), handle ownership/CloseHandle, wait results, critical sections/SRW locks/condition variables and Interlocked alignment/order. Closing a thread handle is not terminating the thread.
- Distinguish process-shared from process-local synchronization and actual platform support; avoid mixing APIs or assuming an ABI/layout for synchronization objects across OS/CRT.
- Thread affinity, callbacks, signal/console handlers and TLS have platform-specific limitations. Do not import kernel/RTOS memory models into hosted user-space C.
- Preserve target policy and wrappers already selected. Do not add fallback libraries, convert threading backends or alter scheduling without authorization. Use official Open Group and Microsoft docs, version-matched libc/compiler docs.
