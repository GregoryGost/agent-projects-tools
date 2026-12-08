# Project-selected formatting and naming

- Read .clang-format, .editorconfig, project naming and tool versions; inspect local patterns, generated/vendored files and scope. Where silent use consistent existing style, not imported Linux/GNU/MISRA rules.
- Use only selected supported formatter/check command for authorized touched files/ranges; inspect actual diff. No blanket -i, broad rename, generated file edits or new formatter configuration by default.
- Respect preprocessor line continuations, comments, macros and language dialect; formatting success does not prove correctness. Keep API/ABI naming changes separate and explicitly authorized.
- Confirm check on final snapshot, distinguish STYLE versus correctness findings and report missing required tool as NOT VERIFIED. Core memory/lifetime/UB requirements always apply independently.
