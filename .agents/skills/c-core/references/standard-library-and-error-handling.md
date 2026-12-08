# Standard library, input/output, signals and errors

- Establish each function's preconditions, return/error convention, state effects and thread/signal safety from the selected edition/libc. Check failure before consuming outputs; errno is meaningful only where the function specifies it and after the documented result. Save it before intervening calls when needed.
- Match format specifiers and variadic argument types (promotions, size_t, ptrdiff_t, fixed-width macros); validate format sources. Never pass external text as a format string. Check formatted I/O result and output capacity.
- For fread/fwrite distinguish item counts from byte counts, short results, EOF and ferror; handle flush/close failures where the contract requires durable output. Text/binary modes, seek/offset ranges and line endings vary by platform.
- For character classification/conversion pass EOF or values representable as unsigned char; check locale-sensitive behavior and conversion state. Distinguish byte sequences from characters and encoding policy.
- Check environment lifetime/ownership and concurrent mutation; do not assume getenv output is owned or permanent. Use documented APIs for time, random values, filesystem and OS-specific behavior; ordinary rand is not a cryptographic source.
- Signal handlers have restricted permissible operations; ISO C and POSIX async-signal-safety are different contracts. Do not call arbitrary logging, malloc or synchronization functions there. Use only a verified signal-safe handoff compatible with the selected platform.
- Define stable error/status and output ownership, including partial I/O and cleanup errors; no silent defaults, ignored results or invented error protocol. CERT FIO/ENV/SIG/ERR/API via official-sources.md.
