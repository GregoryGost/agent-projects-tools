# Bounded runtime diagnostics

- Reproduce the actual symptom on a project-approved isolated target/configuration with known inputs and symbols; inspect current evidence first. Check permission for launches/attachments, files, core dumps, data exposure and interactive input.
- Use installed project-selected GDB/LLDB or platform debugger only where supported and authorized; debugger observation is diagnostic, not final test acceptance. Prefer a bounded command or a controlled interactive session; fall back to logs/tests if input is unavailable.
- Check relevant frame, variables, error return and ownership state without invoking target functions or changing memory unless explicitly authorized. Optimized builds can reorder operations and hide variables; debug rebuild changes conditions.
- Reproduce allocation, lifecycle and concurrency symptoms without introducing shared-process side effects; timing perturbation may change the observed failure. Do not conclude race freedom from debugger behavior.
- Own and clean up spawned debuggee/debugger/temp resources on completion, failure or interruption; verify termination when observable. Never stop unrelated/shared processes or attach without scope. Respect read-only specialist constraints.
- Report actual version, command, target/config, evidence, reproduced versus inferred cause, gaps and next smallest check. See AGENTS.md, project diagnostic policy and official-sources.md.
