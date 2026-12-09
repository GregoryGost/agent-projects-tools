# Android ABIs and ELF

- Determine required ABI set (armeabi-v7a, arm64-v8a, x86/x86_64 as selected) and ELF class, machine, endianness and actual calling convention. Device ABI support and package ABI filters are independent.

- Verify architecture-specific layout/alignment, pointer widths, float/variadic rules and atomics against ABI documentation; do not assume desktop Linux ABI or 64-bit long everywhere.

- Inspect llvm-readelf -h/-l/-d/-Ws or supported equivalent on every delivered SO, including prebuilts; compare DT_NEEDED closure, exports, LOAD alignment and native API compatibility. Distinguish ELF section alignment from program segment alignment.

- Verify installation/loading and calls per required ABI; an emulator for x86_64 does not exercise ARM code.

## Primary sources

- https://developer.android.com/ndk/guides/abis
- https://developer.android.com/ndk/guides/cpu-features
- https://developer.android.com/guide/practices/page-sizes
