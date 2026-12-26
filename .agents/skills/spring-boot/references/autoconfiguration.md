# Custom starters and backoff

Keep dependencies in the starter and conditional behavior in auto-configuration. Register candidates through `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports`. Isolate optional types behind classpath conditions before resolving bean method signatures.

Apply missing-bean conditions with the intended type and context search scope. Ordering affects definition processing. Express instance dependencies through injection. Use `ApplicationContextRunner` for defaults, overrides and property variants, and `FilteredClassLoader` to prove absence paths.
