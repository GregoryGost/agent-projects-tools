# C Style rules

Activate only via exact c_style.md Active Rules entry, c-style Active Stack Profiles entry, or enabled C Style Profile naming the exact rule/skill pair. Merely mentioning C or having tools installed does not activate materials.

## Required skills

- c-style
- c-core

Required rule: .agents/rules/c_core.md (must be independently active).

## Engineering constraints

- Prefer existing project conventions and supported formatter/config/version; no universal GNU/kernel/MISRA style or new style config by default.
- Preserve ABI, public names, macros and observable semantics. Scope formatting to authorized files/ranges and review actual diff; never mass-format or fix-all.
- Do not waive c-core correctness and safety for style. Honor independently active code-comment-quality pair; distinguish style from correctness findings and mark required unavailable checks NOT VERIFIED.
