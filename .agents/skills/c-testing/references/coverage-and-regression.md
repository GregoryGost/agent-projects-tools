# Coverage and regression evidence

- Use project-selected baseline and measurement (line/branch/function, gcov/llvm-cov or approved runner), source scope, compiler/version, instrumented config and test set. No universal coverage threshold; don't import another language's gate.
- Coverage shows executed instrumentation, not oracle strength or proof of UB/race/resource correctness. Check skipped/discovered counts, exclusions, generated/vendor scope and incompatible merged results.
- Convert verified defects into focused regression tests within authorized paths. Reproduce failure before fix when feasible; distinguish assertion failure, instrumentation/environment issue and suspected flake.
- Use actual optimized/target matrix where necessary; do not compare incompatible coverage configs or substitute coverage for required tests. Report exact commands, snapshot and unverified checks; no fake PASS.
