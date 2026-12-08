# Floating-point contracts

- Establish supported formats, precision, rounding, floating environment, compiler flags and libc math behavior. ISO C does not guarantee every target implements IEC 60559/IEEE 754 semantics; verify feature macros and target documentation.
- Choose tolerances and comparison strategy based on required units, error budget and algorithm; no universal epsilon. Treat NaN, infinity, signed zero, subnormal and overflow/underflow behavior explicitly when accepted by the API.
- Check domain/range, return values, math_errhandling, errno and floating exceptions as supported by the selected library. Never infer all math errors set errno. Distinguish finite and representable range before converting to integers; casts do not saturate.
- Do not use float equality as a blanket error or blanket tolerance as a fix. Preserve exact comparisons when part of an exact contract (e.g. zero sentinel with documented semantics).
- Reassociation, contraction, fast-math, excess precision and rounding assumptions affect numerical and exceptional behavior. Do not change flags to speed a computation without checking required semantics and representative tests.
- Serialization needs specified encoding/precision and locale behavior, not raw object representation. Test relevant edge values, reproducible numerical oracles and actual optimized configuration.
- Sources: applicable ISO clauses, CERT FLP, GCC/Clang optimization and math options, selected libc via official-sources.md.
