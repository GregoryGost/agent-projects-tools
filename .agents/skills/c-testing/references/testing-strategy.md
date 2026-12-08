# Native test boundaries and oracles

- Derive independent oracles from original requirements and verified API/ABI contracts, not current implementation quirks. Identify actual runner, test discovery, build config, environment and fixtures; test the narrowest real boundary then required broader suite.
- Check empty/single/maximum valid inputs, just-outside boundaries, invalid inputs the API promises to handle, exact fit/truncation, allocation failures, partial init, error propagation, ownership/cleanup and changed ABI/FFI consumers. Do not invoke documented UB as if it were a valid negative API case; a diagnostic experiment is different from acceptance.
- Use deterministic fixtures and controlled synchronization; avoid arbitrary sleeps, production data, shared network state and hidden test ordering. Test relevant optimized builds separately from debug/instrumented variants.
- Preserve scope and existing framework; use real test targets/registered tests. Check actual execution count and exit status; a successful build or zero discovered tests is not passing acceptance.
- Test ownership/borrow/transfer and repeated lifecycle only when supported by contract. Fault injection must be scoped; no extra production feature solely to test.
- Report exact code/test/fixture/config snapshot, independent oracle, command, target, result and cleanup. Required missing gates NOT VERIFIED; sanitizer/debug/coverage evidence is supplementary.
