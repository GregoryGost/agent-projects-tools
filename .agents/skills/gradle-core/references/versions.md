# Version authority and diagnostics

For a conflict trace the requested coordinate and alias, applicable platform constraints, strict versions, conflict resolution, substitutions and lock state. Inspect `dependencies` and `dependencyInsight` with the real project path, resolvable configuration and module selector. Do not infer the result from file order.

With native Gradle platforms, constraints participate in resolution. With the Spring dependency-management plugin the last imported BOM takes precedence for overlapping managed entries. Identify which mechanism actually applies. Require an explained compatibility or security need for overrides and validate both outgoing metadata formats when publishing.
