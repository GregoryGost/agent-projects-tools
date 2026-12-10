---
name: c-style
description: "Use for idiomatic C naming, headers, formatting, style review and scoped API-preserving formatting changes."
---

# C Style — version-aware C engineering

## Activation

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/config. Use c_style.md only when independently active. File presence or mentioning C is not activation; this skill does not activate rules or other overlays. Respect request routing and declared dependency validation.
## Required Dependencies

- c-core
- .agents/rules/c_core.md

## Workflow

1. Read project convention, local patterns, .clang-format/.editorconfig and tool versions. Confirm authorized touched paths/ranges and generated/vendor ownership.
2. Preserve public/FFI names, macro semantics and observable behavior; prefer consistent readable C. Core semantic safety applies regardless of style activation.
3. Run only selected approved formatting/check commands and examine actual diff. Report style separately from correctness and required missing checks; no global format or config by default.
4. When independent comment-quality pair is active follow full declaration documentation coverage.

## Reference routing

- references/idiomatic-c.md — idiomatic c.
- references/formatting-and-naming.md — formatting and naming.
- references/official-sources.md — official sources.

Load only relevant references; use official-sources.md for version-sensitive or disputed contracts.
