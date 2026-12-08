# Idiomatic C without semantic churn

- Follow project conventions and verified dialect. Prefer readable control flow, explicit narrow linkage, meaningful types/names, initialized state, clear ownership and error paths. No universal C style guide overrides project contracts.
- Prefer functions over macros when equivalent; don't replace required preprocessor or ABI constructs for style. Keep declarations, public headers and implementation consistent; preserve const/volatile/restrict semantics.
- Express units, capacity and count distinctly. Keep cleanup paths clear; a bounded forward goto cleanup is legitimate in staged C acquisition. Avoid excessive abstraction, boilerplate and comments that repeat syntax.
- Preserve naming/ABI of public symbols, macros, structs, callbacks, generated/vendor code and foreign consumers. Do not alter behavior or expand code scope for aesthetics.
- When the independent code-comment-quality pair is active, document every affected authored declaration including local/loop variables, using verified behavior and natural project language; group comments name each binding. Do not use this profile to waive core safety requirements.
