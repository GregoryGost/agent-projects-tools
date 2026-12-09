# 4 KB and 16 KB page-size compatibility

- Android 15 supports 16-KB page-size devices. Check required delivery policy and target architecture; do not assume all newer devices use 16 KB. NDK r28+ defaults to 16-KB ELF alignment; older NDK configurations require version-specific linker settings (current guide gives max-page-size and common-page-size=16384). Inspect actual output including transitive prebuilts.

- Check every relevant ELF PT_LOAD segment alignment (e.g. llvm-objdump -p / llvm-readelf -l) against official guide, not section or file size. Verify ZIP alignment of uncompressed native libraries in final installable APKs (e.g. zipalign -c -P 16 -v 4 with supported Build Tools); for AAB inspect bundle config and actual generated splits, not only bundle or universal debug APK. Compressed-library packaging has different constraints.

- Use sysconf(_SC_PAGESIZE)/getpagesize at runtime and checked arithmetic for mmap offsets, mapping/protection alignment and allocation boundaries. Distinguish logical block size from OS page size; do not hardcode PAGE_SIZE=4096. Check external Go/native libraries with actual toolchain too.

- Run representative 4-KB and 16-KB runtime devices/images as required; verify adb -s SERIAL shell getconf PAGE_SIZE and actual app/native behavior (load, allocation/mmap, feature paths). Compatibility mode or successful install is not proof of correct native operation.

- Record each ABI/SO/artifact hash, ELF and packaging checks and observed runtime page size. Required missing combinations are NOT VERIFIED.

## Primary sources

- https://developer.android.com/guide/practices/page-sizes
- https://developer.android.com/tools/zipalign
- https://developer.android.com/tools/bundletool
