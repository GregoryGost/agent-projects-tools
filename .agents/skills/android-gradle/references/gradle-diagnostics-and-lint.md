# Gradle diagnostics and Android Lint

- Identify effective task, variant, diagnostic provider, plugin versions and severity/baseline. Compiler, IDE inspections and Android Lint differ; CLI lint does not guarantee access to unsaved IDE diagnostics.

- Use actual project commands (e.g. :app:lintRelease, dependencies/dependencyInsight with real configuration) and preserve original failure and stack trace. Diagnose configuration, resolution, compile, resource, shrink, package and runtime separately.

- Do not blanket suppress, regenerate baselines or downgrade severity to pass. Apply scoped justified fixes and validate final saved snapshot. Report existing versus introduced findings and unavailable provider.

- Verify relevant lint reports and tasks, including release-specific issues; document command, variant, result and limitations.

## Primary sources

- https://developer.android.com/studio/write/lint
- https://docs.gradle.org/current/userguide/command_line_interface.html
- https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html
